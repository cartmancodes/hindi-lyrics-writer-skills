"""Turn a melody into phrases and syllable slots.

Usage: python3 scripts/melody_map.py SOURCE [--production RENDER.json]
           [--track NAME|INDEX] [--phrase-bars N] [--json]

SOURCE is a music-decoder take folder (the folder holding composition.mid),
its parent folder when it holds exactly one take, or any .mid file. Every
note of the melody becomes one syllable slot; notes are grouped into the
phrases a listener hears as lines. All positions and lengths are in
quarter-note beats.

build_map() returns the map as a dict (the contract fit_check.py reads),
render_text() formats it for reading.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys

from smf import Note, Track, read_midi

GRID = 0.25  # quantize to sixteenth notes
MIN_TRACK_NOTES = 8
MIN_MONOPHONIC_SHARE = 0.8
REST_BREAK = 1.0  # a rest this long, in beats, ends a phrase
MIN_PHRASE_NOTES = 3

SYMBOLS = {"short": "○", "medium": "●", "long": "━━", "held": "━━━━"}
PITCH_NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]

POPRAP_SECTIONS = ["Intro", "Hook 1", "Verse", "Hook 2", "Outro"]
RAP_SYLLABLES_PER_BAR = {"relaxed": 8, "typical": 12, "dense": 16}  # eighths, triplet eighths, sixteenths


class MapError(Exception):
    """An input problem the user must fix; the CLI exits 2 with this message."""


# --- input -------------------------------------------------------------------


def _resolve_source(source) -> tuple[str, str | None]:
    """Return (midi path, composition.json path or None)."""
    source = os.fspath(source)
    if os.path.isfile(source):
        if not source.lower().endswith((".mid", ".midi")):
            raise MapError(f"{source} is not a .mid file or a take folder holding composition.mid")
        beside = os.path.join(os.path.dirname(source), "composition.json")
        return source, beside if os.path.isfile(beside) else None
    if not os.path.isdir(source):
        raise MapError(f"{source} does not exist")
    folder = source
    if not os.path.isfile(os.path.join(folder, "composition.mid")):
        takes = sorted(
            entry.path
            for entry in os.scandir(folder)
            if entry.is_dir() and os.path.isfile(os.path.join(entry.path, "composition.mid"))
        )
        if not takes:
            raise MapError(
                f"{source} holds no composition.mid, nor does any subfolder; "
                "pass a take folder or a .mid file"
            )
        if len(takes) > 1:
            names = ", ".join(os.path.basename(t) for t in takes)
            raise MapError(f"{source} holds {len(takes)} takes with a composition.mid ({names}); pass one of them")
        folder = takes[0]
    composition = os.path.join(folder, "composition.json")
    return os.path.join(folder, "composition.mid"), composition if os.path.isfile(composition) else None


def _read_json(path) -> dict:
    with open(path, encoding="utf-8-sig") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise MapError(f"{path} does not hold a JSON object")
    return data


# --- the melody line ---------------------------------------------------------


def _quantize(x: float) -> float:
    return math.floor(x / GRID + 0.5) * GRID


def _quantized(notes: list[Note]) -> list[Note]:
    out = [Note(_quantize(n.start), max(GRID, _quantize(n.length)), n.pitch, n.channel) for n in notes]
    out.sort(key=lambda n: (n.start, n.pitch))
    return out


def _monophonic_share(notes: list[Note]) -> float:
    """Share of notes (sorted by start) that overlap no other note."""
    alone = 0
    latest_end = -math.inf
    for i, n in enumerate(notes):
        end = n.start + n.length
        overlaps_before = latest_end > n.start
        overlaps_after = i + 1 < len(notes) and notes[i + 1].start < end
        if not (overlaps_before or overlaps_after):
            alone += 1
        latest_end = max(latest_end, end)
    return alone / len(notes)


def _describe_tracks(tracks: list[Track]) -> str:
    return "; ".join(f"{i}: {t.name or '(unnamed)'} ({len(t.notes)} notes)" for i, t in enumerate(tracks))


def _choose_track(tracks: list[Track], track) -> tuple[int, str]:
    """Return (track index, reason)."""
    if not tracks:
        raise MapError("the MIDI file has no notes")
    if track is not None:
        wanted = str(track)
        for i, t in enumerate(tracks):
            if t.name.lower() == wanted.lower():
                return i, "chosen with --track"
        if wanted.isdigit() and int(wanted) < len(tracks):
            return int(wanted), "chosen with --track"
        raise MapError(f"no track named or numbered {wanted!r}; tracks are {_describe_tracks(tracks)}")
    for i, t in enumerate(tracks):
        if t.name.lower() == "melody":
            return i, "named melody"
    best = None
    for i, t in enumerate(tracks):
        notes = _quantized(t.notes)
        if len(notes) < MIN_TRACK_NOTES or _monophonic_share(notes) < MIN_MONOPHONIC_SHARE:
            continue
        mean = sum(n.pitch for n in notes) / len(notes)
        if best is None or mean > best[0]:
            best = (mean, i)
    if best is None:
        raise MapError(
            "no track is named melody and none is mostly monophonic with at least "
            f"{MIN_TRACK_NOTES} notes; pick one with --track (tracks are {_describe_tracks(tracks)})"
        )
    return best[1], "highest mostly-monophonic track"


def _melody_line(notes: list[Note]) -> list[Note]:
    """One note per onset (the highest), each cut at the next onset."""
    by_onset: dict[float, Note] = {}
    for n in _quantized(notes):
        if n.start not in by_onset or n.pitch > by_onset[n.start].pitch:
            by_onset[n.start] = n
    line = [by_onset[start] for start in sorted(by_onset)]
    for cur, nxt in zip(line, line[1:]):
        cur.length = min(cur.length, nxt.start - cur.start)
    return line


# --- phrases -----------------------------------------------------------------


def _length_class(beats: float) -> str:
    # A dotted quarter (1.5) is medium, as the map contract's example shows.
    if beats < 0.75:
        return "short"
    if beats <= 1.5:
        return "medium"
    if beats < 2.5:
        return "long"
    return "held"


def _phrases_by_ear(line: list[Note]) -> list[list[Note]]:
    groups: list[list[Note]] = []
    current: list[Note] = []
    for n in line:
        if current and n.start - (current[-1].start + current[-1].length) >= REST_BREAK:
            groups.append(current)
            current = []
        current.append(n)
        if _length_class(n.length) == "held":
            groups.append(current)
            current = []
    if current:
        groups.append(current)

    merged: list[list[Note]] = []
    carry: list[Note] = []
    for group in groups:
        group = carry + group
        carry = []
        if len(group) < MIN_PHRASE_NOTES:
            carry = group  # merge into the following phrase
        else:
            merged.append(group)
    if carry:  # a short last phrase joins the previous one
        if merged:
            merged[-1].extend(carry)
        else:
            merged.append(carry)
    return merged


def _phrases_by_bars(line: list[Note], phrase_bars: int, bar_beats: float) -> list[list[Note]]:
    windows: dict[int, list[Note]] = {}
    for n in line:
        windows.setdefault(int(n.start // (phrase_bars * bar_beats)), []).append(n)
    return [windows[k] for k in sorted(windows)]


def _pitch_name(pitch: int) -> str:
    return f"{PITCH_NAMES[pitch % 12]}{pitch // 12 - 1}"


def _phrase_dicts(groups: list[list[Note]], time_signature: tuple[int, int]) -> list[dict]:
    num, den = time_signature
    bar_beats = num * 4 / den
    strong_offsets = {0.0, bar_beats / 2} if num % 2 == 0 else {0.0}
    letters: dict[tuple, str] = {}
    phrases = []
    for index, group in enumerate(groups, 1):
        first = group[0].start
        signature = tuple((n.start - first, _length_class(n.length)) for n in group)
        letter = letters.setdefault(signature, chr(ord("A") + len(letters)))
        notes = []
        for n in group:
            offset = n.start - (n.start // bar_beats) * bar_beats
            notes.append({
                "bar": int(n.start // bar_beats) + 1,
                "beat": offset + 1.0,
                "beats": n.length,
                "length": _length_class(n.length),
                "strong": offset in strong_offsets,
                "pitch": _pitch_name(n.pitch),
            })
        end = group[-1].start + group[-1].length
        phrases.append({
            "id": f"P{index}",
            "letter": letter,
            "start_bar": int(first // bar_beats) + 1,
            "end_bar": max(int(first // bar_beats) + 1, math.ceil(end / bar_beats)),
            "notes": notes,
        })
    return phrases


# --- form --------------------------------------------------------------------


def _poprap_form(render: dict, bars: int, warnings: list[str]) -> dict | None:
    metadata = render.get("metadata") if isinstance(render.get("metadata"), dict) else {}
    style = metadata.get("style")
    if style != "pop-rap":
        warnings.append(f"the production render's style is {style!r}, not pop-rap; no form added")
        return None
    passes = max(1, round(16 / bars))
    p = passes * bars
    sections = [
        {"name": "Intro", "bars": 8, "lyric": "nothing"},
        {"name": "Hook 1", "bars": p, "lyric": "mukhda"},
        {"name": "Verse", "bars": p, "lyric": "rap", "syllables_per_bar": dict(RAP_SYLLABLES_PER_BAR)},
        {"name": "Hook 2", "bars": p, "lyric": "mukhda"},
        {"name": "Outro", "bars": 4, "lyric": "mukhda first half"},
    ]
    if metadata.get("sections") != POPRAP_SECTIONS:
        warnings.append(
            f"the render's sections {metadata.get('sections')!r} differ from {POPRAP_SECTIONS!r}; "
            "the form assumes the standard pop-rap layout"
        )
    return {"style": "pop-rap", "passes": passes, "sections": sections}


# --- the map -----------------------------------------------------------------


def build_map(source, production=None, track=None, phrase_bars=None) -> dict:
    """Build the melody map. Raises MapError (or ValueError/OSError) on bad input."""
    midi_path, composition_path = _resolve_source(source)
    midi = read_midi(midi_path)
    warnings = list(midi.warnings)
    num, den = midi.time_signature
    bar_beats = num * 4 / den

    index, reason = _choose_track(midi.tracks, track)
    chosen = midi.tracks[index]
    line = _melody_line(chosen.notes)

    if phrase_bars is not None:
        if phrase_bars < 1:
            raise MapError("--phrase-bars must be at least 1")
        groups = _phrases_by_bars(line, phrase_bars, bar_beats)
    else:
        groups = _phrases_by_ear(line)

    composition = _read_json(composition_path) if composition_path else {}
    progression = composition.get("progression") or []
    bars_per_chord = composition.get("bars_per_chord")
    if progression and bars_per_chord:
        bars = len(progression) * bars_per_chord
        chords = [{"bar": 1 + i * bars_per_chord, "chord": c} for i, c in enumerate(progression)]
    else:
        last = line[-1]
        bars = math.ceil((last.start + last.length) / bar_beats)
        chords = []

    form = None
    if production is not None:
        form = _poprap_form(_read_json(production), bars, warnings)

    return {
        "source": midi_path,
        "track": {"name": chosen.name, "reason": reason},
        "tempo_bpm": midi.tempo_bpm,
        "time_signature": [num, den],
        "bars": bars,
        "key": composition.get("scale"),
        "chords": chords,
        "phrases": _phrase_dicts(groups, (num, den)),
        "form": form,
        "warnings": warnings,
    }


# --- text view ---------------------------------------------------------------


def _bars_label(start: int, end: int) -> str:
    return f"bar {start}" if start == end else f"bars {start}-{end}"


def render_text(m: dict) -> str:
    num, den = m["time_signature"]
    lines = [
        f"Source: {m['source']}",
        f"Track:  {m['track']['name'] or '(unnamed)'} ({m['track']['reason']})",
        f"Key: {m['key'] or 'unknown'}   Tempo: {m['tempo_bpm']:g} bpm   Time: {num}/{den}   Bars: {m['bars']}",
    ]
    if m["chords"]:
        lines.append("Chords: " + " | ".join(f"bar {c['bar']} {c['chord']}" for c in m["chords"]))
    else:
        lines.append("Chords: unknown (no composition.json)")

    for p in m["phrases"]:
        count = len(p["notes"])
        symbols = " ".join(SYMBOLS[n["length"]] for n in p["notes"])
        lines.append("")
        lines.append(
            f"{p['id']} [{p['letter']}]  {_bars_label(p['start_bar'], p['end_bar'])}   "
            f"{count} syllable{'s' if count != 1 else ''}   {symbols}"
        )
        for i, n in enumerate(p["notes"], 1):
            where = f"bar {n['bar']} beat {n['beat']:g}"
            lines.append(
                f"  {i:>2}  {where:<16} {n['beats']:>5g} beats  {n['length']:<6}  "
                f"{'strong' if n['strong'] else '':<6}  {n['pitch']}"
            )

    form = m.get("form")
    if form:
        lines.append("")
        lines.append(f"Form ({form['style']}; the melody plays {form['passes']} times per hook section):")
        for s in form["sections"]:
            row = f"  {s['name']:<7} {s['bars']:>3} bars   {s['lyric']}"
            budget = s.get("syllables_per_bar")
            if budget:
                per_second = {k: v * m["tempo_bpm"] / 60 / (num * 4 / den) for k, v in budget.items()}
                row += "; syllables per bar " + ", ".join(
                    f"{k} {v} ({per_second[k]:.1f}/s, {v * s['bars']} in all)" for k, v in budget.items()
                )
            lines.append(row)

    if m["warnings"]:
        lines.append("")
        lines.append("Warnings:")
        lines.extend(f"  - {w}" for w in m["warnings"])
    return "\n".join(lines) + "\n"


# --- CLI ---------------------------------------------------------------------


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(
        prog="melody_map.py", description="Turn a melody into phrases and syllable slots."
    )
    parser.add_argument("source", help="take folder, its parent folder, or a .mid file")
    parser.add_argument("--production", metavar="RENDER.json", help="pop-rap render JSON, to add the song form")
    parser.add_argument("--track", metavar="NAME|INDEX", help="melody track by name or 0-based index")
    parser.add_argument("--phrase-bars", type=int, metavar="N", help="force phrases of N bars")
    parser.add_argument("--json", action="store_true", help="print the map as JSON")
    args = parser.parse_args(argv)
    try:
        m = build_map(args.source, production=args.production, track=args.track, phrase_bars=args.phrase_bars)
    except (MapError, ValueError, OSError) as e:
        print(f"melody_map: error: {e}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(m, ensure_ascii=False, indent=2))
    else:
        sys.stdout.write(render_text(m))
    return 0


if __name__ == "__main__":
    sys.exit(main())
