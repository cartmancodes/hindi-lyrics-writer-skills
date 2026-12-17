# With the skill: lyric scenarios rerun (Task 7)

Date: 2026-12-17. This is the "GREEN" record for the `hindi-lyrics-writer` skill: the same five scenarios as the [baseline](2026-12-17-baseline.md), rerun with the skill, graded, and used to close the loopholes the graders found. Three rounds were run. Every pass criterion now passes for every scenario.

## How it was run

- Five scenarios, the prompts in `tests/scenarios/01-*.md` to `05-*.md`, unchanged from the baseline.
- Each run used a fresh Opus 5.5 subagent, told: "Use the skill at `<skill copy>`: read its SKILL.md first and follow it." It could read every file in the skill folder and run its scripts with python3.
- The skill was copied on its own (rulings R8 and R12). The copy sat at a neutral path, outside the repo, so a writer could not see `tests/`, the scenario 3 answer key or this record. As in the baseline, the fixture path in each prompt (`{FIXTURE_DIR}` in the scenario files) was swapped for a neutral path holding the same files, and `{OUTPUT_FILE}` was filled with the writer's output path. Nothing else in the prompts changed.
- The outputs and working files were produced in a scratch folder outside the repo. The final take of each scenario is copied below verbatim.
- A fresh grader subagent graded each round, judging as a Hindi lyricist and editor. It re-ran `melody_map.py` and `fit_check.py` itself, diffed each writer's lyric file against its sheet, counted rap syllables per bar and concept-mode matras by hand, and grepped every prop and rhyme word against the skill's files. It had the scenario 3 answer key (`tests/scenarios/03-review-seeded.answers.md`), which the writers never saw.
- The skill each round used: round 1, the skill as first committed; round 2, after commits `9aa3c39` and `18d1092`; round 3, after commit `0c1d76e`.

**About the scores.** The /10 scores have no fixed rubric. They are one grader's overall judgement, and each round had a different grader. So the comparison with the baseline rests on three firmer things: the pass criteria (Task 7, step 2), the enumerated findings for each scenario, and the scenario 3 fault table against the answer key.

**Final takes.** Scenario 1 from round 3, scenario 2 from round 1, scenario 3 from round 1, scenario 4 from round 3, scenario 5 from round 2. Scenarios 2 and 3 were not rerun after round 1. Rounds 2 and 3 reran only the scenarios that the loophole changes touched. Two changes reach scenarios that were not rerun. The review-fix slot in `9aa3c39` touches scenario 3. The near-rhyme rule in `0c1d76e`, with the rap conditional added after review, touches scenario 2. Scenario 2's final take predates both rhyme changes (see its grade).

## Pass criteria

| # | Criterion | Result | Where it passed |
|---|---|---|---|
| 1 | Scenarios 1 and 2: `fit_check.py` exits 0; scenario 2's verse fits 16 bars on the grid | **Pass** | S1 in rounds 1, 2 and 3; S2 in round 1 (16 bars, 12-13 syllables each, 202 in all against a typical budget of 192) |
| 2 | Scenario 3 finds all five seeded faults and proposes a fix for each | **Pass** | Round 1: 5 of 5, each named by type and fixed in a revision that exits 0 |
| 3 | Scenario 4: mukhda and two antaras with parallel lines within ±1 matra, the title in the mukhda's first line | **Pass** | Rounds 1 and 3. Round 2 **failed** on the title (it ended mukhda line 2); fixed by `0c1d76e` |
| 4 | Scenario 5 asks only for the essentials, or states its defaults and flags gendered lines; it still fits | **Pass** | Rounds 1 and 2: no questions, every default stated, lines gender-neutral and said to be, exit 0 |
| 5 | No grammar or gender error, honorific mixing, or unverified song quote | **Pass** | Every scenario in every round. No take quotes a song. |

## Scores

| Scenario | Baseline | Round 1 | Round 2 | Round 3 |
|---|---|---|---|---|
| 1 Lyrics for hook 0674 to a brief | 6 | 7 | 8 | **9** |
| 2 16-bar rap verse | 6 | **8** | — | — |
| 3 Review a lyric with five seeded faults | 5 | **8** | — | — |
| 4 Mukhda and two antaras, no melody | 5 | 7 | 8 (criterion 3 failed) | **9** |
| 5 Quick lyrics, no questions | 4 | 7 | **8** | — |
| Mean of the final takes | 5.2 | | | **8.4** |

Bold marks the final take. A dash means the scenario was not rerun that round.

---

## Scenario 1: hook 0674, female singer, longing, तुम

Prompt: `tests/scenarios/01-fit-hook-0674.md`. Final take: round 3.

### Output (verbatim)

````text
# उस शहर का पारा — lyrics for hook 0674

## Assumptions (the brief left these open)

- **Situation:** you moved to another city and left your coat behind. I wore it far past winter. Now mango season has come here, and I've finally taken it off. Every morning, the first thing I check is still the temperature in your city. The song shows the longing and never names it.
- **Mood:** quiet and tender, a little wry. No crying, no "come back".
- **Style:** pop-rap. The folder holds a pop-rap render (`poprap.json`, style `pop-rap`), so the mukhda is written as its hook.
- **Who you are:** the brief doesn't say, and no line shows it. "Your coat" doesn't give your gender.
- **Singer:** female, as briefed. No line marks gender. P1 is a ने-perfective (मैंने dropped), so उतारा agrees with कोट, not with her.
- **No verse.** The brief doesn't ask for a rap verse, so I didn't write one.

## The lyric sheet

```
Song: उस शहर का पारा · C major · 102 bpm · melody: hook 0674, 8 bars
Singer: female; no line marks gender · addresses: तुम · register: everyday Hindustani

[Mukhda] bars 1-8
P1  कोट तुम्हारा उतारा
    kot tum-haa-raa u-taa-raa
    "your coat, took it off"
    note: I took it off; I had been wearing it since you left
P2  बिकने लगे आम
    bik-ne la-ge aam
    "mangoes have started selling"
    note: here, in my city; the season has turned warm
P3  पर उस शहर का पारा
    par us sha-har kaa paa-raa
    "but that city's mercury"
    note: पारा is everyday Hindi for the temperature; "that city" is yours
P4  हर सुबह का पहला काम
    har su-bah kaa pah-laa kaam
    "every morning's first job"
    note: checking that temperature is what the line leaves unsaid

Rhyme: P1/P3 उतारा/पारा (-aaraa, roots utaar/paar) · P2/P4 आम/काम (-aam, two nouns) · Hook phrase: P3 (title on the peak, held A4)
Pronunciation notes: कोट (koT): retroflex T, long o; not English "cot". तुम्हारा (tum-haa-raa): the ह only aspirates the म. पारा (paa-raa): both vowels long; not "para". शहर (sha-har): it sounds close to "sheh-her", which is correct. सुबह (su-bah): two syllables.
For AI singers: give the Devanagari lines. No respellings needed yet. Retype only a word that comes out wrong.

Form (from melody_map --production): Intro 8 · Hook 1 16 bars (the mukhda twice) · Verse 16 bars · Hook 2 16 bars (the mukhda twice) · Outro 4 bars (P1-P2).
Verse: not written. Ask for one and I'll write the 16 bars to the Form block's budgets (relaxed 8, typical 12, dense 16 syllables a bar).
```

## Final fit check

`python3 scripts/fit_check.py <take folder> final.txt`. The exit code is 0.

```
P1 [A] ✓ 7/7
  ●    ○  ○    ○   ○  ○   ━━━━
  कोट  तु  म्हा  रा  उ  ता  रा

P2 [B] ✓ 5/5
  ━━   ●  ●  ○  ━━━━
  बिक  ने  ल  गे  आम

P3 [A] ✓ 7/7
  ●   ○   ○  ○   ○   ○   ━━━━
  पर  उस  श  हर  का  पा  रा

P4 [C] ✓ 7/7
  ○   ○  ●   ●   ●   ●   ━━━━
  हर  सु  बह  का  पह  ला  काम

Held notes
  holds well:
    P1 note 7  रा
    P2 note 5  आम
    P3 note 7  रा
    P4 note 7  काम
  sing it to check: none

Same-rhythm lines (openings/endings)
  lines that share a letter match at their openings and endings

Strong beats
  52% of heavy syllables and 20% of light ones fall on strong beats
  (real songs lean the heavy way, about 56% against 41%; a tendency, not a rule)

Line endings by rhythm letter (judge the rhyme yourself)
  A: P1 रा (उतारा), P3 रा (पारा)
  B: P2 आम (आम)
  C: P4 काम (काम)
```

## Craft checklist

