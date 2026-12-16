"""Standard MIDI File reader, standard library only.

read_midi(path) returns the notes of every track in quarter-note beats, with
the first tempo and time signature. Format 0 files are split by channel.
Drum notes (channel 10) are dropped.
"""
from __future__ import annotations

from collections import defaultdict, deque
from dataclasses import dataclass, field

DRUM_CHANNEL = 9  # channel 10, 0-based


@dataclass
class Note:
    start: float  # quarter-note beats from the song start
    length: float  # quarter-note beats
    pitch: int
    channel: int  # 0-based MIDI channel


@dataclass
class Track:
    name: str  # track name meta; "channel N" (1-based) for split format-0 data; "" if none
    notes: list[Note]  # sorted by start, then pitch


@dataclass
class Midi:
    tracks: list[Track]
    tempo_bpm: float  # first tempo event; 120.0 if none
    time_signature: tuple[int, int]  # first event; (4, 4) if none
    ticks_per_beat: int
    warnings: list[str]


@dataclass
class _RawTrack:
    name: str = ""
    notes: list[tuple[int, int, int, int]] = field(default_factory=list)  # start, end, pitch, channel
    tempos: list[tuple[int, float]] = field(default_factory=list)  # tick, bpm
    time_signatures: list[tuple[int, tuple[int, int]]] = field(default_factory=list)


class _Reader:
    def __init__(self, data: bytes):
        self.data = data
        self.pos = 0

    def take(self, n: int) -> bytes:
        if self.pos + n > len(self.data):
            raise ValueError("MIDI track data is truncated")
        out = self.data[self.pos:self.pos + n]
        self.pos += n
        return out

    def byte(self) -> int:
        return self.take(1)[0]

    def vlq(self) -> int:
        value = 0
        for _ in range(4):
            b = self.byte()
            value = (value << 7) | (b & 0x7F)
            if not b & 0x80:
                return value
        raise ValueError("MIDI variable-length quantity is longer than 4 bytes")


def _decode_text(raw: bytes) -> str:
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        text = raw.decode("latin-1")
    return text.strip("\x00").strip()


def _read_meta(r: _Reader, tick: int, raw: _RawTrack, named: bool) -> tuple[bool, bool]:
    """Read one meta event. Returns (end_of_track, track_name_seen)."""
    kind = r.byte()
    payload = r.take(r.vlq())
    if kind == 0x2F:
        return True, named
    if kind == 0x03 and not named:
        raw.name = _decode_text(payload)
        return False, True
    if kind == 0x51 and len(payload) >= 3:
        micros = int.from_bytes(payload[:3], "big")
        if micros:
            raw.tempos.append((tick, round(60_000_000 / micros, 2)))
    elif kind == 0x58 and len(payload) >= 2:
        raw.time_signatures.append((tick, (payload[0], 2 ** payload[1])))
    return False, named


def _parse_track(data: bytes) -> _RawTrack:
    raw = _RawTrack()
    r = _Reader(data)
    tick = 0
    status = None
    named = False
    sounding: dict[tuple[int, int], deque[int]] = defaultdict(deque)  # (channel, pitch) -> start ticks
    while r.pos < len(data):
        tick += r.vlq()
        first = r.byte()
        if first == 0xFF:
            # Running status is kept across meta and sysex events: some
            # writers rely on that, and it never misreads a valid file.
            ended, named = _read_meta(r, tick, raw, named)
            if ended:
                break
            continue
        if first in (0xF0, 0xF7):
            r.take(r.vlq())
            continue
        if first > 0xF0:
            raise ValueError(f"unexpected status byte 0x{first:02X} in MIDI track")
        if first & 0x80:
            status = first
            data1 = r.byte()
        elif status is None:
            raise ValueError("MIDI data byte without a status byte")
        else:
            data1 = first
        kind, channel = status & 0xF0, status & 0x0F
        data2 = None if kind in (0xC0, 0xD0) else r.byte()
        if kind == 0x90 and data2:
            sounding[(channel, data1)].append(tick)
        elif kind in (0x80, 0x90):
            starts = sounding.get((channel, data1))
            if starts:  # an off without a matching on is ignored
                raw.notes.append((starts.popleft(), tick, data1, channel))
    for (channel, pitch), starts in sounding.items():
        raw.notes.extend((start, tick, pitch, channel) for start in starts)  # hanging: end of track
    return raw


def _chunks(data: bytes):
    pos = 0
    while pos + 8 <= len(data):
        tag = data[pos:pos + 4]
        length = int.from_bytes(data[pos + 4:pos + 8], "big")
        body = data[pos + 8:pos + 8 + length]
        if len(body) < length:
            raise ValueError(f"MIDI chunk {tag!r} is truncated")
        yield tag, body
        pos += 8 + length


def _first(events, default):
    """Value of the earliest (tick, value) event across tracks, in track order on ties."""
    return min(events, key=lambda e: e[0])[1] if events else default


def read_midi(path) -> Midi:
    with open(path, "rb") as f:
        data = f.read()
    chunks = _chunks(data)
    try:
        tag, head = next(chunks)
    except StopIteration:
        tag, head = b"", b""
    if tag != b"MThd" or len(head) < 6:
        raise ValueError(f"{path} is not a Standard MIDI File (no MThd header)")
    fmt = int.from_bytes(head[0:2], "big")
    division = int.from_bytes(head[4:6], "big")
    if division & 0x8000:
        raise ValueError("SMPTE time division is not supported; re-export the MIDI with ticks per beat")
    if division == 0:
        raise ValueError("MIDI header has zero ticks per beat")

    raws = [_parse_track(body) for tag, body in chunks if tag == b"MTrk"]
    warnings: list[str] = []

    tempos = [e for raw in raws for e in raw.tempos]
    tempo_bpm = _first(tempos, 120.0)
    distinct = sorted({bpm for _, bpm in tempos})
    if len(distinct) > 1:
        listed = ", ".join(f"{bpm:g}" for bpm in distinct)
        warnings.append(f"tempo changes during the song ({listed} bpm); using the first, {tempo_bpm:g} bpm")
    time_signature = _first([e for raw in raws for e in raw.time_signatures], (4, 4))

    groups: list[tuple[str, list[tuple[int, int, int, int]]]] = []
    if fmt == 0:
        by_channel: dict[int, list[tuple[int, int, int, int]]] = defaultdict(list)
        for raw in raws:
            for note in raw.notes:
                by_channel[note[3]].append(note)
        groups = [(f"channel {ch + 1}", by_channel[ch]) for ch in sorted(by_channel)]
    else:
        groups = [(raw.name, raw.notes) for raw in raws]

    tracks: list[Track] = []
    drums = 0
    for name, raw_notes in groups:
        notes = []
        for start, end, pitch, channel in raw_notes:
            if channel == DRUM_CHANNEL:
                drums += 1
                continue
            notes.append(Note(start / division, (end - start) / division, pitch, channel))
        if notes:
            notes.sort(key=lambda n: (n.start, n.pitch))
            tracks.append(Track(name, notes))
    if drums:
        warnings.append(f"dropped {drums} drum notes on channel 10")

    return Midi(tracks, float(tempo_bpm), tuple(time_signature), division, warnings)
