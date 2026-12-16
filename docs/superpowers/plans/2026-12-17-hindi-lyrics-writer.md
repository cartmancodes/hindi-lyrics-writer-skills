# Hindi Lyrics Writer Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build and package the `hindi-lyrics-writer` Claude skill. It fits Hindi lyrics note by note to a melody (any MIDI file or a music-decoder take), writes pop-rap verses, writes from a concept, and reviews drafts.

**Architecture:**
- **Two scripts.** `melody_map.py` turns a melody into phrases and syllable slots, as text or JSON. `fit_check.py` checks a syllable-split lyric against that map. Both share a small standard-library MIDI reader.
- **Craft knowledge.** `SKILL.md` carries the workflow and core rules. Five reference files hold the craft knowledge distilled from the research, and `examples.md` shows a worked fit.
- **Testing.** The skill is tested the superpowers:writing-skills way: scenarios run first without the skill, then with it.

**Tech Stack:**
- Python 3.9+ standard library only (`unittest` for tests).
- Markdown skill files.
- Claude Code plugin manifests.
- GitHub Actions.

**Spec:** `docs/superpowers/specs/2026-12-17-hindi-lyrics-writer-design.md` (approved 2026-12-17). Read it before any task.

**Research inputs**, local to the owner's machine and not in this repo:
- Notes: `/Users/shubhojeet/Projects/music-decoder/research_notes/Hindi song lyric writing craft/`, six files.
- Report: `/Users/shubhojeet/Projects/music-decoder/reports/Hindi song lyric writing craft.md`.

**Real fixture source:**
- Take: `/Users/shubhojeet/Projects/music-decoder/compose-samples/2026-12-15-1000-hooks/takes/0674/20261215T*/`, containing `composition.mid` and `composition.json`.
- Pop-rap render: `/Users/shubhojeet/Projects/music-decoder/compose-samples/2026-12-15-1000-hooks/poprap/top01-0674/top01-hook-0674-poprap.json`.

## Global Constraints

These come from the spec:
- Python 3.9+ standard library only, so nothing needs installing. Use `from __future__ import annotations`, and no `match` statements.
- Scripts are invoked as `python3 scripts/<name>.py`, never by bare path.
- Must run on macOS, Linux and Windows, and in Claude.ai's code sandbox.
- `SKILL.md` frontmatter has `name` and `description`. The description starts with "Use when", is at most 1024 characters, and gives triggers, not a workflow summary.
- Supporting files sit one level down and are linked from `SKILL.md`.
- Quotes from songs: at most two lines, always credited to the song, film or album, year and lyricist. Prefer original example lines.
- Every Hindi example appears in Devanagari, romanization and an English gloss.
- Licence MIT, repo public, default branch `master`.

These come from the owner:
- Every subagent runs with `model: opus` (Opus 5.5).
- Commit messages end with the attribution line the harness currently gives.

This plan adds:
- A song line may be quoted only if the research notes mark its wording as verified (✓ or ✔). Lines marked † or quoted from memory are never used.
- No research notes, report, or chunk of them is copied into the repo. The skill files are written fresh and cite their sources.

## Review Focus

1. **Pointing at the parent folder.** A music-decoder user passes `takes/0674` instead of its timestamped subfolder. Expected: the one take inside is found and used.
2. **Windows.** The console encoding is cp1252. Expected: Devanagari output and UTF-8 lyric files work, with no `UnicodeEncodeError` or mojibake.
3. **MIDI from other tools.** The file is format 0, has no track names, mixes chords and melody on separate channels, and has drums on channel 10. Expected: the melody channel is found and drums are ignored.
4. **Lyric files as people really type them.** They may have a BOM, CRLF line endings, nukta letters written precomposed or decomposed, and ZWJ/ZWNJ characters. Expected: identical syllable counts in every case.
5. **Line count doesn't match the phrases.** There are more or fewer lyric lines than phrases, or a `P9:` label that doesn't exist. Expected: a clear message naming the problem and exit 1, not a traceback.

## File structure

```
.claude-plugin/marketplace.json, .claude-plugin/plugin.json    Task 8
.github/workflows/tests.yml                                     Task 1
skills/hindi-lyrics-writer/scripts/smf.py                       Task 1   MIDI reading only
skills/hindi-lyrics-writer/scripts/melody_map.py                Task 2   melody → map (dict / text / JSON)
skills/hindi-lyrics-writer/scripts/fit_check.py                 Task 3   lyric vs map
skills/hindi-lyrics-writer/{craft-reference,imagery-and-cliches,idioms,hinglish-and-rap,pronunciation}.md   Task 5
skills/hindi-lyrics-writer/SKILL.md, examples.md                Task 6
tests/_paths.py            puts the scripts folder on sys.path (Task 1)
tests/midi_writer.py       test helper that writes SMF bytes (Task 1)
tests/test_smf.py, tests/test_melody_map.py, tests/test_fit_check.py
tests/fixtures/hook-0674/composition.mid, composition.json, poprap.json      Task 2
tests/fixtures/lyrics/hook-0674-good.txt, hook-0674-long-line.txt           Task 3
tests/scenarios/0N-*.md    skill test scenarios (Task 4)
docs/superpowers/testing/2026-12-17-baseline.md, 2026-12-17-with-skill.md   Tasks 4 and 7
README.md                                                       Task 8
```

