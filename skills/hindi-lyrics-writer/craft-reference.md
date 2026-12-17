# Craft reference: form, fit, meter, rhyme, register, grammar, alankar

This file is the working reference for writing a Hindi song line by line. It covers the shape of a film song (mukhda, antara, the line that leads back), how to write words to a melody that already exists using `scripts/melody_map.py` and `scripts/fit_check.py`, which classical meters to borrow when there is no tune yet, what counts as a real rhyme, how to pick a register, the grammar points that most often break, and the figures of speech (alankar) and how often films use them. Pronunciation, romanization and schwa deletion are in [pronunciation.md](pronunciation.md); images and clichés in [imagery-and-cliches.md](imagery-and-cliches.md); idioms in [idioms.md](idioms.md); Hinglish and rap in [hinglish-and-rap.md](hinglish-and-rap.md). All lines marked "(example)" were written for this file and are not from any song.

Contents:
1. [Song form](#song-form)
2. [Writing to a tune](#writing-to-a-tune)
3. [Meter for concept-only songs](#meter-for-concept-only-songs)
4. [Rhyme](#rhyme)
5. [Register](#register)
6. [Grammar](#grammar)
7. [Alankar](#alankar)

---

## Song form

**The classic film form.** A Hindi film song has a मुखड़ा (mukh-daa, "face"), the opening lines that return as a refrain, and two or three अंतरे (an-ta-re, "verses") on a different tune from the mukhda. The last line of each antara leads back into the mukhda ([Songs of Yore, "Where is the mukhada gone"](https://www.songsofyore.com/where-is-the-mukhada-gone-where-is-antara-gone/)). A blog anatomy of the form calls the mukhda the song's "face" that says briefly what it is about, and the antaras "the heart or the soul of the song", each expanding on it ([Apna Sangeet blog, 2008](https://musicalchords.blogspot.com/2008/10/clinical-view-of-hindi-cinema-song.html)). Hindi navgeet practice states the same shape as rules: one mukhda and two or three antaras, balanced line lengths so the song stays singable, and **the last line of each antara rhymes with the mukhda so the mukhda can come back** ([Hindi Wikipedia: नवगीत](https://hi.wikipedia.org/wiki/नवगीत)).

**The title usually sits in the mukhda's first line.** Classic examples where the title is the opening phrase: "Main Zindagi Ka Saath Nibhata Chala Gaya" (*Hum Dono*, 1961, Sahir Ludhianvi), "Aap Ki Nazron Ne Samjha" (*Anpadh*, 1962, Raja Mehdi Ali Khan), "Mera Kuchh Saamaan" (*Ijaazat*, 1987, Gulzar) ([Film Companion](https://www.filmcompanion.in/article/13-hum-dono-top-100-bollywood-albums); [madanmohan.in](https://madanmohan.in/html/Milestone-Films-Anpadh.html); [Wikipedia](https://en.wikipedia.org/wiki/Mera_Kuchh_Saamaan)). Departures exist (songs that open on the antara, songs with two refrains, free verse), and Songs of Yore lists them, but the title-first mukhda is the common film shape. The default layout below says where this skill puts the title.

**Default layout** (the order is sourced; the line counts are an inference, since no source gives a norm):
- MUKHDA: 2 to 4 lines, often repeated. With no melody, the title's own words appear in the text of line 1; a sentence that starts in line 1 and reaches the title in line 2 does not count. With a melody, the title goes on the most prominent phrase: the highest held note, or the phrase that returns ([SKILL.md](SKILL.md#workflow), step 3).
- ANTARA 1: 4 to 6 lines on a new tune; the last line is the connector that rhymes with the mukhda.
- MUKHDA again.
- ANTARA 2: **the same tune as antara 1**, so the same number of lines, the same syllables per line and the same rhyme scheme as antara 1. This follows from the antaras sharing one tune.
- MUKHDA, often extended as the outro.

Each antara develops the mukhda's idea rather than starting a new topic.

(example) A mukhda's opening lines and the connector that brings them back:
- ताक पे रेडियो / जमी हुई धूल
- taak pe re-di-yo / ja-mee hu-ee dhool
- "The radio in the wall niche / settled dust"
- antara's last line: कौन-सा गाना था, गए हम भूल · kaun-saa gaa-naa thaa, ga-e ham bhool · "which song was it? we've forgotten"

भूल rhymes with धूल on the root (-ool), so the ear expects the mukhda to return.

**The modern hook-first habit.** Short-video apps and streaming now judge a song by its opening seconds, and the people who make the songs say so. Shivansh Jindal, head of artist management at Merchant Records: listeners "can't wait for the antara (verse), mukhda (opening), or chorus to come"; a lyricist: "Now, we're down to a minute"; a sound designer: "If the hook works, then who cares about the song?" ([VICE, 2022](https://vice.com/en/article/instagram-changing-bollywood-music-for-viral-trending-reels)). For a current pop single, put the hook (the title phrase) in the first lines, make it survive as a 10 to 30 second clip, and allow one antara instead of three. Those numbers are an inference from the VICE quotes, not a measured norm. For hooks in Hinglish and rap songs see [hinglish-and-rap.md](hinglish-and-rap.md#hooks).

---

## Writing to a tune

Writing to a finished tune has been the normal way to write a Hindi film song since the 1940s. Gulzar: "I usually write words on the metre of the tune" ([Scroll.in, 2016](https://scroll.in/reel/814293/scroll_in)). Amitabh Bhattacharya: "I only write to melodies" ([Scroll.in, 2015](https://scroll.in/reel/800869/film-lyricist-amitabh-bhattacharya-if-we-write-what-we-find-in-everyday-usage-that-creates-a-connection)). Composers hand over the meter as sung "dummy words": "The music director sings a song with these dummy words so that the lyricist can understand what is expected from him" (Javed Akhtar, [Bollywood Hungama, 2025](https://www.bollywoodhungama.com/news/features/37-years-of-tezaab-javed-akhtar-decodes-the-secret-behind-ek-do-teen-born-as-dummy-words-rooted-in-barah-maasa-destined-for-immortailty-laxim)).

**Treat the melody like the composer's dummy.** It tells you, per phrase, how many syllables, which ones land on strong beats, which notes are held, and where the singer breathes. Keep all four.

### The procedure

1. **Map the tune.** `python3 scripts/melody_map.py TAKE_DIR` (a take folder holding `composition.mid`, or any `.mid` file) prints each phrase with its note count ("7 syllables"), a rhythm letter (phrases with the same rhythm share a letter, A, B, C), and per note: bar and beat, length in beats, a length class (`short` under 0.75 beats, `medium` up to 1.5, `long` under 2.5, `held` from 2.5), `strong` on beats 1 and 3 in 4/4, and the pitch. The highest pitch and the held notes are the phrase's peaks.
2. **Count spoken syllables, not letters.** One note takes one spoken syllable. Delete the silent schwas first ([pronunciation.md](pronunciation.md#schwa-deletion)). For example बरसती (ba-ras-tee, "raining", f.) is written with four letters, ब-र-स-ती, but is three spoken syllables, so three notes.
3. **Use written matras for the duration budget.** Classical meter counts a short vowel as 1 matra and a long vowel or a closed syllable as 2. Schwa deletion often keeps the total and only regroups it: बरसती is 1+1+1+2 = 5 matras written and ba-ras-tee = 1+2+2 = 5 spoken. It keeps the total when the dropped schwa follows a short syllable, which then closes and becomes long. After a long syllable the count drops: आदमी (aad-mee, "man") is 2+1+2 = 5 written but 2+2 = 4 spoken ([Hindi Wikipedia: छन्द](https://hi.wikipedia.org/wiki/छन्द); [Kaavyaalaya](https://kaavyaalaya.org/en/hindipoetrystructure2)). So the matra count tells you how much time a word fills; the spoken syllable count tells you how many notes it needs.
4. **Lean heavy syllables onto strong beats.** For note setting, `fit_check.py` calls a syllable heavy if it has a long vowel, any nasal vowel (short ones too, such as हँ) or a closing consonant (रात raat, दिल dil, हैं hain); a light one ends in a plain short vowel (क ka, ति ti). This is not the matra count of [Meter](#meter-for-concept-only-songs), where a short nasal vowel stays 1; the two measures answer different questions. In a sheet-music study of 16 Hindi film songs (3,823 syllables), heavy syllables fell on the beat about 56% of the time against about 41% for light ones; in heavy-light words like बुद्धि the first syllable was on the beat about 63% of the time, the second about 25%. Note lengths did **not** track syllable weight: light and heavy syllables got about the same average duration. This is a **preliminary study** (conference slides, 16 songs, melisma and syncopation excluded) ([Rehan, Charan & Narkar, UCLA, LSA 2026](https://rehan-muh.github.io/assets/files/presentations/lsa_2026_pres.pdf)). Treat it as a tendency to lean on, not a rule.
5. **Give the peaks to the words that matter.** Two separate checks:
   - **Can the syllable hold?** `fit_check.py` uses one rule: a syllable "holds well" if it ends in a long vowel or nasal vowel with nothing after it, or if everything after its vowel is a sonorant (म न ण ल र य व ङ ञ; m n l r y v). Anything else is "sing it to check". So दिल (dil), लोकल (lo-kal), नाम (naam) and हूँ (hoon) all hold; शायद (shaa-yad), दर्द (dard) and रात (raat) are worth singing before you keep them on a held note. This widens the older advice that Hindi sustains on vowels and on म and न: "The nasal quality of the Hindustani sound allows M and N to also serve as sustaining notes" (Reena Esmail, a composer, **one practitioner**: [NewMusicBox, 2014](https://newmusicusa.org/?p=276922)).
   - **Is it worth holding?** The held note and the highest note are the most audible moments of the phrase. Put the title word or the line's key content word there. A function word such as है, हूँ, का, की, से on the peak or a long hold "holds well" by sound but wastes the note on a word with no meaning. That is a word-choice fault, and `fit_check.py` will not catch it.
6. **Keep same-letter lines alike at both ends.** Lines on the same rhythm letter should open and close with the same weight pattern; the middle can vary. In classical matching the beginning and end of a line matter most, and 2 matches 1+1 while 1+2 does not match 2+1 ([Kaavyaalaya](https://kaavyaalaya.org/en/hindipoetrystructure2)).
7. **Write the lyric file and check it.** One line per phrase (optional `P1:` labels, `[Mukhda]` headers, `#` comments), syllables split with `-`, words with spaces, `_` to carry a syllable onto the next note. Run `python3 scripts/fit_check.py TAKE_DIR LYRICS.txt`, with the same take folder or `.mid` you mapped (or the `MAP.json` that `melody_map.py --json` wrote, which you must pass after `--track` or `--phrase-bars`, since the take folder gives only the default track and phrasing). Write the file in Devanagari and trust that reading: a Roman file can weigh short nasal vowels and यह, वह, कह differently ([pronunciation.md](pronunciation.md#the-romanization-house-style)). Exit 0 means every phrase has one line and every line fits it. Exit 1 means the lyric does not fit: a count mismatch, a different number of lines and phrases, a label that names no phrase, labels on some lines but not others, or, with labels, a phrase with no line or a label used twice. Exit 2 is an input error, such as a bad path or a file that is not UTF-8 or UTF-16 text. The notes after a fit (held notes, same-rhythm lines, strong beats, line endings by rhythm letter) are advisory: read them by ear.
8. **Sing it at tempo** and listen for words that turn into other words across the boundaries. Amitabh Bhattacharya dropped words from "Sawaar Loon" (*Lootera*) because, sung, they sounded too much like a word for puffed rice ([Scroll.in, 2022](https://scroll.in/reel/1028910/scroll_in)).

### A worked check

(example) The output quoted here is from hook 0937, a composer hook used for this skill's examples (C# minor, 102 bpm, four phrases of 5 notes with rhythms A B A B; each phrase ends on a note held 3.75 beats, and the peak is P2's held A4). On your own tune the commands are `python3 scripts/melody_map.py TAKE_DIR` and `python3 scripts/fit_check.py TAKE_DIR LYRICS.txt`. First draft:

```
ताक पे रे-डि-यो
बर-सों से बंद है
बज उ-ठे शा-यद
सु-बह का उ-सूल
```

`fit_check.py` exits 0: every count fits. Two sections of its notes:

```
Held notes
  holds well:
    P1 note 5  यो
    P2 note 5  है
    P4 note 5  सूल
  sing it to check:
    P3 note 5  यद

Same-rhythm lines (openings/endings)
  P2/P4 [B]: openings differ: P2 बर heavy, P4 सु light
```

Two fixes, one for each kind of held-note check:
- P2 holds है, on the hook's peak. It sounds fine but means nothing; rewrite so a content word gets the hold: ज-मी हु-ई धूल (ja-mee hu-ee dhool, "settled dust"). Its light opening ज now matches P4's सु, so the B lines also agree at both ends.
- P3 ends on a stop on a held note. Reorder so a long vowel takes it: शा-यद बज उ-ठे (shaa-yad baj u-the, "perhaps it will start playing"). शायद moves to the two medium notes at the start, and the hold goes to the verb.

The rerun lists all four holds under "holds well" and reports that "lines that share a letter match at their openings and endings". Glosses: "The radio in the wall niche / settled dust / perhaps it will start playing / the morning's rule." धूल/उसूल rhyme on the root (-ool). Adding one word, ताक पे वो रेडियो, gives exit 1 and "P1 (line 1): 6 syllables for 5 notes".

### Absorbing mismatches

When a line is one syllable off, adjust the words, not the Hindi:
- **Flexible small words.** In Urdu prosody का के की को से में है हैं हो तो जो भी ही ने मैं can be long or short as the meter needs; क्या, क्यों and या are always long; कि and न are always short ([Pritchett, *Urdu Meter*, §2.1](https://franpritchett.com/00ghalib/meterbk/02_flexibility.html)). In a song, that means the small words can go on quick notes or longer ones. Give क्या (kyaa) a note that can carry a long vowel and keep कि (ki) on a quick one.
- **Spelling variants that change the count.** मेरा/मिरा (me-raa/mi-raa), तेरा/तिरा, एक/इक (ek/ik), वहाँ/वाँ (va-haan/vaan), ख़ामोशी/ख़मोशी ([Pritchett §2.4](https://franpritchett.com/00ghalib/meterbk/02_flexibility.html)). These are accepted in verse; use them sparingly in modern pop, where मिरा sounds old-fashioned. तुम्हारा (tum-haa-raa) is an exception: the ह only aspirates the म, so tum stays short ([Pritchett §4.3](https://franpritchett.com/00ghalib/meterbk/04_irregular.html)).
- **Two shorts for one long.** In Mir's "Hindi" meter, a long can be replaced by two shorts ([Pritchett §6.2](https://franpritchett.com/00ghalib/meterbk/06_meters.html)). In a tune, two quick notes can take two short syllables where one long syllable would fill one longer note. The pair must be two real syllables: कमल is ka-mal, not ka-ma-la.
- **Melisma.** Where the tune has more notes than you need, carry a syllable with `_` instead of inventing a filler.

**Never stretch or squeeze a vowel to fit.** Songs of Yore (one enthusiast's blog) lists such distortions in classic songs as faults: कविता (ka-vi-taa, "poem") sung as कवीता, भूल (bhool, "mistake") sung short as भुल, and दवा (da-vaa, "medicine") sung so it sounds like दबा (da-baa, "pressed") ([Songs of Yore, 2019](https://songsofyore.com/phonetic-and-grammatical-violence-in-songs)). Kaavyaalaya does record singers shortening long vowels and adding a final अ, but as compromises the tabla covers, not something to write in ([Kaavyaalaya](https://kaavyaalaya.org/en/hindipoetrystructure2)).

**If a phrase cannot be set cleanly, say so.** When every honest wording puts a function word on the peak, or needs a distorted vowel, flag the phrase to the user ("P3 wants a held note on its fourth syllable, and every natural wording puts का there") and offer the closest options. Do not bend the Hindi. S. D. Burman's complaint, as Majrooh recalled it, was simply "this line isn't sitting in the tune here, change it" ([Learning and Creativity, 2015](https://learningandcreativity.com/silhouette/majrooh-sultanpuri-interview/2/)).

---

## Meter for concept-only songs

When there is no tune yet, write in a regular meter so a composer can set it. No lyricist interview describes counting matras while writing to a tune; this section is for the case where the words come first.

**Matra rules** ([Hindi Wikipedia: छन्द](https://hi.wikipedia.org/wiki/छन्द); [Kaavyaalaya](https://kaavyaalaya.org/en/hindipoetrystructure2)):
- अ इ उ count 1 (लघु, la-ghu, ।); आ ई ऊ ऐ औ count 2 (गुरु, gu-ru, ऽ).
- ए and ओ are 2 in strict Khari Boli verse; counting them as 1 "is now common through Urdu and film influence".
- A short vowel before a conjunct inside a word becomes 2 (सर्दी, sar-dee, "winter" = 2+2). A conjunct at the start of a word adds nothing (प्यार, pyaar = 2+1).
- Chandrabindu does not lengthen a short vowel (हँसी, ha~-see = 1+2); anusvara before a consonant does. This is the meter count only. For setting notes, `fit_check.py` treats any nasal vowel as heavy and able to hold (steps 4 and 5 of [the procedure](#the-procedure)), so हँ is 1 matra here and a heavy, holdable syllable there.
- The classical count uses the written form: a final consonant still counts 1 (कमल = 1+1+1).

**Three templates:**
- **दोहा (do-haa):** two lines of 13 + 11 matras, the 11-matra halves ending guru then laghu (ऽ।), rhyming at the end ([Hindi Wikipedia: दोहा](https://hi.wikipedia.org/wiki/दोहा)). Good for a single couplet that has to land, such as a mukhda or a spoken intro.
- **चौपाई (chau-paa-ee):** 16 matras per half-line, rhymed in pairs ([Hindi Wikipedia: छन्द](https://hi.wikipedia.org/wiki/छन्द)). Its 16-count sits on teentaal, and the Ramcharitmanas is typically sung that way ([Kaavyaalaya](https://kaavyaalaya.org/en/hindipoetrystructure2)), so it suits an even, walking groove.
- **गीतिका (gee-ti-kaa):** 26 matras, break after 14, ending laghu-guru ([Hindi Wikipedia: छन्द](https://hi.wikipedia.org/wiki/छन्द)). It matches the Urdu ramal meter 2122 2122 2122 212, so it works for a ghazal-style song.

Others on the same page: रोला (ro-laa) 11 + 13, हरिगीतिका (ha-ri-gee-ti-kaa) 16 + 12.

(example) Doha:
- सोई बस्ती रात की, चूल्हे में है आग।
- अम्मा बैठी सोचती: बेटा, अब तो जाग॥
- so-ee bas-tee raat kee, chool-he mein hai aag / am-maa bai-thee soch-tee: be-taa, ab to jaag
- "The town still sleeps off the night; the stove's already lit. / Mother sits and thinks: son, it's time you woke."
- Count: so-ee 4, bas-tee 4, raat 3, kee 2 = 13; chool-he 4, mein 2, hai 2, aag 3 = 11. आग/जाग rhyme on the root and end ऽ।.

(example) Chaupai, two half-lines of 16:
- खिड़की खुलती, चाय उबलती / शहर जागता, धूप फिसलती
- khid-kee khul-tee, chaay u-bal-tee / sha-har jaag-taa, dhoop phi-sal-tee
- "The window opens, tea comes to the boil / the city wakes, sunlight slips in"
- Each half-line is 16 matras and 8 spoken syllables. उबलती/फिसलती rhyme on -altee, which takes in the stems उबल/फिसल, not just the ending ती.

(example) Geetika, on the ramal pattern:
- रोज़ लोकल में जो मिलती, आज क्यों दिखती नहीं
- roz lo-kal mein jo mil-tee, aaj kyon dikh-tee na-hin
- "The girl I meet on the local every day, why can't I see her today?"
- Scansion: roz (2 1) lo-kal (2 2) | mein jo mil-tee (2 1 2 2) | aaj kyon dikh (2 1 2 2) | tee na-hin (2 1 2), with जो taken short. 14 matras before the comma, 12 after.

**Behr basics.** Urdu meter (बहर, ba-har) fixes a sequence of long (2) and short (1) syllables, written as feet such as 2122 or 1222 ([Pritchett ch. 5](https://franpritchett.com/00ghalib/meterbk/05_feet.html)). Patterns from the meters Pritchett lists ([Pritchett ch. 6](https://franpritchett.com/00ghalib/meterbk/06_meters.html)):
- ramal: 2122 2122 2122 212
- hazaj: 1222 ×4
- khafif: 2122 1212 22
- mutadarik: 212 ×4
- Mir's moric "Hindi" meter, where two shorts may replace a long at even positions.

In Urdu scansion, a consonant left after a long vowel stands as its own short (raat = raa + t), particles are flexible, and aspiration and vowel nasalization do not count ([Pritchett ch. 1–2](https://franpritchett.com/00ghalib/meterbk/01_genrules.html)). Rekhta's taqti tool checks the meter of a couplet typed in Devanagari or Urdu script ([Rekhta Taqti](https://rekhta.org/taqti?lang=hi)). It has not been tested for this skill; use it as a second opinion.

---

## Rhyme

**Find the tail first.** Hindi film rhyme comes from the ghazal. The रदीफ़ (ra-deef) is the word or phrase repeated at the end of the lines; the क़ाफ़िया (qaa-fi-yaa) is the rhyming word **directly before** it ([Wikipedia: Radif](https://en.wikipedia.org/wiki/Radif); [Rekhta blog](https://blog.rekhta.org/?p=1894)). If two lines end in the same tail (है, हैं, था, हो, रे, चला गया), that tail is the radif, and the rhyme has to be in the word before it.

(example) Rhyme before the radif:
- दाल में थोड़ा नमक बाक़ी है
- आँख में थोड़ी चमक बाक़ी है
- daal mein tho-daa na-mak baa-qee hai / aankh mein tho-dee cha-mak baa-qee hai
- "There's still a little salt left in the dal / still a little shine left in the eye"
- Radif बाक़ी है; qafiya नमक/चमक, rhyming on the root -amak. (नमक is masculine, so थोड़ा; चमक is feminine, so थोड़ी.)

**Root rhyme beats suffix rhyme.** From strong to weak (this ranking is an inference from the qafiya rules, not a sourced scale):
1. Two content words that rhyme on the root: नमक/चमक, आग/जाग.
2. A rhyme that runs through the stem, as in उबलती/फिसलती (-altee).
3. Near rhyme (Rekhta's "close" and "open" types below). Ghazal practice accepts it. In a mukhda, an antara or a sung hook it never fills a planned rhyme position: there, strip the radif, the grammatical ending and any derivational ending (the -ी of गर्मी · gar-mee · heat), and what is left must rhyme. A rap verse also counts a vowel match at the line end, after stripping a verb's inflectional ending: verb stems must rhyme (बढ़ता/चढ़ता · badh-taa/chadh-taa · grows/climbs), a noun or adjective keeps its final vowel and matches the vowels of its last two or more syllables, nasality ignored (गद्दा/अड्डा · gad-daa/ad-daa · mattress/hangout), and a verb against a noun or adjective compares the verb's stem with the noun's root, the noun without its final vowel (भागा/आग · bhaa-gaa/aag · ran/fire: भाग/आग). The rule is in [SKILL.md](SKILL.md#the-craft-checklist), item 9; see also [hinglish-and-rap.md](hinglish-and-rap.md#rap-verse-craft).
4. Only a grammatical ending matches: (example) टहलता है / सोता है (ta-hal-taa hai / so-taa hai, "strolls / sleeps"). Strip the radif है and the ending -ता, and nothing is left that rhymes.

Three things are **not rhymes**, and a draft that claims them as rhymes is wrong:
- **Suffix-only rhymes**, as above: any two verbs in -ता है, -ती हूँ, -ना है, -एगा.
- **The same word twice**: two lines ending in the same word have a radif and no qafiya.
- **Function-word endings**: lines that end in है / है or में / में with unrelated words before them.

**Rekhta's three rhyme types** ([Rekhta qaafiya dictionary](https://www.rekhta.org/qaafiya/?qafiya=dosha)):

| Type | Pattern | Rekhta's example | House style |
|---|---|---|---|
| Exact | -iyaa | पिया, लिया, किया | pi-yaa, li-yaa, ki-yaa |
| Close | -oge | ख़रीदोगे, चाहोगे, भिगोगे | kha-ree-do-ge, chaa-ho-ge, bhi-go-ge |
| Open | -ee | सादगी, हँसी, बेख़ुदी | saad-gee, ha~-see, be-khu-dee |

Rekhta's rule: "The same type of qaafiyaa (exact or close or open) that is used in the matla should follow in the rest of the misras." For a song, that means the rhyme the mukhda sets, every antara keeps. At a planned rhyme position in a mukhda, an antara or a sung hook, the rhyme is exact on what is left after stripping (above); the close and open types are for lines off those positions, and the sheet does not list them as rhymes. A rap verse follows the rule in item 3. Vowel length is part of the rhyme: -ि (i) does not rhyme with -ी (ee).

**Keep the rhyme for the whole song.** In one practitioner's fine-tuning of language models on ghazals, the refrain was kept in 98% of opening couplets and the rhyme word in 88%: "Qafiya is consistently harder than radif because it's linguistic" ([Uday Kamath](https://udaykamath.substack.com/p/teaching-language-models-urdu-poetry), one practitioner). A songwriter testing AI tools reports lyric models "lose the pattern after two or three couplets" ([Abhishek Chaudhary](https://abhishekchaudhary.com/blog/suno-udio-hindi-songwriters-producer-view), one practitioner). Check the last antara's rhyme as carefully as the mukhda's. `fit_check.py` lists line endings by rhythm letter so you can compare them, but it leaves the judgement to you ("judge the rhyme yourself").

**Predictable is not always fatal.** Amitabh Bhattacharya was "not happy" with a title track because it rhymed शामिल (shaa-mil), क़ाबिल (qaa-bil) and मंज़िल (man-zil), and conceded after its success that "a little bit of predictability also works" ([Wikipedia: Ae Dil Hai Mushkil soundtrack](https://en.wikipedia.org/wiki/Ae_Dil_Hai_Mushkil_(soundtrack))). A stock pair can survive when the line around it is fresh; it cannot be the line's only idea. The worn pairs to avoid are listed in [imagery-and-cliches.md](imagery-and-cliches.md#clichés).

**Register applies to rhyme words too.** The "Kesariya" (2022) rhyme of लव स्टोरियाँ (love sto-ri-yaan) drew ridicule in an otherwise Hindustani love song; see [hinglish-and-rap.md](hinglish-and-rap.md#code-switching).

---

## Register

**Default to बोल-चाल (bol-chaal), everyday spoken Hindustani.** Gulzar calls it "a kind of middle-of-the-road language" and avoids Persianised words "because they are not widely understood"; "the lyrics should match the vocabulary a character uses in dialogue" ([Scroll.in, 2016](https://scroll.in/reel/814293/scroll_in)). Amitabh Bhattacharya: "My source material is everyday, conversational grammar, bol-chaal ki bhaasha" ([Scroll.in, 2015](https://scroll.in/reel/800869/film-lyricist-amitabh-bhattacharya-if-we-write-what-we-find-in-everyday-usage-that-creates-a-connection)). Irshad Kamil: "If your thought is strong, you don't have to beg in front of the vocabulary" ([Scroll.in, 2024](https://scroll.in/reel/1065983/irshad-kamil-on-imtiaz-ali-and-film-lyrics-you-wont-need-heavy-words-to-save-you)).

**The three word stocks and what each does.** The words are standard vocabulary; the mood each stock carries is an inference from the sources above, not a measured finding.

| Stock | Examples (Devanagari · house style · gloss) | What it signals |
|---|---|---|
| तत्सम (tat-sam), from Sanskrit | हृदय · hri-day · heart; नयन · na-yan · eyes; प्रेम · prem · love; केवल · ke-val · only | devotional, patriotic, ceremonial; comic when dropped in unexpectedly |
| Urdu, from Persian and Arabic | दिल · dil · heart; नज़र · na-zar · gaze; इश्क़ · ishq · passion; ख़्वाब · khvaab · dream | romantic, courtly, ghazal, Sufi |
| तद्भव (tad-bhav), inherited everyday and folk | मन · man · heart, mind; आँख · aankh · eye; प्यार · pyaar · love; सपना · sap-naa · dream | intimate, folk, rural, playful |

Rules:
- **One dominant register per song.** A word that jumps register (heavy tatsam in a street song, Persianised Urdu in a village song, an English word in a ghazal) needs a reason: the joke, the character, or a deliberate surprise. Amitabh: "It is sometimes fun to throw in a pure Hindi word which nobody would expect like keval" ([Scroll.in, 2022](https://scroll.in/reel/1028910/scroll_in)).
- **Use dialect as flavour unless the brief asks for a folk song.** On *Dangal*: "It was a conscious decision not to keep the songs Haryanvi, but to retain the flavour" ([DNA, 2016](https://www.dnaindia.com/entertainment/interview-i-think-and-write-in-hindi-says-dangal-lyricist-amitabh-bhattacharya-2277220)).
- **Avoid stiff "shuddh" Hindi in pop.** Human checkers of machine-made Hindi dialogue had to fix "rigid/overly formal phrasing" and turn "grammatically sound yet robotic or overly formal expressions into natural, colloquial style" ([BaatCheet, arXiv 2609.33296](https://arxiv.org/html/2609.33296)). ChatGPT asked for a rap in Raftaar's style "loosely translated into Hindi everything it had just generated in English" ([Rolling Stone India, 2023](https://rollingstoneindia.com/raftaar-chatgpt-video-desi-hip-hop-lyrics-ai/)). Compose in Hindi; never translate an English draft.
- **Simple is the hard part.** Javed Akhtar's father's maxim: "it's very easy to write difficult songs and very difficult to write easy songs" ([Bollywood Hungama](https://www.bollywoodhungama.com/?p=158400)).

---

## Grammar

Simple language is no licence for errors. Javed Akhtar: "catering to the lowest common denominator is no excuse for bad grammar and bad language" ([Gulf News, 2022](https://gulfnews.com/amp/entertainment/bollywood/bollywood-legend-javed-akhtar-on-why-he-rejects-suggestive-songs-and-why-poetry-rules-1.91926298)). Prasoon Joshi: "Entertainment does not give you the license to be wrong or incorrect" ([Millennium Post, 2015](https://www.millenniumpost.in/poetry-is-rare-in-todays-lyrics-62907)). Language models still slip on Hindi gender: on one synthetic agreement test GPT-4o-mini scored 93.36 and LLaMA-3.3-70B 91.40 out of 100 ([MORPHOGEN, arXiv 2604.18914](https://arxiv.org/html/2604.18914)). Check every line.

**Gender agreement.** Adjectives, possessives and verb participles agree with their noun ([Wikipedia: Hindustani grammar](https://en.wikipedia.org/wiki/Hindustani_grammar)): मेरा दिल (me-raa dil, "my heart"), मेरी जान (me-ree jaan, "my darling"). Genders of common song nouns (standard grammar; check a dictionary when unsure):
- masculine: दिल (dil, heart), प्यार (pyaar, love), इश्क़ (ishq, passion), ख़्वाब (khvaab, dream), सपना (sap-naa, dream), चाँद (chaand, moon), दर्द (dard, pain), ग़म (gham, sorrow), सफ़र (sa-far, journey), मौसम (mau-sam, season), शहर (sha-har, city)
- feminine: जान (jaan, life, darling), याद (yaad, memory), बात (baat, talk), रात (raat, night), आँख (aankh, eye), नज़र (na-zar, gaze), ज़िंदगी (zin-da-gee, life), धड़कन (dhad-kan, heartbeat), मोहब्बत (mo-hab-bat, love), दुनिया (du-ni-yaa, world), मंज़िल (man-zil, destination), राह (raah, path), हवा (ha-vaa, wind), बारिश (baa-rish, rain), चिट्ठी (chit-thee, letter)

Songs of Yore (one enthusiast's blog) lists agreement slips even in classic songs, such as का धार for की धार (धार, "stream", is feminine) and a masculine adjective on the feminine plural निगाहें ([Songs of Yore, 2019](https://songsofyore.com/phonetic-and-grammatical-violence-in-songs)).

**ने and the perfective.** With a transitive verb in the perfective, the subject takes ने and the verb agrees with the **object**, not the singer. If the object takes को, the verb defaults to masculine singular ([Wikipedia: Hindustani grammar](https://en.wikipedia.org/wiki/Hindustani_grammar)).
- (example) मैंने तेरी चिट्ठी पढ़ी · main-ne te-ree chit-thee pa-dhee · "I read your letter" (feminine चिट्ठी, so पढ़ी)
- (example) मैंने तेरा नंबर मिटाया · main-ne te-raa nam-bar mi-taa-yaa · "I deleted your number" (masculine नंबर, so मिटाया)
- (example) मैंने तुझको देखा · main-ne tujh-ko de-khaa · "I saw you" (को object, so default देखा)
- Wrong: मैंने तेरी चिट्ठी पढ़ा. Dropping ने (मैं देखा) is a regional or Bambaiya feature; give it only to a character who talks that way.

**The singer's gender shows in first-person verbs.** Habitual, progressive, future and intransitive perfective forms carry gender ([Wikipedia: Hindustani grammar](https://en.wikipedia.org/wiki/Hindustani_grammar)):

| Form | Male singer | Female singer |
|---|---|---|
| habitual | मैं जाता हूँ · main jaa-taa hoon | मैं जाती हूँ · main jaa-tee hoon |
| progressive | जा रहा हूँ · jaa ra-haa hoon | जा रही हूँ · jaa ra-hee hoon |
| future | जाऊँगा · jaa-oon-gaa | जाऊँगी · jaa-oon-gee |
| perfective | मैं चला · main cha-laa | मैं चली · main cha-lee |
| self-description | अकेला · a-ke-laa | अकेली · a-ke-lee |

Decide the singer's gender before writing, and keep every first-person form consistent with it.

**Duet-neutral forms.** The subjunctive, imperatives, ने-perfectives and noun phrases do not show the speaker's gender, so both singers can share them. (example) चल, कहीं दूर चलें · chal, ka-hin door cha-len · "come, let's go somewhere far". If a shared mukhda has to be gendered, write a version for each voice and re-sing it: चला गया (cha-laa ga-yaa) becomes चली गई (cha-lee ga-ee), which changes the vowel on the held note.

**तू, तुम, आप.** Three levels of address, each with its own imperative and possessive ([Wikipedia: Hindustani grammar](https://en.wikipedia.org/wiki/Hindustani_grammar)):

| Pronoun | "wait!" | "your" | "you are" |
|---|---|---|---|
| तू (too), intimate or rough | रुक जा · ruk jaa | तेरा / तेरी · te-raa / te-ree | तू है · too hai |
| तुम (tum), familiar | रुक जाओ · ruk jaa-o | तुम्हारा / तुम्हारी · tum-haa-raa / tum-haa-ree | तुम हो · tum ho |
| आप (aap), formal | रुक जाइए · ruk jaa-i-ye | आपका / आपकी · aap-kaa / aap-kee | आप हैं · aap hain |

तू जाओ and आप जा are errors. तुम with तेरा is common in casual speech and many songs; allow that possessive in a street register and avoid it in a formal one (an inference). The imperative still matches तुम: तुम रुक जाओ · tum ruk jaa-o · "you, wait", never तुम रुक जा (tum ruk jaa). This is the one exception to SKILL.md's rule 12. Switching from तुम to तू between sections can mark growing intimacy or anger, but keep one level within a section. आप is not unsingable: "Aap Ki Nazron Ne Samjha" (*Anpadh*, 1962) is built on it. Machine translation "routinely collapse[s]" these distinctions ([BaatCheet](https://arxiv.org/html/2609.33296)), so check every imperative against its pronoun.

**Three more slips to check** (standard grammar; the examples are original):
- **A group takes तुम forms.** तू is singular; a crowd, friends or "everyone" take the plural imperative. (example) रुक जाओ, यारो · ruk jaa-o, yaa-ro · "wait, friends", not रुक जा, यारो.
- **Future is not subjunctive.** The future states; the subjunctive wonders or offers. (example) मैं रुकूँगा · main ru-koon-gaa · "I will stay" (m.) against मैं रुकूँ? · main ru-koon · "should I stay?" Don't let one stand in for the other to save a syllable.
- **न after an imperative urges; it does not forbid.** In speech, जा न (jaa na) means "go on, go". So a line like हाथ छोड़ न (haath chhod na) can be heard as "come on, let go". To forbid, put मत before the verb or use ना with the infinitive: (example) मेरा हाथ मत छोड़ · me-raa haath mat chhod · "don't let go of my hand"; मेरा हाथ ना छोड़ना · me-raa haath naa chhod-naa · "don't ever let go of my hand".

**Accepted licences.**
- Word order inverted for the line, such as the verb first or the adjective after the noun.
- The copula है or हूँ dropped.
- Urdu izafat, such as ग़म-ए-दिल (gham-e-dil, "the heart's sorrow").
- Braj and Awadhi forms in folk-flavoured songs: मोहे (mo-he, "me"), नैनन (nai-nan, "eyes"), पिया (pi-yaa, "beloved").
- A character's dialect. Songs of Yore (one enthusiast's blog) accepts खुल्ली for खुली in a tramp's song and सोर for शोर for a rustic character as characterisation ([Songs of Yore, 2019](https://songsofyore.com/phonetic-and-grammatical-violence-in-songs)).

**Not accepted:** wrong gender or number agreement, vowel length bent to fit the meter, a pronoun with the wrong imperative, and a missing nuqta in a pure Urdu register. Amitabh Bhattacharya's test for new usages is whether they are "grammatically wrong" ([Scroll.in, 2015](https://scroll.in/reel/800869/film-lyricist-amitabh-bhattacharya-if-we-write-what-we-find-in-everyday-usage-that-creates-a-connection)).

---

## Alankar

अलंकार (a-lan-kaar, "ornament") divides into figures of sound (शब्दालंकार), figures of sense (अर्थालंकार) and figures of both ([Hindi Wikipedia: अलंकार](https://hi.wikipedia.org/wiki/अलंकार_(साहित्य))). How often films use each comes from **one blogger's judgement**, AK of Songs of Yore, not from a count ([Songs of Yore, "Songs of Alankars", 2025](https://www.songsofyore.com/songs-of-alankars)):
- upma (simile) is so common that listing examples would be "trite";
- yamak is common, and modern lyricists use it freely;
- anupras is rare as a structural device, shlesh rarer still;
- anaphora is "not so common".

| Device | What it is | (example), original |
|---|---|---|
| अनुप्रास (a-nu-praas) | the same sound repeated close together | छत पे छतरी छोड़ आई · chhat pe chhat-ree chhod aa-ee · "left the umbrella on the roof" (f.) |
| यमक (ya-mak) | one word twice, two meanings | कल जो खोया, वो कल पाऊँगी · kal jo kho-yaa, vo kal paa-oon-gee · "what I lost yesterday I'll find tomorrow" (f.); कल is both "yesterday" and "tomorrow" |
| श्लेष (shlesh) | one word carrying two meanings at once | बारिश थमी तो शहर का पानी उतर गया · baa-rish tha-mee to sha-har kaa paa-nee u-tar ga-yaa · "the rain stopped and the city's water went down", and पानी उतरना is also "to lose face", from पानी in the sense of honour, the sense Rahim's doha रहिमन पानी राखिये (ra-hi-man paa-nee raa-khi-ye, "Rahim, keep your water", that is, keep your honour) plays on ([Hindi Wikipedia: अलंकार](https://hi.wikipedia.org/wiki/अलंकार_(साहित्य)), which gives the doha as its shlesh example). The idiom itself is general usage; check it in an idiom dictionary |
| उपमा (up-maa) | simile with सा / सी / जैसे | उसकी हँसी प्रेशर कुकर की सीटी-सी · us-kee ha~-see pre-shar ku-kar kee see-tee-see · "her laugh like a pressure cooker's whistle" |
| उत्प्रेक्षा (ut-prek-shaa) | "as if", with मानो / जैसे in a conjecture frame | स्टेशन यूँ ख़ाली, मानो शहर छुट्टी पर हो · ste-shan yoon khaa-lee, maa-no sha-har chhut-tee par ho · "the station so empty, as if the city were on leave" |
| रूपक (roo-pak) | metaphor: one thing stated as another | ये शहर एक लंबी क़तार है · ye sha-har ek lam-bee qa-taar hai · "this city is one long queue" |
| अतिशयोक्ति (a-ti-shay-ok-ti) | hyperbole | इतना रोई कि नल भी शरमा गया · it-naa ro-ee ki nal bhee shar-maa ga-yaa · "I cried so much even the tap was embarrassed" (f.) |
| मानवीकरण (maa-na-vee-ka-ran) | personification | थका हुआ पंखा भी रात भर जागता रहा · tha-kaa hu-aa pan-khaa bhee raat bhar jaag-taa ra-haa · "even the tired fan stayed awake all night" |
| पुनरुक्ति (pu-na-ruk-ti) | a word doubled | रुक-रुक के बरसा पानी · ruk-ruk ke bar-saa paa-nee · "the rain came in fits and starts" |

**Label by the frame, not the comparing word.** A line of जैसे comparisons framed by "it seemed" is utpreksha, not upma; Songs of Yore calls "Ek Ladki Ko Dekha" (*1942: A Love Story*, 1994, Javed Akhtar) a "perfect utpreksha" on that basis, and its run of parallel जैसे lines is also anaphora.

**What fits a melody best** (an inference from the usage notes above): simile chains, because each unit has the same rhythm and can be swapped; a doubled word, which makes a ready two-beat hook; a yamak on the title word, so the hook pays off twice; and personification of the heart, the night or an object. Treat dense anupras and true shlesh as spice: one per song, where the listener has time to catch it.
