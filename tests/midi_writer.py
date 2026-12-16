"""Test helper: writes small Standard MIDI Files from note lists."""
from __future__ import annotations

import struct


def vlq(value: int) -> bytes:
    """Encode a non-negative int as a MIDI variable-length quantity."""
    out = [value & 0x7F]
    value >>= 7
    while value:
        out.append((value & 0x7F) | 0x80)
        value >>= 7
    return bytes(reversed(out))


def chunk(tag: bytes, data: bytes) -> bytes:
    return tag + struct.pack(">I", len(data)) + data


def header(fmt: int, ntracks: int, division: int) -> bytes:
    return chunk(b"MThd", struct.pack(">HHH", fmt, ntracks, division))


def _meta(kind: int, data: bytes) -> bytes:
    return bytes([0xFF, kind]) + vlq(len(data)) + data


def _tempo_events(tempo_bpm, ticks_per_beat):
    """tempo_bpm is a number, or a list of (beat, bpm) for tempo changes."""
    if isinstance(tempo_bpm, (int, float)):
        tempo_bpm = [(0.0, tempo_bpm)]
    events = []
    for beat, bpm in tempo_bpm:
        micros = round(60_000_000 / bpm)
        events.append((round(beat * ticks_per_beat), 0, _meta(0x51, micros.to_bytes(3, "big"))))
    return events


def _time_signature_event(time_signature):
    num, den = time_signature
    return (0, 0, _meta(0x58, bytes([num, den.bit_length() - 1, 24, 8])))


def _note_events(channel, notes, ticks_per_beat, running_status):
    """Return (tick, order, (status, data1, data2)) tuples; offs sort before ons."""
    events = []
    for start, length, pitch in notes:
        on = round(start * ticks_per_beat)
        off = round((start + length) * ticks_per_beat)
        events.append((on, 1, (0x90 | channel, pitch, 100)))
        if running_status:
            events.append((off, 0, (0x90 | channel, pitch, 0)))
        else:
            events.append((off, 0, (0x80 | channel, pitch, 64)))
    return events


def _track_bytes(events, running_status):
    """events: (tick, order, payload); payload is meta bytes or a channel triple."""
    out = bytearray()
    now = 0
    last_status = None
    for tick, _order, payload in sorted(events, key=lambda e: (e[0], e[1])):
        out += vlq(tick - now)
        now = tick
        if isinstance(payload, bytes):
            out += payload
            last_status = None  # meta events cancel running status
        else:
            status, d1, d2 = payload
            if not (running_status and status == last_status):
                out.append(status)
            out += bytes([d1, d2])
            last_status = status
    out += vlq(0) + _meta(0x2F, b"")
    return chunk(b"MTrk", bytes(out))


def write_midi(
    path,
    tracks,
    tempo_bpm=120.0,
    time_signature=(4, 4),
    fmt=1,
    ticks_per_beat=480,
    running_status=False,
):
    """Write a Standard MIDI File.

    tracks: list of (name, channel, [(start_beats, length_beats, pitch), ...]),
    channel 0-based. fmt=1 writes a conductor track then one named MTrk per
    track; fmt=0 merges everything into one unnamed MTrk. With
    running_status=True, repeated status bytes are omitted and note-offs are
    written as note-on velocity 0. tempo_bpm may also be a list of
    (beat, bpm) pairs to write tempo changes.
    """
    conductor = _tempo_events(tempo_bpm, ticks_per_beat)
    conductor.append(_time_signature_event(time_signature))
    if fmt == 0:
        events = list(conductor)
        for _name, channel, notes in tracks:
            events += _note_events(channel, notes, ticks_per_beat, running_status)
        body = [_track_bytes(events, running_status)]
    else:
        body = [_track_bytes(conductor, running_status)]
        for name, channel, notes in tracks:
            events = [(0, 0, _meta(0x03, name.encode("utf-8")))]
            events += _note_events(channel, notes, ticks_per_beat, running_status)
            body.append(_track_bytes(events, running_status))
    with open(path, "wb") as f:
        f.write(header(fmt, len(body), ticks_per_beat))
        for track in body:
            f.write(track)
