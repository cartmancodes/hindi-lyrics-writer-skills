# Hindi lyrics writer skill: design

Date: 2026-12-17. Status: draft, reviewed by a builder check, waiting for the owner's approval.

## Why this exists

The owner composes melodies with the composer in [music-decoder](https://github.com/cartmancodes/music-decoder):
8-bar fingerstyle hooks, which can be rendered as pop-rap tracks.
They want Hindi lyrics for those songs.

Most Hindi film songs are written to a finished tune ("dhun par likhna"), and that is the job here.
When a general language model is asked for Hindi lyrics, it tends to:
- write lines that read like translated English;
- ignore the tune;
- get grammatical gender wrong;
- lean on worn phrases such as दिल/मुश्किल and रब्बा/मौला.

This skill makes Claude write lyrics a Hindi lyricist would accept:
- fitted syllable by syllable to the melody;
- idiomatic and grammatical;
- fresh.

The skill is also published (MIT) so other Hindi songwriters can install it and use it, with or without a MIDI melody.

## How it is used

The main case: "Write Hindi lyrics for this hook", pointing at a music-decoder take folder.
For hook 0674 (C major, 102 bpm, Fmaj7 G7 Em7 Am7, two bars per chord) the skill finds:
- 26 melody notes, in four 2-bar phrases, each ending on a note held 3-4 beats;
- phrases 1 and 3 share one rhythm.

It asks for the brief, then writes a four-line mukhda that fits note for note:
- one syllable per note;
- sustainable vowels on the held notes;
- lines 1 and 3 parallel;
- a rhyme at the phrase ends.

It checks the result and hands over a lyric sheet.

Other cases, in order of importance:
1. **A pop-rap render** of a hook. The form is an 8-bar intro, a 16-bar hook, a 16-bar verse with no lead melody, a 16-bar hook and a 4-bar outro.
   - The hook takes the mukhda (the melody plays twice).
   - The verse takes 16 bars of rap at the song's tempo.
   - The outro reuses the mukhda's first half.
2. **Any MIDI melody**, from other people's tools: the same fitting as the main case.
3. **A concept with no melody**: a mukhda and antaras in a steady meter, so a composer can set them.
4. **Review**: find and fix problems in a Hindi lyric someone already wrote, with or without its melody.

## Goals

1. **Fit.**
   - Every melody note gets exactly one syllable, unless the sheet marks a melisma.
   - Held notes get syllables a singer can sustain cleanly.
   - Lines end where phrases end.
   - Phrases with the same rhythm get lines with the same syllable count, and with matching openings and endings.
   - The title or hook phrase sits on the most prominent phrase.
2. **Hindi craft.**
   - Idiomatic Hindustani (the everyday Hindi-Urdu blend of film songs) at the register the brief asks for.
   - Correct grammar: gender agreement, including the singer's own gender in first-person verbs, and तू/तुम/आप used consistently.
   - Real rhyme: the qafiya before any repeated tail, not only है/था/ना endings.
   - Idioms used correctly, fresh imagery, and no stacking of clichés.
   - Hinglish and rap conventions when the brief calls for them.
3. **A usable lyric sheet.**
   - A Devanagari line (what AI singing tools should be given).
   - A consistent romanization for human singers, and an English gloss.
   - The syllable-to-note alignment.
4. **Review.** Point to each problem in a given lyric and propose a fix.
5. **Easy to install.**
   - As a Claude Code plugin from this repo.
   - As a plain skill folder.
   - As an upload to Claude.ai.

## Non-goals

- Composing melodies or chords (the composer does that) or changing music-decoder.
- Generating vocals or audio.
- Suno or Udio prompt engineering beyond a short note on giving them Hindi text.
- Languages other than Hindi/Hindustani and Hinglish: no Punjabi, Bhojpuri or Urdu script.
- Translating existing English songs.

## Anti-goals (a failure even if everything "works")

- Lines that read like translated English, or like textbook Sanskritized Hindi nobody sings.
- Lines whose syllable counts are right but that a singer stumbles on, such as consonant pile-ups on fast notes, or a held note on a syllable the singer cannot sustain cleanly.
- Wrong gender or honorifics.
- A cliché in every line.
- Copying lines from existing songs.
- Presenting an invented line as a quote from a real song, or reproducing more than a short attributed line of a copyrighted lyric.
- Claiming quality the skill cannot judge: the songwriter's ear is the final judge.

## Constraints

- **Skill format.** Follow the Agent Skills format.
  - A folder with `SKILL.md`, whose YAML frontmatter has `name` and `description`.
  - The description starts with "Use when", is at most 1024 characters, and gives triggers, not a workflow summary.
  - Supporting files sit one level down and are linked from `SKILL.md`.
- **Scripts.**
  - Python 3.9+ standard library only, so nothing needs installing.
  - Invoked as `python3 scripts/<name>.py`, never by bare path.
  - Must run on macOS, Linux and Windows, and in Claude.ai's code sandbox.
- **music-decoder take folders, as they are today.**
  - `composition.mid`: the melody track is named `melody`; 4/4; one tempo.
  - `composition.json`: `scale`, `progression`, `bars_per_chord`, `tempo_bpm`.
  - Pop-rap render JSON: `metadata.style == "pop-rap"`, `metadata.sections`, `metadata.tempo_bpm`.
  - The pop-rap section lengths come from music-decoder's documented rule. P is the whole number of melody passes closest to 16 bars, at least one: 16 bars for a 4- or 8-bar melody, 12 for a 12-bar one. The form is intro 8, hook P, verse P, hook P, outro 4.
- **Other MIDI.** Any Standard MIDI File, format 0 or 1, must work too.
- **Repo.** The repo is public at https://github.com/cartmancodes/hindi-lyrics-writer-skills, default branch `master`, MIT licence.
- **Quotes from songs.** At most two lines, always credited to the song, film or album, year and lyricist. Prefer original example lines.

## Approaches considered

1. **Its own public repo, with melody-reading scripts (chosen by the owner, 2026-12-17).**
   - A standalone skill whose small scripts read any MIDI melody, including music-decoder takes.
   - Works for anyone with a MIDI file; costs a second repo to maintain.
2. **Inside music-decoder, with a `lyrics-map` command in its CLI.**
   - The tightest fit, tested with music-decoder's suite.
   - Rejected: other people would need music-decoder installed to get melody fitting, and a lyrics skill is hard to find in a chords-and-tabs tool.
3. **A contribution to bitwize-music-studio/claude-ai-music-skills.**
   - The biggest existing audience.
   - Rejected: that repo is built around Suno album workflows and its own tools, knows nothing of our composer, and its maintainers decide what gets in.
   - A port could still be offered later.

## The design

### Repo layout

```
.claude-plugin/            plugin marketplace + plugin manifest (format per current Claude Code docs)
skills/hindi-lyrics-writer/
  SKILL.md                 when to use, the workflow, the core rules, the checklist
  craft-reference.md       song form, fitting words to notes, meter, rhyme, register, grammar, alankar
  imagery-and-cliches.md   mood (rasa) palette, image bank, cliché words and rhyme pairs, ways to be fresh
  idioms.md                idiom bank by emotion, with correct usage
  hinglish-and-rap.md      code-switching, rap verse craft, syllable budgets per bar, authenticity
  pronunciation.md         Devanagari and romanization conventions, schwa, nuqta, nasals, notes for AI singers
  examples.md              a worked end-to-end fit on a real composer hook, plus before/after fixes
  scripts/melody_map.py    melody → phrases and syllable slots
  scripts/fit_check.py     a written lyric vs the melody map
tests/                     unit tests for the scripts, with fixtures (including hook 0674's take)
docs/superpowers/          this design and the build plan
README.md, LICENSE
```

One skill, `hindi-lyrics-writer`, covers all four cases in v1. The repo name leaves room for more skills later.

### The workflow `SKILL.md` teaches

1. **Find the input.**
   - A take folder or MIDI file: run `melody_map.py`.
   - A pop-rap render: also note its form.
   - Lyrics to review: read them, and map their melody if there is one.
   - Only a concept: no map.
2. **Get the brief, asked once, in one message.**
   - Singer's gender, or a duet: first-person verbs show it (मैं चला / मैं चली).
   - Theme or story, and mood.
   - Register: everyday Hindustani, Urdu-leaning, शुद्ध Hindi, or how much Hinglish.
   - How the singer addresses the listener: तू, तुम or आप.
   - Style: film, indie, pop or pop-rap.
   - Any title or hook idea, and words to use or avoid.
   - If the person says "just write": use stated defaults (everyday Hindustani, तुम, gender-neutral first person where Hindi allows it) and flag every line where gender shows.
3. **Plan the song.**
   - Map phrases to lines, and repeated rhythms to parallel lines.
   - Choose the hook phrase and the rhyme positions.
   - For pop-rap: mukhda for the hook, a 16-bar verse plan, an outro taken from the mukhda.
4. **Draft line by line.**
   - Write each line with its syllables split (ते-री गलि-यों → ते-री ग-लि-यों).
5. **Check.**
   - Run `fit_check.py` until the syllable counts pass.
   - Read its notes on held notes, line openings and endings, and strong beats by ear. Change a line only where singing it shows a real problem.
   - Then run the craft checklist: grammar and gender, register, idioms, clichés, rhyme quality, imagery, and whether the verse echoes the hook.
6. **Refine.**
   - Up to three passes: tighten, strengthen, ear.
   - Each pass re-runs the checks, and a log shows what changed.
7. **Hand over the lyric sheet** (format below).

Review mode runs steps 1 and 5 on the given lyric and reports each problem with a fix.

### `melody_map.py`

**Input**
- A music-decoder take folder (the folder holding `composition.mid`) or any `.mid` file.
- Optional flags:
  - `--production <render.json>` to add the pop-rap form;
  - `--track <name|index>` if the melody track guess is wrong;
  - `--phrase-bars N` to force the phrase length;
  - `--json` for machine-readable output.

**Choosing the melody track**
- The track named `melody` (any case).
- Otherwise the mostly-monophonic track with the highest average pitch.
- The output says which track it chose and why.

**Text output**
- Song facts: key, tempo, time signature, bars, and chords per bar when `composition.json` is present.
- Then each phrase, for example:

```
P1 [A]  bars 1-2   7 syllables   ○ ○ ○ ○ ○ ○ ━━━━
P2 [B]  bars 3-4   5 syllables   ━━ ● ● ○ ━━━━
P3 [A]  bars 5-6   7 syllables   ○ ○ ○ ○ ○ ○ ━━━━
P4 [C]  bars 7-8   ...
```

- Each note shows its bar and beat, its length in beats, a length class (short, medium, long, held) and whether it falls on a strong beat.
- Phrases with the same rhythm share a letter: their lines must match.
- With a pop-rap render, the output adds the form: which section gets what, its bars, and a rap syllable budget for the verse at that tempo.

**Phrase rules**
- A phrase must match what a listener hears as one line. Break at rests of a beat or more and after held notes.
- Merge any phrase of fewer than 3 notes into its neighbour.
- Phrases do not follow chord spans. Checked on five composer hooks while planning: hook 0674 phrases as 7, 5, 7 and 7 notes, rhythms A B A C, and its last phrase starts on a two-note pickup.
- `--phrase-bars` overrides the guess.

### `fit_check.py`

**Input**
- The map (JSON) and a lyric file: one line per phrase, optionally prefixed `P1:`, with section headers such as `[Mukhda]` allowed.
- Syllables are split with `-` inside words and spaces between words, in Devanagari or Roman.
- `_` carries the previous syllable onto the next note (a melisma).

**Checks**

Only check 1 can fail a lyric. The others are notes to read by ear.
1. Syllables (with `_`) equal notes, for every line.
2. **Held notes.**
   - The note says "holds well" when the held syllable ends in a long vowel, a nasal vowel, or म/न (other sonorants such as ल/र count too).
   - It says "sing it to check" when the held syllable is a short open vowel (अ, इ, उ), or ends in a stop or a consonant cluster (रात, दर्द).
   - Real songs hold रात and बात all the time, so this is never a failure.
3. **Lines that share a rhythm letter.**
   - Compare only their opening and closing syllables (long or short). The middle may vary.
   - The research (film_song_craft.md §3 and poetic_forms_and_prosody.md §6) recommends this, citing a preliminary UCLA study of 16 film songs.
4. **Strong beats.**
   - Report the share of heavy syllables on strong beats against light ones.
   - Real songs lean that way (about 56% vs 41% in the same study), but it is a tendency, not a rule.
5. **Rhyme review by eye.**
   - List the line-ending syllables by rhythm letter.
   - The script never judges rhyme quality.

**Output**
- ✓ or ✗ per line, with counts, then the notes.
- An alignment view of each syllable under its note's length.
- The exit code is nonzero only on a count mismatch.

**Syllable weight**
- Devanagari: ा ी ू े ै ो ौ, and the independent vowels आ ई ऊ ए ऐ ओ औ, are long; the inherent अ, ि and ु are short; ं and ँ mark nasals; a following consonant in the same syllable closes it.
- Roman: aa, ee, ii, oo, uu, e, ai, o, au are long; a, i, u are short.

### Craft content

The reference files are written from the research done for this skill: six research notes and a synthesized report, kept with music-decoder's local research folder. The topics are:
- idioms and colloquial speech;
- poetic forms and prosody (matra, chhand, behr, radif and qafiya, alankar);
- film-song craft (mukhda and antara, writing to a tune, singability, register, grammar, lyricists' principles);
- themes, imagery and clichés;
- Hinglish and desi hip-hop;
- pronunciation and how AI models fail at Hindi lyrics.

Each file cites its sources. Where a rule rests on one practitioner's report rather than a study, the file says so.

### The lyric sheet

```
Song: <title> · C major · 102 bpm · melody: hook 0674, 8 bars
Singer: female · addresses: तुम · register: everyday Hindustani

[Mukhda] bars 1-8
P1  <Devanagari line>
    <romanized line, the same syllable split as the fit>
    <English gloss>
...
Rhyme: P1/P3 ... · Hook phrase: P3
Pronunciation notes: <only words a singer or AI singer could get wrong>
For AI singers: give the Devanagari lines; <any per-word respellings>
```

### Testing

- **Scripts.**
  - Unit tests on synthetic MIDI written by the tests.
  - Hook 0674's real take: expect 26 notes, 4 phrases, and the shared rhythm of phrases 1 and 3.
  - The fit checker on known-good and known-bad lyric files.
  - A GitHub Actions workflow runs them.
- **The skill.** Per superpowers:writing-skills, scenarios run first without the skill to record what goes wrong, then with it. Subagents run on Opus 5.5, per the owner.
  - Fit lyrics to hook 0674.
  - A 16-bar rap verse for the hook 0674 pop-rap render at 102 bpm.
  - Review a seeded bad lyric: a gender error, a verb-tail rhyme, a cliché, a line one syllable too long, and translated-English phrasing.
  - A concept-only mukhda and antara.
  - A "just give me something quick" request.
  - With the skill, `fit_check.py` must pass and the seeded faults must all be found.
- **Human check.** A model judging Hindi quality is weak evidence. The owner reads, and ideally sings, two or three results, and that verdict decides the first release.

### Publishing

- **Now.** A README with the status and the plan, and the GitHub description.
- **At release.**
  - A full README: what it does, the three ways to install (with commands checked against current Claude Code docs), a quick start for music-decoder takes, any MIDI and no melody, a sample sheet, how it works, sources, contributing, licence.
  - GitHub topics.
  - A `v0.1.0` tag, once the owner is happy.

## Calls made in this design (the owner may overrule any)

- One skill with four uses, not separate writer, reviewer and pronunciation skills.
- The name `hindi-lyrics-writer`.
- The repo doubles as a Claude Code plugin marketplace, and the skill folder also works copied by hand.
- Standard-library Python only.
- Devanagari first, then romanization and gloss.
- Ask the singer's gender; write gender-neutral lines when it is not given.
- The full research report is not published, because it was written by research agents and any error would go out under the owner's name. The skill's files carry their own sources.
- This design lives in the new repo under `docs/superpowers/`.
- CI for the script tests.
- Release only after the owner's read-through.
- `fit_check.py` fails a lyric only on syllable counts.
  - Held-note syllables are sorted into "holds well" and "sing it to check", and never fail.
  - Same-rhythm lines must match only at their openings and endings.
  - Both follow the research rather than a stricter long-on-long rule that real songs don't keep.

## Left to the builder

- Exact thresholds and heuristics: length classes, phrase breaks, rhythm matching.
- The MIDI parser's internals.
- The wording of every rule and the choice of examples, drawn from the research.
- The romanization scheme's details, within the research's recommendation of a consistent singer's romanization of the spoken form.
- The plugin manifest format, per current Claude Code docs.
