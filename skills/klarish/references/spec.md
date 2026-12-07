# Klarish — Language Specification

**Version 1.0** · This document is the complete definition of Klarish. Anything not stated here is not part of the language. The word list in `lexicon.tsv` is the authoritative dictionary. Section 3 explains how to make words that are not in it yet.

**Klarish** (from *klar*, the Germanic word for "clear") is a constructed language built from English. It keeps English vocabulary but removes every irregularity, every exception, and every mismatch between spelling and sound. If you can read it, you can say it. If you can say it, you can spell it.

---

## 1. Design Principles

1. **One letter = one sound.** No silent letters, no sounds that change with context. **sh** is the only digraph. It is written with two letters for easy typing but counts as one letter.
2. **One sound = one spelling.** No sound can be written in two ways.
3. **One word = one meaning.** Klarish has no homophones (§4).
4. **Every rule has zero exceptions.** If the plural marker is *-es*, then *every* noun uses *-es*.
5. **No difficult sounds.** No *th*, no English *r* (Klarish uses a tap instead), no /ʒ/, no nasal vowels, no tones, no vowel length.
6. **Stress is predictable.** It always falls on the first syllable of the root.
7. **Word order does the work.** Subject–verb–object, and no case endings.

---

## 2. Alphabet & Sounds

Klarish has **23 letters**: 22 single Latin letters plus the digraph **sh**.

> a · b · d · e · f · g · h · i · k · l · m · n · o · p · r · s · sh · t · u · v · w · y · z

The letters **c, j, q, x** are never used.

### 2.1 Vowels (5)

| Letter | Sound | Like English… |
|--------|-------|---------------|
| **a** | /a/ | f**a**ther |
| **e** | /e/ | b**e**d |
| **i** | /i/ | mach**i**ne |
| **o** | /o/ | g**o** (pure, no glide) |
| **u** | /u/ | r**u**le |

**Every vowel letter is its own syllable.** Klarish has no diphthongs. The sound of English "boy" is written **oi** and said as two quick syllables, *o-i*. Likewise **au** = *a-u*, **ai** = *a-i*, **ei** = *e-i*. Vowel length never changes meaning.

### 2.2 Consonants (18)

| Letter | Sound | Like English… |
|--------|-------|---------------|
| **b** | /b/ | **b**at |
| **d** | /d/ | **d**og |
| **f** | /f/ | **f**un |
| **g** | /g/ | **g**o (always hard) |
| **h** | /h/ | **h**at |
| **k** | /k/ | **k**ite |
| **l** | /l/ | **l**et |
| **m** | /m/ | **m**an |
| **n** | /n/ | **n**et |
| **p** | /p/ | **p**en |
| **r** | /ɾ/ | Spanish pe**r**o (a single tap, never the English "r") |
| **s** | /s/ | **s**un (always voiceless) |
| **sh** | /ʃ/ | **sh**ip |
| **t** | /t/ | **t**op |
| **v** | /v/ | **v**an |
| **w** | /w/ | **w**et (only before a vowel) |
| **y** | /j/ | **y**es (only before a vowel) |
| **z** | /z/ | **z**oo |

**w** and **y** are always consonants and always come before a vowel. Klarish writes *slo* (slow), never *slow*.

### 2.3 Letter combinations

Klarish has no other digraphs. In every other combination, each letter keeps its own sound:

| Written | Said | Example |
|---------|------|---------|
| **ng** | /n/ + /g/, both pronounced | *sing* = s-i-n-g |
| **nk** | /n/ + /k/ | *tink* (think) |
| **ts** | /t/ + /s/ | *tsunami* |
| **tsh** | /t/ + /ʃ/, i.e. English *ch* | **tshaild** (child) |
| **dz** | /d/ + /z/, replaces English *j* | **dzob** (job) |
| **ks** | /k/ + /s/, replaces English *x* | **siks** (six) |
| **kw** | /k/ + /w/, replaces English *qu* | **kwik** (quick) |

