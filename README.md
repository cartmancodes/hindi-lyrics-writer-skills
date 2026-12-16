# Hindi lyrics writer skills

A Claude skill for writing Hindi song lyrics that fit a melody.

Give it a melody (a MIDI file, or a take from the [music-decoder](https://github.com/cartmancodes/music-decoder) composer) and a brief. It writes Hindi lyrics that fit the tune note by note:
- one syllable per note;
- vowels a singer can hold on the long notes;
- lines that break where the music breaks;
- real rhyme;
- idiomatic Hindustani, not translated English.

It can also:
- write rap verses for pop-rap tracks;
- write a mukhda and antaras from just an idea;
- review Hindi lyrics you've already written.

> **Status: in development.** Nothing is installable yet. The design is in [docs/superpowers/specs/2026-12-17-hindi-lyrics-writer-design.md](docs/superpowers/specs/2026-12-17-hindi-lyrics-writer-design.md). Install instructions will come with the first release.

## What it will do

- **Fit lyrics to a melody.**
  - A script reads the melody and lays out its phrases, syllable slots and held notes.
  - It marks phrases that share a rhythm, so their lines can match.
  - A checker confirms the finished lyric fits.
- **Write like a Hindi lyricist.**
  - It uses the mukhda and antara form and correct grammatical gender, including the singer's own.
  - It keeps तू, तुम and आप consistent.
  - It rhymes on the word before any repeated tail, and uses idioms correctly.
  - It uses fresh imagery instead of cliché.
- **Handle Hinglish and rap.**
  - It writes verses sized to the beat and tempo, and mixes Hindi and English the way artists actually do.
- **Produce a lyric sheet.**
  - A Devanagari line, which AI singers handle best.
  - A consistent romanization for singers, and an English gloss.
  - The syllable-to-note alignment.

## License

[MIT](LICENSE)
