# Examples: a worked fit, and before/after fixes

Two parts. The first follows one real composer hook from the melody map to the finished lyric sheet, with the scripts' real output pasted. The second shows six common faults, each with a before and an after. Every Hindi line here was written for this file and is marked "(example)"; none is from a song. Romanization follows the house style in [pronunciation.md](pronunciation.md#the-romanization-house-style).

Contents:
1. [A worked fit: hook 0937](#a-worked-fit-hook-0937)
2. [Before/after fixes](#beforeafter-fixes)

---

## A worked fit: hook 0937

Hook 0937 is an 8-bar fingerstyle hook from the music-decoder composer, with a pop-rap render. The commands below run from the folder that holds its take (`takes/0937/`) and render (`poprap/top02-0937/`). `<skill-dir>` is this skill's base directory.

### 1. The melody

```bash
python3 <skill-dir>/scripts/melody_map.py takes/0937/
```

```
Source: takes/0937/20261215T124854-3946885a/composition.mid
Track:  melody (named melody)
Key: C#:minor   Tempo: 102 bpm   Time: 4/4   Bars: 8
Chords: bar 1 C#m | bar 3 A | bar 5 E | bar 7 B

P1 [A]  bars 1-2   5 syllables   ● ● ○ ○ ━━━━
   1  bar 1 beat 1       1.5 beats  medium  strong  E4
   2  bar 1 beat 2.5     1.5 beats  medium          E4
   3  bar 1 beat 4       0.5 beats  short           F#4
   4  bar 1 beat 4.5     0.5 beats  short           E4
   5  bar 2 beat 1      3.75 beats  held    strong  C#4

P2 [B]  bars 3-4   5 syllables   ○ ○ ● ● ━━━━
   1  bar 3 beat 1.5     0.5 beats  short           D#4
   2  bar 3 beat 2       0.5 beats  short           C#4
   3  bar 3 beat 2.5       1 beats  medium          E4
   4  bar 3 beat 3.5     1.5 beats  medium          E4
   5  bar 4 beat 1      3.75 beats  held    strong  A4

P3 [A]  bars 5-6   5 syllables   ● ● ○ ○ ━━━━
   1  bar 5 beat 1       1.5 beats  medium  strong  G#4
   2  bar 5 beat 2.5     1.5 beats  medium          G#4
   3  bar 5 beat 4       0.5 beats  short           A4
   4  bar 5 beat 4.5     0.5 beats  short           G#4
   5  bar 6 beat 1      3.75 beats  held    strong  E4

P4 [B]  bars 7-8   5 syllables   ○ ○ ● ● ━━━━
   1  bar 7 beat 1.5     0.5 beats  short           D#4
   2  bar 7 beat 2       0.5 beats  short           C#4
   3  bar 7 beat 2.5       1 beats  medium          E4
   4  bar 7 beat 3.5     1.5 beats  medium          E4
   5  bar 8 beat 1      3.75 beats  held    strong  B3
```

With the render, the phrases print the same and a Form block is added:

```bash
python3 <skill-dir>/scripts/melody_map.py takes/0937/ --production poprap/top02-0937/top02-hook-0937-poprap.json
```

```
Form (pop-rap; the melody plays 2 times per hook section):
  (intro length: the form that fits the render's length, 60.1 bars after the tail)
  Intro     8 bars   nothing
  Hook 1   16 bars   mukhda
  Verse    16 bars   rap; syllables per bar relaxed 8 (3.4/s, 128 in all), typical 12 (5.1/s, 192 in all), dense 16 (6.8/s, 256 in all)
  Hook 2   16 bars   mukhda
  Outro     4 bars   mukhda first half
```

What the map says, read straight off the output:
- 20 notes in four phrases of 5. Rhythms A B A B: lines 1 and 3 must match, and so must lines 2 and 4.
- Every phrase ends on a note held 3.75 beats, on the downbeat of its second bar. Those four holds are where the lyric is heard.
- The peak is P2's held A4 (bar 4). A4 also sounds in P3, but as a short note.
- The A phrases start on the downbeat with two medium notes; the B phrases start half a beat late (bar 3 beat 1.5) with two quick notes.
- The four-line mukhda fills each 16-bar hook twice; the 4-bar outro takes P1 and P2.

`fit_check.py` takes the same take folder and builds the map itself, so there is no map file to save. (To keep one, `melody_map.py takes/0937/ --json > map.json`, then pass `map.json` in place of the folder.)

### 2. The brief

(example) A brief written for this file:
- **Singer:** male.
- **Situation:** the night before his younger sister's wedding. He is on the roof, stringing up the lights.
- **Mood:** tender and a little wry. He doesn't cry, and the song doesn't say "sad".
- **Address:** तू, to his sister.
- **Register:** everyday Hindustani, no English.
- **Style:** pop-rap (the hook has a render).
- **Avoid:** बिदाई, डोली, पराई, the stock bride's-farewell words.

### 3. The plan

- **The A lines (P1, P3) are his chores; the B lines (P2, P4) are what is really happening.** The chores are a sign: he keeps busy instead of naming the feeling.
- **Rhyme.** A lines on -aar, B lines on -aan, each pair on two content nouns.
- **Hook.** P2 sits on the peak, so the title goes there.
- **Holds.** All four holds get content nouns that end in a long vowel plus a sonorant, so they "hold well" and mean something.
- **Gender.** P1 and P3 drop मैंने, so their ने-perfectives agree with the objects, not the singer, and no line shows gender. The sheet must say "male" anyway.

### 4. The draft

`draft.txt`, split into spoken syllables:

```
[Mukhda]
P1: छत पे बाँ-धे तार
P2: सब बँध ग-या है
P3: सी-ढ़ी भी ली उ-धार
P4: घर सू-ना हो-गा
```

```bash
python3 <skill-dir>/scripts/fit_check.py takes/0937/ draft.txt
```

```
Melody: takes/0937/20261215T124854-3946885a/composition.mid

✗ Does not fit:
  - P3 (line 4): 6 syllables for 5 notes

P1 [A] ✓ 5/5
  ●   ●  ○   ○  ━━━━
  छत  पे  बाँ  धे  तार

P2 [B] ✓ 5/5
  ○   ○   ●  ●   ━━━━
  सब  बँध  ग  या  है

P3 [A] ✗ 6/5   1 syllable too many
  ●   ●   ○   ○   ━━━━  +
  सी  ढ़ी  भी  ली  उ     धार

P4 [B] ✓ 5/5
  ○   ○  ●   ●   ━━━━
  घर  सू  ना  हो  गा

Notes to read by ear, for the lines that fit; none of them fails a lyric.

Held notes
  holds well:
    P1 note 5  तार
    P2 note 5  है
    P4 note 5  गा
  sing it to check: none

Same-rhythm lines (openings/endings)
  lines that share a letter match at their openings and endings

Strong beats
  29% of heavy syllables and 0% of light ones fall on strong beats
  (real songs lean the heavy way, about 56% against 41%; a tendency, not a rule)

Line endings by rhythm letter (judge the rhyme yourself)
  A: P1 तार (तार), P3 धार (उधार)
  B: P2 है (है), P4 गा (होगा)
```

Exit code 1. ("line 4" counts the file's lines, including the `[Mukhda]` header.)

**Count fix.** Drop भी: सी-ढ़ी ली उ-धार (see-dhee lee u-dhaar, "borrowed a ladder"). `fit_check.py` now exits 0, and every hold "holds well". But passing is not the end. Two sections of the rerun's output (an excerpt):

```
Held notes
  holds well:
    P1 note 5  तार
    P2 note 5  है
    P3 note 5  धार
    P4 note 5  गा
  sing it to check: none

Line endings by rhythm letter (judge the rhyme yourself)
  A: P1 तार (तार), P3 धार (उधार)
  B: P2 है (है), P4 गा (होगा)
```

Read against the checklist:
- **P2 puts है on the peak.** It holds, but the highest note of the hook is spent on a word with no meaning.
- **P2/P4 don't rhyme.** है and गा are an auxiliary and a future ending, with nothing before them that rhymes. The A pair, तार/उधार, is a real root rhyme on two nouns.
- **P4 ends on गा**, the future ending of होगा, on the final hold.

### 5. One refinement (strengthen)

```
Pass        Line  Before          After            Why
strengthen  P2    सब बँध गया है    बँध गया सामान     a content noun on the peak; the title
strengthen  P4    घर सूना होगा     कल सूना मकान      rhymes with सामान on -aan; a noun on the last hold
```

- बँध गया सामान (ba~dh ga-yaa saa-maan, "the bags are packed") takes the verb from line 1: he ties the wires (बाँधना), her bags get tied up (बँधना). The hook answers line 1.
- मकान is the building, not the home (घर). Without her, the house is just a मकान. The line never says so.

```bash
python3 <skill-dir>/scripts/fit_check.py takes/0937/ final.txt
```

```
Melody: takes/0937/20261215T124854-3946885a/composition.mid

P1 [A] ✓ 5/5
  ●   ●  ○   ○  ━━━━
  छत  पे  बाँ  धे  तार

P2 [B] ✓ 5/5
  ○   ○  ●   ●   ━━━━
  बँध  ग  या  सा  मान

P3 [A] ✓ 5/5
  ●   ●   ○   ○  ━━━━
  सी  ढ़ी  ली  उ  धार

P4 [B] ✓ 5/5
  ○   ○  ●   ●  ━━━━
  कल  सू  ना  म  कान

Notes to read by ear, for the lines that fit; none of them fails a lyric.

Held notes
  holds well:
    P1 note 5  तार
    P2 note 5  मान
    P3 note 5  धार
    P4 note 5  कान
  sing it to check: none

Same-rhythm lines (openings/endings)
  lines that share a letter match at their openings and endings

Strong beats
  35% of heavy syllables and 0% of light ones fall on strong beats
  (real songs lean the heavy way, about 56% against 41%; a tendency, not a rule)

Line endings by rhythm letter (judge the rhyme yourself)
  A: P1 तार (तार), P3 धार (उधार)
  B: P2 मान (सामान), P4 कान (मकान)
```

Exit code 0. The strong-beat share looks low only because this hook has six strong-beat notes out of twenty; all six carry heavy syllables (छत, तार, सी, धार, मान, कान).

Checklist, the rest:
- **Grammar.** (मैंने) तार बाँधे: तार is masculine plural, so बाँधे. (मैंने) सीढ़ी ली: सीढ़ी is feminine, so ली. सामान बँध गया: masculine singular. P4 drops the copula, an accepted licence, so there is no tense clash with कल.
- **Rhyme.** तार/उधार and सामान/मकान: strip nothing, and the nouns still rhyme on the root. Neither pair is in the rhyme chains of [imagery-and-cliches.md](imagery-and-cliches.md#clichés).
- **Clichés.** None of the saturated words. The emotion is never named.
- **Camera.** Wires, packed bags, a ladder, a house: each line can be filmed.
- **Shape.** Three lines carry a finite verb: बाँधे and ली with the subject dropped, and P2 a full sentence, बँध गया सामान. Only P4 is verbless, inside the limit of two. Heard alone, with no verse, the four lines still say it: wires up, bags packed, a house empty tomorrow.

### 6. The lyric sheet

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
Pronunciation notes: सीढ़ी (seeRhee): ढ़ is a flap, not a stop. बँध (ba~dh): a nasal vowel, then an aspirated dh; not English "band". छत (chhat): aspirated chh.
For AI singers: give the Devanagari lines; no respellings needed yet.

Form: Hook 1 and Hook 2 sing the mukhda twice each. Outro: P1-P2.
Verse: not written. Ask for one and I'll write the 16 bars to the Form block's budgets.
```

Nothing in the brief asks for a verse, so the sheet offers it in one line instead of writing it. The 16-bar rap verse is written only when the person asks for a verse, a rap or a whole song, to the budgets in the Form block ([hinglish-and-rap.md](hinglish-and-rap.md#rap-verse-craft)).

---

## Before/after fixes

Six faults, one example each. All lines are (example).

### Translated English

- **Before:** मैं तुम्हारे लिए गिर रहा हूँ · main tum-haa-re li-e gir ra-haa hoon · "I'm falling for you"
- **After:** तुम्हारे स्टॉप पे उतरने लगा हूँ · tum-haa-re stop pe u-tar-ne la-gaa hoon · "I've started getting off at your stop"

"Falling for you" carried into Hindi means falling over, for your sake. Don't look for the Hindi word for the English idea. Show what a man who has fallen for someone does. The after keeps the male singer (लगा हूँ) and the तुम address.

### A gender error

Female singer.
- **Before:** स्टेशन पे अकेला खड़ा हूँ · ste-shan pe a-ke-laa kha-daa hoon · "I'm standing alone at the station"
- **After:** स्टेशन पे अकेली खड़ी हूँ · ste-shan pe a-ke-lee kha-dee hoon · the same, from a woman

Both the adjective and the participle agree with the singer. Don't "fix" a ने-perfective, though: मैंने खिड़की खोली · main-ne khid-kee kho-lee · "I opened the window" is right for either singer, because खोली agrees with खिड़की.

### A verb-tail rhyme

- **Before:** सुबह वो घर से निकलती है / शाम को थक के लौटती है · su-bah vo ghar se ni-kal-tee hai / shaam ko thak ke laut-tee hai · "In the morning she leaves home / in the evening she comes back tired"
- **After:** सुबह गई थी रूमाल ले के / शाम को लौटी गुलाल ले के · su-bah ga-ee thee roo-maal le ke / shaam ko lau-tee gu-laal le ke · "She left this morning with a handkerchief / came home this evening with gulal"

Strip the repeated है and the ending -ती, and निकल/लौट don't rhyme at all. In the after, ले के is the repeated tail (the radif) and रूमाल/गुलाल rhyme on the root, two nouns. The habitual day also became one Holi, which a camera can film.

### A cliché pair

- **Before:** तेरे बिना ये रात / अधूरी हर बात · te-re bi-naa ye raat / a-dhoo-ree har baat · "Without you this night / every word is incomplete"
- **After:** तेरे कमरे पे ताला / कोने में जाला · te-re kam-re pe taa-laa / ko-ne mein jaa-laa · "A lock on your room / a cobweb in the corner"

रात/बात is the most guessable pair in the chains, and तेरे बिना is a stock phrase. The after rhymes two concrete nouns (ताला/जाला), and the cobweb says how long you've been gone without saying "long".

### Honorific mixing

- **Before:** तुम ज़रा रुक जा, एक बात सुन · tum za-raa ruk jaa, ek baat sun · "you, wait a moment, hear one thing"
- **After (तू):** तू ज़रा रुक जा, एक बात सुन · too za-raa ruk jaa, ek baat sun
- **After (तुम):** तुम ज़रा रुको, एक बात सुनो · tum za-raa ru-ko, ek baat su-no

रुक जा and सुन are तू imperatives. Pick the level the brief set and match every imperative to it. The तुम version has 9 syllables, one more than the 8 of the before, so run `fit_check.py` again after any change of address.

### A short syllable on a held note

On hook 0937's P1 shape (● ● ○ ○ ━━━━):
- **Before:** आज तू बोल दे सच · aaj too bol de sach · "today, tell the truth"
- **After:** आज तो तू सच बोल · aaj to too sach bol · "today at least, tell the truth"

`fit_check.py` lists the before's hold under "sing it to check: P1 note 5 सच": a short vowel cut off by a consonant, which the singer can't sustain for 3.75 beats. Reordering puts बोल on the hold, and the same check moves it to "holds well". बोल is also the word that matters: the order is "speak".