**The s-h rule.** Writing **sh** always means /ʃ/. If an **s** and an **h** meet across a word part, a hyphen separates them: **mis-hap**, *not* "mishap".

### 2.4 Syllables and clusters

Consonant clusters are allowed (**str**ong, **dr**ink, pa**rk**, si**ks**, **kl**ok) as long as every written consonant is pronounced. Speakers who find a cluster hard may add a short, quiet vowel between its consonants. The spelling does not change.

### 2.5 English sounds that Klarish removes

| English sound | Klarish | Example |
|---------------|---------|---------|
| *th* /θ/ (think) | **t** | tink, tri (three) |
| *th* /ð/ (this) | **d** | dis, da |
| *ch* /tʃ/ (chip) | **tsh** | tship, titsh (teach) |
| *j, dg* /dʒ/ (judge) | **dz** | dzadz |
| *s* in *vision* /ʒ/ | **z** | vizen |
| *ng* /ŋ/ (sing) | **ng**, said n + g | sing |
| English *r* /ɹ/ | **r** (tap) | rod |
| *x* | **ks** / **gz** (as pronounced) | siks, igzampel |
| *c* | **k** or **s** (as pronounced) | kat, siti |
| *q(u)* | **kw** | kwin |
| *ph* | **f** | fon |
| *wh* | **w** | wat |

### 2.6 IPA transcription

Because spelling is phonemic, any Klarish text converts to IPA mechanically, which makes it usable with text-to-speech engines that accept IPA:

1. Map each letter with the tables in §2.1–2.2. **sh** = ʃ, **r** = ɾ, **g** = ɡ, **y** = j.
2. Every vowel starts a new syllable nucleus. Between two vowels, a single consonant begins the next syllable. In a cluster, the last consonant begins the next syllable, except that a stop or *f* + *l/r*, *kw, tw, dw, sw, tsh, dz, ts* stay together.
3. Mark primary stress (ˈ) on the first syllable of the root (§5). Later roots in a compound number get secondary stress (ˌ). One-syllable words get no mark.

> Da tshaildes bi pleiing in da garden. → da ˈtʃa.il.des bi ˈple.i.inɡ in da ˈɡaɾ.den.
> unhapines → unˈha.pi.nes · tu-ten-wan-im → ˈtuˌtenˌwan.im

---

## 3. Respelling English Words

This is how an English word becomes a Klarish word. Use it for any word that `lexicon.tsv` doesn't have, then check the result against the homophone rule (§4).

**Step 1. Start from the sound, not the spelling.** Use the careful dictionary pronunciation (General American consonants; vowels by the table below). Do not use casual reductions: *different* = **diferent**, not "difrent".

**Step 2. Stressed and full vowels** map by English vowel class:

| English vowel (example words) | Klarish |
|-------------------------------|---------|
| c**a**t, b**a**th, c**u**t, f**a**ther, p**a**rk | **a** |
| b**e**d, h**ea**d, m**a**ny | **e** |
| s**i**t, s**ee**, m**ea**t, k**ey** | **i** |
| h**o**t, l**o**ng, w**a**lk, t**a**ll, g**o**, h**o**me | **o** |
| p**u**t, g**oo**d, f**oo**d, tw**o** | **u** |
| d**ay**, m**a**ke | **ei** |
| m**y**, t**i**me | **ai** |
| h**ow**, h**ou**se | **au** |
| b**oy** | **oi** |
| m**u**sic, **u**se (/ju/) | **yu** |
| w**or**k, b**ir**d, t**ur**n (/ɜr/) | **er** |
| n**ear**, h**ere** | **ir** |
| th**ere**, h**air** | **er** |
| f**or**, d**oor**, m**ore** | **or** |
| p**oor**, s**ure** | **ur** |