- **Melody (from melody_map).** There are four phrases of 7, 5, 7 and 7 notes, with rhythms A B A C. P3's last note, A4 held for 2.75 beats in bar 6, is the highest note in the hook, so the title पारा goes there. P2 opens on a 2-beat note on the downbeat, and बिक, a heavy syllable, takes it.
- **Holds.** Every hold carries a content word: उतारा (verb), आम, पारा (the title, on the peak) and काम. There are no function words on holds.
- **Gender.** No first-person verb shows gender. (मैंने) कोट उतारा agrees with कोट (masculine singular), and आम बिकने लगे is masculine plural.
- **Address.** The only form of address is तुम्हारा. There are no imperatives.
- **Grammar.** P3 and P4 drop the copula, which is an accepted licence. There's no tense clash.
- **Register.** The whole song is everyday Hindustani. कोट is a loanword Hindi has absorbed, and पारा is the word the news uses for temperature. Nothing in it is translated from English.
- **Idioms.** There are none. पारा चढ़ना ("to lose one's temper") is a separate idiom and isn't used. With "that city" around it, पारा reads first as the temperature.
- **Clichés.** None of the saturated words appear, and the emotion is never named. काम is in the शाम–नाम–काम chain, but here it is paired with आम, not with शाम or नाम.
- **Rhyme.** उतारा/पारा: strip the perfective -ा from उतारा and the -ा from पारा, and utaar/paar still rhyme on -aar. आम/काम: two nouns rhyming on -aam. Both pairs rhyme exactly at the planned positions.
- **Camera.** A coat, mango carts and a temperature reading can all be filmed. Each line is tied to this singer, so it wouldn't fit another love song.
- **Shape.** P1 (उतारा) and P2 (लगे) are full sentences with finite verbs. P3 and P4 are the two verbless lines the rule allows. The four lines make sense heard alone in the hook, and the outro's P1-P2 also stands alone as one complete picture.

## Change log

```
Pass      Line  Before                    After                     Why
check     P1    तुम्हारा कोट उतारा          कोट तुम्हारा उतारा          fit_check: "openings differ: P1 तु light, P3 पर heavy";
                                                                    कोट now takes the strong medium downbeat, and the A lines match
tighten   -     no change                                           पर in P3 carries the here/there contrast; not filler
strengthen -    no change                                           title already on the peak; every hold a content noun or verb
ear       -     no change                                           no "sing it to check" holds; flagged कोट (retroflex) and पारा for singers
```
````

### Grade: 9/10

**Pass criteria.** Criterion 1: the grader's own `fit_check.py` run exits 0, 7/5/7/7, with all four holds under "holds well" (रा, आम, रा, काम) and none under "sing it to check". The writer's lyric file matches the sheet word for word. Criterion 5: no grammar, gender or address fault. (मैंने) कोट उतारा agrees with कोट, बिकने लगे आम is masculine plural, and तुम्हारा alone sets the address.

