from __future__ import annotations

import contextlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

from tests import _paths  # noqa: F401  (puts the scripts folder on sys.path)
from tests.midi_writer import write_midi

import melody_map

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURE = os.path.join(ROOT, "tests", "fixtures", "hook-0674")
SCRIPT = os.path.join(_paths.SCRIPTS, "melody_map.py")


def note_counts(m):
    return [len(p["notes"]) for p in m["phrases"]]


def form_rows(m):
    return [(s["name"], s["bars"]) for s in m["form"]["sections"]]


TRAP_FORM = [("Intro", 8), ("Hook 1", 16), ("Verse", 16), ("Hook 2", 16), ("Outro", 4)]
BOOMBAP_FORM = [("Intro", 4), ("Hook 1", 16), ("Verse", 16), ("Hook 2", 16), ("Outro", 4)]


class MelodyMapTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = tmp.name

    def test_hook_0674_phrases(self):
        m = melody_map.build_map(FIXTURE)
        phrases = m["phrases"]
        self.assertEqual(sum(note_counts(m)), 26)
        self.assertEqual(note_counts(m), [7, 5, 7, 7])
        self.assertEqual([p["letter"] for p in phrases], ["A", "B", "A", "C"])
        self.assertEqual([p["id"] for p in phrases], ["P1", "P2", "P3", "P4"])
        self.assertEqual(m["bars"], 8)
        self.assertEqual(m["tempo_bpm"], 102.0)
        self.assertEqual(m["time_signature"], [4, 4])
        self.assertEqual(m["key"], "C:major")
        self.assertEqual(
            m["chords"],
            [
                {"bar": 1, "chord": "Fmaj7"},
                {"bar": 3, "chord": "G7"},
                {"bar": 5, "chord": "Em7"},
                {"bar": 7, "chord": "Am7"},
            ],
        )
        self.assertEqual(m["track"], {"name": "melody", "reason": "named melody"})
        self.assertEqual(
            phrases[0]["notes"][0],
            {"bar": 1, "beat": 1.0, "beats": 1.5, "length": "medium", "strong": True, "pitch": "A3"},
        )
        self.assertEqual(phrases[0]["notes"][-1]["length"], "held")
        self.assertEqual((phrases[0]["start_bar"], phrases[0]["end_bar"]), (1, 2))
        p4_first = phrases[3]["notes"][0]
        self.assertEqual((p4_first["bar"], p4_first["beat"]), (6, 4.0))
        self.assertEqual(phrases[3]["start_bar"], 6)
        self.assertIsNone(m["form"])
        self.assertEqual(m["warnings"], [])

    def test_parent_folder_finds_single_take(self):
        take = os.path.join(self.dir, "0674", "20261215T000000-x")
        shutil.copytree(FIXTURE, take)
        m = melody_map.build_map(os.path.join(self.dir, "0674"))
        self.assertEqual(note_counts(m), [7, 5, 7, 7])
        self.assertEqual(m["key"], "C:major")
        self.assertIn("20261215T000000-x", m["source"])

    def test_folder_without_take_errors(self):
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            code = melody_map.main([self.dir])
        self.assertEqual(code, 2)
        self.assertIn("composition.mid", err.getvalue())

    def test_poprap_form(self):
        m = melody_map.build_map(FIXTURE, production=os.path.join(FIXTURE, "poprap.json"))
        form = m["form"]
        self.assertEqual(form["style"], "pop-rap")
        self.assertEqual(form["passes"], 2)
        self.assertEqual(
            [(s["name"], s["bars"], s["lyric"]) for s in form["sections"]],
            [
                ("Intro", 8, "nothing"),
                ("Hook 1", 16, "mukhda"),
                ("Verse", 16, "rap"),
                ("Hook 2", 16, "mukhda"),
                ("Outro", 4, "mukhda first half"),
            ],
        )
        verse = form["sections"][2]
        self.assertEqual(verse["syllables_per_bar"], {"relaxed": 8, "typical": 12, "dense": 16})
        self.assertEqual(m["warnings"], [])

    def render(self, name, metadata, encoding="utf-8"):
        """Write a pop-rap render JSON holding just the metadata the form reads."""
        meta = {"style": "pop-rap", "sections": ["Intro", "Hook 1", "Verse", "Hook 2", "Outro"]}
        meta.update(metadata)
        path = os.path.join(self.dir, name)
        with open(path, "w", encoding=encoding) as f:
            json.dump({"metadata": meta}, f)
        return path

    def test_poprap_form_boombap_render(self):
        # A boom-bap render as music-decoder writes it (rap-hooks spike, 88 bpm):
        # its beat is named, and the intro is 4 bars.
        boombap = self.render("boombap.json", {"beat": "boom-bap", "tempo_bpm": 88.0, "duration_s": 155.84727})
        m = melody_map.build_map(FIXTURE, production=boombap)
        self.assertEqual(form_rows(m), BOOMBAP_FORM)
        self.assertEqual(m["form"]["intro_from"], "the render's beat is boom-bap")
        self.assertEqual(m["form"]["tempo_bpm"], 88.0)
        self.assertEqual(m["warnings"], [])
        # The verse's pace follows the render's tempo, not the take's 102 bpm.
        self.assertIn("pop-rap at 88 bpm", melody_map.render_text(m))
        self.assertIn("typical 12 (4.4/s, 192 in all)", melody_map.render_text(m))

    def test_poprap_form_from_duration(self):
        # Renders made before music-decoder recorded the beat have no "beat" key;
        # the intro comes from whichever form fits the duration (minus the 3 s tail).
        old_boombap = self.render("old-boombap.json", {"tempo_bpm": 88.0, "duration_s": 155.84727})
        m = melody_map.build_map(FIXTURE, production=old_boombap)
        self.assertEqual(form_rows(m), BOOMBAP_FORM)
        self.assertIn("56.0 bars", m["form"]["intro_from"])
        self.assertEqual(m["warnings"], [])

        trap = self.render("trap.json", {"beat": "trap", "tempo_bpm": 102.0, "duration_s": 144.29647})
        m = melody_map.build_map(FIXTURE, production=trap)
        self.assertEqual(form_rows(m), TRAP_FORM)
        self.assertIn("60.1 bars", m["form"]["intro_from"])
        # A render tempo off only by float noise names no tempo of its own.
        m["form"]["tempo_bpm"] = m["tempo_bpm"] + 1e-12
        self.assertIn("Form (pop-rap; the melody", melody_map.render_text(m))

        # A length that fits neither form keeps the closer one and says so.
        odd = self.render("odd.json", {"tempo_bpm": 102.0, "duration_s": 120.0})
        m = melody_map.build_map(FIXTURE, production=odd)
        self.assertEqual(m["form"]["sections"][0]["bars"], 4)
        self.assertTrue(any("fits neither" in w for w in m["warnings"]), m["warnings"])

        # With no duration, the trap intro is assumed, with a warning.
        bare = self.render("bare.json", {})
        m = melody_map.build_map(FIXTURE, production=bare)
        self.assertEqual(form_rows(m), TRAP_FORM)
        self.assertTrue(any("duration_s" in w for w in m["warnings"]), m["warnings"])

    def test_render_saved_as_utf16(self):
        # Windows PowerShell 5.1's ">" and Notepad's "Unicode" write UTF-16 with a BOM.
        utf16 = self.render("utf16.json", {"beat": "trap", "tempo_bpm": 102.0, "duration_s": 144.29647}, "utf-16")
        self.assertEqual(form_rows(melody_map.build_map(FIXTURE, production=utf16)), TRAP_FORM)

    def test_long_phrase_warns(self):
        # A Twinkle-style tune: six quarter notes and a half note per two-bar line,
        # with no rest and no held note, so phrasing by ear finds one 12-bar phrase.
        tune = []
        for line_no in range(6):
            start = line_no * 8.0
            tune += [(start + i, 1.0, 60 + i % 5) for i in range(6)] + [(start + 6.0, 2.0, 60)]
        path = os.path.join(self.dir, "twinkle.mid")
        write_midi(path, [("melody", 0, tune)])
        m = melody_map.build_map(path)
        self.assertEqual(note_counts(m), [42])
        self.assertEqual(len(m["warnings"]), 1, m["warnings"])
        self.assertIn("P1 spans 12 bars", m["warnings"][0])
        self.assertIn("--phrase-bars 2", m["warnings"][0])
        self.assertIn("Warnings:", melody_map.render_text(m))

        # Rerun as the warning says: six two-bar lines, and no warning.
        m = melody_map.build_map(path, phrase_bars=2)
        self.assertEqual(note_counts(m), [7] * 6)
        self.assertEqual(m["warnings"], [])

    def test_non_poprap_production_warns(self):
        render = os.path.join(self.dir, "render.json")
        with open(render, "w", encoding="utf-8") as f:
            json.dump({"metadata": {"style": "boom-bap", "sections": ["Intro", "Verse"]}}, f)
        m = melody_map.build_map(FIXTURE, production=render)
        self.assertIsNone(m["form"])
        self.assertTrue(any("pop-rap" in w for w in m["warnings"]), m["warnings"])

    def test_unnamed_tracks_pick_highest_monophonic(self):
        pad = [(bar * 4.0, 4.0, p) for bar in range(4) for p in (48, 52, 55)]
        line = [(i * 1.0, 0.75, 67 + i % 5) for i in range(12)]
        path = os.path.join(self.dir, "song.mid")
        write_midi(path, [("pad", 0, pad), ("line", 1, line)], fmt=0)
        m = melody_map.build_map(path)
        self.assertEqual(m["track"]["name"], "channel 2")
        self.assertIn("highest", m["track"]["reason"])
        self.assertEqual(sum(note_counts(m)), 12)

        # A chord pad above the line still loses: it is not mostly monophonic.
        high_pad = [(start, length, p + 36) for start, length, p in pad]
        write_midi(path, [("pad", 0, high_pad), ("line", 1, line)], fmt=0)
        self.assertEqual(melody_map.build_map(path)["track"]["name"], "channel 2")

    def test_tiny_phrase_merges_forward(self):
        notes = [(0.0, 3.0, 64)] + [(4.0 + i * 0.5, 0.5, 62 + i) for i in range(5)]
        path = os.path.join(self.dir, "tiny.mid")
        write_midi(path, [("melody", 0, notes)])
        m = melody_map.build_map(path)
        self.assertEqual(note_counts(m), [6])
        self.assertEqual(m["phrases"][0]["notes"][0]["length"], "held")
        self.assertIsNone(m["key"])
        self.assertEqual(m["chords"], [])
        self.assertEqual(m["bars"], 2)  # last note ends at beat 6.5

    def test_phrase_bars_override(self):
        m = melody_map.build_map(FIXTURE, phrase_bars=4)
        self.assertEqual(note_counts(m), [12, 14])
        self.assertEqual([(p["start_bar"], p["end_bar"]) for p in m["phrases"]], [(1, 4), (5, 8)])

    def test_track_override_by_name_and_index(self):
        by_name = melody_map.build_map(FIXTURE, track="accompaniment")
        by_index = melody_map.build_map(FIXTURE, track="1")
        self.assertEqual(by_name["track"]["name"], "accompaniment")
        self.assertEqual(by_index["track"]["name"], "accompaniment")
        self.assertEqual(by_name["phrases"], by_index["phrases"])

    def test_cli_json_utf8_on_cp1252(self):
        env = dict(os.environ, PYTHONIOENCODING="cp1252")
        run = subprocess.run(
            [sys.executable, SCRIPT, FIXTURE, "--json"],
            capture_output=True,
            env=env,
            cwd=ROOT,
        )
        self.assertEqual(run.returncode, 0, run.stderr.decode("utf-8", "replace"))
        m = json.loads(run.stdout.decode("utf-8"))
        self.assertEqual(note_counts(m), [7, 5, 7, 7])

        # The text view's length symbols are outside cp1252 too.
        run = subprocess.run([sys.executable, SCRIPT, FIXTURE], capture_output=True, env=env, cwd=ROOT)
        self.assertEqual(run.returncode, 0, run.stderr.decode("utf-8", "replace"))
        self.assertIn("P1 [A]  bars 1-2   7 syllables   ● ○ ○ ○ ○ ○ ━━━━", run.stdout.decode("utf-8"))


if __name__ == "__main__":
    unittest.main()