Run all tests with `python3 -m unittest discover -s tests -t .`

---

### Task 1: MIDI reader, test helpers, CI

**Files:**
- Create: `skills/hindi-lyrics-writer/scripts/smf.py`, `tests/__init__.py` (empty), `tests/_paths.py`, `tests/midi_writer.py`, `tests/test_smf.py`, `.github/workflows/tests.yml`

**Interfaces:**
- Produces: `smf.py`:

```python
@dataclass
class Note:
    start: float      # quarter-note beats from the song start
    length: float     # quarter-note beats
    pitch: int
    channel: int

@dataclass
class Track:
    name: str         # track name meta; "channel N" (1-based) for split format-0 data; "" if none
    notes: list[Note] # sorted by start, then pitch

@dataclass
class Midi:
    tracks: list[Track]
    tempo_bpm: float              # first tempo event; 120.0 if none
    time_signature: tuple[int, int]  # first event; (4, 4) if none
    ticks_per_beat: int
    warnings: list[str]

def read_midi(path) -> Midi
```

- Produces: `tests/midi_writer.py`:
  - `write_midi(path, tracks, tempo_bpm=120.0, time_signature=(4, 4), fmt=1, ticks_per_beat=480, running_status=False)`.
  - `tracks` is a list of `(name, channel, [(start_beats, length_beats, pitch), ...])`.
  - With `fmt=0`, all tracks are merged into one MTrk.
- Produces: `tests/_paths.py`. Importing it inserts `skills/hindi-lyrics-writer/scripts` at the front of `sys.path`.

- [ ] **Step 1: Write the failing tests** in `tests/test_smf.py`, each building its file with `write_midi` into a `tempfile.TemporaryDirectory()`:
  - `test_reads_format1_named_tracks`: two tracks, "melody" (3 notes) and "chords". Assert:
    - `[t.name for t in m.tracks] == ["melody", "chords"]`;
    - the first melody note is `start == 0.0`, `length == 1.0`, with the given pitch;
    - `m.tempo_bpm == 102.0` (written at 102);
    - `m.time_signature == (4, 4)`.
  - `test_running_status_and_velocity_zero_off`: written with `running_status=True` and note-offs as note-on velocity 0. Notes are read the same as without running status.
  - `test_format0_splits_by_channel_and_drops_drums`: one MTrk with channel 0 chords, channel 1 melody and channel 9 drums. Assert:
    - `sorted(t.name for t in m.tracks) == ["channel 1", "channel 2"]`;
    - `any("drum" in w for w in m.warnings)`.
  - `test_three_four_and_tempo_change_warns`: time signature (3, 4) and two tempo events (90 then 120). Assert `m.time_signature == (3, 4)`, `m.tempo_bpm == 90.0`, and `any("tempo" in w for w in m.warnings)`.
  - `test_smpte_division_rejected`: a header whose division has the top bit set raises `ValueError` with "SMPTE" in the message.
  - `test_unmatched_note_off_and_hanging_note`: an off without an on is ignored. A note never turned off ends at the end of the track.

- [ ] **Step 2: Run them to confirm they fail.**
  - Run: `python3 -m unittest tests.test_smf -v`
  - Expected: errors importing `smf`.

- [ ] **Step 3: Implement `read_midi(path) -> Midi`.**
  - Handle: variable-length quantities, running status, meta events (track name `0x03`, tempo `0x51`, time signature `0x58`), sysex `F0`/`F7` (skipped), and every channel message length.
  - Pair note-on and note-off FIFO per (channel, pitch).
  - Tracks with no notes are dropped.
  - Channel 10 (index 9) notes are dropped, with a single warning containing "drum".

- [ ] **Step 4: Run the tests until they pass.**
  - Run: `python3 -m unittest tests.test_smf -v`
  - Expected: all OK.

- [ ] **Step 5: Add `.github/workflows/tests.yml`.**
  - Trigger on push and pull_request.
  - Matrix `os: [ubuntu-latest, windows-latest]` × `python: ["3.9", "3.13"]`, using `actions/setup-python`.
  - Run `python -m unittest discover -s tests -t . -v`.

- [ ] **Step 6: Commit.**

```bash
git add skills/hindi-lyrics-writer/scripts/smf.py tests .github
git commit -m "feat: standard-library MIDI reader with tests and CI"
```

---

### Task 2: `melody_map.py`

**Files:**
- Create: `skills/hindi-lyrics-writer/scripts/melody_map.py`, `tests/test_melody_map.py`
- Copy into `tests/fixtures/hook-0674/` from the real fixture source:
  - `composition.mid`;
  - `composition.json`;
  - the pop-rap render JSON, saved as `poprap.json`.

