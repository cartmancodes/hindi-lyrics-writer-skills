# Hindi lyrics writer skills

A Claude skill that writes Hindi song lyrics to fit a melody.

**Status:** v0.1.0, awaiting its first tagged release.

Give it a melody (a MIDI file, or a take from the [music-decoder](https://github.com/cartmancodes/music-decoder) composer) and a brief. It writes Hindi lyrics that fit the tune note by note:
- one syllable per note;
- vowels a singer can hold on the long notes;
- lines that break where the music breaks;
- real rhyme;
- idiomatic Hindustani, not translated English.

## What it does

The skill has four uses:

| Use | You give it | You get back |
|---|---|---|
| **Fit lyrics to a melody** | A music-decoder take folder or any `.mid` file, plus a brief | A mukhda (and antaras if the melody has them) that passes the fit checker |
| **Pop-rap song** | A music-decoder pop-rap render, ideally with its take | The mukhda for the hooks and the outro; a rap verse sized to the bars and tempo when you ask for one |
| **Concept, no melody** | An idea, a mood or a situation | A mukhda and two antaras in a steady meter, with the matra count of every line |
| **Review** | A Hindi or Hinglish lyric, and its melody if there is one | Every problem named by type, with the line, the reason and a replacement line that still fits |

It asks for the brief once: the singer's gender, the theme and mood, the register, and which "you" the singer uses: तू (too, intimate), तुम (tum, familiar) or आप (aap, formal). If you say "just write", it uses stated defaults and lists them at the top.

Every lyric comes back as a lyric sheet: a Devanagari line (which AI singers handle best), a consistent romanization for singers, and an English gloss. This excerpt is from the worked example in [examples.md](skills/hindi-lyrics-writer/examples.md), fitted to an 8-bar music-decoder hook:

```
Song: बँध गया सामान · C# minor · 102 bpm · melody: hook 0937, 8 bars
Singer: male (no line marks gender) · addresses: तू (no line names her yet) · register: everyday Hindustani

[Mukhda] bars 1-8
P1  छत पे बाँधे तार
    chhat pe baan-dhe taar
    "strung wires on the roof"
P2  बँध गया सामान
    ba~dh ga-yaa saa-maan
    "the bags are packed"
    note: her bags; the line doesn't say whose
P3  सीढ़ी ली उधार
    see-dhee lee u-dhaar
    "borrowed a ladder"
P4  कल सूना मकान
    kal soo-naa ma-kaan
    "tomorrow, a hollow house"
Rhyme: P1/P3 तार/उधार (-aar) · P2/P4 सामान/मकान (-aan) · Hook phrase: P2
```

The full sheet goes on with pronunciation notes, notes for AI singers and the song form, and the checker's output follows it.

## Install

### Claude Code plugin

In a Claude Code session:

```
/plugin marketplace add cartmancodes/hindi-lyrics-writer-skills
/plugin install hindi-lyrics-writer@hindi-lyrics-writer-skills
```

Or from your shell:

```bash
claude plugin marketplace add cartmancodes/hindi-lyrics-writer-skills
claude plugin install hindi-lyrics-writer@hindi-lyrics-writer-skills
```

Start a new session, or run `/reload-plugins`, to load it. To remove it:

```bash
claude plugin uninstall hindi-lyrics-writer@hindi-lyrics-writer-skills
claude plugin marketplace remove hindi-lyrics-writer-skills
```

### Manual copy

Copy the skill folder into your personal skills folder. The `mkdir -p` matters: if `~/.claude/skills` doesn't exist yet, `cp -r` would put the skill's files straight into it instead of into a `hindi-lyrics-writer` folder.

```bash
git clone https://github.com/cartmancodes/hindi-lyrics-writer-skills.git
mkdir -p ~/.claude/skills
cp -r hindi-lyrics-writer-skills/skills/hindi-lyrics-writer ~/.claude/skills/
```

To use it in one project only, copy it into that project's `.claude/skills/` instead, from the project's root folder:

```bash
mkdir -p .claude/skills
cp -r path/to/hindi-lyrics-writer-skills/skills/hindi-lyrics-writer .claude/skills/
```

On Windows, in PowerShell:

```powershell
git clone https://github.com/cartmancodes/hindi-lyrics-writer-skills.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse hindi-lyrics-writer-skills\skills\hindi-lyrics-writer "$HOME\.claude\skills\"
```

### Claude.ai

Zip the skill folder and upload the zip as a skill in Claude.ai's settings:

```bash
git clone https://github.com/cartmancodes/hindi-lyrics-writer-skills.git
cd hindi-lyrics-writer-skills/skills
zip -r hindi-lyrics-writer.zip hindi-lyrics-writer -x '*/__pycache__/*'
```

On Windows 10 or later, use the `tar` that ships with Windows, from inside `skills/` so the `hindi-lyrics-writer` folder sits at the top of the zip:

```powershell
cd hindi-lyrics-writer-skills\skills
tar -a -c -f hindi-lyrics-writer.zip --exclude=__pycache__ hindi-lyrics-writer
```

Or, in File Explorer, open `skills`, right-click the `hindi-lyrics-writer` folder and choose **Send to > Compressed (zipped) folder**; delete any `__pycache__` folder inside it first. Avoid `Compress-Archive` in Windows PowerShell 5.1: it writes backslashes into the zip's paths, which other systems may not read as folders.

The skill runs its scripts, so code execution must be turned on.

## Quick start

Ask in plain words. The skill starts when the request is about Hindi or Hinglish lyrics.

**A music-decoder take.** [music-decoder](https://github.com/cartmancodes/music-decoder) writes each take to `takes/<hook>/<timestamp>/`, a folder holding `composition.mid`. Point Claude at the take folder, or at `takes/<hook>/` when that holds only one take:

> Write Hindi lyrics for the take in `takes/0937/`. Male singer, addressing his sister as तू (too, intimate), the night before her wedding. Everyday Hindustani, no English.

For a pop-rap render, name the render JSON too, and say whether you want the 16-bar rap verse:

> Write the hook and a rap verse for `poprap/top02-0937/top02-hook-0937-poprap.json`. Its take is in `takes/0937/`.

**Any MIDI file.** If the file has several tracks, the script picks the melody track and says why. If it picks the wrong one, tell Claude which track to use.

> Fit Hindi lyrics to `melody.mid`. Female singer, तुम (tum, familiar), a song about the first day in a new city.

**No melody.**

> Write a mukhda and two antaras about meeting an old school friend after ten years. Warm, a little funny.

**A review.**

> Review these lyrics for fit, rhyme, grammar and clichés: (paste the lyric, and attach its MIDI if it has one)

You can also run the scripts yourself:

```bash
python3 <skill-dir>/scripts/melody_map.py <take-folder>
python3 <skill-dir>/scripts/fit_check.py <take-folder> lyric.txt
```

- `<skill-dir>` is the skill folder: `skills/hindi-lyrics-writer` in this repo, or wherever you copied it.
- `<take-folder>` is a music-decoder take folder, its `takes/<hook>/` parent when that holds one take, or any `.mid` file. `fit_check.py` builds the map from it itself, with the default track and phrasing; if you used `--track` or `--phrase-bars`, save the map as below and pass `map.json` instead.
- To keep the map as a file, run `melody_map.py <take-folder> --json > map.json` and pass `map.json` to `fit_check.py` in place of the folder. In Windows PowerShell 5.1, `>` writes UTF-16; `fit_check.py` reads that too, and also lyric files saved as UTF-8 or as Notepad's "Unicode".
- On Windows, `python3` may be `py -3` or `python`.

## How it works

**Two scripts** do the counting, so nothing about the melody is guessed.

- `melody_map.py` reads a take folder, its parent folder (when that holds one take) or a `.mid` file. It prints the key, tempo and bars, then each phrase with its syllable count and a rhythm letter (phrases that share a letter share a rhythm), and for every note its beat, length, strength and pitch. With `--production RENDER.json` it adds the pop-rap form (the intro is 8 bars on music-decoder's trap beat and 4 on its boom-bap beat) and a rap syllable budget per bar. `--track` picks the melody track by name or index. If a phrase runs longer than 4 bars, because the tune has no rests between its lines, it warns and suggests `--phrase-bars 2`, which cuts phrases every two bars.
- `fit_check.py` checks a lyric file against the map. It exits 0 when every phrase has one line and every line has the right number of syllables. It exits 1 when the lyric does not fit: a count is wrong, the number of lyric lines differs from the number of phrases, a `P` label names no phrase, some lines are labelled and some not, or, with labels, a phrase has no line or a label is used twice. It exits 2 on an input error, such as a bad path or a file that is not UTF-8 or UTF-16 text. It also lists, for reading by ear, which held notes hold well, how same-rhythm lines match, which syllables land on strong beats, and the line endings to judge the rhyme by.

The lyric file has one line per phrase, split into spoken syllables:

```
[Mukhda]
P1: छत पे बाँ-धे तार
P2: बँध ग-या सा-मान
# comments and blank lines are skipped
```

`-` splits a word, spaces separate words, and `_` carries the previous syllable onto one more note. Syllables are split as spoken, after schwa deletion: सम-झा (sam-jhaa, "understood"), not स-म-झा.

**The craft files** hold the songwriting rules, with their sources:

- [SKILL.md](skills/hindi-lyrics-writer/SKILL.md): the four uses, the workflow, the core rules and the craft checklist.
- [craft-reference.md](skills/hindi-lyrics-writer/craft-reference.md): song form, writing to a tune, meter, rhyme, register, grammar.
- [imagery-and-cliches.md](skills/hindi-lyrics-writer/imagery-and-cliches.md): choosing the situation, an image bank, clichés and stock rhymes, freshness tests.
- [idioms.md](skills/hindi-lyrics-writer/idioms.md): idiom rules and an idiom bank by emotion.
- [hinglish-and-rap.md](skills/hindi-lyrics-writer/hinglish-and-rap.md): code-switching, hooks, rap verse craft.
- [pronunciation.md](skills/hindi-lyrics-writer/pronunciation.md): the sheet's layers, the romanization, schwa deletion, AI singers.
- [examples.md](skills/hindi-lyrics-writer/examples.md): a worked fit from melody to sheet, and before/after fixes.

## Tested

Five scenarios were run without the skill and then with it: lyrics for a composer hook, a 16-bar rap verse, a review of a lyric with five seeded faults, a mukhda and antaras with no melody, and a quick request with no chance to ask questions. A grader re-ran the scripts and judged each take as a Hindi lyricist would. The mean score went from 5.2 without the skill to 8.4 with it, and every pass criterion was met. Each score is one grader's judgement, not a fixed rubric. See the [baseline](docs/superpowers/testing/2026-12-17-baseline.md) and the [results with the skill](docs/superpowers/testing/2026-12-17-with-skill.md).

## Requirements

- Python 3.9 or later. The scripts use the standard library only, so there is nothing to install.
- Claude Code, Claude.ai, or another Claude setup that loads skills.

## Sources and credits

Each craft file cites its sources inline. The main ones:

- **Meter and prosody:** Frances W. Pritchett, [*Urdu Meter*](https://franpritchett.com/00ghalib/meterbk/01_genrules.html); [Kaavyaalaya](https://kaavyaalaya.org/en/hindipoetrystructure2) on the structure of Hindi poetry; Hindi Wikipedia on [छन्द](https://hi.wikipedia.org/wiki/छन्द).
- **Rhyme:** [Rekhta](https://www.rekhta.org/qaafiya/?qafiya=dosha)'s qaafiya dictionary and its [blog](https://blog.rekhta.org/?p=1894) on radif and qaafiya. Rekhta's [taqti](https://rekhta.org/taqti?lang=hi) meter tool is suggested as a second opinion.
- **Syllables on beats:** Rehan, Charan and Narkar (UCLA), [a sheet-music study of 16 Hindi film songs](https://rehan-muh.github.io/assets/files/presentations/lsa_2026_pres.pdf) (LSA 2026 slides). It is preliminary, and the skill treats it as a tendency, not a rule.
- **Schwa deletion:** Arora, Gessler and Schneider, [ACL 2020](https://arxiv.org/abs/2004.10353).
- **Hinglish in songs:** Chandra et al., [*Language in India*, 2016](https://languageinindia.com/nov2016/bollywoodhinglishsongs1.pdf); Kheria, [2023](https://www.questjournals.org/jrhss/papers/vol11-issue12/1112193198.pdf).
- **Practitioners, in interviews and profiles:** the lyricists Amitabh Bhattacharya, Irshad Kamil, Varun Grover, Gulzar, Javed Akhtar, Prasoon Joshi and Majrooh Sultanpuri; the rappers DIVINE, KR$NA, Raftaar, Badshah and Seedhe Maut. The interviews are from Scroll.in, Rolling Stone India, Film Companion, The Quint and others, linked where they are cited.
- **Faults in sung Hindi:** [Songs of Yore](https://songsofyore.com/phonetic-and-grammatical-violence-in-songs).

Every Hindi line in [examples.md](skills/hindi-lyrics-writer/examples.md) was written for the skill; none is from a song.

## Contributing

Issues and pull requests are welcome, especially from Hindi lyricists and singers: a rule that is wrong, a cliché the lists miss, an idiom used badly.

- Cite a source for any new craft rule, inline, as the craft files do.
- Don't add copied song lyrics. Mark original example lines "(example)".
- Run the script tests before you send a change:

  ```bash
  python3 -m unittest discover -s tests -t . -v
  ```

- The lyric scenarios used for testing are in [tests/scenarios](tests/scenarios).

## License

[MIT](LICENSE)