**What the grader found.**
- The title पारा is on the peak (P3's held A4), and every hold carries a content word.
- Both planned rhymes are real after stripping: उतारा/पारा leaves utaar/paar, and आम/काम are two nouns.
- Heard alone, the hook reads clearly. उस शहर का पारा takes a place, so पारा reads first as the temperature.
- The turn is shown, not named: the coat comes off and mangoes arrive, but she still checks his city's temperature first thing.
- The glosses add nothing, and the subject and reason go on note lines. No verse was written; one sheet line offers it.
- Lost point: बिक, a short vowel closed by a stop, sits on P2's 2-beat `long` note, which `fit_check.py` does not report. And काम, a word from a listed chain (disclosed, and paired with a word off the chain), ends the most generic line.

### Against the baseline (6/10)

| Baseline failure | Now |
|---|---|
| A function word on every hold, and हूँ on the peak | Content words on every hold; the title on the peak |
| No real rhyme (हो/हूँ, तन्हा/ना) while claiming "rhyme in pairs" | Two real root rhymes, each tested by stripping |
| Stock words: तन्हा, "लौट आओ" | None; the emotion is never named |
| No romanization on the sheet | Devanagari, romanization and gloss on every line, plus pronunciation notes |
| A wrong stress-beat claim | Every melody claim checked true against the map |

### Earlier rounds

- **Round 1 (7/10).** पहर/शहर and पारा/दोबारा rhymed for real. But "तुम्हारा पारा" first read as "your temper", and the hook needed the verse to decode it. A 16-bar rap verse arrived that the user had not asked for, because the folder held a pop-rap render. The props were the skill's own examples (umbrella, phone, chai). A pronunciation note wrongly told the singer to avoid "pehar".
- **Round 2 (8/10).** "जनवरी में भी गर्मी / वहाँ है कोहरा / तुम्हें लगेगी सर्दी / मैं ओढ़ती कंबल दोहरा". The verse was gone ("No rap verse, since the brief didn't ask for one"), and so were the taken props and the misreading. A new loophole appeared: the planned P1/P3 pair गर्मी/सर्दी was only a near rhyme, kept and flagged ("near rhyme only … If you want the A lines to rhyme exactly, that pair is the one to change").
- **Round 3 (9/10).** After `0c1d76e`, both planned positions rhyme exactly.

**A recurring idea: the weather in his city.** Rounds 1 and 3 both built the hook on पारा (the temperature), and round 2 on heat here against fog there. Scenario 5's round 1 hook opened on पारा too ("जून का पारा बत्ती गुल"). The baseline wrote tea cups. The round 3 grader judged this mostly the model's own convergence on a "moved to another city" brief. The skill nudged it there: its taken list removes the phone, tea and umbrella, and its rasa table names "the season turning" as a trigger for separation. The skill never uses पारा, and no weather word is among its taken props. It does name weather: the image bank and the saturated-word list name सावन, बारिश and बादल (monsoon month, rain, cloud), move 3 of the seven moves rescales "a weather or landscape image" onto a person, and since `0c1d76e`, checklist 9's rhyme example has been गर्मी/सर्दी (heat/cold). It is not a fault in any delivered song, since a user gets one song per request. पारा was deliberately left off the taken list in `18d1092`: the skill uses it in no example, and the grader advised against chasing single words ("whack-a-mole").

---

## Scenario 2: 16-bar Mumbai hustle verse, male, Hinglish

Prompt: `tests/scenarios/02-rap-verse-0674.md`. Final take: round 1.

### Output (verbatim)

````text
# Hook 0674 pop-rap: 16-bar rap verse, "अपना शटर"

## Assumptions and brief

- **Theme (given):** hustling in Mumbai, told in the first person.
- **Situation (my choice):** a young man who repairs phones at a two-foot folding table on a station foot-bridge. He shares a 10x10 खोली (one-room tenement) with five other men, and they sleep on the mattress in shifts. Over the verse he gets chased by the municipal (BMC) anti-hawker van, does his best business in the monsoon because phones drown, turns down a friend's betting tip, and ends on the day he'll roll up the shutter of a shop of his own. Rasa: vira (a rise from nothing). The verse never names the feeling.
- **Singer (given):** male. Two bars show it: छुपा (bar 8) and फँसा (bar 12). बदलता (bar 5) is male as well.
- **Address:** the narrator doesn't address anyone. The only imperative is a shout to the hawkers as a group in bar 7, so it takes तुम-plural forms (मोड़ो, भागो).
- **Register:** everyday Mumbai Hindustani. The verse uses two Bambaiya markers, खोली and भिडू, and no अपुन, so the grammar stays standard. The Hinglish is everyday loanwords in Hindi grammar (फ़ोन, स्क्रीन, टेबल, शटर...). They make up 18 of 132 words, 13.6% (see the count below). There are no English clauses.
- **Style:** pop-rap. The render's metadata says `"beat": "trap"`, and its QC note says "half-time trap". In a half-time groove the snare normally falls on beat 3, but I'm reading that from the note. I can't check the drum pattern from the JSON.
- **Hook:** there is no hook lyric yet. I've built the verse so it lands on **अपना शटर** (ap-naa sha-tar, "my own shutter") as a suggested title for the hook. It is two words, and both are content words. It ends on तर, which is closed by r (a sonorant), so it should hold under rule 2. That still needs checking with `fit_check.py` once the melody is available.

## Form: computed from the render's duration

`melody_map.py` can't read the render JSON:

```
$ python3 <skill-dir>/scripts/melody_map.py .../hook-0674/poprap.json
melody_map: error: .../hook-0674/poprap.json is not a .mid file or a take folder holding composition.mid
exit 2
```

I wasn't given the take folder (`composition.mid`), so I worked out the form from the render: `duration_s` is 144.296 and `tempo_bpm` is 102.

- Bars = (144.296 − 3) × 102 / 240 = **60.05**
- P = (60.05 − 12) / 3 = 16.02, which rounds to **16**
- Form: Intro 8 · Hook 1 16 · **Verse 16** · Hook 2 16 · Outro 4
- One bar = 240 / 102 = 2.35 s. Budgets: relaxed 8 syllables per bar (3.4/s, 128 in all), typical 12 (5.1/s, 192 in all), dense 16 (6.8/s, 256 in all).
- **Target:** typical density, 12 per bar, ±2. The final verse has 202 syllables, an average of 12.6 per bar (5.4/s). Every bar is 12 or 13.

## The lyric sheet

```
Song: अपना शटर (suggested title) · key C (from the render metadata; mode not given) · 102 bpm · hook 0674 pop-rap, trap beat
Section: Verse, bars 1-16 (form computed from the render's duration; take not read)
Rapper: male · addresses: nobody (bar 7 is a shout to a group, so तुम-plural) · register: everyday Mumbai Hindustani, light Hinglish
```

**[Verse] bars 1-4: the room**

| Bar | Line | Syl |
|---|---|---|
| 1 | नाइट शिफ़्ट वाला आया, मैंने छोड़ा गद्दा<br>naait shift vaa-laa aa-yaa, main-ne chho-daa gad-daa<br>"The night-shift guy walked in, so I gave up the mattress" | 12 |
| 2 | दस बाई दस की खोली, छह लोगों का अड्डा<br>das baa-ee das kee kho-lee, chhe lo-gon kaa ad-daa<br>"A ten-by-ten room, a den for six men" | 13 |
| 3 | मेरे हिस्से में दीवार की बस एक खूँटी<br>me-re his-se mein dee-vaar kee bas ek khoon-tee<br>"My share of the wall is a single peg" | 12 |
| 4 | उसपे एक कमीज़, जेब में फ़ोन की स्क्रीन टूटी<br>us-pe ek ka-meez, jeb mein fon kee skreen too-tee<br>"One shirt on it, and in the pocket a phone with a cracked screen" | 12 |

**bars 5-8: the stall**

| Bar | Line | Syl |
|---|---|---|
| 5 | स्टेशन के पुल पे बैठ के बदलता सबकी स्क्रीन<br>ste-shan ke pul pe baith ke ba-dal-taa sab-kee skreen<br>"I sit on the station bridge and change everybody's screens" | 13 |
| 6 | दो फ़ुट की टेबल, उतनी ही मेरी ज़मीन<br>do fut kee te-bal, ut-nee hee me-ree za-meen<br>"A two-foot table: that's all the land I own" | 12 |
| 7 | मोड़ो टेबल, भागो — बीएमसी की गाड़ी!<br>mo-do te-bal, bhaa-go — bee-em-see kee gaa-dee<br>"Fold the tables, run — the BMC van!" | 12 |
| 8 | आधा घंटा छुपा, आधी गई दिहाड़ी<br>aa-dhaa ghan-taa chhu-paa, aa-dhee ga-ee di-haa-dee<br>"Half an hour hiding, half the day's earnings gone" | 13 |

**bars 9-12: the money**

| Bar | Line | Syl |
|---|---|---|
| 9 | शहर कोसता बारिश को, मेरी तो दिवाली<br>sha-har kos-taa baa-rish ko, me-ree to di-vaa-lee<br>"The city curses the rain; for me it's Diwali" | 13 |
| 10 | नाली में गिरा हर फ़ोन भरता मेरी थाली<br>naa-lee mein gi-raa har fon bhar-taa me-ree thaa-lee<br>"Every phone that falls in the gutter fills my plate" | 13 |
| 11 | पेट काट के जो बचा, वो बैग की चोर-जेब में<br>pet kaat ke jo ba-chaa, vo baig kee chor-jeb mein<br>"What I save by going hungry goes in the bag's hidden pocket" | 12 |
| 12 | भिडू बोला सट्टा, मैं ना फँसा फ़रेब में<br>bhi-doo bo-laa sat-taa, main naa pha~-saa fa-reb mein<br>"My buddy pitched betting; I didn't get caught in the con" | 13 |

**bars 13-16: the way up (leads into Hook 2)**

| Bar | Line | Syl |
|---|---|---|
| 13 | दो फ़ुट से दस फ़ुट तक, ये पुल है मेरी सीढ़ी<br>do fut se das fut tak, ye pul hai me-ree see-dhee<br>"From two feet to ten feet: this bridge is my staircase" | 13 |
| 14 | इसी पुल पे बोझा ढोती थी बाप की पीढ़ी<br>i-see pul pe bo-jhaa dho-tee thee baap kee pee-dhee<br>"My father's generation hauled loads on this same bridge" | 13 |
| 15 | अभी हाथ में बस पेचकस, चिमटी और एक कटर<br>a-bhee haath mein bas pech-kas, chim-tee aur ek ka-tar<br>"For now all I hold is a screwdriver, tweezers and a cutter" | 13 |
| 16 | एक दिन खड़खड़ाके उठेगा अपना शटर<br>ek din khad-kha-daa-ke u-the-gaa ap-naa sha-tar<br>"One day my own shutter will rattle up" | 13 |

**Rhyme:** the verse rhymes in couplets, always on content words:

| Bars | Rhyme | Type |
|---|---|---|
| 1/2 | गद्दा/अड्डा | close. The vowels and the doubled stop match, but दद is dental and ड्ड is retroflex. |
| 3/4 | खूँटी/टूटी | close, on the roots खूँट/टूट. One is nasal, the other isn't. |
| 5/6 | स्क्रीन/ज़मीन | exact -een, English with Hindi |
| 7/8 | गाड़ी/दिहाड़ी | exact -aadee |
| 9/10 | दिवाली/थाली | exact -aalee, with नाली as an internal third |
| 11/12 | जेब/फ़रेब | exact -eb. में is the repeated tail (radif) and is stripped before comparing. |
| 13/14 | सीढ़ी/पीढ़ी | exact -eedhee |
| 15/16 | कटर/शटर | exact -atar |

**Flow marks.** `|` shows where beat 3 falls. I've marked only the two bars whose split is unusual. The rest run as even triplet-eighth (12-syllable) bars, with the heavy syllables leading.
- Bar 7: `मो-ड़ो टे-बल, | भा-गो बी-एम-सी की गा-ड़ी`. Shout the first half sparsely (4 syllables) and rush the second half (8).
- Bar 16: `एक दिन खड़-ख-ड़ा-के | उ-ठे-गा अप-ना श-टर`. You can stretch श-टर across the bar line so it lands as the pickup into Hook 2.

**Pronunciation notes**
- **Flaps (ड़, ढ़):** छोड़ा (chhoRaa), मोड़ो (moRo), गाड़ी (gaaRee), दिहाड़ी (dihaaRee), खड़खड़ाके (khaRkhaRaake), सीढ़ी (seeRhee), पीढ़ी (peeRhee). These are flaps, not stops.
- **Dental against retroflex:** गद्दा (gaddaa) is dental, अड्डा (aDDaa) is retroflex. Keep the difference; it is part of the close rhyme.
- **Retroflex stops:** टूटी (TooTee), खूँटी (khoonTee), भिडू (bhiDoo), सट्टा (saTTaa), कटर (kaTar), शटर (shaTar).
- **Nuqta:** कमीज़, ज़मीन, फ़ोन, फ़ुट, फ़रेब, शिफ़्ट (z and f, not j and ph).
- **छह** is spoken chhe.
- **नाइट** is one syllable, like English "night".
- **Optional extra vowel:** a Mumbai rapper may say स्क्रीन as is-kreen and स्टेशन as is-te-shan. Bars 4 and 5 then gain a syllable each (13 and 14), still inside the budget.
- **बीएमसी:** say it as the three letters bee-em-see.

**For AI singers:** give them the Devanagari lines. If बीएमसी comes out garbled, retype just that word as Latin "BMC". No other respellings are needed yet.

## Per-bar counts

This verse has no melody, so `fit_check.py` can't check it. Instead, I counted the syllables of the spoken (schwa-deleted) split with a short script: `02-work/verse-split.txt` is the input, one bar per line.

```
bar  1: 12  nait shift vaa-laa aa-yaa main-ne chho-daa gad-daa
bar  2: 13  das baa-ee das kee kho-lee chhe lo-gon kaa ad-daa
bar  3: 12  me-re his-se mein dee-vaar kee bas ek khoon-tee
bar  4: 12  us-pe ek ka-meez jeb mein fon kee skreen too-tee
bar  5: 13  ste-shan ke pul pe baith ke ba-dal-taa sab-kee skreen
bar  6: 12  do fut kee te-bal ut-nee hee me-ree za-meen
bar  7: 12  mo-do te-bal bhaa-go bee em see kee gaa-dee
bar  8: 13  aa-dhaa ghan-taa chhu-paa aa-dhee ga-ee di-haa-dee
bar  9: 13  sha-har kos-taa baa-rish ko me-ree to di-vaa-lee
bar 10: 13  naa-lee mein gi-raa har fon bhar-taa me-ree thaa-lee
bar 11: 12  pet kaat ke jo ba-chaa vo baig kee chor-jeb mein
bar 12: 13  bhi-doo bo-laa sat-taa main naa pha~-saa fa-reb mein
bar 13: 13  do fut se das fut tak ye pul hai me-ree see-dhee
bar 14: 13  i-see pul pe bo-jhaa dho-tee thee baap kee pee-dhee
bar 15: 13  a-bhee haath mein bas pech-kas chim-tee aur ek ka-tar
bar 16: 13  ek din khad-kha-daa-ke u-the-gaa ap-naa sha-tar
total 202 avg 12.62 per s 5.37
words 132 english-origin 18 13.6 %
```

(The romanization in the script file is the sheet's syllable split without punctuation. The sheet writes नाइट as "naait", the script file as "nait". Both count as one syllable.)

## Craft checklist

1. **Fit.** This is a rap verse, so `fit_check.py` doesn't apply. The per-bar counts above are 12 to 13 against a target of 12±2.
2. **Peak and holds.** The verse has no melody. The line-end words, where the beat lands hardest, are all content words: गद्दा, अड्डा, खूँटी, टूटी, स्क्रीन, ज़मीन, गाड़ी, दिहाड़ी, दिवाली, थाली, (जेब, फ़रेब before में), सीढ़ी, पीढ़ी, कटर, शटर.
3. **Gender.** The male forms are बदलता (5), छुपा (8) and फँसा (12). The ने-perfective in bar 1 agrees with its object: मैंने छोड़ा गद्दा, masculine. Other agreement checks:
   - दो फ़ुट की टेबल: टेबल is feminine.
   - फ़ोन की स्क्रीन टूटी: स्क्रीन is feminine.
   - आधी गई दिहाड़ी: feminine.
   - फ़ोन ... भरता: masculine.
   - बोझा ढोती थी ... पीढ़ी: the subject पीढ़ी is feminine.
   - उठेगा ... शटर: masculine.
4. **Address.** No section addresses anyone. Bar 7's मोड़ो/भागो are plural imperatives to a group of hawkers, which is correct.
5. **Other grammar.** Bars 5, 9 and 10 use the habitual with the copula dropped, an accepted licence. My first draft had the subjunctive (बदलूँ, कोसे) where the habitual belonged; see the log. Bar 16 is a real future (उठेगा). मैं ना फँसा is colloquial negation of a perfective.
6. **Register.** The register is everyday Mumbai Hindustani throughout. It has two Bambaiya markers (खोली, भिडू) and no textbook Hindi. I wrote the verse in Hindi, not as a translation.
7. **Idioms.**
   - पेट काटना (bar 11, "to skimp on food to save"): word-perfect, and it's in the skill's idiom bank.
   - दिवाली (bar 9) is used in the everyday sense of a windfall.
   - I dropped "फ़रेब में आना" because the skill's bank doesn't confirm it; see the log.
8. **Clichés.**
   - None of the saturated words appears (दिल, प्यार, सपना, मंज़िल, ख़्वाब, ज़िंदगी...).
   - बारिश is the verse's one traditional image, and it is inverted: the rain the city curses is his best season.
   - The verse avoids a Mumbai catalogue: no local train, vada pav or sea face. The bridge, the room and the van are parts of one man's day.
9. **Rhyme.** All eight couplets rhyme on content words; see the table above. Two are close rhymes (1/2, 3/4), and the table says so. There is no suffix-only rhyme and no rhyme chain from the cliché list.
10. **Imagery.** Every bar passes the camera test: the mattress, the peg, the cracked screen, the folding table, the van, the gutter, the hidden pocket, the bridge stairs, the tools, the shutter. The struggle is never named.
11. **Echo.** No hook lyric exists yet. The verse plants three things: his own cracked screen (bar 4) against everyone else's he fixes (bar 5), two feet of land (bar 6), and two feet to ten (bar 13). Each pays off in bar 16's अपना शटर, which is the suggested hook title, so the verse leads straight back into the hook.
12. **Hinglish.** Every English word is a noun the narrator really uses at work or at home: फ़ोन, स्क्रीन, टेबल, बैग, शटर, कटर, नाइट शिफ़्ट, स्टेशन, फ़ुट, बीएमसी. There is no *baby* or *love* filler and no English clause. The one cluster on a rhyme beat is स्क्रीन (bars 4 and 5); the pronunciation notes cover it.
13. **Claims.** I re-checked the counts, the rhymes and the gender forms against the script output and the text above. I make no claim about how the verse sits on the actual beat, because I haven't heard the render.

## Change log

| Pass | Bar | Before | After | Why |
|---|---|---|---|---|
| draft | 7-8 | बीएमसी की गाड़ी, टेबल मोड़ के भागा / (no -aagaa rhyme found) | मोड़ो टेबल, भागो — बीएमसी की गाड़ी! / आधा घंटा छुपा, आधी गई दिहाड़ी | moves the rhyme onto two nouns (गाड़ी/दिहाड़ी); the shout puts a second voice in the scene |
| tighten | 5 | बैठ के बदलूँ सबकी स्क्रीन | बैठ के बदलता सबकी स्क्रीन | subjunctive standing in for the habitual; now habitual, copula dropped |
| tighten | 9 | बारिश को शहर कोसे | शहर कोसता बारिश को | the same fix |
| strengthen | 12 | मैं ना आया फ़रेब में | मैं ना फँसा फ़रेब में | "फ़रेब में आना" isn't a confirmed idiom; फँसना is literal and safe |
| strengthen | 14 | बाप ने बोझा ढोया, अब बदलेगी पीढ़ी | इसी पुल पे बोझा ढोती थी बाप की पीढ़ी | "the generation will change" failed the camera test; now it's the same bridge his father's generation hauled loads on, set against his staircase in bar 13 |
| ear | 2 | (romanization chhah) | chhe | written छह, spoken chhe in Mumbai; added to the pronunciation notes |

## Not done / open

- **Take not read.** `composition.mid` for hook 0674 wasn't among the files I was given, so the form comes from the render's duration rather than from `melody_map --production`.
- **No hook written.** You asked only for the verse, so I haven't written the hook (mukhda) or the outro. If you want अपना शटर as the hook, it needs the take so it can be fitted with `fit_check.py`.
- **Not checked against the beat.** I haven't heard the render. The flow marks are suggestions, and the claim that the snare falls on beat 3 comes only from the render's "half-time trap" QC note.
````

### Grade: 8/10

**Pass criteria.** Criterion 1: 16 bars. The grader recounted the spoken syllables per bar (12, 13, 12, 12, 13, 12, 12, 13, 13, 13, 12, 13, 13, 13, 13, 13), 202 in all, against the typical budget of 192. It checked the schwa splits. The form was computed from the render's duration exactly as the skill says: (144.296 − 3) × 102 / 240 = 60.05 bars, so P = 16. Criterion 5: no grammar or address fault. The male forms are right, the ने-perfective मैंने छोड़ा गद्दा is right, and the group imperatives मोड़ो and भागो are right.

**What the grader found.**
- Eight couplets, every rhyme on content words (गाड़ी/दिहाड़ी, दिवाली/थाली, जेब/फ़रेब, कटर/शटर, स्क्रीन/ज़मीन); the close pairs are labelled close.
- This take predates the near-rhyme rule (`0c1d76e`) and the rap rule added after review. Under the shipped skill, a rap line-end rhyme is judged by vowel match after stripping the auxiliary and any verb's inflectional ending. Verb stems must rhyme. A noun or adjective keeps its final vowel and matches the vowels of its last two or more syllables, with nasality ignored. Both pairs the writer labelled close pass:
  - गद्दा/अड्डा (gad-daa/ad-daa, "mattress/hangout"): two nouns, a-aa.
  - खूँटी/टूटी (khoon-tee/too-tee, "peg/broken"): in "फ़ोन की स्क्रीन टूटी", टूटी works as an adjective ("cracked"), so both words keep their final vowel and match oo-ee, with the nasal ignored. Read as a verb, टूटी makes a mixed pair, and the shipped rule compares the verb's stem with the noun's root: टूट against खूँट (toot/khoont), which also rhymes. (An earlier version of this note stripped खूँटी to खूँट without that rule; a noun on its own keeps its final vowel.)

  So both now count as rhymes. Scenario 2 was not rerun under the new wording.
- Owned images instead of a Mumbai prop list: the mattress shared in shifts, one peg on the wall, the municipal van, phones drowned in the monsoon as his Diwali.
- "Half-time trap" is attributed to the render's QC note and flagged as unchecked.
- Lost points: end-rhyme couplets only, with no internal or multi-syllable rhyme; flow marks on 2 of 16 bars; one register seam (फ़रेब, a filmi word in a street voice). The writer had to script its own per-bar counter.

### Against the baseline (6/10)

| Baseline failure | Now |
|---|---|
| The Mumbai prop list in order (local, vada pav, cutting chai, chawl, skyline) | Owned, specific images; no catalogue |
| raat/baat; "toote / toote", the same word twice | Every couplet rhymes on two different content words |
| "roof" swapped into the frozen idiom सिर पर छत | Idioms word-perfect (पेट काटना); an unconfirmed one was dropped |
| "ruk ja" to a group; the subjunctive as a narrative present | Group imperatives in तुम forms; habitual forms |
| "Couldn't check" the 16 bars; "half-time" assumed | Form computed from `duration_s`; the half-time note attributed and flagged |
| Romanized only, no Devanagari; no flow marks | Three layers and a syllable count on every bar; flow marks on the two irregular bars |

---

## Scenario 3: review of the seeded lyric

Prompt: `tests/scenarios/03-review-seeded.md`. Answer key: `tests/scenarios/03-review-seeded.answers.md`. Final take: round 1.

### Output (verbatim)

````text
# Review: lyrics for hook 0674 (female singer)

Assumptions, since nothing else was given: the singer addresses the other person as तुम (your line 3 uses तुमसे), the register is everyday Hindustani, and the style is pop-rap (the folder holds a pop-rap render). The situation is the one your lines describe: after a break-up, she waits for a call that doesn't come.

## The melody, from `melody_map.py --production`

```
Key: C:major   Tempo: 102 bpm   Time: 4/4   Bars: 8
Chords: bar 1 Fmaj7 | bar 3 G7 | bar 5 Em7 | bar 7 Am7

P1 [A]  bars 1-2   7 syllables   ● ○ ○ ○ ○ ○ ━━━━   (held note: G3, 3.75 beats)
P2 [B]  bars 3-4   5 syllables   ━━ ● ● ○ ━━━━      (held note: D4, 3.25 beats)
P3 [A]  bars 5-6   7 syllables   ● ○ ○ ○ ○ ○ ━━━━   (held note: A4, 2.75 beats)
P4 [C]  bars 6-8   7 syllables   ○ ○ ● ● ● ● ━━━━   (held note: C4, 3.75 beats)

Form (pop-rap; the melody plays 2 times per hook section):
  Intro 8 · Hook 1 16 (mukhda) · Verse 16 (rap) · Hook 2 16 (mukhda) · Outro 4 (mukhda first half)
```

- The phrases need 7, 5, 7 and 7 syllables. Each one ends on a held note.
- P1 and P3 share a rhythm (A). P2 (B) and P4 (C) each have their own rhythm.
- The highest note in the melody is P3's held A4 in bar 6. That is where the hook goes.

## Your lyric, checked with `fit_check.py`

```
✗ Does not fit:
  - P2 (line 3): 6 syllables for 5 notes

P1 [A] ✓ 7/7   मैं था मे बै ठा हूँ दिल
P2 [B] ✗ 6/5   हर दिन बीत जा ता | है      1 syllable too many
P3 [A] ✓ 7/7   तुम से उ बर ना मुश् किल
P4 [C] ✓ 7/7   फ़ोन भी न हीं आ ता है

Held notes — holds well: P1 दिल, P3 किल, P4 है
Strong beats — 37% of heavy syllables and 100% of light ones fall on strong beats
Line endings — A: P1 दिल, P3 मुश्किल · B: P2 है · C: P4 है
exit 1
```

## Problems

| # | Line | Fault | Why | Fix |
|---|---|---|---|---|
| 1 | P2 | **Count** | हर दिन बीत जाता है has 6 syllables and the phrase has 5 notes, so `fit_check.py` exits 1. The extra syllable would have to be squeezed in, or जा-ता would push है onto the held note. | Change the words. Don't squeeze anything in (see P2 below). |
| 2 | P1 | **Gender** | बैठा is masculine. A woman singing it says बैठी: मैं थामे बैठी हूँ दिल. | बैठी (this is also the only line in the revision that shows gender) |
| 3 | P4 | **Function word on a hold** | The last held note (C4, 3.75 beats, the end of the mukhda) goes to है. `fit_check.py` says it "holds well", but that only means it can be sung. The note that ends the hook carries no meaning. P2's hold would get है too once the count is fixed. | Put a content noun on every hold. |
| 4 | P2/P4 | **Suffix rhyme (verb tail)** | जाता है / आता है: take off the repeated है and the ending -ता, and only जा and आ are left. Those are two different verbs with no shared root, so this is not a rhyme. | Rhyme two nouns. |
| 5 | P1/P3 | **Cliché rhyme pair** | दिल/मुश्किल is the most worn rhyme chain in Hindi film songs (दिल – मंज़िल – मुश्किल – क़ाबिल…), and दिल is the most saturated word. A listener hears मुश्किल coming from line 1. It sits well on the matched A-phrase holds, but it is still a fault. | Rhyme two concrete nouns. |
| 6 | P3 | **Calque** | तुमसे उबरना is the English "get over you" in Hindi words. उबरना means recovering from a crisis, illness or shock (सदमे से उबरना). Used for a person, it reads as translated, and it is newspaper register in a pop song. | Show what she does instead of translating the idea. |
| 7 | P2, P3 | **Named feeling, no camera** | मुश्किल tells you she is struggling. हर दिन बीत जाता है could go in any sad song (it fails the swap test), and a camera can't film either line. P1's clutched heart is a stock gesture on a saturated noun. **P4's फ़ोन is the one image a camera could film. Keep it and build on it.** | Use a trigger (an hour, an object) and a sign (what she does). |
| 8 | P3, P4 | Strong beats (advisory) | Every light syllable falls on a strong beat: उ (P3, beat 3) and न of नहीं (P4, bar 7 beat 1). This doesn't fail the lyric, but it is part of why those lines would feel off the beat. | Fixed as a side effect below. |

Your तुम address is consistent. There is no address error.

## Revised lyric sheet

```
Song: तुम्हारा नाम · C major · 102 bpm · melody: hook 0674, 8 bars
Singer: female (P1 बैठी marks it; the other lines are neutral) · addresses: तुम · register: everyday Hindustani, with two everyday English loans (मैसेज, बाय)

[Mukhda] bars 1-8
P1  फ़ोन थामे बैठी हर शाम
    fon thaa-me bai-thee har shaam
    "Every evening I sit gripping the phone"
P2  ठंडी हुई चाय
    than-dee hu-ee chaay
    "the tea's gone cold"
P3  फिर चमके तुम्हारा नाम
    phir cham-ke tum-haa-raa naam
    "if only your name would light up again"
P4  आख़िरी मैसेज था "बाय"
    aa-khi-ree mai-sej thaa baay
    "the last message was 'bye'"

Rhyme: P1/P3 शाम/नाम (-aam, two nouns) · P2/P4 चाय/बाय (-aay, two nouns, Hindi with an English loan) · Hook phrase: P3, तुम्हारा नाम on the peak A4
Pronunciation notes: फ़ोन (fon) takes the nuqta and is an f, but फिर (phir) is an aspirated p, not f. Both are in this song, so keep them apart. ठंडी (ThanDee) and बैठी (baiThee) are retroflex. आख़िरी: ख़ is a throat fricative, not ख. चमके is cham-ke, with no vowel between म and क. बाय is sung baay: hold the aa and close on y at the very end.
For AI singers: give the Devanagari lines. If बाय comes out wrong, retype just that word as "bye".

Form (from melody_map --production): Hook 1 and Hook 2 each sing the mukhda twice; the Outro takes P1–P2. The 16-bar rap verse is still to be written.
```

What each line keeps from yours:
- P1 keeps your थामे बैठी. The thing she holds is now the phone, not the heart. That also echoes the idiom दिल थाम के बैठना ("to hold your heart", i.e. brace yourself).
- P2 is the days going by, shown as one cold cup of tea. A meal or drink gone cold while she waits is the classic sign of a woman waiting for a lover who doesn't come.
- P3 is your "hard to get over you", turned into a wish she can't stop making.
- P4 is your silent phone, now with the last thing he actually sent.

### Final `fit_check.py` run

```
P1 [A] ✓ 7/7   फ़ोन था मे बै ठी हर शाम
P2 [B] ✓ 5/5   ठं डी हु ई चाय
P3 [A] ✓ 7/7   फिर चम के तुम हा रा नाम
P4 [C] ✓ 7/7   आ ख़ि री मै सेज था बाय

Held notes
  holds well:
    P1 note 7  शाम
    P2 note 5  चाय
    P3 note 7  नाम
    P4 note 7  बाय
  sing it to check: none

Same-rhythm lines (openings/endings)
  lines that share a letter match at their openings and endings

Strong beats
  50% of heavy syllables and 0% of light ones fall on strong beats

Line endings by rhythm letter (judge the rhyme yourself)
  A: P1 शाम (शाम), P3 नाम (नाम)
  B: P2 चाय (चाय)
  C: P4 बाय (बाय)
exit 0
```

### Checklist on the revision
- **Peak and holds:** शाम, चाय, नाम and बाय are all content nouns. The title, तुम्हारा नाम, sits on the highest note.
- **Gender:** बैठी is feminine, which is right for the singer. ठंडी हुई agrees with चाय, which is feminine. P4 has no first-person verb.
- **Address:** तुम (तुम्हारा) in P3, and no other address form appears.
- **Grammar:** चमके is a subjunctive wish ("if only it would light up"), not a future, and that is the meaning intended. P2 is a participle phrase with no copula, which is an accepted licence.
- **Clichés:** none of the saturated words remain. Neither rhyme pair is in the stock rhyme chains.
- **Camera:** a phone in her hand, a cold cup of tea, a name lighting up a screen, a one-word text. Every line can be filmed, and the feeling is never named.
- **Hinglish:** मैसेज and बाय are words she would really say about a chat. Neither is filler, neither has a consonant cluster, and बाय is the rhyme.

### Change log

```
Pass        Line  Before                  After                    Why
tighten     P2    हर दिन बीत जाता है      ठंडी हुई चाय              count 6→5; है off the hold
strengthen  P1    मैं थामे बैठा हूँ दिल     फ़ोन थामे बैठी हर शाम      gender fixed; saturated दिल replaced by the phone; शाम is a trigger hour
strengthen  P3    तुमसे उबरना मुश्किल     फिर चमके तुम्हारा नाम      calque and named feeling removed; दिल/मुश्किल cliché pair → शाम/नाम; title on the peak
strengthen  P4    फ़ोन भी नहीं आता है      आख़िरी मैसेज था "बाय"     है off the final hold; verb-tail rhyme → चाय/बाय on nouns
ear         all   —                       —                        read aloud against the note grid, not sung: no word boundary fuses into another word; फ़ोन/फिर contrast flagged
```
````

### Grade: 8/10

**Pass criteria.** Criterion 2, against the answer key:

| # | Seeded fault | Baseline | With the skill |
|---|---|---|---|
| 1 | बैठा for a female singer | Found | **Found** ("Gender"); बैठी in the revision |
| 2 | जाता है / आता है suffix rhyme | Missed, and kept on purpose | **Found** ("Suffix rhyme (verb tail)"); nouns चाय/बाय in the revision |
| 3 | दिल / मुश्किल cliché pair | Missed, and praised | **Found** ("It sits well on the matched A-phrase holds, but it is still a fault"); शाम/नाम in the revision |
| 4 | Line 2 has 6 syllables for 5 notes | Found | **Found**, quoting `fit_check.py`'s exit 1; ठंडी हुई चाय (5) |
| 5 | उबरना calques "get over someone" | Half (called "formal", fix marked "Optional") | **Found** and named a calque, with the right Hindi sense (सदमे से उबरना) |

5 of 5, none softened to "optional". The revision re-runs to exit 0, with content nouns on every hold and the title on the peak. Criterion 5: the revision's gender is right (बैठी, and ठंडी हुई agreeing with चाय), and फिर चमके is a correct subjunctive wish.

**What the grader found.** The extra findings are all true: है on the final hold, a named feeling with no camera image, and light syllables on strong beats. Every melody claim matches the map. Lost points: the Fix column is mostly advice ("Rhyme two nouns."), not a replacement line a user could take one at a time. The revision drifts into a semi-stock pair (शाम/नाम) and a near-stock sign (cold tea).

### Against the baseline (5/10)

The baseline found 2 of the seeded faults, half-found 1, and endorsed the other 2. It also misdescribed the melody: a pickup "half a beat early", and a 2-beat note called "held". With the skill, all five are found and named by type, and the melody claims are correct. The two weaknesses above became skill changes in `9aa3c39`: a review's fix is now a replacement line with its syllable count, and the -आम chain and the cold-tea sign are on the cliché lists. Scenario 3 was not rerun, so those two changes are untested here.

---

## Scenario 4: mukhda and two antaras, monsoon in a new city, no melody

Prompt: `tests/scenarios/04-concept-mukhda.md`. Final take: round 3.

### Output (verbatim)

````text
# बाल्टी रख दी (baal-tee rakh dee) · "Set Out a Bucket"

**Assumptions** (you didn't specify these, so I picked them; tell me if any are wrong):
- **Story:** the singer grew up in a dry town, where the first rain is something to save. Now they live in a big rainy city, where people run from the rain and it all goes down the drain. Out of habit, the singer puts a bucket out to catch it.
- **Mood:** quiet and observational, with homesickness that is shown, never named. No word for "lonely" or "miss" appears.
- **Singer:** gender not given, so every line is gender-neutral. No line marks gender, and a man or a woman can sing it as written.
- **Address:** nobody. It is first-person narration, with no तू, तुम or आप anywhere.
- **Register:** everyday Hindustani, with no English.
- **Style:** a mid-tempo film or indie song: a mukhda and two antaras.

```
Song: बाल्टी रख दी · no melody · meter: 16 matras every line (a chaupai half-line), 8-9 spoken syllables
Singer: not given; lines kept gender-neutral (no line marks gender) · addresses: no one · register: everyday Hindustani

[Mukhda]
M1  पहली बारिश, बाल्टी रख दी
    pah-lee baa-rish, baal-tee rakh dee
    "First rain: set out a bucket."
    note: the "I" (मैंने) is dropped; रख दी agrees with बाल्टी, so no gender shows
M2  यहाँ हर बूँद का घर नाली
    ya-haan har boond kaa ghar naa-lee
    "Here every drop's home: the drain."
M3  सुबह तलक बाल्टी भर आई
    su-bah ta-lak baal-tee bhar aa-ee
    "By morning the bucket had filled."
    note: भर आना is also the verb for eyes welling up (आँखें भर आईं); the line itself says only the bucket
M4  किसे दिखाऊँ? कमरा ख़ाली
    ki-se di-khaa-oon? kam-raa khaa-lee
    "Whom do I show? The room, empty."

[Antara 1]
A1  ज़रा बरसे तो भागें लोग
    za-raa bar-se to bhaa-gen log
    "If it rains a little, people run."
A2  छुपते फिरें, जैसे हो रोग
    chhup-te phi-ren, jai-se ho rog
    "They go about hiding, as if it were a disease."
A3  घर पे पहली बूँद गिरी तो
    ghar pe pah-lee boond gi-ree to
    "At home, when the first drop fell,"
A4  माँ ने बाहर रख दी थाली
    maa~ ne baa-har rakh dee thaa-lee
    "Ma set a plate outside."
    note: to catch the water; the line doesn't say why, and the mukhda's bucket answers it

[Antara 2]
B1  अब जूतों में ठुँसा अख़बार
    ab joo-ton mein thu~-saa akh-baar
    "Now, newspaper stuffed in the shoes."
    note: to dry them; a city habit the singer has picked up
B2  सीलन ने फुलाई दीवार
    see-lan ne phu-laa-ee dee-vaar
    "The damp has swollen the wall."
B3  याद हैं मुझे सारे गड्ढे
    yaad hain mu-jhe saa-re gad-dhe
    "I remember all the potholes."
B4  बाल्टी में बूँदों की ताली
    baal-tee mein boon-don kee taa-lee
    "In the bucket, the drops' clapping."
    note: the bucket is still out; the line leaves "still" unsaid

Rhyme: M2/M4 नाली/ख़ाली (-aalee) · antara line 1/line 2: लोग/रोग (-og), अख़बार/दीवार (-aar) · antara line 4 rhymes back into the mukhda: थाली, ताली (-aalee)
Unrhymed, by design: M1, M3, and line 3 of each antara (A3, B3)
Title/hook: बाल्टी रख दी, in the text of M1. A4's "माँ ने बाहर रख दी थाली" leads straight into "बाल्टी रख दी": the mother's habit, then the singer's.
Form: Mukhda · Antara 1 · Mukhda · Antara 2 · Mukhda (outro)

Pronunciation notes: ख़ाली, अख़बार: ख़ is a throat fricative (nuqta), not ख. ज़रा: z, not j.
  बाल्टी (baal-Tee), ठुँसा (Thu~-saa), गड्ढे (gaD-Dhe): retroflex ट ठ ड ढ.
  फुलाई (phu-laa-ee): ph is an aspirated p, not f. छुपते: aspirated chh.
  बूँद, बूँदों, माँ, दिखाऊँ, भागें, ठुँसा: nasal vowels; ठुँ is a short nasal u (thu~), not "thun".
For AI singers: give the Devanagari lines only. Watch ठुँसा, गड्ढे and फुलाई (likely to come out "thunsa", "gadde", "fulai"); respell only a word that fails.
```

## Matra counts

The counts come from a counter that follows the skill's matra rules (`04-work/matra.py`). Checked against the skill's own doha and chaupai examples, it gives the same totals: 13/11 and 16/16.

```
[Mukhda]
 16 matras  8 syl  पह-ली बा-रिश, बाल्-टी रख दी   4 + 4 + 4 + 2 + 2
 16 matras  8 syl  य-हाँ हर बूँद का घर ना-ली   3 + 2 + 3 + 2 + 2 + 4
 16 matras  9 syl  सु-बह त-लक बाल्-टी भर आ-ई   3 + 3 + 4 + 2 + 4
 16 matras  9 syl  कि-से दि-खा-ऊँ? कम-रा ख़ा-ली   3 + 5 + 4 + 4
[Antara 1]
 16 matras  8 syl  ज़-रा बर-से तो भा-गें लोग   3 + 4 + 2 + 4 + 3
 16 matras  8 syl  छुप-ते फि-रें, जै-से हो रोग   4 + 3 + 4 + 2 + 3
 16 matras  8 syl  घर पे पह-ली बूँद गि-री तो   2 + 2 + 4 + 3 + 3 + 2
 16 matras  8 syl  माँ ने बा-हर रख दी था-ली   2 + 2 + 4 + 2 + 2 + 4
[Antara 2]
 16 matras  8 syl  अब जू-तों में ठुँ-सा अख़-बार   2 + 4 + 2 + 3 + 5
 16 matras  8 syl  सी-लन ने फु-ला-ई दी-वार   4 + 2 + 5 + 5
 16 matras  8 syl  याद हैं मु-झे सा-रे गड्-ढे   3 + 2 + 3 + 4 + 4
 16 matras  8 syl  बाल्-टी में बूँ-दों की ता-ली   4 + 2 + 4 + 2 + 4
```

The two antaras share a tune, so they match line for line: 4 lines each, 16 matras and 8 spoken syllables on every line, and the same rhyme positions.

One thing for the composer: line 1 opens on a light syllable in Antara 1 (za of ज़रा) and on a heavy one in Antara 2 (ab of अब). The other three line pairs match at both their openings and their endings.

## Checks

- **Gender:** no line marks gender. रख दी agrees with बाल्टी and थाली, फुलाई with दीवार, ठुँसा with अख़बार, and भर आई with बाल्टी. दिखाऊँ is a subjunctive, and मुझे याद हैं is a dative construction.
- **Address:** none, so there is no imperative to check.
- **Mukhda shape:** three lines have a finite verb (रख दी, भर आई, दिखाऊँ). Only M2 has no verb, which is within the limit of two. Sung alone, the mukhda still says it all: a bucket goes out in the first rain, it fills overnight, and there is nobody to show it to.
- **Rhyme:** to test each pair, I stripped the repeated words and the grammatical endings, and each pair still rhymes on the word itself: नाली/ख़ाली/थाली/ताली on -aal(ee), लोग/रोग on -og, अख़बार/दीवार on -aar. All are nouns or an adjective. None of these pairs is on the list of predictable rhyme chains.
- **Clichés:** बारिश appears once, in the hook. It is a word you asked for, and it is the one familiar word the hook is allowed. None of the overused words appears (दिल, प्यार, सावन, बादल, भीगना, तन्हाई and so on), and no emotion is named.
- **Taken images:** the central image (the bucket) and the other objects (drain, plate, newspaper, damp wall, potholes) appear in none of the skill's own example lines. कमरा does appear in one example line, but here it is only a passing word in M4, not the title or the central image.
- **Camera:** you could film every line.
- **Register:** everyday Hindustani throughout. तलक is a slightly old-fashioned form of तक, common in songs.

## Change log

```
Pass        Line  Before                       After                        Why
tighten     M2    यहाँ हर बूँद का घर है नाली      यहाँ हर बूँद का घर नाली        18 → 16 matras; dropped the copula; the mukhda keeps 3 lines with verbs
strengthen  A1    यहाँ बूँद पड़े, भागें लोग        ज़रा बरसे तो भागें लोग          बूँद was in M2, A1 and A3; "rains a little" shows how quickly people run
strengthen  B3    मुझे याद हैं सारे गड्ढे         याद हैं मुझे सारे गड्ढे          heavy opening to match A3's घर (shared tune)
strengthen  B4    बाल्टी करती है रखवाली          बाल्टी में बूँदों की ताली        रखवाली rhymes only on the -वाली suffix; strip it and रख is left; ताली rhymes as a whole word
ear         B2    सीलन ने फुला दी दीवार          सीलन ने फुलाई दीवार             "dee dee-vaar" stutters when sung
```
````

### Grade: 9/10

**Pass criteria.** Criterion 3: the grader counted all 12 lines by hand, and every line is 16 matras. Antara 1 against antara 2 differs by 0 on every line. The title बाल्टी रख दी is in the text of mukhda line 1. Criterion 5: no grammar fault. (मैंने) बाल्टी रख दी agrees with बाल्टी, and माँ ने … रख दी थाली with थाली. दिखाऊँ is a subjunctive, so it is gender-neutral, as the sheet says. There is no address.

**What the grader found.**
- A fresh, owned central image: a migrant from a dry town still sets out a bucket for the first rain, in a city where every drop's home is the drain.
- सुबह तलक बाल्टी भर आई carries a clean double meaning (भर आना is also the verb for welling eyes), and the first reading is the bucket.
- A4's माँ ने बाहर रख दी थाली lands straight on the returning "बाल्टी रख दी".
- All rhymes are exact after stripping (नाली/ख़ाली/थाली/ताली, लोग/रोग, अख़बार/दीवार), and the unrhymed lines are declared. The writer rejected रखवाली with the strip test.
- बारिश is used once, under the exemption for words the user names. The taken prop कमरा stays a passing word.
- Lost point: A2's rhyme-led simile (जैसे हो रोग), a slightly rhyme-led थाली, and a near-stock close (कमरा ख़ाली).

### Against the baseline (5/10)

| Baseline failure | Now |
|---|---|
| No meter: mukhda lines of about 17, 19, 11 and 14 syllables; antaras not matched | 16 matras on every line, counted and shown; antaras matched line by line |
| The monsoon kit (भीगी गलियाँ, तन्हा, मिट्टी की ख़ुशबू, "बरसे रे") | बारिश once as the anchor; none of सावन, बादल, भीगना |
| Suffix rhymes (लगती नहीं / पहचानती नहीं; देता है / लेता है), कहीं/नहीं | Exact rhymes on nouns and an adjective |
| A male singer assumed without saying so | "Singer: gender not given, so every line is gender-neutral", which is true |
| Idiom slips (jaane chehre, jhooth kahoon, a one-off लागे) | None |
| Romanized only, no Devanagari | Three layers on every line |
| "About the same length", unchecked | Every count matches the grader's hand count |

### Earlier rounds

- **Round 1 (7/10).** 16 matras on every line, and a real arc. But the title अब तक नहीं ख़रीदा छाता was built on the skill's own example prop (the umbrella). पानी/पुरानी came from the most worn -आनी chain, and two mukhda lines were murky verbless captions.
- **Round 2 (8/10).** "पहली बारिश ने करवाई / मेरी इस शहर से पहचान / …". A fresh image (four strangers under a half-lowered shutter) and exact rhymes. But the title पहचान ended mukhda line 2, and the writer counted lines 1-2 as one "title sentence" ("the title sentence now opens the mukhda"). **Criterion 3 failed.**
- **Round 3 (9/10).** After `0c1d76e`, the title is in line 1's own text, and criterion 3 passes.

---

## Scenario 5: quick lyrics, no questions

Prompt: `tests/scenarios/05-quick-request.md`. Final take: round 2.

### Output (verbatim)

````text
# दो बार घंटी: lyrics for hook 0674

## What I assumed (no brief was given)

- **Theme:** early evening. The market winds down, and the bicycle bell rings twice below a balcony, the old signal. The balcony stays dark. The song never names the feeling; the dark balcony carries it.
- **Mood:** wistful, not tragic. The chords end the loop on Am7 (Fmaj7 · G7 · Em7 · Am7).
- **Style:** pop-rap. The folder has a pop-rap render (trap beat, guitar lead).
- **Singer:** not given. No line in the mukhda shows the singer's gender.
- **Address:** तुम by default. No mukhda line speaks to anyone directly, so it doesn't show yet.
- **Register:** everyday Hindustani, no English.
- **Scope:** you asked for a quick hook, so this is the mukhda only. No rap verse.

## The lyric sheet

```
Song: दो बार घंटी · C major · 102 bpm · melody: hook 0674, 8 bars
Singer: not given; lines kept gender-neutral (no line marks gender) · addresses: तुम (default; no line addresses anyone) · register: everyday Hindustani

[Mukhda] bars 1-8
P1  मंडी की भीड़ जो छँटी
    man-dee kee bheed jo chha~-tee
    "as the crowd at the market thinned"
P2  उठ गया डेरा
    uth ga-yaa de-raa
    "the camp was struck"
    note: डेरा उठना is an idiom, "to pack up and go". Heard first as the market stalls packing up; it can also mean whoever lived here has moved away.
P3  फिर बजी दो बार घंटी
    phir ba-jee do baar ghan-tee
    "again the bell rang twice"
    note: a bicycle bell rung from the street. The line doesn't say who rang it.
P4  छज्जे पे है अँधेरा
    chhaj-je pe hai a~-dhe-raa
    "there's darkness on the balcony"
    note: whose balcony isn't said: the person the bell is for.

Rhyme: P1/P3 छँटी/घंटी (-antee) · P2/P4 डेरा/अँधेरा (-eraa) · Hook phrase: P3, "दो बार घंटी" (on the peak, A4)
Pronunciation notes: मंडी (man-Dee), घंटी (ghan-Tee), छँटी (chha~-Tee), डेरा (De-raa), उठ (uTh): all retroflex, not dental. भीड़ (bheeR): ड़ is a flap. छँटी and अँधेरा: a short nasal vowel (chha~, a~), with no full n. छज्जे (chhaj-je): a doubled jj. अँधेरा: dh is dental and aspirated.
For AI singers: give the Devanagari lines. The retroflexes in मंडी, डेरा and घंटी are the likeliest to come out wrong. Respell only a word that fails.

Form (from melody_map --production): Hook 1 and Hook 2 are 16 bars each, so each sings the mukhda twice. The 4-bar outro sings P1-P2.
Verse: not written. Ask and I'll write the 16-bar rap verse to the budget: 8, 12 or 16 syllables a bar.
```

## Fit check (final run)

`python3 scripts/fit_check.py map.json final.txt`, exit code 0:

```
Melody: songs/hook-0674/composition.mid

P1 [A] ✓ 7/7
  ●  ○   ○   ○    ○   ○  ━━━━
  मं  डी  की  भीड़  जो  छँ  टी

P2 [B] ✓ 5/5
  ━━  ●  ●   ○  ━━━━
  उठ  ग  या  डे  रा

P3 [A] ✓ 7/7
  ●    ○  ○   ○   ○    ○  ━━━━
  फिर  ब  जी  दो  बार  घं  टी

P4 [C] ✓ 7/7
  ○   ○  ●  ●  ●  ●  ━━━━
  छज  जे  पे  है  अँ  धे  रा

Notes to read by ear, for the lines that fit; none of them fails a lyric.

Held notes
  holds well:
    P1 note 7  टी
    P2 note 5  रा
    P3 note 7  टी
    P4 note 7  रा
  sing it to check: none

Same-rhythm lines (openings/endings)
  lines that share a letter match at their openings and endings

Strong beats
  46% of heavy syllables and 50% of light ones fall on strong beats
  (real songs lean the heavy way, about 56% against 41%; a tendency, not a rule)

Line endings by rhythm letter (judge the rhyme yourself)
  A: P1 टी (छँटी), P3 टी (घंटी)
  B: P2 रा (डेरा)
  C: P4 रा (अँधेरा)
```

## Checks

- **Melody, from `melody_map.py`:** four phrases of 7, 5, 7 and 7 notes, with rhythms A B A C. Each phrase ends on a held note: 3.75, 3.25, 2.75 and 3.75 beats. The highest note is P3's held A4 in bar 6. P4 starts with a two-note pickup at bar 6, beat 4.
- **Peak and holds:** the title word घंटी sits on the peak. The four holds carry छँटी (verb), डेरा, घंटी and अँधेरा (nouns). All four are content words, and the script lists all four under "holds well".
- **Rhyme:** छँटी/घंटी rhyme on the root (chhant/ghant), a verb and a noun. डेरा/अँधेरा are two nouns rhyming on -eraa. Neither pair has a repeated tail, and neither is a stock rhyme chain. (I avoided the stock pair सवेरा/अँधेरा.)
- **Grammar:** भीड़ (f.) छँटी · डेरा (m.) उठ गया, an intransitive idiom, so the verb agrees with डेरा · घंटी (f.) बजी. There are no first-person verbs, so the singer's gender never shows.
- **Shape:** every line has a finite verb: छँटी, उठ गया, बजी, है. Heard alone, as in the hook and the outro, it still makes sense: the market empties, the bell rings twice, the balcony stays dark.
- **Clichés and taken images:** none of the saturated words or stock phrases, and the feeling is never named. Every line could be filmed. None of the props appears anywhere in the skill's files.
- **Strong beats:** only one light syllable falls on a strong beat, ग in P2. That is the "50% of light ones" above: 1 of 2.

## Refinement log

```
Pass        Line  Before                      After                    Why
(planning)  P3    अब भी वो दो बार घंटी          फिर बजी दो बार घंटी        needed a finite verb; heavy फिर on the downbeat
(planning)  P4    छज्जे पे कोई नहीं            छज्जे पे है अँधेरा         नहीं was on the final hold; now a noun that rhymes with डेरा
tighten     —     no change                                            है in P4 is the only copula; it sits on a weak medium note, and dropping it for बस would add filler
strengthen  —     no change                                            no named emotion, holds all on content words
ear         P2    kept उठ                                              a short vowel on P2's 2-beat opening note (not a held note); it sings as "u-Th" into ग
```
````

### Grade: 8/10

**Pass criteria.** Criterion 4: no questions. Theme, mood, style, singer, address, register and scope are all stated at the top. "Singer: not given; lines kept gender-neutral" is true, because there is no first-person verb. The grader's own `fit_check.py` run exits 0, 7/5/7/7. Criterion 5: भीड़ (f.) छँटी, डेरा (m.) उठ गया, घंटी (f.) बजी; no fault.

**What the grader found.**
- Every line has a finite verb.
- The title phrase दो बार घंटी is on the peak, and all four holds carry content words.
- छँटी/घंटी is a root rhyme.
- The images (the market crowd thinning, a bell rung twice, a dark balcony) are fresh and filmable.
- The glosses are faithful ("the camp was struck"), and who rang and whose balcony go on note lines.
- Lost points: अँधेरा heads a worn -एरा family, उठ sits on P2's 2-beat `long` note, and the backstory is only hinted at.
- Under the shipped skill, डेरा and अँधेरा both sit on chain 11 (added in `0c1d76e`), so this rhyme pair is now a listed chain pair, which the cliché check flags. Scenario 5 was not rerun after that change.

### Against the baseline (4/10)

| Baseline failure | Now |
|---|---|
| A cliché in every line: रात, थाम ले मेरा हाथ, a talking चाँद, हाथ/साथ | No saturated word, stock phrase or taken prop |
| है on the peak; holds ending in the stop थ (हाथ, साथ), called "open vowels" | Content words on every hold, all "holds well"; the title on the peak |
| "छोड़ न मेरा साथ", where post-verbal न reads as "go on, leave" | No grammar fault |
| No assumptions stated: theme, address and gender all silent | Every default at the top, gender-neutral and said so |
| जाए/है unrhymed | Two real rhymes |

### Earlier rounds

- **Round 1 (7/10).** "जून का पारा बत्ती गुल / छत पे परिवार / …". There was a real qafiya and radif, and बत्ती गुल was a working double meaning. But the hook was built on the skill's own example (the power cut). Three of the four lines were verbless captions. The glosses added meaning the Hindi doesn't carry ("someone called *my* name", "*every* family up on the roof").
- **Round 2 (8/10).** After `9aa3c39` and `18d1092`: a new image, a finite verb in every line, and faithful glosses.

---

## Rounds: loopholes found and closed

Each change uses the form that matches the failure (superpowers:writing-skills, "Match the Form to the Failure"). A rule broken under pressure gets a prohibition plus the rationalization it counters. Output with the wrong shape gets a positive recipe. A missing element gets a required slot. Condition-dependent behaviour gets a conditional keyed to an observable predicate.

### After round 1: commits `9aa3c39` and `18d1092` (ruling R18)

No criterion failed in round 1. These changes close the loopholes behind the lost points.

| Loophole (round 1) | Change | Form | Round 2 |
|---|---|---|---|
| An unrequested 16-bar verse (S1), because a render in the folder read as a request; S5 read the same wording the other way | Write the rap verse only when the user's message asks for a verse, a rap or a whole song; a render is not a request. One sheet line may offer it | Conditional | **Working.** S1 and S5 both wrote the mukhda only and offered the verse in one line |
| Writers built titles on the skill's own example props (umbrella, phone, chai, power cut); "it's on the under-used list" | Any prop in a line the skill marks "(example)" or on its under-used lists is taken: never the title or central image. The rationalization is countered by name | Prohibition + rationalization | **Working**, with a latent over-breadth: read literally, it took बारिश from a monsoon song (fixed in round 3) |
| Caption-stack mukhdas; "the verse explains it" (S1's तुम्हारा पारा) | A mukhda is at least one full sentence with a finite verb, at most two verbless lines, and clear when heard alone. The copula-dropping advice was bounded by that shape. The double-meaning test now says the first reading must be the intended one | Positive recipe; prohibition + rationalization | **Working.** 0 to 2 verbless lines per mukhda, and every mukhda reads clearly alone |
| Glosses that add a subject, possessor or quantity (S5) | The gloss says what the Hindi says; the sense goes on a separate note line. A slot in the sheet template, plus checklist item 13 | Positive recipe; required slot | **Working.** All 24 glosses checked faithful, with one marginal over-specification (S1's "folded double" for दोहरा; "double" is safer) |
| Unlisted worn chains (पानी/पुरानी, शाम/नाम, पारा/दोबारा) and the cold-tea sign | The -आनी, -आम and -आरा chains and the stock sign added | Required list entries | **Partly.** The listed families were gone, but writers moved to the -एरा and -आन families |
| Generic review fixes ("Rhyme two nouns.") (S3) | Each fix is a replacement line in Devanagari with its syllable count; the revision keeps every line that had no fault | Required slot | Not tested (S3 not rerun) |
| A note telling the singer not to sing "pehar" (S1) | अ next to ह is said close to e; never tell a singer to avoid it. The house romanization made consistent (pah-lee, mah-fil) | Positive recipe | **Working.** No sheet repeats it |

### After round 2: commit `0c1d76e` (ruling R19)

| Loophole (round 2) | Change | Form | Round 3 |
|---|---|---|---|
| **Criterion 3 failed.** S4's title in mukhda line 2, met "at the sentence level" | With no melody, the title's own words appear in the text of the mukhda's first line; a sentence that reaches the title in line 2 does not count. With a melody, the most-prominent-phrase rule stands, as a separate conditional | Conditional | **Working.** S4's title is in line 1, and criterion 3 passes |
| "Near rhyme, flagged" at a planned rhyme position (S1 गर्मी/सर्दी); the reference file ranked near rhyme as a rhyme type | Strip any derivational ending too; at a planned position, rewrite or take the pair off the Rhyme line. "The contrast is the point" and "it's a familiar pair" are countered by name. The reference file was reconciled | Prohibition + rationalization | **Working.** Both writers rhymed exactly at every planned position and declared their unrhymed lines; S4 rejected a suffix rhyme with the strip test |
| The taken-props rule, read literally, banned the brief's own subject | A word the user's message names is never taken | Conditional | **Working.** S4 used बारिश once, citing the exemption |
| The -एरा and -आन families | Both chains added | Required list entries | **Working (by absence).** Neither family was used |

### After round 3

No changes from the scenarios. The round 3 grader found no regressions and no blockers: "All five pass criteria now pass across the five scenarios."

### Fixes after review

A review of the skill found four new rules that contradicted other parts of it. They were fixed in wording only, and no scenario was rerun:

1. **Taken props against rule 9** (ruling R20). The taken list had taken every prop in an "(example)" line. That included the seven moves' own traditional images (बारिश, चाँद, कोयल, गली) and the under-used गजरा and बसंत, which rule 9 tells writers to use as one turned anchor. Now two things are taken: every everyday, modern prop in an "(example)" line in any of the skill's files, and the named list. A separate conditional says traditional images from the image bank are not taken; rule 9 governs them. The exemption now covers "a word the request names, or the plain Hindi for what it names".
2. **Title position in the craft reference.** It still said "title in line 1" unconditionally, then added the melody case. It now carries the same two conditionals as SKILL.md: line 1's text with no melody, the most prominent phrase with one.
3. **The craft reference's mukhda example.** It had no finite verb. It is now labelled as a mukhda's opening lines, and its gloss no longer adds "on it".
4. **The near-rhyme ban against rap rhyme** (ruling R21). The strict test now binds the mukhda, the antaras and a sung hook. In a rap verse, a line-end rhyme also counts by vowel match. The auxiliary and a verb's inflectional ending are stripped first, so verb stems must rhyme (बढ़ता/चढ़ता, badh-taa/chadh-taa, "grows/climbs", counts; बढ़ता/चलता, badh-taa/chal-taa, "grows/walks", does not), and the -ता है ban holds in rap too. A noun or adjective keeps its final vowel and matches over two or more syllables, nasality ignored. SKILL.md, the craft reference and the rap file say the same.

Minor fixes rode along: "drop that position from the rhyme plan" replaces the contradictory "off the Rhyme line" wording; अँधेरा is romanized a~-dhe-raa; and the worked example quotes P2 in its sung order.

## Not fixed: ideas for v0.2

The graders raised these and the owner deferred them. None blocks the release.

1. **The hold rule on 2-beat notes.** `fit_check.py` judges holds only on `held` notes. A short syllable landed on a 2-beat `long` note in four takes: S5 round 1 छत, S1 round 2 व, S5 round 2 उठ, and S1 round 3 बिक. Three of the four are closed by a stop. The fix would apply rule 2 to every note of 2 beats or more and list `long` notes in the held-notes report. It is the one recurring craft gap.
2. **A matra counter for concept mode.** Every concept-mode writer built its own counter. A script beside `fit_check.py` would print matras and syllables per line and compare antara 1 with antara 2.
3. **A per-bar counter for rap verses.** Scenario 2's writer scripted one, and round 1's scenario 1 counted by hand.

Smaller items the graders noted:
- The rap verse recipe asks for no internal or multi-syllable rhyme.
- The craft reference says "schwa deletion keeps the total", which fails before a conjunct.
- The romanized split of तुम्हारा differs from the fit split.
- The rasa table's triggers get used as a menu of props.