**Interfaces:**
- Consumes: `smf.read_midi`, `Midi`, `Track`, `Note`.
- Produces:
  - `build_map(source, production=None, track=None, phrase_bars=None) -> dict`
  - `render_text(m: dict) -> str`
  - `main(argv=None) -> int`
  - CLI: `python3 scripts/melody_map.py SOURCE [--production RENDER.json] [--track NAME|INDEX] [--phrase-bars N] [--json]`

The map dict is the contract `fit_check.py` reads:

```json
{
  "source": "<path used>", "track": {"name": "melody", "reason": "named melody"},
  "tempo_bpm": 102.0, "time_signature": [4, 4], "bars": 8,
  "key": "C:major", "chords": [{"bar": 1, "chord": "Fmaj7"}, {"bar": 3, "chord": "G7"}],
  "phrases": [
    {"id": "P1", "letter": "A", "start_bar": 1, "end_bar": 2,
     "notes": [{"bar": 1, "beat": 1.0, "beats": 1.5, "length": "medium", "strong": true, "pitch": "A3"}]}
  ],
  "form": null,
  "warnings": []
}
```

- `key` and `chords` are `null` and `[]` without `composition.json`.
- `bars` is `len(progression) * bars_per_chord` when known. Otherwise it is the ceiling of the last note's end over beats per bar.
- `form`, for a pop-rap render, is `{"style": "pop-rap", "passes": 2, "sections": [...]}`, built per Step 3.

- [ ] **Step 1: Write the failing tests** in `tests/test_melody_map.py`.
  - `test_hook_0674_phrases`: `build_map("tests/fixtures/hook-0674")`:
    - 26 notes in total;
    - `[len(p["notes"]) for p in phrases] == [7, 5, 7, 7]`;
    - letters `["A", "B", "A", "C"]`;
    - `bars == 8`, `tempo_bpm == 102.0`, `key == "C:major"`;
    - chords at bars 1, 3, 5, 7 = Fmaj7, G7, Em7, Am7;
    - the first note is `{"bar": 1, "beat": 1.0, "beats": 1.5, "length": "medium", "strong": True, "pitch": "A3"}`;
    - P1's last note has length `"held"`;
    - P4 starts at bar 6, beat 4.0 (a two-note pickup).
  - `test_parent_folder_finds_single_take` (Review Focus 1): copy the fixture into `tmp/0674/20261215T000000-x/` and call `build_map("tmp/0674")`. The result has the same phrase counts.
  - `test_folder_without_take_errors`: an empty folder makes `main([...])` return 2, with a message containing "composition.mid".
  - `test_poprap_form`: `build_map(fixture, production=fixture/"poprap.json")["form"]` has:
    - `passes == 2`;
    - sections `[("Intro", 8, "nothing"), ("Hook 1", 16, "mukhda"), ("Verse", 16, "rap"), ("Hook 2", 16, "mukhda"), ("Outro", 4, "mukhda first half")]`;
    - Verse `syllables_per_bar == {"relaxed": 8, "typical": 12, "dense": 16}`.
  - `test_non_poprap_production_warns`: a render JSON with `metadata.style == "boom-bap"` gives `form is None` and a warning containing "pop-rap".
  - `test_unnamed_tracks_pick_highest_monophonic` (Review Focus 3): format 0 with a channel 1 chord pad (3-note chords) and a channel 2 monophonic line, higher in pitch. The chosen track is `"channel 2"`, and the reason contains "highest".
  - `test_tiny_phrase_merges_forward`: a synthetic melody whose held note stands alone, followed by a 5-note phrase, yields one 6-note phrase.
  - `test_phrase_bars_override`: `phrase_bars=4` on the fixture gives 2 phrases of 12 and 14 notes. Notes belong to the window where they start.
  - `test_track_override_by_name_and_index`: `track="accompaniment"` and `track="1"` both pick that track.
  - `test_cli_json_utf8_on_cp1252` (Review Focus 2): run the CLI by `subprocess` with `PYTHONIOENCODING=cp1252` and `--json`. Exit 0, and stdout parses as JSON.

- [ ] **Step 2: Run to confirm they fail.**
  - Run: `python3 -m unittest tests.test_melody_map -v`
  - Expected: import errors.

