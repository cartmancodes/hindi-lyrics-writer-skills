from __future__ import annotations

import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest

from tests import _paths  # noqa: F401  (puts the scripts folder on sys.path)

import fit_check
import melody_map

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURE = os.path.join(ROOT, "tests", "fixtures", "hook-0674")
LYRICS = os.path.join(ROOT, "tests", "fixtures", "lyrics")
GOOD = os.path.join(LYRICS, "hook-0674-good.txt")
LONG_LINE = os.path.join(LYRICS, "hook-0674-long-line.txt")
SCRIPT = os.path.join(_paths.SCRIPTS, "fit_check.py")

with open(GOOD, encoding="utf-8") as _f:
    GOOD_TEXT = _f.read()
GOOD_LINES = GOOD_TEXT.splitlines()


def run_main(argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = fit_check.main(argv)
    return code, out.getvalue(), err.getvalue()


def info(syl):
    i = fit_check.syllable_info(syl)
    return (i.weight, i.hold)


def with_line(index, new_line):
    lines = list(GOOD_LINES)
    lines[index] = new_line
    return "\n".join(lines) + "\n"


class FitCheckTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.map = melody_map.build_map(FIXTURE)

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = tmp.name

    def write(self, name, data):
        path = os.path.join(self.dir, name)
        mode = "wb" if isinstance(data, bytes) else "w"
        with open(path, mode, **({} if isinstance(data, bytes) else {"encoding": "utf-8", "newline": ""})) as f:
            f.write(data)
        return path

    def check_text(self, text):
        return fit_check.check(self.map, fit_check.parse_lyrics(text))

    # --- splitting and syllables ---------------------------------------------

    def test_split_slots(self):
        self.assertEqual(fit_check.split_slots("ते-री ग-ली में शाम_"), ["ते", "री", "ग", "ली", "में", "शाम", "_"])
        self.assertEqual(len(fit_check.split_slots("te-ri ga-li _ _")), 6)
        self.assertEqual(len(fit_check.split_slots("शाम__")), 3)
        # Punctuation is not a syllable.
        self.assertEqual(fit_check.split_slots("शाम, ढ-ली ।"), ["शाम", "ढ", "ली"])
        # Any dash splits, so an en dash or a Unicode hyphen never merges two syllables.
        self.assertEqual(fit_check.split_slots("ते\u2013री ग\u2010ली"), ["ते", "री", "ग", "ली"])

    def test_syllable_info_devanagari(self):
        self.assertEqual(info("शाम"), ("heavy", "holds well"))
        self.assertEqual(info("ली"), ("heavy", "holds well"))
        self.assertEqual(info("में"), ("heavy", "holds well"))
        self.assertEqual(info("दिल"), ("heavy", "holds well"))  # ल is a sonorant
        self.assertEqual(info("ग"), ("light", "sing it to check"))
        self.assertEqual(info("रात"), ("heavy", "sing it to check"))
        self.assertEqual(info("दर्द"), ("heavy", "sing it to check"))

    def test_syllable_info_roman(self):
        self.assertEqual(info("pyaar"), ("heavy", "holds well"))
        self.assertEqual(info("mein"), ("heavy", "holds well"))
        self.assertEqual(info("yeh"), ("heavy", "holds well"))  # a final h is silent
        self.assertEqual(info("saath"), ("heavy", "sing it to check"))
        self.assertEqual(info("ga"), ("light", "sing it to check"))

    def test_normalization(self):
        precomposed = "ज़-रा"  # ज़ as one code point
        decomposed = "ज़-रा"  # ज + nukta
        self.assertEqual(fit_check.split_slots(precomposed), fit_check.split_slots(decomposed))
        self.assertEqual(info("ज़"), info("ज़"))

        clean = self.write("clean.txt", GOOD_TEXT)
        dirty_text = (
            GOOD_TEXT.replace("ढ-ली", "ढ‌-ली").replace("पु-का", "पु‍-का").replace("\n", "\r\n")
        )
        dirty = self.write("dirty.txt", "﻿".encode("utf-8") + dirty_text.encode("utf-8"))

        def slots(path):
            code, out, err = run_main([FIXTURE, path, "--json"])
            self.assertEqual(code, 0, out + err)
            return [line["slots"] for line in json.loads(out)["lines"]]

        self.assertEqual(slots(dirty), slots(clean))
        self.assertEqual(
            [l.slots for l in fit_check.parse_lyrics("﻿" + dirty_text)],
            [l.slots for l in fit_check.parse_lyrics(GOOD_TEXT)],
        )

    # --- parsing and mapping -------------------------------------------------

    def test_parse_labels_headers_comments(self):
        text = "[Mukhda]\n# a comment\n\nधी-रे धी-रे शाम ढ-ली\n[Antara] bars 9-16\nP3: आ-जा अब तो लौट के आ\n"
        lines = fit_check.parse_lyrics(text)
        self.assertEqual(len(lines), 2)
        self.assertIsNone(lines[0].phrase_id)
        self.assertEqual(lines[0].line_no, 4)
        self.assertEqual(lines[0].text, "धी-रे धी-रे शाम ढ-ली")
        self.assertEqual(lines[1].phrase_id, "P3")
        self.assertEqual(lines[1].text, "आ-जा अब तो लौट के आ")
        self.assertEqual(lines[1].slots, ["आ", "जा", "अब", "तो", "लौट", "के", "आ"])
        self.assertEqual(lines[1].line_no, 6)

    def test_labels_map_by_label(self):
        # Two labelled lines for four phrases, out of order: each maps by its label.
        report = self.check_text(f"P3: {GOOD_LINES[2]}\nP2: {GOOD_LINES[1]}\n")
        self.assertTrue(report["ok"], report["problems"])
        self.assertEqual([l["phrase"] for l in report["lines"]], ["P3", "P2"])

        # Labelling some lines but not others is a mapping problem.
        report = self.check_text(f"P1: {GOOD_LINES[0]}\n{GOOD_LINES[1]}\n")
        self.assertFalse(report["ok"])
        self.assertTrue(any("label" in p for p in report["problems"]), report["problems"])

    def test_good_lyric_passes(self):
        code, out, err = run_main([FIXTURE, GOOD])
        self.assertEqual(code, 0, out + err)
        for header in ("P1 [A] ✓ 7/7", "P2 [B] ✓ 5/5", "P3 [A] ✓ 7/7", "P4 [C] ✓ 7/7"):
            self.assertIn(header, out)
        for section in (
            "Held notes",
            "Same-rhythm lines (openings/endings)",
            "Strong beats",
            "Line endings by rhythm letter",
        ):
            self.assertIn(section, out)

        # The map can also come from melody_map.py --json, saved to a file.
        map_json = self.write("map.json", json.dumps(self.map, ensure_ascii=False))
        code, out, err = run_main([map_json, GOOD])
        self.assertEqual(code, 0, out + err)

    def test_long_line_fails(self):
        code, out, err = run_main([FIXTURE, LONG_LINE])
        self.assertEqual(code, 1, out + err)
        self.assertIn("P2 [B] ✗ 6/5", out)

        code, out, err = run_main([FIXTURE, LONG_LINE, "--json"])
        self.assertEqual(code, 1)
        report = json.loads(out)
        self.assertFalse(report["ok"])
        p2 = [l for l in report["lines"] if l["phrase"] == "P2"][0]
        self.assertEqual((p2["count"], p2["notes"], p2["ok"]), (6, 5, False))
        self.assertTrue(any("P2" in p and "6" in p and "5" in p for p in report["problems"]), report["problems"])

    def test_line_count_mismatch(self):
        three = self.write("three.txt", "\n".join(GOOD_LINES[:3]) + "\n")
        code, out, err = run_main([FIXTURE, three])
        self.assertEqual(code, 1, out + err)
        self.assertIn("4 phrases", out)
        self.assertIn("3 lines", out)
        self.assertNotIn("Held notes", out)  # nothing mapped, so no notes to read

        p9 = self.write("p9.txt", f"P9: {GOOD_LINES[0]}\n")
        code, out, err = run_main([FIXTURE, p9])
        self.assertEqual(code, 1, out + err)
        self.assertIn("P9", out)

    def test_bad_input_exits_2(self):
        code, out, err = run_main([os.path.join(self.dir, "missing"), GOOD])
        self.assertEqual(code, 2)
        self.assertIn("fit_check: error", err)

        not_a_map = self.write("composition.json", json.dumps({"scale": "C:major"}))
        code, out, err = run_main([not_a_map, GOOD])
        self.assertEqual(code, 2)
        self.assertIn("melody_map.py --json", err)

        code, out, err = run_main([FIXTURE, os.path.join(self.dir, "missing.txt")])
        self.assertEqual(code, 2)

    # --- notes to read by ear ------------------------------------------------

    def test_notes_never_fail(self):
        # "जागा है सारा जग" (jaagaa hai saaraa jag, "the whole world has woken"),
        # sung with जग split so the lone short ग lands on the held note.
        text = with_line(0, "जा-गा है सा-रा ज-ग")
        report = self.check_text(text)
        self.assertTrue(report["ok"], report["problems"])
        held = [h for h in report["held_notes"] if h["phrase"] == "P1"]
        self.assertEqual(held, [{"phrase": "P1", "line_no": 1, "note": 7, "syllable": "ग", "carried": False,
                                 "hold": "sing it to check"}])

        path = self.write("held.txt", text)
        code, out, err = run_main([FIXTURE, path])
        self.assertEqual(code, 0, out + err)
        section = out.split("Held notes", 1)[1].split("Same-rhythm lines", 1)[0]
        check_part = section.split("sing it to check", 1)[1]
        self.assertIn("P1 note 7", check_part)

    def test_held_over_note_uses_the_carried_syllable(self):
        # "दिल पुकारे" (dil pukaare, "the heart calls") with रे held over onto P2's held note by _.
        report = self.check_text(with_line(1, "दिल पु-का-रे_"))
        self.assertTrue(report["ok"], report["problems"])
        p2 = [h for h in report["held_notes"] if h["phrase"] == "P2"][0]
        self.assertEqual((p2["syllable"], p2["carried"], p2["hold"]), ("रे", True, "holds well"))

    def test_same_letter_openings_endings(self):
        # "ज़रा अब तो लौट के आ" (zaraa ab to laut ke aa, "do come back now"):
        # P3 opens light where P1 opens heavy.
        report = self.check_text(with_line(2, "ज़-रा अब तो लौट के आ"))
        self.assertTrue(report["ok"], report["problems"])
        self.assertEqual(len(report["same_rhythm"]), 1, report["same_rhythm"])
        note = report["same_rhythm"][0]
        self.assertEqual((note["letter"], note["phrases"], note["where"]), ("A", ["P1", "P3"], "opening"))
        self.assertEqual(note["weights"], ["heavy", "light"])
        path = self.write("opening.txt", with_line(2, "ज़-रा अब तो लौट के आ"))
        self.assertIn("P1/P3", run_main([FIXTURE, path])[1])

        # The good lyric's P1 and P3 differ in the middle (ढ light, के heavy on note 6)
        # but match at both ends: no note.
        self.assertNotEqual(info("ढ")[0], info("के")[0])
        report = self.check_text(GOOD_TEXT)
        self.assertEqual(report["same_rhythm"], [])

    def test_strong_beat_share(self):
        report = self.check_text(GOOD_TEXT)
        share = report["strong_beats"]
        self.assertEqual(set(share), {"heavy_on_strong", "light_on_strong"})
        for value in share.values():
            self.assertIsInstance(value, float)
            self.assertGreaterEqual(value, 0.0)
            self.assertLessEqual(value, 1.0)

    def test_rhyme_listing(self):
        report = self.check_text(GOOD_TEXT)
        ends = report["line_ends"]
        self.assertEqual(sorted(ends), ["A", "B", "C"])
        self.assertEqual([len(ends[k]) for k in ("A", "B", "C")], [2, 1, 1])
        self.assertEqual([e["syllable"] for e in ends["A"]], ["ली", "आ"])
        self.assertEqual(ends["C"][0], {"phrase": "P4", "line_no": 4, "syllable": "कूँ", "word": "तकूँ"})

    def test_cli_utf8_on_cp1252(self):
        env = dict(os.environ, PYTHONIOENCODING="cp1252")
        run = subprocess.run([sys.executable, SCRIPT, FIXTURE, GOOD], capture_output=True, env=env, cwd=ROOT)
        self.assertEqual(run.returncode, 0, run.stderr.decode("utf-8", "replace"))
        self.assertIn("P1 [A] ✓ 7/7", run.stdout.decode("utf-8"))


if __name__ == "__main__":
    unittest.main()
