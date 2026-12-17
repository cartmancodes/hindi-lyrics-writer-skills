"""Check a syllable-split lyric against a melody map.

Usage: python3 scripts/fit_check.py SOURCE|MAP.json LYRICS.txt [--json]

SOURCE is what melody_map.py reads (a take folder, its parent, or a .mid
file); the map is built on the spot. A file ending .json is read as a map
saved from melody_map.py --json. Text files may be UTF-8 (with or without a
BOM) or UTF-16/32 with a BOM, as Windows PowerShell's ">" writes them.

The lyric file holds one line per phrase, in Devanagari or Roman, with
syllables split by "-" inside words and spaces between words. Each "_" is
one more note carrying the previous syllable. A line may start with a label
such as "P2:"; "[Mukhda]" headers, "#" comments and blank lines are skipped.
For example the line

    ते-री ग-ली में शाम_     (te-ri ga-li mein shaam_, "evening in your lane")

fills seven notes: ते री ग ली में शाम, with शाम held over onto the seventh.

A lyric fails (exit 1) when a line's syllable count differs from its
phrase's note count, or when its lines don't match the phrases one to one:
a different number of lines and phrases, a label that names no phrase,
labels on some lines but not others, and with labels, a phrase with no line
or a label used twice. Held notes, same-rhythm lines, strong beats and line
endings are notes to read by ear. Input errors exit 2.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from dataclasses import dataclass

from melody_map import SYMBOLS, MapError, build_map, read_text

HOLD_WELL = "holds well"
HOLD_CHECK = "sing it to check"
STRIPPED = dict.fromkeys(map(ord, "﻿‌‍"))
LABEL = re.compile(r"\s*[Pp](\d+)\s*:\s*(.*)")

# Devanagari
NUKTA = "़"
VIRAMA = "्"
LONG_SIGNS = set("ाीूेैोौॉ")
SHORT_SIGNS = set("िुृ")
LONG_VOWELS = set("आईऊएऐओऔऑ")
SHORT_VOWELS = set("अइउऋ")
NASALS = set("ंँ")
DEVANAGARI_SONORANTS = set("मनणलरयवङञ")

# Roman
ROMAN_VOWELS = "aeiou"
ROMAN_SONORANTS = set("mnlryvw")


@dataclass
class LyricLine:
    phrase_id: str | None  # "P2" when the line starts with "P2:", else None
    slots: list[str]  # one entry per note: a syllable, or "_" for a held-over note
    text: str  # the line as written, label stripped
    line_no: int


@dataclass
class SyllableInfo:
    weight: str  # "heavy" | "light"
    hold: str  # "holds well" | "sing it to check"


# --- lyric text --------------------------------------------------------------


def _normalize(text: str) -> str:
    return unicodedata.normalize("NFC", text).translate(STRIPPED)


def _letters(s: str) -> str:
    """Drop punctuation and symbols, keeping letters, vowel signs and digits."""
    return "".join(ch for ch in s if unicodedata.category(ch)[0] in "LMN")


def split_slots(line: str) -> list[str]:
    slots = []
    # Any dash (-, an en dash, a Unicode hyphen) splits syllables.
    spaced = "".join(" " if unicodedata.category(ch) == "Pd" else ch for ch in _normalize(line))
    for piece in spaced.split():
        syllable = ""
        for ch in piece + "_":  # the sentinel flushes the last syllable
            if ch != "_":
                syllable += ch
                continue
            syllable = _letters(syllable)
            if syllable:
                slots.append(syllable)
            syllable = ""
            slots.append("_")
        slots.pop()  # the sentinel's own slot
    return slots


def parse_lyrics(text: str) -> list[LyricLine]:
    lines = []
    for line_no, raw in enumerate(_normalize(text).splitlines(), 1):
        stripped = raw.strip()
        if not stripped or stripped.startswith(("#", "[")):  # blank, comment, or a header such as [Mukhda] bars 1-8
            continue
        phrase_id = None
        label = LABEL.fullmatch(stripped)
        if label:
            phrase_id, stripped = f"P{int(label.group(1))}", label.group(2).strip()
        lines.append(LyricLine(phrase_id, split_slots(stripped), stripped, line_no))
    return lines


# --- syllable weight ---------------------------------------------------------


def _is_consonant(ch: str) -> bool:
    return "क" <= ch <= "ह" or "क़" <= ch <= "य़"


def _devanagari_parts(syl: str) -> tuple[bool, bool, list[str], set[str]]:
    """Return (long nucleus, nasal, coda letters, sonorants)."""
    chars = syl.replace(NUKTA, "")
    long_vowel = nasal = False
    i = 0
    while i < len(chars):
        ch = chars[i]
        if ch in LONG_VOWELS or ch in SHORT_VOWELS:
            long_vowel = ch in LONG_VOWELS
            i += 1
            break
        if _is_consonant(ch):
            following = chars[i + 1] if i + 1 < len(chars) else ""
            if following == VIRAMA:  # part of the onset cluster
                i += 2
                continue
            if following in LONG_SIGNS or following in SHORT_SIGNS:
                long_vowel = following in LONG_SIGNS
                i += 2
            else:  # the inherent vowel
                i += 1
            break
        i += 1
    coda = []
    for ch in chars[i:]:
        if ch in NASALS:
            nasal = True
        elif _is_consonant(ch):
            coda.append(ch)
    return long_vowel, nasal, coda, DEVANAGARI_SONORANTS


def _roman_parts(syl: str) -> tuple[bool, bool, list[str], set[str]]:
    s = syl.lower()
    if len(s) > 1 and s.endswith("h") and s[-2] in ROMAN_VOWELS:
        s = s[:-1]  # a final h after a vowel is silent: yeh
    groups = list(re.finditer(f"[{ROMAN_VOWELS}]+", s))
    if not groups:
        return False, False, list(s), ROMAN_SONORANTS
    nucleus = groups[-1]
    long_vowel = len(nucleus.group()) >= 2 or nucleus.group() in ("e", "o")
    return long_vowel, False, list(s[nucleus.end():]), ROMAN_SONORANTS


def syllable_info(syl: str) -> SyllableInfo:
    syl = _letters(_normalize(syl))
    devanagari = any("ऀ" <= ch <= "ॿ" for ch in syl)
    long_vowel, nasal, coda, sonorants = (_devanagari_parts if devanagari else _roman_parts)(syl)
    heavy = long_vowel or nasal or bool(coda)
    holds = ((long_vowel or nasal) and not coda) or (bool(coda) and all(c in sonorants for c in coda))
    return SyllableInfo("heavy" if heavy else "light", HOLD_WELL if holds else HOLD_CHECK)


# --- the check ---------------------------------------------------------------


def _plural(n: int, word: str) -> str:
    return f"{n} {word}{'' if n == 1 else 's'}"


def _sung(slots: list[str]) -> list[tuple[str, bool]]:
    """Per slot, the syllable sung on that note and whether "_" carried it there."""
    out = []
    current = ""
    for slot in slots:
        if slot != "_":
            current = slot
        out.append((current, slot == "_"))
    return out


def _map_lines(phrases: list[dict], lines: list[LyricLine], problems: list[str]) -> list[tuple[LyricLine, dict]]:
    by_id = {p["id"]: p for p in phrases}
    labelled = [line for line in lines if line.phrase_id]
    if labelled and len(labelled) < len(lines):
        bare = ", ".join(str(line.line_no) for line in lines if not line.phrase_id)
        problems.append(f"some lines carry a P label and some do not (unlabelled: line {bare}); label every line or none")
        return []
    if labelled:
        pairs = []
        seen: dict[str, list[int]] = {}
        for line in lines:
            if line.phrase_id in by_id:
                pairs.append((line, by_id[line.phrase_id]))
                seen.setdefault(line.phrase_id, []).append(line.line_no)
            else:
                ids = ", ".join(by_id) or "none"
                problems.append(f"line {line.line_no}: {line.phrase_id} is not a phrase in the map (phrases: {ids})")
        for phrase_id, line_nos in seen.items():
            if len(line_nos) > 1:
                where = ", ".join(map(str, line_nos))
                problems.append(f"{phrase_id} is labelled on more than one line (lines {where}); give each phrase one line")
        missing = [phrase_id for phrase_id in by_id if phrase_id not in seen]
        if missing:
            problems.append(
                f"{', '.join(missing)} {'has' if len(missing) == 1 else 'have'} no line; "
                "give every phrase a labelled line"
            )
        return pairs
    if len(lines) != len(phrases):
        notes = ", ".join(str(len(p["notes"])) for p in phrases)
        counts = ", ".join(str(len(line.slots)) for line in lines)
        problems.append(
            f"the map has {_plural(len(phrases), 'phrase')} ({notes} notes) but the lyric has "
            f"{_plural(len(lines), 'line')} ({counts or 'no'} syllables); give one line per phrase, "
            "or label lines with P1:, P2: ..."
        )
        return []
    return list(zip(lines, phrases))


def check(m: dict, lines: list[LyricLine]) -> dict:
    problems: list[str] = []
    pairs = _map_lines(m["phrases"], lines, problems)

    report_lines = []
    held_notes = []
    line_ends: dict[str, list[dict]] = {}
    fitting = []  # (line, phrase, sung) for lines whose counts match
    for line, phrase in pairs:
        notes = phrase["notes"]
        ok = len(line.slots) == len(notes)
        report_lines.append({
            "line_no": line.line_no,
            "phrase": phrase["id"],
            "letter": phrase["letter"],
            "text": line.text,
            "slots": line.slots,
            "count": len(line.slots),
            "notes": len(notes),
            "ok": ok,
        })
        if not ok:
            problems.append(
                f"{phrase['id']} (line {line.line_no}): {_plural(len(line.slots), 'syllable')} "
                f"for {_plural(len(notes), 'note')}"
            )
        sung = _sung(line.slots)
        words = [w for w in (_letters(w) for w in line.text.split()) if w]
        if sung and sung[-1][0]:
            line_ends.setdefault(phrase["letter"], []).append({
                "phrase": phrase["id"],
                "line_no": line.line_no,
                "syllable": sung[-1][0],
                "word": words[-1] if words else "",
            })
        if ok and any(syl for syl, _ in sung):
            fitting.append((line, phrase, sung))

    heavy = light = heavy_strong = light_strong = 0
    groups: dict[str, list[tuple[LyricLine, dict, list]]] = {}
    for line, phrase, sung in fitting:
        groups.setdefault(phrase["letter"], []).append((line, phrase, sung))
        for note_no, (note, slot, (syl, carried)) in enumerate(zip(phrase["notes"], line.slots, sung), 1):
            if note["length"] == "held" and syl:
                held_notes.append({
                    "phrase": phrase["id"],
                    "line_no": line.line_no,
                    "note": note_no,
                    "syllable": syl,
                    "carried": carried,
                    "hold": syllable_info(syl).hold,
                })
            if slot == "_":
                continue
            if syllable_info(slot).weight == "heavy":
                heavy += 1
                heavy_strong += note["strong"]
            else:
                light += 1
                light_strong += note["strong"]

    same_rhythm = []
    for letter, group in groups.items():
        if len(group) < 2:
            continue
        for where, pick in (("opening", lambda s: next(syl for syl, _ in s if syl)), ("ending", lambda s: s[-1][0])):
            syllables = [pick(sung) for _, _, sung in group]
            weights = [syllable_info(syl).weight for syl in syllables]
            if len(set(weights)) > 1:
                same_rhythm.append({
                    "letter": letter,
                    "phrases": [phrase["id"] for _, phrase, _ in group],
                    "lines": [line.line_no for line, _, _ in group],
                    "where": where,
                    "syllables": syllables,
                    "weights": weights,
                })

    return {
        "ok": not problems,
        "source": m.get("source"),
        "problems": problems,
        "lines": report_lines,
        "held_notes": held_notes,
        "same_rhythm": same_rhythm,
        "same_rhythm_groups": sum(1 for g in groups.values() if len(g) > 1),
        "strong_beats": {
            "heavy_on_strong": heavy_strong / heavy if heavy else 0.0,
            "light_on_strong": light_strong / light if light else 0.0,
        },
        "line_ends": line_ends,
    }


# --- text view ---------------------------------------------------------------


def _width(s: str) -> int:
    return sum(1 for ch in s if unicodedata.category(ch) not in ("Mn", "Me", "Cf"))


def _pad(s: str, width: int) -> str:
    return s + " " * (width - _width(s))


def render_text(report: dict, m: dict) -> str:
    out = [f"Melody: {report['source']}"]
    if report["problems"]:
        out.append("")
        out.append("✗ Does not fit:")
        out.extend(f"  - {p}" for p in report["problems"])

    phrases = {p["id"]: p for p in m["phrases"]}
    for line in report["lines"]:
        notes = phrases[line["phrase"]]["notes"]
        mark = "✓" if line["ok"] else "✗"
        head = f"{line['phrase']} [{line['letter']}] {mark} {line['count']}/{line['notes']}"
        diff = line["count"] - line["notes"]
        if diff:
            head += f"   {_plural(abs(diff), 'syllable')} too {'many' if diff > 0 else 'few'}"
        symbols = [SYMBOLS[n["length"]] for n in notes] + ["+"] * max(0, diff)
        syllables = line["slots"] + ["·"] * max(0, -diff)
        widths = [max(_width(a), _width(b)) + 2 for a, b in zip(symbols, syllables)]
        out.append("")
        out.append(head)
        out.append("  " + "".join(_pad(s, w) for s, w in zip(symbols, widths)).rstrip())
        out.append("  " + "".join(_pad(s, w) for s, w in zip(syllables, widths)).rstrip())

    if not report["lines"]:
        return "\n".join(out) + "\n"
    out.append("")
    out.append("Notes to read by ear, for the lines that fit; none of them fails a lyric.")
    out.append("")
    out.append("Held notes")
    for verdict in (HOLD_WELL, HOLD_CHECK):
        entries = [h for h in report["held_notes"] if h["hold"] == verdict]
        out.append(f"  {verdict}:{'' if entries else ' none'}")
        for h in entries:
            carried = " (held over with _)" if h["carried"] else ""
            out.append(f"    {h['phrase']} note {h['note']}  {h['syllable']}{carried}")

    out.append("")
    out.append("Same-rhythm lines (openings/endings)")
    if report["same_rhythm"]:
        for note in report["same_rhythm"]:
            each = ", ".join(
                f"{p} {s} {w}" for p, s, w in zip(note["phrases"], note["syllables"], note["weights"])
            )
            out.append(f"  {'/'.join(note['phrases'])} [{note['letter']}]: {note['where']}s differ: {each}")
    elif report["same_rhythm_groups"]:
        out.append("  lines that share a letter match at their openings and endings")
    else:
        out.append("  no two fitting lines share a rhythm letter")

    share = report["strong_beats"]
    out.append("")
    out.append("Strong beats")
    out.append(
        f"  {share['heavy_on_strong']:.0%} of heavy syllables and {share['light_on_strong']:.0%} "
        "of light ones fall on strong beats"
    )
    out.append("  (real songs lean the heavy way, about 56% against 41%; a tendency, not a rule)")

    out.append("")
    out.append("Line endings by rhythm letter (judge the rhyme yourself)")
    for letter in sorted(report["line_ends"]):
        ends = ", ".join(f"{e['phrase']} {e['syllable']} ({e['word']})" for e in report["line_ends"][letter])
        out.append(f"  {letter}: {ends}")
    return "\n".join(out) + "\n"


# --- CLI ---------------------------------------------------------------------


def _load_map(source: str) -> dict:
    if not source.lower().endswith(".json"):
        return build_map(source)
    m = json.loads(read_text(source))
    if not isinstance(m, dict) or not isinstance(m.get("phrases"), list):
        raise MapError(f"{source} is not a melody map (no phrases list); make one with melody_map.py --json")
    return m


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(
        prog="fit_check.py", description="Check a syllable-split lyric against a melody map."
    )
    parser.add_argument(
        "map", metavar="SOURCE|MAP.json", help="a take folder, its parent or a .mid; or a map saved by melody_map.py --json"
    )
    parser.add_argument("lyrics", metavar="LYRICS.txt", help="the lyric, one line per phrase, syllables split with -")
    parser.add_argument("--json", action="store_true", help="print the report as JSON")
    args = parser.parse_args(argv)
    try:
        m = _load_map(args.map)
        lines = parse_lyrics(read_text(args.lyrics))
    except (MapError, ValueError, OSError) as e:
        print(f"fit_check: error: {e}", file=sys.stderr)
        return 2
    report = check(m, lines)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        sys.stdout.write(render_text(report, m))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