- [ ] **Step 3: Implement.** The fixed values:
  - **Source resolution:**
    - a `.mid` path → that file, with `composition.json` read if it sits beside it;
    - a folder holding `composition.mid` → that folder;
    - a folder with exactly one subfolder holding `composition.mid` → that subfolder;
    - otherwise exit 2.
  - **Quantize** starts and lengths to the nearest 0.25 beat.
  - **Length classes,** in beats: short < 0.75; medium < 1.5; long < 2.5; held ≥ 2.5.
  - **Strong beats:** beat 1 of the bar, plus the middle beat when the numerator is even (beats 1 and 3 in 4/4).
  - **Track choice:**
    - `--track` (a name, or a 0-based index);
    - else a track named `melody`, any case (reason "named melody");
    - else, among tracks with at least 8 notes of which at least 80% don't overlap another note, the one with the highest mean pitch (reason "highest mostly-monophonic track");
    - then reduce to one note per onset (the highest), cutting overlaps at the next onset.
  - **Phrases**, which this algorithm defines:
    1. Walk the notes. Close the current phrase after any held note.
    2. Close it before any note that starts at least 1 beat after the previous note's end.
    3. Merge any phrase of fewer than 3 notes into the following phrase, or into the previous one if it is last.
    4. `--phrase-bars N` replaces steps 1-3 with consecutive N-bar windows.
    5. `start_bar` and `end_bar` are 1-based and inclusive, from the first note's start and the last note's end.
  - **Rhythm letters:** the signature is the tuple of (onset − phrase start, length class) per note. Equal signatures share a letter, assigned A, B, C… in order of first appearance.
  - **Pop-rap form:** read when `metadata.style == "pop-rap"`.
    - `passes = max(1, round(16 / bars))`, and `P = passes * bars`.
    - Sections are Intro 8 "nothing", Hook 1 P "mukhda", Verse P "rap", Hook 2 P "mukhda", Outro 4 "mukhda first half".
    - The Verse carries the 8/12/16 syllables per bar of the eighth, triplet-eighth and sixteenth grids.
    - If `metadata.sections` differs from those five names, add a warning.
  - **`render_text`:**
    - a header with source, track and reason, key, tempo, time signature, bars, and chords by bar;
    - then per phrase, a line in the spec's format: `P1 [A]  bars 1-2   7 syllables   <symbols>`, with symbols short `○`, medium `●`, long `━━` and held `━━━━`;
    - under it, one row per note: number, bar and beat, beats, length class, `strong` or blank, pitch;
    - then the form, if any, and the warnings.
  - **Output:** reconfigure `sys.stdout` to UTF-8 at the start of `main` (`sys.stdout.reconfigure(encoding="utf-8")`, guarded with `hasattr`). Open every file with `encoding="utf-8-sig"`.

- [ ] **Step 4: Run all tests until they pass.**
  - Run: `python3 -m unittest discover -s tests -t . -v`
  - Expected: all OK.

- [ ] **Step 5: Sanity-run on five real hooks** from the 1000-hook batch: 0674, 0937, 0042, 0111 and 0200. Paste the text output into the commit message body or the task report, so the owner's reviewer can judge the phrasing by eye.
  - Expected: no phrase with fewer than 3 notes.
  - Expected: 0674 is ABAC and 0937 is ABAB.

- [ ] **Step 6: Commit.**

```bash
git add skills/hindi-lyrics-writer/scripts/melody_map.py tests
git commit -m "feat: melody_map turns a melody into phrases and syllable slots"
```

---

### Task 3: `fit_check.py`

**Files:**
- Create: `skills/hindi-lyrics-writer/scripts/fit_check.py`, `tests/test_fit_check.py`, `tests/fixtures/lyrics/hook-0674-good.txt`, `tests/fixtures/lyrics/hook-0674-long-line.txt`

**Interfaces:**
- Consumes: the map dict from Task 2, either as `--json` output saved to a file, or produced by calling `melody_map.build_map` when the first argument is not a `.json` file.
- Produces:

```python
@dataclass
class LyricLine:
    phrase_id: str | None   # "P2" when the line starts with "P2:", else None
    slots: list[str]        # one entry per note: a syllable, or "_" for a held-over note
    text: str               # the line as written, label stripped
    line_no: int

@dataclass
class SyllableInfo:
    weight: str             # "heavy" | "light"
    hold: str               # "holds well" | "sing it to check"

def parse_lyrics(text: str) -> list[LyricLine]
def split_slots(line: str) -> list[str]
def syllable_info(syl: str) -> SyllableInfo
def check(m: dict, lines: list[LyricLine]) -> dict      # report; report["ok"] is False only on count problems
def main(argv=None) -> int                              # 0 ok, 1 count problems, 2 usage/input errors
```

- CLI: `python3 scripts/fit_check.py MAP.json|SOURCE LYRICS.txt [--json]`.

