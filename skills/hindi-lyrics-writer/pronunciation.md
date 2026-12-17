# Pronunciation, script and the lyric sheet

This file covers how a Hindi lyric is written down so that a human singer and an AI singing tool both pronounce it as intended. It defines the layered lyric sheet (a Devanagari master line, a singer's romanization, an English gloss), the romanization house style that every example in this skill uses, the sound contrasts that change meaning, schwa deletion, and what to give AI singers such as Suno and Udio. The house style is built to agree with `scripts/fit_check.py` as far as Roman letters can, but the Devanagari master is the reference: run `fit_check.py` on the Devanagari line and trust that reading. The two can differ on short nasal vowels and on यह, वह and कह ([Nasal vowels](#nasal-vowels), [Consonants](#consonants)).

Contents:
1. [The lyric sheet's layers](#the-lyric-sheets-layers)
2. [The romanization house style](#the-romanization-house-style)
3. [Minimal pairs](#minimal-pairs)
4. [Schwa deletion](#schwa-deletion)
5. [AI singers](#ai-singers)

---

## The lyric sheet's layers

Each sung line gets three layers, in this order:

1. **Devanagari master.** The canonical text. Standard spelling, the nuqta where the word's origin calls for it, chandrabindu (ँ) and anusvara (ं) used correctly, and one spelling per word for the whole song (always ज़िंदगी, never sometimes जिंदगी). This is the line a human singer reads and the line pasted into an AI singer.
2. **Singer's romanization.** The spoken form in the house style below, split into syllables the same way as the fit (`te-ree ga-lee`). It is for singers who do not read Devanagari, and it is the source of any one-word respelling for an AI singer.
3. **English gloss.** What the Hindi says, in plain English and no more: no subject, possessor, quantity or intensity the line doesn't have. A line that drops its subject gets a gloss that drops it too. When the line needs the missing word to be understood, write it on a separate note line under the gloss (`note: her bags, not his`), or fix the line.

At the top of the sheet, a short **pronunciation note** lists only the words a singer could get wrong: nuqta words, retroflex words, minimal-pair risks, and any schwa deliberately restored for the melody.

Why layered: Devanagari records vowel length, nasal vowels, dental against retroflex and the nuqta, which casual Roman spelling drops ([Autunes](https://www.autunes.com/blog/devanagari-vs-romanized-hindi-lyrics-for-ai-songs), a vendor; [Soundverse](https://www.soundverse.ai/blog/article/best-ai-song-generator-for-hindi-songs), a vendor). But Devanagari does not mark which schwas are silent, so a romanization that spells the spoken form is still needed. Romanized Hindi on lyric sites has no standard and varies wildly: one study of song-lyric data found मुझे spelled muhjhe, mujhee, muhje and muujhe ([Gupta et al., SIGIR 2014](https://microsoft.com/en-us/research/wp-content/uploads/2016/02/SIGIR_2014_MSIR.pdf); [Chandra et al. 2016](https://languageinindia.com/nov2016/bollywoodhinglishsongs1.pdf)). So the sheet declares its scheme and keeps to it.

Keep the canonical lyric separate from any test respellings made while trying an AI singer, so experimental spellings never leak into the published text ([Jack Righteous](https://jackrighteous.com/blogs/guides-using-suno-ai-music-creation/suno-v5-multilingual-english-pronunciation-guide), a practitioner guide).

(example)
- छत पे सूखती नीली साड़ी
- chhat pe sookh-tee nee-lee saa-dee
- "a blue sari drying on the terrace"

---

## The romanization house style

The style follows the loose convention Hindi artists already use in titles (*aa* for आ, *ee* for ई, *oo* for ऊ, final schwa unwritten; [Chandra et al. 2016](https://languageinindia.com/nov2016/bollywoodhinglishsongs1.pdf) on spelling variation, artist titles such as "Paagal" and "Baarishein"), made strict and consistent. ASCII letters only, plus `~`, `-` and `_`.

### Vowels

| Devanagari | Write | Length | Example (Devanagari · house style · gloss) |
|---|---|---|---|
| अ (inherent) | a | short | कल · kal · "yesterday, tomorrow" |
| आ ा | aa | long | आग · aag · "fire" |
| इ ि | i | short | दिन · din · "day" |
| ई ी | ee | long | दीन · deen · "humble, poor" |
| उ ु | u | short | सुना · su-naa · "heard" |
| ऊ ू | oo | long | सूना · soo-naa · "deserted" |
| ए े | e | long | मेरा · me-raa · "my" |
| ऐ ै | ai | long | है · hai · "is" |
| ओ ो | o | long | रोज़ · roz · "every day" |
| औ ौ | au | long | मौसम · mau-sam · "season" |
| ऋ ृ | ri | short | कृपा · kri-paa · "grace" |
| ऑ ॉ | o | long | कॉफ़ी · ko-fee · "coffee" |

Rules:
- **Double every long आ ई ऊ, at the end of a word too:** meraa, teree, zindagee, aansoo. Artists often write a final long vowel single (mera, zindagi). This style does not, because `fit_check.py` reads a single a, i or u as short, and a singer should see the length.
- **e, o, ai and au are always long.** They need no doubling. `fit_check.py` reads e and o as long and any two-letter vowel as long, so it agrees.
- **ऑ (ॉ), the open o of English "off", is written o** and is long, as `fit_check.py` reads both ॉ and o. The pronunciation note names it where the quality matters: "बॉस (bos): ऑ, open o".
- **a, i and u are always short.** Never write a single a for आ: kyaa (क्या), not kya.
- **अ next to ह is said close to e** in standard Hindi: शहर · sha-har · "city" sounds nearly "sheh-her", and कहना · kah-naa · "to say" nearly "keh-naa". That is the right sound; never tell a singer to avoid it. The house style still writes a (पहली · pah-lee · "first"; महफ़िल · mah-fil · "gathering"), because the vowel is short and `fit_check.py` reads e as long.

### Nasal vowels

- Write **n** after the vowel, as Hindi romanization usually does ([Autunes](https://www.autunes.com/blog/devanagari-vs-romanized-hindi-lyrics-for-ai-songs); artist practice such as "Baarishein"): hain, mein, main, nahin, kahaan, aankhen, hoon. The research behind this skill suggested a tilde (ã) for the singer's line and the trailing n only for AI respellings. This style uses n on the singer's line as well, for three reasons: it stays ASCII, it is what singers already read in artist titles, and `fit_check.py` reads a Roman n as heavy and holdable, the same verdict it gives the Devanagari long nasal vowel.
- Write **~** instead of n where an n would be read as a real consonant that changes the word or its weight. That means after a short vowel (ha~s "laugh!" against hans "swan") and where n spells another word (maa~ "mother" against maan "respect"). `fit_check.py` ignores `~`, so it reads Roman ha~ as light and "sing it to check", while it reads Devanagari हँ as heavy and "holds well". Trust the Devanagari reading for note setting. (For meter, हँ is still 1 matra; see [craft-reference.md](craft-reference.md#meter-for-concept-only-songs).)
- An anusvara before a consonant is a real nasal consonant: write the n or m you hear (hin-dee, gan-gaa, cham-paa).

Fixed pairs, never blurred ([Autunes](https://www.autunes.com/blog/devanagari-vs-romanized-hindi-lyrics-for-ai-songs) maps mai/main to मैं and hain to हैं):

| Write | Devanagari | Meaning |
|---|---|---|
| main | मैं | I |
| mein | में | in |
| hai | है | is |
| hain | हैं | are; also the honorific |
| nahin | नहीं | not (use this one spelling) |

### Consonants

- Aspirates take h: kh gh chh jh th dh ph bh. **ph is an aspirated p, not f; th is an aspirated dental t, not English "th"** ([Wikipedia: Devanagari transliteration](https://en.wikipedia.org/wiki/Devanagari_transliteration)).
- च = ch, छ = chh, श and ष = sh, ज्ञ = gy (gyaan), व = v.
- **Retroflex consonants are unmarked in the singer's line:** t, th, d, dh, n for ट ठ ड ढ ण, and d and dh for the flaps ड़ ढ़ too (ba-daa, padh-naa). Most informal romanization does the same ([Wikipedia: Devanagari transliteration](https://en.wikipedia.org/wiki/Devanagari_transliteration)). The **pronunciation note** marks them, in capitals: TooTaa (टूटा), Dar (डर), and R and Rh for the flaps: baRaa (बड़ा), paRh-naa (पढ़ना).
- **Nuqta sounds:** z for ज़, f for फ़, q for क़. ख़ and ग़ are written kh and gh, like ख and घ, and the pronunciation note names the nuqta: "gham: ग़, a throat fricative, not घ".
- यह and वह are written as spoken: ye, vo. In Roman, `fit_check.py` drops a final h after a vowel, so ye and yeh both read "holds well". In Devanagari it counts the written ह as a closing consonant, so यह, वह and कह come out "sing it to check" on a held note. Trust the Devanagari reading and sing the word before you keep it on a hold.

### Spelling the spoken form

- Drop every schwa that is not spoken (see [Schwa deletion](#schwa-deletion)): kam-laa, not ka-ma-laa; sam-jhaa, not sa-ma-jhaa.
- Split syllables with `-` inside a word and spaces between words, exactly as in the lyric file `fit_check.py` reads. `_` carries a syllable onto the next note.
- English words come in two kinds:
  - **Loanwords Hindi has absorbed** and says the Hindi way (स्टेशन, नंबर, लोकल, प्रेशर कुकर) are written in Devanagari in the master and spelled as spoken in the romanization: ste-shan, nam-bar, lo-kal.
  - **English meant to be sung as English** (a code-switched phrase such as "baby" or "one more time") stays in Latin letters with English spelling in both layers, as vendors advise for AI singers (see [AI singers](#ai-singers)).
  `fit_check.py` weighs both by the Hindi rules above, which can misjudge an English syllable; judge English syllables by ear.
- Do not use diacritics (ā, ṭ). `fit_check.py` does not read them, and an AI singer may take an accent for a stress mark ([Udio help centre](https://help.udio.com/en/articles/10716541-prompt-like-a-master)).
- One spelling per word throughout the song.

(example)
- मैं हिंदी में हँसती हूँ
- main hin-dee mein ha~s-tee hoon
- "I (f.) laugh in Hindi"

---

## Minimal pairs

Six contrasts change meaning in Hindi, and they are exactly where English-trained voices and casual romanization slip ([Wikipedia: Hindustani phonology](https://en.wikipedia.org/wiki/Hindustani_phonology)). The example pairs below are standard dictionary words.

| Contrast | Pair (Devanagari · house style · gloss) | What goes wrong |
|---|---|---|
| Vowel length | दिन · din · "day" / दीन · deen · "humble" | sung or typed short for long |
| Vowel length | सुना · su-naa · "heard" / सूना · soo-naa · "deserted" | the same |
| Vowel length | सदा · sa-daa · "always" / सादा · saa-daa · "plain" | both typed "sada" ([Soundverse](https://www.soundverse.ai/blog/article/best-ai-song-generator-for-hindi-songs)) |
| Dental / retroflex | ताल · taal · "rhythm" / टाल · taal (Taal) · "put off" | retroflex flattened to English t |
| Dental / retroflex | दाल · daal · "lentils" / डाल · daal (Daal) · "branch" | the same |
| Aspiration | कान · kaan · "ear" / खान · khaan · "mine, quarry" | h dropped |
| Aspiration | पल · pal · "moment" / फल · phal · "fruit" | ph sung as f |
| Nasal vowel / nasal consonant | हँस · ha~s · "laugh!" / हंस · hans · "swan" | ~ read as n |
| Flap | पढ़ना · padh-naa (paRh-naa) · "to read" | flap sung as a stop |
| Nuqta | सजा · sa-jaa · "decorated" / सज़ा · sa-zaa · "punishment" | nuqta dropped |
| Nuqta | राज · raaj · "rule" / राज़ · raaz · "secret" | the same |
| Nuqta | जरा · ja-raa · "old age" / ज़रा · za-raa · "a little" | the same |

The nuqta pairs are from [Anuvaadika](https://www.anuvaadika.com/blog/common-hindi-translation-mistakes-1/); the length, retroflex, aspiration and nasal pairs from [Wikipedia: Hindustani phonology](https://en.wikipedia.org/wiki/Hindustani_phonology).

**The nuqta cuts both ways.**
- Many Hindi speakers merge ज़ फ़ ख़ ग़ क़ into ज फ ख ग क ([Wikipedia: Hindustani phonology](https://en.wikipedia.org/wiki/Hindustani_phonology)), so whether the singer voices z or j is a style choice. Record the choice on the sheet, and keep the nuqta in the master text either way, so the information is never lost. Critics do notice dropped Urdu sounds in film songs ([The News, "Bollywood should mind its Ks and Qs"](https://thenews.com.pk/print/1147436-bollywood-should-mind-its-ks-and-qs-when-using-urdu-words)).
- Adding a nuqta to a native word is also an error. सफल (sa-phal, "successful") is a native word; सफ़ल is not a word at all ([Anuvaadika](https://www.anuvaadika.com/blog/common-hindi-translation-mistakes-1/)). Likewise फिर (phir, "again") and फूल (phool, "flower") take no nuqta, while ज़िंदगी (zin-da-gee, "life") and इंतज़ार (in-ta-zaar, "waiting") do. Check a dictionary when unsure.

**Chandrabindu and anusvara.** Chandrabindu (ँ) nasalizes the vowel: चाँद (chaand, "moon"), माँ (maa~, "mother"), हूँ (hoon, "am"). Anusvara (ं) before a consonant is a nasal consonant: गंगा (gan-gaa), हिंदी (hin-dee). Over a vowel sign that rises above the line, the dot is written even for a nasal vowel: मैं, में ([SuccessCDS, अनुनासिक](https://www.successcds.net/Class10/hindi/anunasik.html)).

**Vowel quality.** ऐ is a single long vowel close to the vowel of English "bed" held long, not the diphthong of "high"; औ is a long open o ([Wikipedia: Hindustani phonology](https://en.wikipedia.org/wiki/Hindustani_phonology)). So *hai* sung like English "high" is wrong.

---

## Schwa deletion

Every Devanagari consonant carries an inherent short a (a schwa). Hindi drops many of them in speech, so the written form has more syllables than the sung one ([Wikipedia: Schwa deletion in Indo-Aryan languages](https://en.wikipedia.org/wiki/Schwa_deletion_in_Indo-Aryan_languages)):
- **At the end of a word, almost always:** राम (raam), नमक (na-mak, "salt"), not ra-ma or na-ma-ka.
- **Inside a word, between a vowel-consonant before and a consonant-vowel after:** रचना (rach-naa, "creation"), not ra-cha-naa.
- **Never where it would leave an unsayable cluster, and not two schwas in a row.**

About half of all written schwas are silent: 52.94% in the McGregor dictionary ([Arora, Gessler & Schneider, ACL 2020](https://arxiv.org/abs/2004.10353)). Rules predict deletion right about 89% of the time ([Wikipedia](https://en.wikipedia.org/wiki/Schwa_deletion_in_Indo-Aryan_languages)), and the errors cluster in loanwords from Persian, Arabic and English and in compounds ([Arora et al.](https://arxiv.org/abs/2004.10353)). Check those by ear or with a dictionary.

**Inflection moves the deleted vowel.** Adding an ending changes which schwa is silent, and so the syllable count ([Wikipedia](https://en.wikipedia.org/wiki/Schwa_deletion_in_Indo-Aryan_languages)):

| Word | Spoken (house style) | Syllables | Gloss |
|---|---|---|---|
| समझ | sa-majh | 2 | understanding |
| समझा | sam-jhaa | 2 | understood |
| समझना | sa-majh-naa | 3 | to understand |
| धड़कन | dhad-kan | 2 | heartbeat |
| धड़कनें | dhad-ka-nen | 3 | heartbeats |
| कमल | ka-mal | 2 | lotus |
| कमला | kam-laa | 2 | Kamla (a name) |
| लड़कियाँ | lad-ki-yaan | 3 | girls |

Two consequences for lyrics:
- **Count notes from the spoken form.** [craft-reference.md](craft-reference.md#writing-to-a-tune) gives the procedure.
- **Restoring a schwa to fill a note** (कमल sung ka-ma-la) is a known singing licence in classical and devotional settings ([Kaavyaalaya](https://kaavyaalaya.org/en/hindipoetrystructure2)). In pop it tends to sound like a mistake or an affectation; that judgement is an inference, not a measured finding. If a line restores a schwa on purpose, list it in the pronunciation note.

---

## AI singers

No controlled test compares scripts on Suno or Udio. What exists is vendor advice and one practitioner's report, and they agree.

**Give them Devanagari.**
- A New Delhi Hindi and Urdu singer-songwriter testing Suno v5 and v5.5 reports that "If I transliterate the lyric properly into Hindi or Urdu script, the output jumps up a full tier," while lyrics given as English meaning are "not worth salvaging." This is **one practitioner's** experience ([Abhishek Chaudhary](https://abhishekchaudhary.com/blog/suno-udio-hindi-songwriters-producer-view)).
- Vendors say the same: write Hindi in Devanagari and English words in Latin letters ([Soundverse](https://www.soundverse.ai/blog/article/best-ai-song-generator-for-hindi-songs); [HookGenius](https://hookgenius.app/learn/suno-hindi-prompts/)).
- Paste only the Devanagari master into the lyrics box. Suno "reads lyrics literally" and does not support IPA ([pronunciation guide on GitHub](https://github.com/bitwize-music-studio/claude-ai-music-skills/blob/main/reference/suno/pronunciation-guide.md), a practitioner guide), so a romanized helper line in the same box may get sung.
- Put a language statement in the style prompt, such as "Hindi vocals" ([HookGenius](https://hookgenius.app/learn/suno-hindi-prompts/), a vendor).

**Respell only a word that fails.** Draft and generate in Devanagari, listen, and retype only the failing word ([Autunes](https://www.autunes.com/blog/devanagari-vs-romanized-hindi-lyrics-for-ai-songs), a vendor). When one word comes out wrong, change as little as you can, cheapest first (an order put together from the sources above):
- Generate again a few times; the same spelling often comes out right on a later take.
- If it still fails, retype just that word in the other script. In Roman letters, double the long vowels and end a nasal vowel with n (main, hain, nahin), the spelling romanized Hindi readers expect.
- If the word sits on a long note, split it with hyphens.
- Failing that, replace it with a word of the same syllable shape.
- Some sounds may never come out right. Mark the word for a human singer before release.

Romanized Hindi words that are also English words (main, man, hai, to, do, par, bus) are the likeliest to be sung with English sounds. That is an inference from "reads literally", not a tested finding.

**Hyphens (Udio).** Udio's help centre says to split a word that sounds off into hyphenated syllables ("Un-be-liev-a-ble") and that accented characters shift stress ([Udio](https://help.udio.com/en/articles/10716541-prompt-like-a-master)). Its examples are English; nothing is documented for Hindi.

**One language per section.** Mixing languages inside a section "causes pronunciation drift" ([pronunciation guide on GitHub](https://github.com/bitwize-music-studio/claude-ai-music-skills/blob/main/reference/suno/pronunciation-guide.md)). For a Hinglish hook, keep the English words in Latin letters in the same line and test that line on its own.

**Known weak spots.** The same practitioner found, on Suno v5 ([Abhishek Chaudhary](https://abhishekchaudhary.com/blog/suno-udio-hindi-songwriters-producer-view), one practitioner):
- **Vowel length** collapses, so a line can scan or fail to scan on one vowel.
- **Retroflexes** (ट ठ ड ढ) come out as their nearest English sounds.
- **ग़** in ग़म (gham, "sorrow") came out as "ghum" across runs and spellings; he judged this not fixable by prompting.
- The default delivery has an English accent.

A vendor adds that stressing small words such as का and की "gives the game away" ([Soundverse](https://www.soundverse.ai/blog/article/best-ai-song-generator-for-hindi-songs)). Mark these words in the pronunciation note, write the line so they fall on weak notes, and expect a human take to be needed for the hardest ones.

(example) pronunciation note for a sheet:
- ग़म (gham, "sorrow"): ग़ is a throat fricative, not घ.
- टूटा (too-taa, TooTaa, "broken"): both t's retroflex.
- For AI singers: give the Devanagari lines. If ग़म still comes out as घम, swap in दुख (dukh, "sorrow"), which has the same one-syllable shape. On a held note, check it first: `fit_check.py` marks ग़म "holds well" but दुख "sing it to check", because the kh does not sustain.
