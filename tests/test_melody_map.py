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