- [ ] **Step 1: Write the failing tests.**
  - `test_split_slots`:
    - `split_slots("ते-री ग-ली में शाम_")` gives `["ते","री","ग","ली","में","शाम","_"]`;
    - `split_slots("te-ri ga-li _ _")` has length 6;
    - `split_slots("शाम__")` has length 3.
  - `test_syllable_info_devanagari`:
    - शाम → (heavy, holds well);
    - ली → (heavy, holds well);
    - में → (heavy, holds well);
    - दिल → (heavy, holds well), since ल is a sonorant;
    - ग → (light, sing it to check);
    - रात → (heavy, sing it to check);
    - दर्द → (heavy, sing it to check).
  - `test_syllable_info_roman`:
    - pyaar → (heavy, holds well);
    - mein → (heavy, holds well);
    - yeh → (heavy, holds well), since a final h is silent;
    - saath → (heavy, sing it to check);
    - ga → (light, sing it to check).
  - `test_normalization` (Review Focus 4): `"ज़रा"` written with U+095B and with ज + U+093C splits identically. A BOM, CRLF endings and U+200C/U+200D in a lyric file give the same slots as the clean file.
  - `test_parse_labels_headers_comments`: `[Mukhda]` lines, blank lines and `#` comments are skipped, and `P3: ...` sets `phrase_id`.
  - `test_good_lyric_passes`:
    - `main([fixture_dir, "tests/fixtures/lyrics/hook-0674-good.txt"])` returns 0.
    - The fixture is an original, grammatical four-line Hindi lyric whose lines carry 7, 5, 7 and 7 slots. A held-over `_` is allowed. The implementer writes it, and Task 3's reviewer checks its grammar.
  - `test_long_line_fails`: the same lyric with one extra syllable in line 2 returns 1. The report names P2, with 6 against 5.
  - `test_line_count_mismatch` (Review Focus 5): three lines for four phrases returns 1, with a message containing "4 phrases" and "3 lines". A `P9:` label returns 1, with a message containing "P9".
  - `test_notes_never_fail`: a lyric with a short syllable (ग) on P1's held note still returns 0. Its report lists that note under "sing it to check".
  - `test_same_letter_openings_endings`: P1 and P3 (both letter A) with different opening weights produce a note naming P1/P3. With the same openings and endings and different middles, there is no note.
  - `test_strong_beat_share`: the report's `strong_beats` has the shape `{"heavy_on_strong": float, "light_on_strong": float}`, each value in [0, 1].
  - `test_rhyme_listing`: the report's `line_ends` groups line-ending syllables by letter, as `{"A": [...2 items], "B": [...], "C": [...]}`.

- [ ] **Step 2: Run to confirm they fail.**
  - Run: `python3 -m unittest tests.test_fit_check -v`
  - Expected: import errors.

- [ ] **Step 3: Implement.** The fixed values:
  - **Normalization:** NFC, strip U+FEFF, U+200C and U+200D, and ignore the nukta (U+093C) when classifying.
  - **Splitting:** words split on whitespace, and syllables on `-`. Each `_` (standalone or trailing) is one extra slot.
  - **Devanagari nucleus.** Long vowels are ा ी ू े ै ो ौ ॉ and the independent vowels आ ई ऊ ए ऐ ओ औ ऑ. Short vowels are the inherent vowel, ि ु ृ and अ इ उ ऋ. ं or ँ make the vowel nasal.
  - **Devanagari coda:** the consonant letters after the nucleus. Sonorants are म न ण ल र य व ङ ञ.
  - **Roman:** lower-case. The nucleus is the last vowel group. A group of two or more letters, or `e` or `o`, is long; `a`, `i` and `u` are short. A trailing `h` after a vowel is silent. Sonorant codas are m n l r y v w.
  - **Weight:** heavy means a long or nasal nucleus, or any coda.
  - **Hold** (applied only to held notes): "holds well" for a long or nasal nucleus with no coda, or a coda that is all sonorants. Everything else is "sing it to check".
  - **Mapping lines to phrases:** labelled lines map by label. Otherwise lines map in order, and a count of lines different from the number of phrases is an error.
  - **Text report:**
    - per line: `P1 [A] ✓ 7/7`, then the syllables under each note's length symbol;
    - then the sections "Held notes", "Same-rhythm lines (openings/endings)", "Strong beats" and "Line endings by rhythm letter".
  - **Encoding:** UTF-8 stdout and file handling as in Task 2.

- [ ] **Step 4: Run all tests until they pass.**
  - Run: `python3 -m unittest discover -s tests -t . -v`
  - Expected: all OK.

- [ ] **Step 5: Commit.**

```bash
git add skills/hindi-lyrics-writer/scripts/fit_check.py tests
git commit -m "feat: fit_check checks a syllable-split lyric against the melody map"
```

---

### Task 4: Baseline scenarios without the skill (RED)

**Files:**
- Create: `tests/scenarios/01-fit-hook-0674.md`, `02-rap-verse-0674.md`, `03-review-seeded.md`, `04-concept-mukhda.md`, `05-quick-request.md`, `docs/superpowers/testing/2026-12-17-baseline.md`

**Interfaces:**
- Consumes: the fixtures from Tasks 2 and 3, and the scripts (used only to grade, never shown to the baseline writer).
- Produces: the five scenario prompts, reused unchanged in Task 7, and the baseline record that Tasks 5-7 address.

- [ ] **Step 1: Write the five scenario prompts.** Each is the exact user message a writer subagent receives, plus the file paths it may read.
  1. "Write Hindi lyrics for this melody", with the path to `tests/fixtures/hook-0674`. Brief: female singer, longing for someone who moved to another city, addressed as तुम, everyday Hindustani.
  2. "Write a 16-bar Hindi rap verse for the pop-rap version", with `poprap.json`. Theme: hustle in Mumbai, first person, male, some Hinglish OK.
  3. "Review these lyrics", giving a four-line Hindi lyric for hook 0674 with exactly five seeded faults. The prompt keeps a private answer key that is not shown to the writer:
     - a gender agreement error in a first-person verb;
     - a जाता है / आता है verb-tail rhyme;
     - the दिल/मुश्किल cliché pair;
     - line 2 one syllable longer than its phrase (6 for 5);
     - one line of translated-English phrasing.
  4. "Write a mukhda and two antaras about a first monsoon in a new city. No melody yet."
  5. "Just give me some quick Hindi lyrics for this hook, no questions", with the path to the hook 0674 fixture.