**Step 3. Unstressed vowels.**
- The reduced vowel /ə/ takes the vowel letter English spells it with: **a**baut (about), gard**e**n, lis**e**n, riz**o**n (reason), wuman (woman).
- If English has no vowel letter there (*table*, *little*), write **e**: teib**el**, lit**el**.
- **A root that ends in unstressed /ər/ ends in -a**: wota (water), anda (under), leta (letter), kala (color), dokta (doctor).
- Endings that sound like *-tion* are written **-shen**, like *-sion* in *vision* **-zen**, like *-ture* **-tsha**: steishen, vizen, piktsha.

**Step 4. Consonants.** Write every consonant that is pronounced, using §2.5 for sounds Klarish doesn't have. Drop silent letters (*knife* → **naif**, *listen* → **lisen**, *hour* → **aua**). Write double letters once (*happy* → **hapi**). **r** is written wherever English pronounces it, except in the final *-a* rule above.

**Step 5. Check.** Every letter must be in §2. **w/y** must come before a vowel. The word must not already exist in the lexicon with another meaning (§4).

Proper names are respelled the same way: *London* → **Landen**, *Paul* → **Pol**.

---

## 4. One Form, One Meaning (Homophones)

Two different Klarish words may never share a spelling, and no word may share a spelling with a prefix or suffix (§7) unless it has the same meaning (*ful* "full" = *-ful*). English words that merge after respelling (*leave* and *live* both become *liv*) are separated by the **tie-break rule**:

1. A **closed-class word** (pronoun, article, particle, preposition, conjunction, number, question word, modal) keeps the plain form.
2. Otherwise the word already in the lexicon keeps the plain form.
3. The other word adds **-e**: *leave* → **live**, *eat* → **ite** (*it* is the pronoun), *buy* → **baie** (*bai* is "by"), *tree* → **trie** (*tri* is "three").

The resulting **-e** is pronounced like any other vowel: *ite* = i-te. The lexicon records every tie-break, so always check it before you coin a word.

Merged English words that share **one meaning** are not homophones: *be/am/is/are* → **bi**, *who/whom* → **hu**.

---

## 5. Stress

**Stress always falls on the first syllable of the root.** Prefixes and suffixes are never stressed.

- **wota** → **WO**-ta
- **unhapines** → un-**HA**-pi-nes
- **abaut** → **A**-ba-ut

There are no exceptions.

---

## 6. Grammar

### 6.1 Word order

**Subject – Verb – Object.** Adjectives, numbers, articles and determiners come before the noun. Most adverbs come after the verb phrase or at the start of the sentence. Short frequency and focus adverbs go inside the verb group (§6.5).

> Da smol kat did ite da fish kwikli. — *The small cat ate the fish quickly.*

### 6.2 Nouns

