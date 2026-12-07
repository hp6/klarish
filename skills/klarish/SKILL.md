---
name: klarish
description: Translate between English and Klarish, a regular constructed language built from English (no irregular verbs or plurals, one letter per sound, no homophones). Use it when the user wants text translated to or from Klarish, wants to write in Klarish, asks whether some Klarish is correct, or wants Klarish grammar, spelling or vocabulary explained.
version: 1.0.0
metadata:
  openclaw:
    emoji: "🔤"
---

# Klarish

Klarish is fully defined by two files in this skill. Follow them exactly and never improvise a rule:

- `references/spec.md` holds the alphabet, respelling rules, homophone rule and grammar. Read it in full the first time you use this skill in a conversation.
- `references/lexicon.tsv` is the authoritative dictionary (`english⇥klarish⇥class⇥note`). Search it; don't load the whole file.

`scripts/klarish_check.py` (Python 3, standard library only) looks words up and lints text. If Python isn't available, do the same steps by hand with the spec and lexicon.

## Translating English → Klarish

1. **Look up every content word.** Run `python3 scripts/klarish_check.py lookup cat eat house`, or search the lexicon with `grep -i -P '^([^\t]*/)?eat[ /(\t]' references/lexicon.tsv`. Translate the English **lemma**, not the inflected form (*went* → look up *go*).
2. **Respell words the lexicon doesn't have** with spec §3. Then look the new form up. If it already exists with another meaning, apply the tie-break in spec §4 (add **-e**). Tell the user about every word you coined.
3. **Build the grammar** (spec §6). Use this checklist:
   - Plurals take **-es** every time, possession is owner **su** thing, and there are no contractions.
   - Build the verb group as **[did/wil] [no] [modal] [bi …-ing / hav …-ed] verb**.
   - The verb never agrees with the subject, and irregular English verbs become regular.
   - Yes/no questions start with **ke**. Question-word questions put the question word first. Neither changes word order.
   - Comparatives use **mor/mos** + adjective, and adverbs add **-li**.
   - The passive is **bi** + -ed (+ **bai**). Relative clauses use **dat**.
4. **Check the result**: `python3 scripts/klarish_check.py check "<your Klarish>"`. Fix every ERROR. A WARNING marks an unknown word, so make sure it's a proper name or a word you deliberately coined.
5. **Reply** with the Klarish text. Add a word-by-word gloss or notes when the user is learning, or when you coined words.

## Translating Klarish → English

Look up each word with `lookup`, which also breaks derived words into their parts (`unhapines` → `un- hapi -nes`). Read the verb group by its slots, and render natural English: restore irregular forms, articles and agreement. Unknown words are usually respelled English, so sound them out with spec §2.

## Checking or correcting Klarish

Run `check` on the text, then review the grammar by hand against the checklist above, since the script checks spelling and vocabulary only, not word order. For each mistake, cite the spec section that explains it.

## Pronunciation and text-to-speech

`python3 scripts/klarish_check.py ipa "<Klarish>"` prints IPA, following the rules in spec §2.6. Add `--ssml` to wrap each word in `<phoneme alphabet="ipa">` for SSML engines such as Azure, Amazon Polly or Google Cloud TTS. Add `--no-dots` to drop syllable dots for engines that reject them. For Kokoro TTS, use `--kokoro`: it drops the dots and moves stress marks before the vowel. Without that, Kokoro inserts stray vowels. Without Python, transcribe by hand with spec §2.6.

## Teaching and explaining

Answer from the spec and quote its examples. If the spec doesn't cover something, say so plainly instead of inventing a rule.

## Rules of thumb

- English letters **c, j, q, x** never appear. *ch* → **tsh**, *j* → **dz**, *x* → **ks**, *qu* → **kw**, *th* → **t/d**.
- One form, one meaning: *it* = it, **ite** = eat · *bai* = by, **baie** = buy · *tri* = three, **trie** = tree · *dem* = they, *dei* = day · *a* = a/an.
- The words *did* and *wil* carry tense. **-ed** is never the past tense on its own: *mi did go* = I went, *mi hav goed* = I have gone.