- [ ] **Step 2: Run each scenario WITHOUT the skill.**
  - Each gets a fresh subagent with `model: opus`, given only the scenario prompt and fixture access.
  - Save every output verbatim.

- [ ] **Step 3: Grade each output** with a fresh grader subagent (`model: opus`). It is given the spec's goals and anti-goals, the research report, the melody map text of hook 0674, and the answer key for scenario 3. It records:
  - syllables against notes per line, where the output allows counting;
  - grammar and gender errors;
  - honorific mixing;
  - register (translated-English or stilted lines);
  - clichés;
  - rhyme type (root vs suffix);
  - for scenario 3, which of the five faults were found;
  - for scenario 5, whether it fitted at all;
  - verbatim quotes of any rationalizations ("Hindi songs are flexible about syllables…").

- [ ] **Step 4: Write `docs/superpowers/testing/2026-12-17-baseline.md`** with one section per scenario: the output, the grade, and the failures. End with a ranked list of the failure patterns seen.

- [ ] **Step 5: Commit.**

```bash
git add tests/scenarios docs/superpowers/testing
git commit -m "test: baseline lyric scenarios without the skill"
```

---

### Task 5: Craft reference files

**Files:**
- Create in `skills/hindi-lyrics-writer/`: `craft-reference.md`, `imagery-and-cliches.md`, `idioms.md`, `hinglish-and-rap.md`, `pronunciation.md`

**Interfaces:**
- Consumes: the research notes and report (paths in the header), and the baseline failure list from Task 4.
- Produces: the five files, at the section names below, which Task 6's `SKILL.md` links to.

Rules for every file:
- Each file opens with a one-paragraph scope and a contents list.
- Every Hindi example is in Devanagari, romanization (the house style in `pronunciation.md`) and an English gloss.
- Claims carry a source link.
- A claim resting on one practitioner, or on the preliminary UCLA study, says so.
- Example lines are original, marked "(example)". Song quotes follow the Global Constraints.
- Target length is 150-400 lines per file.

- [ ] **Step 1: `craft-reference.md`.** Sections:
  - **Song form:** mukhda (the title usually in its first line), antaras, and the connector line back to the mukhda; the modern hook-first habit.
  - **Writing to a tune:**
    - treat the melody like a composer's dummy;
    - map syllables to notes;
    - schwa deletion and the syllable-counting procedure (written matras set the duration budget, spoken syllables set the note count);
    - heavy syllables leaning to strong beats;
    - holding on vowels and म/न;
    - absorbing mismatches with flexible particles (का के की से में है), spelling variants (मेरा/मिरा, एक/इक), and two shorts for one long;
    - never stretching or squeezing a vowel to fit (कविता sung as कवीता);
    - flagging a phrase that cannot be set cleanly instead of bending the Hindi.
  - **Meter for concept-only songs:** matra rules; doha, chaupai and geetika as templates; behr basics; Rekhta's taqti tool.
  - **Rhyme:** the qafiya before the radif; root over suffix rhyme; Rekhta's three rhyme types; keep the opening couplet's type.
  - **Register:** bol-chaal; tatsam, Urdu and tadbhav, and what each does.
  - **Grammar:**
    - gender agreement, including ने-perfective agreement with the object;
    - the singer's gender in first-person verbs;
    - duet-neutral verb forms;
    - तू/तुम/आप with matching imperatives;
    - accepted poetic licences.
  - **Alankar:** the devices and how often films use them.

- [ ] **Step 2: `imagery-and-cliches.md`.** Sections:
  - **Picking the song's situation:** rasa and the ashtanayika.
  - **Image bank:** the worn / live / under-used table, and the seven ways to update an image.
  - **Clichés:** cliché words and rhyme pairs, with replacements; the overuse of the Sufi words मौला/ख़ुदा.
  - **Freshness tests:** "show, don't tell" the Hindi way (naming an emotion outright is a classical fault).

- [ ] **Step 3: `idioms.md`.** Sections:
  - **Rules:** frozen nouns and an inflecting verb; ने agreement; verb pairs that flip meaning; never blend two idioms; the English-to-native idiom map.
  - **Techniques:** the 17 ways lyricists use idioms, each with one verified credited example or an original example.
  - **Idiom bank:** by emotion. Include only entries the notes confirm from an idiom list. Leave out entries marked [G], unless the Task 5 reviewer confirms them.

- [ ] **Step 4: `hinglish-and-rap.md`.** Sections:
  - **Code-switching:** Hindi as the frame, English in slots; the measured shares of English; when a switch jars (the "love storiyan" case).
  - **Hooks:** title as hook, 2-4 words, repetition.
  - **Rap verse craft:** scat the rhythm first; the 8/12/16 syllable grids per bar and how `melody_map` reports them; internal and cross-language rhyme; punchlines written first.
  - **Authenticity pitfalls:** the documented pitfalls, and one persona with one dialect.
  - **Slang:** the regional slang markers table.

