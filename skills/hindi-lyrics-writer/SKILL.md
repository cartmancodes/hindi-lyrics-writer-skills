---
name: hindi-lyrics-writer
description: Use when writing, fitting or reviewing Hindi or Hinglish song lyrics - lyrics for a melody or MIDI file (including music-decoder compose takes and pop-rap renders), a mukhda and antaras from an idea, desi hip-hop or pop-rap verses, or checking a Hindi lyric's syllable fit, rhyme, grammar, register and singability.
---

# Hindi lyrics writer

## Overview

Fit the tune first: one spoken syllable per note, lines that end where phrases end, and content words a singer can hold on the held notes and the peak, all checked by script rather than by eye. Then write the way a Hindi lyricist would: compose in everyday Hindustani (never translate English), rhyme on the root before any repeated tail, keep gender and तू/तुम/आप right, and show a situation instead of naming an emotion or reaching for a cliché.

The songwriter's ear is the final judge. Say what you checked and how; never claim a line "sings well" or "rhymes" without the evidence.

## The four uses

| Use | Input it needs | What you hand back |
|---|---|---|
| **Fit lyrics to a melody** | A music-decoder take folder (holding `composition.mid`), its parent folder, or any `.mid` file; plus the brief | A mukhda (and antaras if the melody has them) that passes `fit_check.py`, on the lyric sheet |
| **Pop-rap song** | The pop-rap render JSON (`metadata.style == "pop-rap"`), ideally with its take folder; plus the brief. With the render alone, see [A render without its take](#a-render-without-its-take) | The mukhda for the hook sections and the outro from the mukhda's first half. A rap verse sized to the verse's bars and tempo only when the user's message asks for a verse, a rap or a whole song ([step 3](#workflow)) |
| **Concept, no melody** | An idea, a mood, a situation; plus the brief | A mukhda and two antaras in a steady meter a composer can set, with the matra count of every line |
| **Review** | A Hindi or Hinglish lyric; its melody if there is one | Every problem, named by type, with the line, the reason and a fix: a replacement line that still fits, not advice |

## Running the scripts

Paths are relative to this skill's base directory, written here as `<skill-dir>`. Always run the scripts through the interpreter, never by bare path. They need Python 3.9+ and nothing else.

```bash
python3 <skill-dir>/scripts/melody_map.py SOURCE [--production RENDER.json]
python3 <skill-dir>/scripts/fit_check.py SOURCE lyric.txt
```

Give both scripts the same SOURCE; `fit_check.py` builds the map itself, so no file is redirected and nothing depends on the shell's encoding. That map uses the default track and phrasing only: if you ran `melody_map.py` with `--track` or `--phrase-bars`, save that map with `--json > map.json` (below) and pass `map.json` to `fit_check.py` instead of SOURCE.

**`melody_map.py SOURCE`** reads a take folder, its parent (when it holds one take) or a `.mid` file.
- Without `--json` it prints the map for reading: key, tempo, bars, chords per bar when `composition.json` is present, then each phrase with its syllable count, a rhythm letter, and per note its bar and beat, length in beats, length class (`short`, `medium`, `long`, `held`), `strong` beat and pitch. Phrases that share a letter share a rhythm.
- `--production RENDER.json` adds the pop-rap form: each section's bars, what it carries, and a rap syllable budget per bar for the verse (relaxed 8, typical 12, dense 16).
- `--track NAME|INDEX` picks the melody track if the guess is wrong (the output says which track it chose and why). `--phrase-bars N` cuts phrases every N bars instead of at rests and held notes.
- **A phrase longer than 4 bars** gets a warning: the tune has no rest or held note between its lines, so they ran together. Rerun with `--phrase-bars 2` (or 4, if a sung line is that long), check that each phrase now ends where a singer would breathe, and pass the same `--phrase-bars` to every later run of `melody_map.py`. `fit_check.py` takes no such flag, so save that map with `--json` (below) and check against it.
- `--json` prints the map as JSON. To keep it as a file, `melody_map.py SOURCE --json > map.json`; `fit_check.py` accepts `map.json` in place of SOURCE, in UTF-8 or in the UTF-16 that Windows PowerShell 5.1's `>` writes.

**`fit_check.py SOURCE|MAP.json LYRIC.txt`** checks a lyric file against the map.

The lyric file holds one line per phrase:

```
[Mukhda]
P1: छत पे बाँ-धे तार
P2: बँध ग-या सा-मान
# comments and blank lines are skipped
```

- `P1:` labels are optional, but labelled or not, every phrase gets exactly one line. `[Mukhda]`-style headers and `#` comments are skipped.
- Split syllables with `-` inside a word and spaces between words. Split the **spoken** form, after schwa deletion: सम-झा (sam-jhaa), not स-म-झा; धड़-कन (dhad-kan), not ध-ड़-क-न.
- `_` is one more note carrying the previous syllable (a melisma): `शाम_` fills two notes.

Exit codes: **0** every phrase has one line and every line fits it; **1** the lyric does not fit: a syllable count is wrong, the number of lines differs from the number of phrases, a label names no phrase, some lines are labelled and some are not, or, with labels, a phrase has no line or two lines share a label; **2** an input error (a bad path, a file that is not UTF-8 or UTF-16 text).

Only the count can fail a lyric. The rest of the output is advisory, to read by ear:
- **Held notes**, sorted into "holds well" and "sing it to check";
- **Same-rhythm lines**, compared at their openings and endings;
- **Strong beats**, the share of heavy and light syllables on them;
- **Line endings by rhythm letter**, for you to judge the rhyme (the script never judges it).

Write the lyric file in Devanagari and trust that reading. A Roman file can weigh short nasal vowels and यह, वह, कह differently ([pronunciation.md](pronunciation.md#the-romanization-house-style)).

**Quote the output; don't eyeball.** Every claim about the melody or the fit (note counts, which note is held, where a phrase starts, whether a syllable holds) comes from `melody_map.py` or `fit_check.py` output, quoted. If you have not run the script, say so.

## Workflow

1. **Find the input.**
   - A take folder or MIDI file: run `melody_map.py`. If it warns that a phrase spans more than 4 bars, rerun with `--phrase-bars` ([Running the scripts](#running-the-scripts)).
   - A pop-rap render JSON: `melody_map.py` cannot read the JSON itself (it exits 2). Find the take's `composition.mid`: with music-decoder it sits under `takes/<hook>/`. Run `melody_map.py TAKE --production RENDER.json` and note the form. No take: see [A render without its take](#a-render-without-its-take).
   - Lyrics to review: read them, and map their melody if there is one.
   - Only a concept: no map.
2. **Get the brief, asked once, in one message.**
   - Singer's gender, or a duet: first-person verbs show it (मैं चला / मैं चली).
   - Theme or story, and mood.
   - Register: everyday Hindustani, Urdu-leaning, शुद्ध Hindi, or how much Hinglish.
   - How the singer addresses the listener: तू, तुम or आप.
   - Style: film, indie, pop or pop-rap.
   - Any title or hook idea, and words to use or avoid.
   - If the person says "just write": use stated defaults (everyday Hindustani, तुम, gender-neutral first person where Hindi allows it) and flag every line where gender shows. Put every default and assumption at the top of the answer: theme, mood, address, gender, style.
   - **Ask or proceed.** Ask only for what the request leaves open. If no answer can come (no reply is possible, or the person asked for a draft now), don't stop at questions: proceed with the defaults, write the song, and list the assumptions at the top.
3. **Plan the song.**
   - Map phrases to lines, and repeated rhythms to parallel lines.
   - Choose the hook phrase and the rhyme positions. With a melody, the hook or title goes on the most prominent phrase: the highest held note, or the phrase that returns.
   - With no melody, the title's own words appear in the text of the mukhda's first line. A sentence that starts in line 1 and reaches the title in line 2 does not count.
   - Fix the situation before any word: the rasa, the trigger (a place, an hour, an object), the sign (what the body does) ([imagery-and-cliches.md](imagery-and-cliches.md#picking-the-songs-situation)).
   - Every everyday, modern prop in a line this skill marks "(example)", in any of its files, is taken, and so is the named list: umbrella, tea, phone, charger, metro or local train, ration shop, power cut, tiffin. Never make one the song's title or central image. "It's on the under-used list" is not a reason to use a taken prop ([Taken images](imagery-and-cliches.md#taken-images)).
   - A word the request names, or the plain Hindi for what it names, is never taken (बारिश · baa-rish · rain, for a monsoon song). Traditional images from the image bank are not taken either; rule 9 governs them.
   - For pop-rap: the mukhda for the hook and an outro taken from the mukhda. Write the 16-bar rap verse only when the user's message asks for a verse, a rap or a whole song. A pop-rap render in the folder tells you the form and where the hook sits; it is not a request for a verse. When you don't write one, one line on the sheet may offer it.
4. **Draft line by line.**
   - Write each line with its syllables split (ते-री गलि-यों → ते-री ग-लि-यों).
   - Put content words on the held notes and the peak; let particles and postpositions take the quick notes.
   - **A mukhda is** at least one full sentence with a finite verb (बँध गया सामान · ba~dh ga-yaa saa-maan · "the bags are packed"), at most two verbless lines, and words that read clearly heard alone, without the verse, the antara or your notes. The hook and the outro sing it alone, so its first reading is the one you mean.
5. **Check.**
   - Run `fit_check.py` until the syllable counts pass.
   - Read its notes on held notes, line openings and endings, and strong beats by ear. Change a line only where singing it shows a real problem.
   - Then run [the craft checklist](#the-craft-checklist): grammar and gender, register, idioms, clichés, rhyme quality, imagery, and whether the verse echoes the hook.
6. **Refine.**
   - Up to three passes: tighten, strengthen, ear ([Refinement passes](#refinement-passes)).
   - Each pass re-runs the checks, and a log shows what changed.
7. **Hand over the lyric sheet** ([format below](#the-lyric-sheet)).

**Review mode** runs steps 1 and 5 on the given lyric and reports each problem as a row: line · fault type · reason · fix. The fix is a replacement line in Devanagari with its syllable count (its matra count with no melody), never advice such as "rhyme two nouns". Name the fault by its type (suffix rhyme, cliché pair, calque, gender, count, function word on the peak) and do not soften it to "optional" or "also fits". A fault that sits well on the melody is still a fault. Then offer the revised lyric, re-checked with `fit_check.py`; it keeps every line that had no fault.

**Rap verse.** The verse has no melody, so `fit_check.py` cannot check it. Write one line per bar, count spoken syllables per bar against the budget `--production` printed (or the one you computed, below), and show the count beside each bar. Mark where the beat's 1 and 3 fall when the flow is unusual. See [hinglish-and-rap.md](hinglish-and-rap.md#rap-verse-craft).

### A render without its take

The render JSON holds `metadata.sections`, `tempo_bpm` and `duration_s`, but no bar counts and no melody. Work the form out yourself:
- Bars in the song = `(duration_s − 3) × tempo_bpm / 240` (4/4). The render ends with about 3 s of tail; subtract it before counting, or a fast song rounds to the wrong P.
- music-decoder's pop-rap form is Intro, Hook P, Verse P, Hook P, Outro 4, where P is the whole number of melody passes closest to 16 bars: 16 for a 4- or 8-bar melody, 12 for a 12-bar one. The intro is 8 bars on the trap beat and 4 on the boom-bap beat.
- If `metadata.beat` is `boom-bap`, the intro is 4 and P = (bars − 8) / 3. Otherwise (`trap`, or an older render with no `beat`), work out both P = (bars − 12) / 3 and P = (bars − 8) / 3, and take the one that lands within about 0.1 of a whole number; its intro is 8 or 4.
- For example, 144.3 s at 102 bpm is (144.3 − 3) × 102 / 240 = 60.05 bars: (60.05 − 12) / 3 = 16.02, so Intro 8 and P = 16 ((60.05 − 8) / 3 = 17.35 is not whole). And 155.85 s at 88 bpm is 56.04 bars: (56.04 − 8) / 3 = 16.01, so Intro 4 and P = 16, where the Intro 8 reading gives 14.68.
- The verse budget is P bars at 8 (relaxed), 12 (typical) or 16 (dense) syllables a bar.
- With no melody, the hook is written in a steady meter, as in concept mode, and can't be fitted until the take turns up.

Say on the sheet which path you used: "form from melody_map --production" or "form computed from the render's duration".

**Concept mode.** Put the title's own words in the text of the mukhda's first line (step 3). Write in a regular meter, show the matra count of each line, and give antara 2 the same line count, syllable counts and rhyme scheme as antara 1, since they share a tune ([craft-reference.md](craft-reference.md#meter-for-concept-only-songs)).

## The lyric sheet

```
Song: <title> · C major · 102 bpm · melody: hook 0674, 8 bars
Singer: female · addresses: तुम · register: everyday Hindustani

[Mukhda] bars 1-8
P1  <Devanagari line>
    <romanized line, the same syllable split as the fit>
    <gloss: what the Hindi says, nothing added>
    <note: only if needed, the subject, owner or sense the line leaves unsaid>
...
Rhyme: P1/P3 ... · Hook phrase: P3
Pronunciation notes: <only words a singer or AI singer could get wrong>
For AI singers: give the Devanagari lines; <any per-word respellings>
```

- The header values above are a sample, not defaults. Fill every field from the map and the brief; with no melody, write "no melody" and the meter instead.
- Every sung line has all three layers: Devanagari master, the house-style romanization ([pronunciation.md](pronunciation.md#the-romanization-house-style)), and the gloss. Never hand over Roman only.
- The gloss says what the Hindi says: no subject, possessor, quantity or intensity the line doesn't have. When the line needs one of those to be understood, write it on the note line, not in the gloss ([pronunciation.md](pronunciation.md#the-lyric-sheets-layers)).
- After the sheet, paste the final `fit_check.py` run (or, for a rap verse, the per-bar counts; for concept mode, the matra counts).
- State the singer's gender even when no line shows it ("Singer: male; no line marks gender"). When the brief gave none, say so: "Singer: not given; lines kept gender-neutral".

## Core rules

| # | Rule | Reference |
|---|---|---|
| 1 | One spoken syllable per note, counted after schwa deletion; `_` for a melisma, never a filler word | [craft-reference.md: The procedure](craft-reference.md#the-procedure), [pronunciation.md: Schwa deletion](pronunciation.md#schwa-deletion) |
| 2 | A held note holds well if its syllable ends in a long vowel or nasal with no coda, or its coda is all sonorants (म न ण ल र य व ङ ञ); otherwise sing it to check | [craft-reference.md: The procedure](craft-reference.md#the-procedure) |
| 3 | The peak and the long holds carry content words. A function word there (है, हूँ, था, का, से, ना) is a word-choice fault even though it holds | [craft-reference.md: The procedure](craft-reference.md#the-procedure) |
| 4 | Lines on the same rhythm letter match at their openings and endings | [craft-reference.md: The procedure](craft-reference.md#the-procedure) |
| 5 | Off by a syllable: change the words, never stretch or squeeze a vowel; if no honest wording fits, tell the user | [craft-reference.md: Absorbing mismatches](craft-reference.md#absorbing-mismatches) |
| 6 | Rhyme the qafiya, the word before any repeated tail. Suffix-only, same-word and function-word endings are not rhymes | [craft-reference.md: Rhyme](craft-reference.md#rhyme) |
| 7 | No cliché carries a line: saturated words, stock phrases, guessable rhyme chains, Sufi words as seasoning | [imagery-and-cliches.md: Clichés](imagery-and-cliches.md#clichés) |
| 8 | Show a trigger or a sign, not the emotion's name; a camera could film the line | [imagery-and-cliches.md: Freshness tests](imagery-and-cliches.md#freshness-tests) |
| 9 | At most one traditional image as an anchor, turned by one of the seven moves | [imagery-and-cliches.md: Seven ways](imagery-and-cliches.md#seven-ways-to-update-an-old-image) |
| 10 | Compose in everyday Hindustani at one register; never translate an English draft | [craft-reference.md: Register](craft-reference.md#register) |
| 11 | Every first-person verb agrees with the singer's gender; ने-perfectives agree with the object | [craft-reference.md: Grammar](craft-reference.md#grammar) |
| 12 | One address level per section; every imperative and possessive matches तू, तुम or आप. One exception: in a street register, तुम may take तेरा/तेरी (te-raa/te-ree, "your") as its possessive; never in a formal one, and never for an imperative | [craft-reference.md: Grammar](craft-reference.md#grammar) |
| 13 | Idioms word-perfect: frozen nouns, inflecting verb, no blends, no English idiom carried across | [idioms.md: Rules](idioms.md#rules) |
| 14 | English only in the slots where the persona would say it; Hindi grammar stays the frame | [hinglish-and-rap.md: Code-switching](hinglish-and-rap.md#code-switching) |
| 15 | Rap: one line per bar, counted against the budget, rhymes on content words, a place and a narrator | [hinglish-and-rap.md: Rap verse craft](hinglish-and-rap.md#rap-verse-craft) |
| 16 | A pop-rap hook is the title, 2 to 4 words, ending on a syllable a crowd can hold | [hinglish-and-rap.md: Hooks](hinglish-and-rap.md#hooks) |
| 17 | Mukhda then antaras; antaras share a tune, so they share line count, syllables and rhyme scheme | [craft-reference.md: Song form](craft-reference.md#song-form) |
| 18 | Devanagari is the master; one spelling per word, nuqta kept; romanization in the house style | [pronunciation.md: The lyric sheet's layers](pronunciation.md#the-lyric-sheets-layers) |
| 19 | AI singers get the Devanagari only; respell just a word that fails | [pronunciation.md: AI singers](pronunciation.md#ai-singers) |
| 20 | No copied lines. Quote at most two lines of a real song, credited (song, film or album, year, lyricist). Mark an original line "(example)" only when you quote it to explain a point; never tag the delivered lyric | [imagery-and-cliches.md: Seven ways](imagery-and-cliches.md#seven-ways-to-update-an-old-image) (move 6) |

## The craft checklist

Run this in step 5, on every line, after `fit_check.py` exits 0. Write down what fails; don't just tick.

1. **Fit, quoted.** Paste the `fit_check.py` result. Any "sing it to check" hold: sing it, then keep it or change it, and say which.
2. **Peak and holds.** List the word on the highest held note and on every hold. Is each a content word? With a melody: is the hook or title on the most prominent phrase? With no melody: are the title's own words in the text of mukhda line 1?
3. **Gender.** Every first-person verb and self-description matches the singer (or the line is neutral and flagged). Every noun's adjective, possessive and participle agrees with it; after ने, the verb follows the object.
4. **Address.** One of तू/तुम/आप per section; every imperative and possessive checked against it (in a street register only, तुम with तेरा passes, rule 12). A group takes तुम forms.
5. **Other grammar.** Future is not subjunctive; न after an imperative urges, so forbid with मत; no copula tense clash (कल … है).
6. **Register.** One dominant register; any word that jumps register has a reason. No textbook शुद्ध Hindi in a pop song. Nothing reads as translated English.
7. **Idioms.** Each one word-perfect, the verb agreeing, no blend, no calque, and the meaning right in Hindi (not the English sense).
8. **Clichés.** Check every content word against the saturated list, the stock phrases and the rhyme chains in [imagery-and-cliches.md](imagery-and-cliches.md#clichés). One familiar word in the hook is allowed; a cliché pair at the rhyme is not.
9. **Rhyme.** For each rhyme pair, strip the repeated tail (the radif), then any grammatical ending, then any derivational ending (गर्मी/सर्दी · gar-mee/sar-dee · heat/cold: strip -ी and garm/sard is left). If nothing left rhymes, it is not a rhyme. This test binds the mukhda, the antaras and a sung hook. At the rhyme positions you planned there, rewrite until it rhymes, or drop that position from the rhyme plan and say plainly that those lines are unrhymed. "Near rhyme, flagged" is not a third choice. "The contrast is the point" and "it's a familiar pair" do not make it a rhyme, and telling the user which pair to change is not a rewrite. Every antara rhymes at the same positions, by the same test. **In a rap verse**, a line-end rhyme also counts by vowel match. Strip the radif and any auxiliary (है, था). Strip a verb's inflectional ending too (-ता, -ती, -ते, -ना, -कर, -एगा and the like); the stems that remain must rhyme. बढ़ता/चढ़ता · badh-taa/chadh-taa · grows/climbs counts (badh/chadh); बढ़ता/चलता · badh-taa/chal-taa · grows/walks does not (badh/chal), so the -ता है ban holds in rap too. A noun or adjective keeps its final vowel, and the vowels of its last two or more syllables must match, with nasality ignored: गद्दा/अड्डा · gad-daa/ad-daa · mattress/hangout counts (a-aa), and so does पूँजी/सूजी · poon-jee/soo-jee · capital/semolina (oo-ee). A verb against a noun or adjective: compare the verb's stem with the noun's root, the noun without its final vowel. भागा/आग · bhaa-gaa/aag · ran/fire compares भाग/आग (bhaag/aag) and counts.
10. **Imagery.** Run the freshness tests: named emotion, camera, guessable rhyme, swap, stock image, voice.
11. **Echo and shape.** Does the verse or antara develop the hook's idea, and does the antara's last line lead back to the mukhda? Does the mukhda have the shape in step 4: a full sentence with a finite verb, at most two verbless lines, clear heard alone?
12. **Hinglish** (if any). Each English word sits in a natural slot; no filler *baby*/*love*; no English cluster on a stressed note.
13. **Claims and glosses.** Reread every sentence you wrote *about* the lyric (counts, rhymes, "open vowel", "fits"), and every gloss. Each claim must match the script output or the text; each gloss says only what its Hindi line says, with no added subject, intensity or meaning (that goes on the note line). Cut or fix any that don't.

## Refinement passes

Up to three passes, in this order. Each pass re-runs `fit_check.py` and the checklist, and stops early if nothing needs changing.

1. **Tighten.** Cut filler and padding words added for the count (a stray बस, तू, ही, भी on a pickup). Move function words off strong beats and holds. Drop a copula only while the mukhda keeps the shape in step 4: at least one full sentence with a finite verb, at most two verbless lines.
2. **Strengthen.** Replace named emotions with a trigger or sign; replace a cliché or a guessable rhyme with a concrete noun; turn a suffix rhyme into a root rhyme; make sure the hook word sits on the peak.
3. **Ear.** Sing each line at tempo. Listen for words that fuse into other words across a boundary, consonant pile-ups on quick notes, a "sing it to check" hold, and words an AI singer is likely to mangle (nuqta, retroflex, a stressed का/की).

Keep a change log after the sheet:

```
Pass      Line  Before                 After                  Why
strengthen P2   सब बँध गया है          बँध गया सामान          peak was on है; now a content noun
```

## Common mistakes

These are what Claude wrote before this skill existed. Each fix is the rule that prevents it.

| Mistake | Fix |
|---|---|
| Calling endings a rhyme when they are not: two particles (हो/हूँ), a shared final vowel on a particle (…हा/ना), the same word twice, or a verb tail (-ता है / -ता है, -ती नहीं / -ती नहीं) | Strip the radif and the grammatical ending; rhyme what is left, on content words. At a planned rhyme position, rewrite, or drop that position from the rhyme plan and say so plainly. Checklist item 9 |
| Keeping or praising a cliché in a review because it rhymes or sits well on matched holds | A cliché pair is a fault wherever it lands. Name it and replace it with concrete nouns. Rules 7, 8 |
| Stock lines throughout: रात/बात, हाथ/साथ, कहीं/नहीं, तन्हा, a talking चाँद, "लौट आओ", the monsoon kit, a city's prop list in order | Check the cliché lists word by word; one familiar anchor at most; one observed detail instead of a catalogue. Rules 7, 9 |
| The melodic peak or a long hold spent on है, हूँ, हो or ना, then defended ("the verb shows who sings") | Content word on the peak and the holds. "Holds well" says it can be sung, not that it is worth singing. Rule 3 |
| Describing the melody wrongly: a wrong note count, a pickup "half a beat" early, a long note called held, a stress on the wrong beat | Quote `melody_map.py`; never describe the melody from memory. [Running the scripts](#running-the-scripts) |
| Calling a held syllable an "open vowel" when it ends in a stop (हाथ, साथ) | Quote `fit_check.py`'s held-note list. Rule 2 |
| Claims about your own lines that the text contradicts ("about the same length", "couldn't check the bars") | Count, or run the script, before you claim. `--production` gives the pop-rap form and bars; with a render alone, compute them from `duration_s` ([A render without its take](#a-render-without-its-take)). Checklist item 13 |
| A Roman-only sheet, or Devanagari with no romanization | Three layers for every line. Rule 18 |
| A fixed idiom broken for a rhyme (an English noun swapped into सिर पर छत), or a calque (a Hindi verb used in the English idiom's sense) | Idioms word-perfect; check the Hindi meaning, not the English. Rule 13 |
| A male singer assumed without saying so, or the gender never stated | Ask in the brief; if not given, write gender-neutral lines, flag the ones that show gender, and state it on the sheet. Rule 11 |
| Unstated assumptions: a "half-time" beat, a theme, the address level | Put every assumption at the top of the answer. Workflow step 2 |
| तू imperative to a group, subjunctive for future, post-verbal न that flips "don't" into "go on" | Checklist items 4 and 5 |
| Concept-only lyrics with uneven lines and no meter | Count matras per line; antaras match line by line. Rule 17 |
| A rap verse with no per-bar counts or flow marks | One line per bar, count beside it. Rule 15 |

## Supporting files

- [craft-reference.md](craft-reference.md): song form, writing to a tune, meter for concept-only songs, rhyme, register, grammar, alankar.
- [imagery-and-cliches.md](imagery-and-cliches.md): picking the situation, the image bank, clichés and rhyme chains, freshness tests.
- [idioms.md](idioms.md): idiom rules, seventeen techniques, an idiom bank by emotion.
- [hinglish-and-rap.md](hinglish-and-rap.md): code-switching, hooks, rap verse craft, authenticity, slang.
- [pronunciation.md](pronunciation.md): the sheet's layers, the romanization house style, minimal pairs, schwa deletion, AI singers.
- [examples.md](examples.md): a worked fit on a composer hook, and before/after fixes.
- `scripts/melody_map.py`, `scripts/fit_check.py`: run as shown in [Running the scripts](#running-the-scripts).