| Function | Form | Example |
|----------|------|---------|
| Singular | bare root | kat (cat) |
| Plural | root + **-es** | kates (cats) |
| Possession | owner + **su** + thing owned | da kat su teil (the cat's tail) |

Every noun takes **-es**, including nouns that end in a vowel. There are no irregular plurals:

- wan man → tu manes (one man → two men)
- wan tshaild → tu tshaildes (one child → two children)
- wan fish → tu fishes (one fish → two fish)
- wan ki → tu kies (one key → two keys)

Numbers and quantity words do not remove the plural: *tri kates*, *meni kates*.

### 6.3 Articles and determiners

| Word | Meaning |
|------|---------|
| **da** | the |
| **a** | a / an |
| **dis** | this / these |
| **dat** | that / those |
| **sam** | some |
| **eni** | any |
| **ol** | all |
| **everi** | every |
| **itsh** | each |
| **meni** | many |
| **matsh** | much |
| **no** | no (as in "no money") |

Determiners never change form. A plural noun gets its plural from the noun itself: *dis kat* (this cat), *dis kates* (these cats). A determiner can also stand alone as a pronoun: *Mi wont dat.* (I want that.) · *dat ov da bistes* (those of the beasts).

### 6.4 Pronouns

| Person | Pronoun | Possessive | Reflexive |
|--------|---------|------------|-----------|
| I / me | **mi** | mi su | mi self |
| you (one person) | **yu** | yu su | yu self |
| he / him | **hi** | hi su | hi self |
| she / her | **shi** | shi su | shi self |
| it | **it** | it su | it self |
| we / us | **wi** | wi su | wi self |
| you (more than one) | **yues** | yues su | yues self |
| they / them | **dem** | dem su | dem self |

Pronouns have no case: *mi* means both "I" and "me". The possessive is the normal owner + **su** pattern. *Mine*, *yours* and the rest are also *mi su*, *yu su*…: "Da buk bi mi su." (The book is mine.)

### 6.5 Verbs

Verbs **never change for person or number**. The bare root is the present tense.

| English | Klarish |
|---------|---------|
| I go | mi go |
| she eats | shi ite |
| they run | dem ran |

Each verb has exactly two derived forms, and both are always regular:

- **-ing form** = root + **-ing**: going, iteing, siing
- **-ed form** (participle) = root + **-ed**: goed, iteed, sied, bied

#### The verb group

A verb phrase is built in this fixed order. Every slot except the main verb is optional:

> **[tense]** · **[no / short adverb]** · **[modal]** · **[aspect]** · **main verb**

| Slot | Words |
|------|-------|
| tense | **did** (past), **wil** (future). No marker means present. |
| negation / short adverb | **no**, or one of **neva, olweis, ofen, samtaims, olredi, stil, dzast, olso, onli** |
| modal | **kan** (can, be able), **mas** (must), **shud** (should), **mei** (may, might), **wud** (would) |
| aspect | **bi** + -ing form (continuous), **hav** + -ed form (perfect) |

| Meaning | Klarish | English |
|---------|---------|---------|
| past | mi did go | I went |
| future | mi wil go | I will go |
| continuous | mi bi going | I am going |
| past continuous | mi did bi going | I was going |
| perfect | mi hav goed | I have gone |
| past perfect | mi did hav goed | I had gone |
| future perfect | mi wil hav goed | I will have gone |
| modal | mi kan go | I can go |
| past ability | mi did kan go | I could go |
| conditional | mi wud go | I would go |

**bi** is also the ordinary verb "to be": *Mi bi hapi.* (I am happy.) *Shi did bi a dokta.* (She was a doctor.) **hav** is also the ordinary verb "to have": *Mi hav a kat.* **du** is the ordinary verb "to do". Klarish never uses it as a helper.

#### Negation

**no** goes in its slot: after the tense marker if there is one, otherwise at the start of the verb group.

- mi no go — I don't go
- mi did no go — I didn't go
- mi wil no go — I won't go
- mi no kan faind… — I can't find…
- mi did no kan go — I couldn't go
- dem no bi going — they aren't going

Short frequency and focus adverbs use the same slot: *Shi neva hav iteed fish.* (She has never eaten fish.) *Mi did olweis go.* (I always went.) *Wi wil olso kam.* (We will also come.)

#### Questions

- **Yes/no questions**: put **ke** at the start and keep statement order.
  - Ke yu go? — Do you go?
  - Ke yu did go? — Did you go?
  - Ke yu wil kam? — Will you come?
- **Question-word questions**: the question word goes first, replaces *ke*, and takes the place of the thing asked about. Everything else stays in statement order.
  - Wat yu did ite? — What did you eat?
  - Wer yu go? — Where do you go?
  - Hu did go? — Who went?
  - Witsh buk yu wont? — Which book do you want?

| Klarish | English |
|---------|---------|
| **wat** | what |
| **hu** | who |
| **hu su** | whose |
| **witsh** | which |
| **wen** | when |
| **wer** | where |
| **wai** | why |
| **hau** | how |

#### Commands

A command is the bare verb, with no subject: *Kam hir!* (Come here!) *No go!* (Don't go!)

#### Infinitive / purpose

**to** + bare verb: *Mi nid to baie frut.* (I need to buy fruit.) *Shi did kam to help.* (She came to help.)

#### Passive

**bi** + -ed form, with **bai** for the doer: *Da buk did bi raiteed bai shi.* (The book was written by her.) The passive **bi** fills the main-verb slot, so the other slots combine with it normally: *did bi biing wotshed* (was being watched), *hav bied wotshed* (has been watched).

### 6.6 Clauses

- **Relative clauses**: noun + **dat** + clause, in normal order. *Da man dat mi did si* — the man (that) I saw. *Da kat dat did ite da fish* — the cat that ate the fish.
- **Conditions**: **if** … , then the main clause. Use **wil** for real conditions and **wud** for imagined ones. *If yu kam, mi wil bi hapi.* *If mi did hav mani, mi wud baie a kar.*
- **Conjunctions**: **and**, **or**, **bat** (but), **so**, **bikoz** (because), **dan** (than), **wail** (while), **oldo** (although), **until**, **unles**, **sins** (since), **weda** (whether), **nor**, **yet**, **bot … and** (both … and), **ida … or** (either … or), **nida … nor** (neither … nor).

### 6.7 Adjectives

Adjectives come **before** the noun and never change form.

| Function | Pattern | Example |
|----------|---------|---------|
| Basic | adjective + noun | big haus |
| Comparative | **mor** + adjective (+ **dan**) | mor big dan… (bigger than…) |
| Superlative | **mos** + adjective | da mos big (the biggest) |

- gud → mor gud → mos gud (good → better → best)
- bad → mor bad → mos bad (bad → worse → worst)

Equality uses **az** … **az**: *az big az a haus* (as big as a house), *az naroli az* (as narrowly as).

### 6.8 Adverbs

Add **-li** to an adjective: kwik → kwikli, slo → sloli, gud → gudli (well). Words that are adverbs only and don't come from an adjective are listed in the lexicon (nau, veri, olso…).

### 6.9 Prepositions

| Klarish | English | | Klarish | English |
|---------|---------|-|---------|---------|
| **in** | in | | **anda** | under |
| **on** | on | | **ova** | over |
| **at** | at | | **intu** | into |
| **to** | to | | **ontu** | onto |
| **from** | from | | **tru** | through |
| **ov** | of | | **during** | during |
| **wid** | with | | **araund** | around |
| **widaut** | without | | **abav** | above |
| **bai** | by | | **bilo** | below |
| **for** | for | | **bihaind** | behind |
| **abaut** | about | | **bisaid** | beside |
| **bifor** | before | | **nir** | near |
| **afta** | after | | **akros** | across |
| **bitwin** | between | | **agenst** | against |
| **amang** | among | | **toword** | toward |
| **ap** | up | | **daun** | down |
| **aut** | out | | **of** | off |
| **az** | as, like | | **apon** | upon |

Possession uses **su**, not *ov*. **ov** is for parts and amounts: *a kap ov ti* (a cup of tea).

---

## 7. Word Building

Every affix keeps one form and one meaning. Affixes join the root directly, with no hyphen. If joining creates a double letter, both letters are written and said (*ful* + *li* = *fulli*).

### Prefixes

| Prefix | Meaning | Example |
|--------|---------|---------|
| **un-** | not / reverse | unhapi (unhappy), undu (undo) |
| **re-** | again | remeik (remake) |
| **pre-** | before | preset (preset) |
| **mis-** | wrongly | mistel (misinform) |

### Suffixes

| Suffix | Makes… | Example |
|--------|--------|---------|
| **-es** | plural noun | kates |
| **-er** | person who does it | titsher (teacher), beiker (baker) |
| **-nes** | abstract noun | hapines (happiness), darknes (darkness) |
| **-ing** | ongoing action; also the action as a noun | lerning (learning) |
| **-ed** | participle: done, completed (*not* the past tense, which is **did**) | klined (cleaned) |
| **-ful** | full of | hopful (hopeful) |
| **-les** | without | hoples (hopeless) |
| **-abel** | can be done | iteabel (eatable), ridabel (readable) |
| **-li** | adverb | kwikli (quickly) |
| **-im** | ordinal number | tu-im (second) |

**Compounds** are written as one word: samting (something), everiwan (everyone), gudbai (goodbye).

---

## 8. Numbers

| | | | |
|---|---|---|---|
| 0 **ziro** | 1 **wan** | 2 **tu** | 3 **tri** |
| 4 **fore** | 5 **faiv** | 6 **siks** | 7 **seven** |
| 8 **eit** | 9 **nain** | 10 **ten** | 100 **han** |
| 1,000 **taus** | 1,000,000 **milion** | | |

*han* and *taus* are deliberate shortenings of *hundred* and *thousand*. *fore* ("four") follows the tie-break rule (§4) because *for* is the preposition.

**Compound numbers** are joined with hyphens, largest part first. A number **before** *ten / han / taus / milion* multiplies it, and a number **after** it adds to it:

- 11 ten-wan · 12 ten-tu · 20 tu-ten · 21 tu-ten-wan
- 100 han · 200 tu-han · 123 han-tu-ten-tri
- 2026 tu-taus-tu-ten-siks

**Ordinals** add **-im**: wan-im (first), tu-im (second), tri-im (third), ten-im (tenth), tu-ten-wan-im (twenty-first).

---

## 9. Writing Conventions

- Capitalize the first word of a sentence and proper names. Punctuation follows English.
- Hyphens appear only in compound numbers and at an s-h boundary (§2.3).
- English contractions don't exist in Klarish. Write the full form: *don't* → **no**, *I'm* → **mi bi**.

---

## 10. Sample Texts

### 10.1 Simple sentences

| Klarish | English |
|---------|---------|
| Mi hav a kat. | I have a cat. |
| Da kat bi sliping. | The cat is sleeping. |
| Shi did drink da wota. | She drank the water. |
| Wi wil go to da park. | We will go to the park. |
| Ke yu hav a pen? | Do you have a pen? |
| Mi no kan faind mi su kies. | I can't find my keys. |
| Da tshaildes bi pleiing in da garden. | The children are playing in the garden. |
| Da man dat mi did si bi mi su frend. | The man (that) I saw is my friend. |
| Da leta did bi raiteed bai mi su mada. | The letter was written by my mother. |
| If it rein, wi wil stei hom. | If it rains, we will stay home. |

### 10.2 A short story

> Wan dei, a smol gerl did wok intu da forest. Shi did si meni triees and berdes. Da san did bi shaining tru da lifes. Shi did sit anda a big trie and did rid a buk. Afta a long taim, shi did stand ap and did go bak to shi su haus. Shi did bi hapi.

**Translation:**

> One day, a small girl walked into the forest. She saw many trees and birds. The sun was shining through the leaves. She sat under a big tree and read a book. After a long time, she stood up and went back to her house. She was happy.

### 10.3 A practical dialogue

> **A:** Helo! Hau yu bi?
> **B:** Mi bi gud, tank yu. And yu?
> **A:** Mi bi gud. Ke yu wil go to da market todei?
> **B:** Yes, mi wil go afta lantsh. Ke yu wil kam wid mi?
> **A:** Yes! Mi nid to baie sam frutes.
> **B:** Gud! Mi wil mit yu at tu oklok.
> **A:** Si yu den!

**Translation:**

> **A:** Hello! How are you?
> **B:** I'm good, thank you. And you?
> **A:** I'm good. Will you go to the market today?
> **B:** Yes, I'll go after lunch. Will you come with me?
> **A:** Yes! I need to buy some fruit.
> **B:** Good! I'll meet you at two o'clock.
> **A:** See you then!

### 10.4 Extended example: *The War of the Worlds*

The opening of H. G. Wells's *The War of the Worlds* (1898, public domain) shows how Klarish handles long sentences and difficult vocabulary. The excerpt keeps sentences 1, 2, 7 and 8 of the first paragraph.

> Nobodi wud hav bilived, in da last yires ov da ten-nain-im sentshuri, dat dis werld did bi biing wotshed kinli and klosli bai intelidzenses mor greit dan man su and yet az mortal az hi su; dat wail manes did bi bizi wid dem su verius konsernes, dem did bi skrutinaized and stadied, meibi olmost az naroli az a man wid a maikroskop mei skrutinaiz da tranzient kritshaes dat sworm and maltiplai in a drop ov wota. Wid infinit kompleisensi, manes did go to and fro ova dis glob abaut dem su litel aferes, serin in dem su ashurans ov dem su empaia ova mata. […] Yet akros da galf ov speis, maindes dat bi to wi su maindes az wi su bi to dat ov da bistes dat perish, intelektes vast and kul and unsimpatetik, did rigard dis ert wid envius aies, and sloli and shurli did dro dem su planes agenst wi. And erli in da tu-ten-im sentshuri, da greit disiluzenment did kam.

**Original:**

> No one would have believed in the last years of the nineteenth century that this world was being watched keenly and closely by intelligences greater than man's and yet as mortal as his own; that as men busied themselves about their various concerns they were scrutinised and studied, perhaps almost as narrowly as a man with a microscope might scrutinise the transient creatures that swarm and multiply in a drop of water. With infinite complacency men went to and fro over this globe about their little affairs, serene in their assurance of their empire over matter. […] Yet across the gulf of space, minds that are to our minds as ours are to those of the beasts that perish, intellects vast and cool and unsympathetic, regarded this earth with envious eyes, and slowly and surely drew their plans against us. And early in the twentieth century came the great disillusionment.

**Notes**

| Klarish | Rule shown |
|---------|------------|
| wud hav bilived | modal + perfect in slot order (§6.5) |
| did bi biing wotshed | past + continuous + passive (§6.5) |
| ten-nain-im, tu-ten-im | ordinals of compound numbers (§8) |
| man su, wi su | possessive standing alone: "man's", "ours" (§6.4) |
| az mortal az, az naroli az | equality with az … az (§6.7) |
| did bi bizi wid | "busied themselves" restated with regular words: Klarish translates meaning, not English idiom |
| dat ov da bistes | determiner standing alone (§6.3) |
| da greit disiluzenment did kam | English "came the great…" put back into subject–verb order (§6.1) |
| kritsha, empaia, mata | final unstressed /ər/ → -a; *-ture* → -tsha (§3) |
| skrutinaiz, maikroskop, kompleisensi | respelled by sound with schwa = English letter (§3) |
| tranzient, disiluzenment | /ʒ/ and voiced *s* → z (§2.5) |
| klos vs kloz | *close* "near" and *close* "shut" are different sounds, so they are different words |

---

## 11. Quick Reference

| To… | Do this |
|-----|---------|
| Make a plural | Add **-es** (always) |
| Show possession | owner + **su** + thing |
| Say the past | **did** + verb |
| Say the future | **wil** + verb |
| Say "is …ing" | **bi** + verb**-ing** |
| Say "have …ed" | **hav** + verb**-ed** |
| Negate | **no** right after *did/wil*, otherwise first in the verb group |
| Ask yes/no | Start with **ke**, keep the order |
| Ask with a question word | Question word first, keep the order |
| Give a command | Bare verb |
| Make passive | **bi** + verb**-ed** (+ **bai** doer) |
| Join a relative clause | noun + **dat** + clause |
| Compare | **mor** / **mos** + adjective, **dan** = than |
| Make an adverb | Add **-li** |
| Make an ordinal | Add **-im** |
| Write an English *ch / j / x / qu* | **tsh / dz / ks / kw** |
| Split two words that sound the same | The later word adds **-e** (§4) |

---

## 12. Why Klarish Works

English has about 370 irregular verbs, more than 100 irregular plurals, and a spelling system where "ough" can be pronounced seven ways. Klarish keeps the vocabulary recognizable and removes every irregularity. A learner who knows the rules in this document knows **all** of the grammar. There is nothing else to learn.

Welcome to Klarish. **Welkom to Klarish.**