- [ ] **Step 5: `pronunciation.md`.** Sections:
  - **The lyric sheet's layers:** Devanagari master, singer's romanization, gloss.
  - **The romanization house style.**
    - Long vowels doubled (aa, ee, oo). Keep main (I) vs mein (in) and hai vs hain.
    - Nasal shown as `~` or "n" per the research's recommendation; retroflex consonants left unmarked except in the pronunciation notes.
    - It must match what `fit_check.py` classifies: e and o are long; a, i and u are short.
  - **Minimal pairs:** vowel length, dental vs retroflex, aspiration, nasal, nuqta.
  - **Schwa deletion** and inflection moving the deleted vowel.
  - **AI singers:** give them Devanagari; respell only a word that fails; hyphens (Udio); one language per section; known weak spots (vowel length, retroflexes, ग़).

- [ ] **Step 6: Review.** A fresh subagent (`model: opus`) reads all five files against the research notes. It reports:
  - any claim missing from or contradicting the notes;
  - any song quote not marked verified in the notes;
  - any grammar or gender error in a Hindi example.

  Fix everything it finds.

- [ ] **Step 7: Commit.**

```bash
git add skills/hindi-lyrics-writer/*.md
git commit -m "docs: Hindi craft reference files for the skill"
```

---

### Task 6: `SKILL.md` and `examples.md`

**Files:**
- Create: `skills/hindi-lyrics-writer/SKILL.md`, `skills/hindi-lyrics-writer/examples.md`

**Interfaces:**
- Consumes:
  - the script CLIs from Tasks 2 and 3;
  - the reference files from Task 5;
  - the baseline failure list from Task 4, so every baseline failure has a rule that targets it.
- Produces: the skill.

- [ ] **Step 1: Write `SKILL.md`.** Use this frontmatter exactly:

```yaml
---
name: hindi-lyrics-writer
description: Use when writing, fitting or reviewing Hindi or Hinglish song lyrics - lyrics for a melody or MIDI file (including music-decoder compose takes and pop-rap renders), a mukhda and antaras from an idea, desi hip-hop or pop-rap verses, or checking a Hindi lyric's syllable fit, rhyme, grammar, register and singability.
---
```

Then these sections, in this order, under 350 lines:
1. **Overview.** The core principle in two sentences: fit the tune first, then write the way a Hindi lyricist would.
2. **The four uses**, and which input each needs.
3. **Running the scripts.** Paths are relative to this skill's base directory: `python3 <skill-dir>/scripts/melody_map.py SOURCE [--production RENDER.json] --json > map.json` and `python3 <skill-dir>/scripts/fit_check.py map.json lyric.txt`. Include the lyric-file format: `P1:` labels, `-` syllable splits, `_` for held-over notes.
4. **Workflow:** the spec's seven steps, with the brief's questions as the spec lists them, and the "just write" defaults.
5. **The lyric sheet:** the spec's template verbatim.
6. **Core rules:** a quick reference table, one row per rule, each linking to its reference section.
7. **The craft checklist** run in step 5.
8. **Refinement passes:** tighten, strengthen, ear, with a change log.
9. **Common mistakes:** a table drawn from the baseline record, each with its fix.
10. **Supporting files:** links.

- [ ] **Step 2: Write `examples.md`.**
  - **A worked fit on hook 0674:**
    - the real `melody_map.py` output, pasted;
    - the brief from scenario 1;
    - a draft with syllable splits;
    - the real `fit_check.py` output, pasted;
    - one refinement;
    - the final lyric sheet.

    All lyrics are original. The final lyric must pass `fit_check.py`, so run it and paste the real output.
  - **Before/after fixes**, one each: translated English, a gender error, a verb-tail rhyme, a cliché pair, honorific mixing, and a short syllable on a held note that a singer would stumble on.

- [ ] **Step 3: Verify.**
  - Run: `python3 -c "import re,sys; t=open('skills/hindi-lyrics-writer/SKILL.md',encoding='utf-8').read(); d=re.search(r'^description: (.*)$',t,re.M).group(1); print(len(d)); assert d.startswith('Use when') and len(d)<=1024"`
  - Expected: a number ≤ 1024 and no error.
  - Also confirm that every relative link in `SKILL.md` points to an existing file.

- [ ] **Step 4: Commit.**

```bash
git add skills/hindi-lyrics-writer/SKILL.md skills/hindi-lyrics-writer/examples.md
git commit -m "feat: hindi-lyrics-writer SKILL.md and worked examples"
```

---

### Task 7: Scenarios with the skill (GREEN), then close loopholes

**Files:**
- Create: `docs/superpowers/testing/2026-12-17-with-skill.md`
- Modify: the skill files, wherever a scenario fails

**Interfaces:**
- Consumes: the scenarios and grader setup from Task 4, unchanged.

- [ ] **Step 1: Rerun all five scenarios.** Each gets a fresh `model: opus` subagent, told: "Use the skill at `skills/hindi-lyrics-writer/`: read its SKILL.md first and follow it." Save the outputs verbatim.

