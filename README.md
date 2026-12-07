# Klarish — A Clear Language

**Klarish** is a constructed language built from English. It keeps English vocabulary but removes every\* irregularity:
- one letter per sound (only exception: **sh** = /ʃ/)
- no irregular verbs or plurals
- no homophones
- stress always on the first syllable of the root

\*almost

> Da tshaildes bi pleiing in da garden. — *The children are playing in the garden.*
> Mi no kan faind mi su kies. — *I can't find my keys.*

### Examples

Each sentence has a recording made with Kokoro TTS (voice `am_michael`) from the IPA that the checker generates.

| Klarish | English | What it shows | Listen |
|---------|---------|---------------|--------|
| Mi hav a kat. | I have a cat. | Basic word order, article **a** | [▶](#mi-hav-a-kat) |
| Wan dei, shi did go hom. | One day, she went home. | Past tense with **did**; *ei* = two syllables | [▶](#wan-dei-shi-did-go-hom) |
| Da tshaildes bi pleiing. | The children are playing. | Regular plural **-es**; **bi** + -ing; *ch* → **tsh** | [▶](#da-tshaildes-bi-pleiing) |
| Mi did no kan faind mi su kies. | I couldn't find my keys. | Verb group order: tense, **no**, modal; possessive **su** | [▶](#mi-did-no-kan-faind-mi-su-kies) |
| Ke yu wil kam to da park? | Will you come to the park? | Yes/no question with **ke**; tapped **r** | [▶](#ke-yu-wil-kam-to-da-park) |
| Hi bi veri unhapi. | He is very unhappy. | Prefix **un-**; stress stays on the root | [▶](#hi-bi-veri-unhapi) |
| Mi su dzob bi in da siti. | My job is in the city. | *j* → **dz**; *c* → **s** | [▶](#mi-su-dzob-bi-in-da-siti) |
| Tu-ten-wan kates did ite da fish. | Twenty-one cats ate the fish. | Compound numbers; **ite** (eat) vs. **it** (it) | [▶](#tu-ten-wan-kates-did-ite-da-fish) |

#### Listen

##### Mi hav a kat.

https://github.com/user-attachments/assets/29ae61b9-b4d9-4a50-94b7-cb2414efe045

##### Wan dei, shi did go hom.

https://github.com/user-attachments/assets/c45e3c28-11fb-4aef-9a23-4a7003cf6143

##### Da tshaildes bi pleiing.

https://github.com/user-attachments/assets/5e3cf479-8e1c-42ea-8378-2a8d114a2e43

##### Mi did no kan faind mi su kies.

https://github.com/user-attachments/assets/4f6e0eb0-cdfd-4c93-acdc-d6c63324ee71

##### Ke yu wil kam to da park?

https://github.com/user-attachments/assets/43c3664a-6f11-4c24-a869-7baf2fb79d06

##### Hi bi veri unhapi.

https://github.com/user-attachments/assets/f7f9909a-c051-4976-90b1-2393b5d2c405

##### Mi su dzob bi in da siti.

https://github.com/user-attachments/assets/168c228d-983d-4410-b0a7-eff145e12430

##### Tu-ten-wan kates did ite da fish.

https://github.com/user-attachments/assets/29ac80a1-7e0b-45d2-98c4-1c0d35fac534

### A longer example

The opening of H. G. Wells's *The War of the Worlds* (1898, public domain). The spec (§10.4) has the full excerpt and notes on each rule it uses.

> Nobodi wud hav bilived, in da last yires ov da ten-nain-im sentshuri, dat dis werld did bi biing wotshed kinli and klosli bai intelidzenses mor greit dan man su and yet az mortal az hi su […] Yet akros da galf ov speis, maindes dat bi to wi su maindes az wi su bi to dat ov da bistes dat perish, intelektes vast and kul and unsimpatetik, did rigard dis ert wid envius aies, and sloli and shurli did dro dem su planes agenst wi. And erli in da tu-ten-im sentshuri, da greit disiluzenment did kam.

> *No one would have believed in the last years of the nineteenth century that this world was being watched keenly and closely by intelligences greater than man's and yet as mortal as his own […] Yet across the gulf of space, minds that are to our minds as ours are to those of the beasts that perish, intellects vast and cool and unsympathetic, regarded this earth with envious eyes, and slowly and surely drew their plans against us. And early in the twentieth century came the great disillusionment.*

## Language choices

The goal is a language that is much easier to learn, with as few exceptions and confusing grammar rules as possible. Each choice below serves that goal. The [spec](skills/klarish/references/spec.md) has the full rules.

- **English vocabulary, respelled by sound.** Words stay recognizable (*wota*, *haus*, *frend*), and a fixed respelling rule turns any English word into Klarish, so the vocabulary has no limit.
- **Plain Latin letters, no accents.** Everything can be typed on any keyboard. *c, j, q, x* are dropped as redundant, and **sh** is the one digraph.
- **Sounds most people can say.** *th* becomes **t/d**, English *r* becomes a tapped **r**, *ch* becomes **tsh**, *j* becomes **dz**. Five pure vowels (*a e i o u*) with no length distinction.
- **Every vowel is its own syllable.** *dei* is de-i, so spelling and syllables always line up.
- **Consonant clusters stay.** Breaking up *strong* or *drink* would make words harder to recognize.
- **Stress is always on the first syllable of the root.** It never has to be learned word by word.
- **One form, one meaning.** No homophones: when two English words would collide, the newer one adds **-e** (*it* "it" / *ite* "eat", *bai* "by" / *baie* "buy"). Clarity wins over looking like English.
- **Words never change shape for grammar.** Small marker words do the work: **did** (past), **wil** (future), **no** (not), **ke** (question), **su** (possession). They go into a verb group with a fixed slot order.
- **Regular endings only.** One plural (**-es**), one participle (**-ed**), and a small set of word-building affixes that always mean the same thing.
- **Numbers build themselves.** *tu-ten-wan* = 21, *han-tu-ten-tri* = 123, and **-im** makes ordinals.

This repository is an **Agent Skill**. AI agents (OpenClaw, Claude, Codex and other tools that support the open [Agent Skills](https://agentskills.io) format) can use it to translate to and from Klarish, write in it, check it, and teach it.

## What's inside

```
skills/klarish/
  SKILL.md                    instructions the agent follows
  references/spec.md          the complete language specification (start here)
  references/lexicon.tsv      the authoritative dictionary
  scripts/klarish_check.py    lookup + linter (Python 3, standard library only)
```

The full language definition is in **[skills/klarish/references/spec.md](skills/klarish/references/spec.md)**.

## Install

**OpenClaw**
```bash
openclaw skills install ./skills/klarish
```

**Claude Code** (personal skills folder; use `.claude/skills/` for a single project)
```bash
cp -r skills/klarish ~/.claude/skills/
```

**Other Agent Skills tools**: copy `skills/klarish` into the tool's skills folder (for example `~/.agents/skills/`).

**ClawHub**: publish the `skills/klarish` folder with the ClawHub CLI or web UI. Skills on ClawHub are licensed MIT-0. Bump `version` in `SKILL.md` for every release.

## Using the checker directly

```bash
python3 skills/klarish/scripts/klarish_check.py lookup eat tree they
```

```bash
python3 skills/klarish/scripts/klarish_check.py check "Mi did ite da frut."
```

```bash
python3 skills/klarish/scripts/klarish_check.py audit
```

```bash
python3 skills/klarish/scripts/klarish_check.py ipa "Mi bi gud."
```

`ipa` converts Klarish to IPA (`mi bi ɡud.`). Add `--ssml` to get `<phoneme>` tags that text-to-speech engines accepting IPA (Azure, Amazon Polly, Google Cloud TTS, or Kokoro's phoneme input) can speak.

**Listening with Kokoro** (free, local, Apache-2.0). Tested with `kokoro-onnx` 0.6.1 and the v1.0 model files. The project's reference voice is `am_michael`:

```python
import subprocess, soundfile as sf
from kokoro_onnx import Kokoro

ipa = subprocess.run(["python3", "skills/klarish/scripts/klarish_check.py", "ipa", "--kokoro", "Mi bi gud, tank yu."],
                     capture_output=True, text=True).stdout
audio, sr = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin").create(ipa, voice="am_michael", is_phonemes=True)
sf.write("klarish.wav", audio, sr)
```

`audit` checks the lexicon for homophones and illegal letters. Run it after every lexicon edit.

## Editing the language

The spec and the lexicon must stay in agreement. When you add a word:
1. Respell it with spec §3.
2. Make sure its form is unused, or apply the §4 tie-break.
3. Add a row to `lexicon.tsv`.
4. Run `audit`.

Welcome to Klarish. **Welkom to Klarish.**
