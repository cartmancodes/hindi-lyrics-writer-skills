from __future__ import annotations

import os
import tempfile
import unittest

from tests import _paths  # noqa: F401  (puts the scripts folder on sys.path)
from tests.midi_writer import chunk, header, vlq, write_midi

import smf

MELODY = [(0.0, 1.0, 69), (1.0, 0.5, 67), (1.5, 2.5, 65)]
CHORDS = [(0.0, 4.0, 53), (0.0, 4.0, 57), (0.0, 4.0, 60)]


def triples(track):
    return [(n.start, n.length, n.pitch) for n in track.notes]


class ReadMidiTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = tmp.name

    def path(self, name="song.mid"):
        return os.path.join(self.dir, name)

    def test_reads_format1_named_tracks(self):
        write_midi(self.path(), [("melody", 0, MELODY), ("chords", 1, CHORDS)], tempo_bpm=102.0)
        m = smf.read_midi(self.path())
        self.assertEqual([t.name for t in m.tracks], ["melody", "chords"])
        first = m.tracks[0].notes[0]
        self.assertEqual((first.start, first.length, first.pitch), (0.0, 1.0, 69))
        self.assertEqual(triples(m.tracks[0]), MELODY)
        self.assertEqual(triples(m.tracks[1]), sorted(CHORDS))
        self.assertEqual(m.tempo_bpm, 102.0)
        self.assertEqual(m.time_signature, (4, 4))
        self.assertEqual(m.ticks_per_beat, 480)
        self.assertEqual(m.warnings, [])

    def test_running_status_and_velocity_zero_off(self):
        tracks = [("melody", 0, MELODY + [(4.0, 1.0, 69)]), ("chords", 1, CHORDS)]
        plain, running = self.path("plain.mid"), self.path("running.mid")
        write_midi(plain, tracks)
        write_midi(running, tracks, running_status=True)
        self.assertLess(os.path.getsize(running), os.path.getsize(plain))
        a, b = smf.read_midi(plain), smf.read_midi(running)
        self.assertEqual([triples(t) for t in b.tracks], [triples(t) for t in a.tracks])
        self.assertEqual([t.name for t in b.tracks], ["melody", "chords"])

    def test_format0_splits_by_channel_and_drops_drums(self):
        drums = [(beat * 0.5, 0.25, 36) for beat in range(8)]
        write_midi(
            self.path(),
            [("chords", 0, CHORDS), ("melody", 1, MELODY), ("drums", 9, drums)],
            fmt=0,
        )
        m = smf.read_midi(self.path())
        self.assertEqual(sorted(t.name for t in m.tracks), ["channel 1", "channel 2"])
        by_name = {t.name: t for t in m.tracks}
        self.assertEqual(triples(by_name["channel 2"]), MELODY)
        self.assertEqual({n.channel for n in by_name["channel 1"].notes}, {0})
        self.assertTrue(any("drum" in w for w in m.warnings))
        self.assertEqual(sum("drum" in w for w in m.warnings), 1)

    def test_three_four_and_tempo_change_warns(self):
        write_midi(
            self.path(),
            [("melody", 0, MELODY)],
            tempo_bpm=[(0.0, 90.0), (3.0, 120.0)],
            time_signature=(3, 4),
        )
        m = smf.read_midi(self.path())
        self.assertEqual(m.time_signature, (3, 4))
        self.assertEqual(m.tempo_bpm, 90.0)
        self.assertTrue(any("tempo" in w for w in m.warnings))

    def test_smpte_division_rejected(self):
        track = chunk(b"MTrk", vlq(0) + b"\xff\x2f\x00")
        with open(self.path(), "wb") as f:
            f.write(header(0, 1, 0xE728) + track)  # -25 fps, 40 ticks per frame
        with self.assertRaises(ValueError) as caught:
            smf.read_midi(self.path())
        self.assertIn("SMPTE", str(caught.exception))

    def test_unmatched_note_off_and_hanging_note(self):
        events = (
            vlq(0) + bytes([0x90, 60, 100])  # tick 0: on 60, never turned off
            + vlq(480) + bytes([0x80, 62, 0])  # tick 480: off 62 without an on
            + vlq(480) + bytes([0x90, 64, 100])  # tick 960: on 64
            + vlq(480) + bytes([0x80, 64, 0])  # tick 1440: off 64
            + vlq(480) + b"\xff\x2f\x00"  # tick 1920: end of track
        )
        with open(self.path(), "wb") as f:
            f.write(header(0, 1, 480) + chunk(b"MTrk", events))
        m = smf.read_midi(self.path())
        self.assertEqual(len(m.tracks), 1)
        self.assertEqual(triples(m.tracks[0]), [(0.0, 4.0, 60), (2.0, 1.0, 64)])
        self.assertEqual(m.tempo_bpm, 120.0)
        self.assertEqual(m.time_signature, (4, 4))


if __name__ == "__main__":
    unittest.main()