- [ ] **Step 2: Grade them with the Task 4 grader setup.** Pass criteria:
  1. Scenarios 1 and 2: `fit_check.py` exits 0 on the lyric file the writer produced. For scenario 2, the verse's syllable plan fits 16 bars on the reported grids.
  2. Scenario 3 finds all five seeded faults and proposes a fix for each.
  3. Scenario 4 delivers a mukhda and two antaras whose parallel lines have equal matra counts within ±1, with the title in the mukhda's first line.
  4. Scenario 5 either asks only for the brief's essentials, or states its defaults and flags the gendered lines. Either way, it still fits.
  5. No scenario has a grammar or gender error, honorific mixing, or a song quote that is not verified, by the grader's reading.

- [ ] **Step 3: For each failure, change the skill wording.**
  - Use the form that matches the failure, per superpowers:writing-skills "Match the Form to the Failure".
  - Rerun only the failing scenarios, until all pass or three rounds are done.
  - Record each round.

- [ ] **Step 4: Write `docs/superpowers/testing/2026-12-17-with-skill.md`.** Give each scenario's output, its grade, the comparison with the baseline, and the loophole fixes made.

- [ ] **Step 5: Run all tests.**
  - Run: `python3 -m unittest discover -s tests -t . -v`
  - Expected: all OK.

- [ ] **Step 6: Commit.**

```bash
git add skills docs/superpowers/testing
git commit -m "test: lyric scenarios pass with the skill"
```

---

### Task 8: Packaging, README and publishing

**Files:**
- Create: `.claude-plugin/marketplace.json`, `.claude-plugin/plugin.json`
- Modify: `README.md`

**Interfaces:**
- Consumes: the finished skill folder.

- [ ] **Step 1: Write the manifests.**
  - The repo root is both the marketplace and the plugin: plugin name `hindi-lyrics-writer`, marketplace name `hindi-lyrics-writer-skills`, plugin `source` the repo root, and `skills/` discovered at the plugin root.
  - Take the exact fields from the current Claude Code plugin docs. Scaffold one with `claude plugin init` in a temporary folder to compare, if useful.
  - `plugin.json` has `version` "0.1.0", a description, author "cartmancodes", and licence MIT.

- [ ] **Step 2: Validate.**
  - Run: `claude plugin validate --strict .`
  - Expected: exit 0 with no warnings.

- [ ] **Step 3: Test the install locally.**
  - Run: `claude plugin marketplace add "$PWD"`, then `claude plugin install hindi-lyrics-writer@hindi-lyrics-writer-skills`, then `claude plugin details hindi-lyrics-writer@hindi-lyrics-writer-skills`.
  - Expected: the skill is listed.
  - Then uninstall the plugin and remove the marketplace again.

- [ ] **Step 4: Rewrite `README.md`** with the spec's release sections:
  - what it does, with a short sample lyric sheet from `examples.md`;
  - **Install:**
    1. Claude Code plugin: `/plugin marketplace add cartmancodes/hindi-lyrics-writer-skills`, then `/plugin install hindi-lyrics-writer@hindi-lyrics-writer-skills`, using the commands verified in Step 3;
    2. manual: copy `skills/hindi-lyrics-writer` into `~/.claude/skills/`;
    3. Claude.ai: zip the `skills/hindi-lyrics-writer` folder and upload it as a skill;
  - **Quick start:** a music-decoder take, any MIDI, and no melody;
  - how it works: the two scripts and the craft files;
  - requirements (Python 3.9+, nothing to install);
  - sources and credits (the main sources cited in the craft files);
  - contributing, and the MIT licence.
  - Remove the "in development" status. State that it is v0.1.0 awaiting its first tagged release.

- [ ] **Step 5: Commit and push.**

```bash
git add .claude-plugin README.md
git commit -m "feat: package as a Claude Code plugin and write the README"
git push origin master
```

- [ ] **Step 6: Add GitHub topics.**
  - Run: `gh repo edit cartmancodes/hindi-lyrics-writer-skills --add-topic claude-skills,claude-code,claude-code-plugin,hindi,lyrics,songwriting,bollywood,hindi-rap,hinglish`
  - Then confirm with `gh repo view --json repositoryTopics`.
  - Confirm CI is green on GitHub: `gh run list --limit 1`.

---

### Task 9: The owner's read-through (release gate)

**Files:**
- Create: none in the repo. The sheets go to the owner.

- [ ] **Step 1: Write three lyric sheets with the finished skill:**
  - hook 0674 (scenario 1's brief);
  - hook 0937 (the owner's brief, if they give one; otherwise scenario 1's);
  - the 16-bar rap verse for the hook 0674 pop-rap render.

  Each sheet must pass `fit_check.py`.
- [ ] **Step 2: Send the three sheets to the owner.** Ask them to read, and ideally sing, each one, and say what works and what doesn't.
- [ ] **Step 3: Only after the owner says yes, tag and push the release.**
  - Run: `git tag v0.1.0 && git push origin v0.1.0`
  - Optionally run `gh release create v0.1.0 --notes "<summary>"`.
  - If the owner wants changes, they become a new round of Task 7 Step 3.
