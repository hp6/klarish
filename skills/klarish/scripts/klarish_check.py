#!/usr/bin/env python3
"""Klarish checker — standard library only.

Usage:
  klarish_check.py check [--strict] [TEXT | -f FILE]   lint Klarish text (stdin if no TEXT)
  klarish_check.py lookup WORD [WORD ...]              look a word up (English or Klarish)
  klarish_check.py audit                               lint the lexicon itself
  klarish_check.py ipa [--kokoro | --ssml] [--no-dots] [--stress-on-vowel] [TEXT | -f FILE]
                                                       Klarish → IPA for text-to-speech

Exit status: 0 = clean, 1 = problems found (with --strict, unknown words count).
"""
import argparse
import difflib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LEXICON = os.path.join(HERE, "..", "references", "lexicon.tsv")

LETTERS = set("abdefghiklmnoprstuvwyz")
VOWELS = set("aeiou")
PREFIXES = ["un", "re", "pre", "mis"]
SUFFIXES = ["es", "ing", "ed", "er", "nes", "ful", "les", "abel", "li", "im"]
# Which word classes each affix attaches to (spec §7). Used by the audit.
AFFIX_CLASSES = {
    "es": {"noun", "pronoun"}, "ing": {"verb"}, "ed": {"verb"}, "er": {"verb"},
    "nes": {"adjective"}, "ful": {"noun"}, "les": {"noun"}, "abel": {"verb"},
    "li": {"adjective"}, "im": {"number"},
    "un": {"adjective", "verb"}, "re": {"verb"}, "pre": {"verb", "noun"}, "mis": {"verb"},
}
# Affixes that may also exist as a free word because they mean the same thing.
SAME_MEANING_AFFIX_WORDS = {"ful"}


def load_lexicon(path=LEXICON):
    rows = []
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            line = line.rstrip("\n")
            if not line or line.startswith("#") or line.startswith("english\t"):
                continue
            parts = line.split("\t")
            while len(parts) < 4:
                parts.append("")
            rows.append({"line": n, "english": parts[0], "klarish": parts[1],
                         "class": parts[2], "note": parts[3]})
    return rows


def spelling_problems(word):
    """Problems with letters/sequence rules, independent of the lexicon."""
    probs = []
    bad = sorted({ch for ch in word if ch not in LETTERS and ch != "-"})
    if bad:
        probs.append(f"illegal letter(s) {' '.join(bad)} (c j q x are never used; see spec §2)")
    for m in re.finditer(r"[wy](?![aeiou])", word):
        probs.append(f"'{m.group()}' must be followed by a vowel (spec §2.2)")
        break
    return probs


class Analyzer:
    def __init__(self, rows):
        self.forms = {}
        for r in rows:
            self.forms.setdefault(r["klarish"], []).append(r)
        self.english = {}
        for r in rows:
            for alt in re.split(r"/", r["english"]):
                key = re.sub(r"\s*\(.*?\)", "", alt).strip().lower()
                if key:
                    self.english.setdefault(key, []).append(r)

    def analyze(self, word, depth=0):
        """Return a list of morphemes if `word` is derivable, else None.
        Raises ValueError for an s|h boundary written without a hyphen."""
        if word in self.forms:
            return [word]
        if depth > 4:
            return None
        for p in PREFIXES:
            if word.startswith(p) and len(word) > len(p) + 1:
                rest = self.analyze(word[len(p):], depth + 1)
                if rest:
                    if p.endswith("s") and word[len(p)] == "h":
                        raise ValueError(f"write '{p}-{word[len(p):]}': s and h across a word part need a hyphen (spec §2.3)")
                    return [p + "-"] + rest
        for s in SUFFIXES:
            if word.endswith(s) and len(word) > len(s) + 1:
                rest = self.analyze(word[: -len(s)], depth + 1)
                if rest:
                    return rest + ["-" + s]
        return None

    def suggest(self, word):
        hints = []
        if word in self.english:
            hints += [f"English '{word}' = {r['klarish']}" for r in self.english[word]]
        close = difflib.get_close_matches(word, self.forms.keys(), n=3, cutoff=0.75)
        hints += [f"did you mean '{c}' ({self.forms[c][0]['english']})?" for c in close if c != word]
        return hints


TOKEN = re.compile(r"[A-Za-zʃ'’-]+")


def check_text(text, strict=False):
    an = Analyzer(load_lexicon())
    errors, warnings = [], []
    sentence_start = True
    for m in re.finditer(r"[A-Za-zʃ'’-]+|[.!?]", text):
        tok = m.group()
        if tok in ".!?":
            sentence_start = True
            continue
        is_name = tok[0].isupper() and not sentence_start
        sentence_start = False
        if tok.startswith("-") and tok[1:] in SUFFIXES or tok.endswith("-") and tok[:-1] in PREFIXES:
            continue  # an affix cited on its own, e.g. "-es" or "un-"
        word = tok.lower().strip("-")
        if "'" in word or "’" in word:
            errors.append((tok, "apostrophes/contractions are not used in Klarish (spec §9)"))
            continue
        probs = spelling_problems(word)
        if probs:
            errors += [(tok, p) for p in probs]
            continue
        if is_name:
            continue  # respelled proper name: letters checked, not the lexicon
        if word in an.forms:
            continue
        parts = word.split("-")
        for i, part in enumerate(parts):
            if not part:
                continue
            # allow 'mis-hap' style splits: a bare prefix before a hyphen
            if i < len(parts) - 1 and part in PREFIXES:
                continue
            if i == len(parts) - 1 and part == "im" and len(parts) > 1:
                continue  # ordinal on a compound number: tu-ten-wan-im
            try:
                ok = an.analyze(part)
            except ValueError as e:
                errors.append((tok, str(e)))
                continue
            if not ok:
                msg = f"'{part}' is not in the lexicon and is not a regular derivation"
                hints = an.suggest(part)
                if hints:
                    msg += " — " + "; ".join(hints)
                (errors if strict else warnings).append((tok, msg))
    return errors, warnings


def cmd_check(args):
    if args.file:
        text = open(args.file, encoding="utf-8").read()
    elif args.text:
        text = " ".join(args.text)
    else:
        text = sys.stdin.read()
    errors, warnings = check_text(text, strict=args.strict)
    for tok, msg in errors:
        print(f"ERROR   {tok}: {msg}")
    for tok, msg in warnings:
        print(f"WARNING {tok}: {msg}")
    if not errors and not warnings:
        print("OK — no problems found.")
    return 1 if errors else 0


def cmd_lookup(args):
    rows = load_lexicon()
    an = Analyzer(rows)
    status = 0
    for w in args.words:
        w = w.lower()
        hits = list(an.forms.get(w, [])) + [r for r in an.english.get(w, []) if r not in an.forms.get(w, [])]
        if not hits:
            try:
                parts = an.analyze(w)
            except ValueError as e:
                parts, hits = None, []
                print(f"{w}: {e}")
            if parts:
                print(f"{w}: derived = {' '.join(parts)}")
                continue
            print(f"{w}: not found" + ("" if not an.suggest(w) else " — " + "; ".join(an.suggest(w))))
            status = 1
        for r in hits:
            note = f"  [{r['note']}]" if r["note"] else ""
            print(f"{r['english']}\t{r['klarish']}\t{r['class']}{note}")
    return status


def cmd_audit(args):
    rows = load_lexicon()
    problems = []
    by_form, by_en = {}, {}
    for r in rows:
        by_form.setdefault(r["klarish"], []).append(r)
        by_en.setdefault((r["english"], r["class"]), []).append(r)
        for p in spelling_problems(r["klarish"]):
            problems.append(f"line {r['line']} {r['klarish']}: {p}")
        if r["klarish"] in set(PREFIXES) | set(SUFFIXES) and r["klarish"] not in SAME_MEANING_AFFIX_WORDS:
            problems.append(f"line {r['line']} {r['klarish']}: same form as an affix (spec §4)")
    for form, rs in by_form.items():
        if len(rs) > 1:
            problems.append(f"homophone '{form}': " + ", ".join(f"{r['english']} (line {r['line']})" for r in rs))
    for (en, cls), rs in by_en.items():
        if len(rs) > 1:
            problems.append(f"duplicate English key '{en}' ({cls}): " + ", ".join(r["klarish"] for r in rs))
    # A regular derivation must not land on a different word, unless that
    # entry is the derivation itself (its note says e.g. "gud + -li").
    def collides(form, derived, affix_label):
        return derived in by_form and not any(
            f"{form} + {affix_label}" in r["note"] for r in by_form[derived])
    for form, rs in by_form.items():
        classes = {r["class"] for r in rs}
        for s in SUFFIXES:
            if classes & AFFIX_CLASSES[s] and collides(form, form + s, "-" + s):
                problems.append(f"'{form}' + -{s} = '{form + s}', which is a different lexicon word")
        for p in PREFIXES:
            if classes & AFFIX_CLASSES[p] and collides(form, p + form, p + "-"):
                problems.append(f"{p}- + '{form}' = '{p + form}', which is a different lexicon word")
            if p.endswith("s") and form.startswith("h") and p + form in by_form:
                problems.append(f"'{p + form}' needs a hyphen at the s-h boundary")
    for p in problems:
        print(p)
    print(f"{len(rows)} entries, {len(problems)} problem(s).")
    return 1 if problems else 0


# ── Klarish → IPA ────────────────────────────────────────────────
# Spelling is phonemic (spec §2), so conversion is mechanical:
# letter → phoneme, every vowel is its own syllable (§2.1),
# stress on the first syllable of the root (§5).

PHONEME = {"a": "a", "e": "e", "i": "i", "o": "o", "u": "u",
           "b": "b", "d": "d", "f": "f", "g": "ɡ", "h": "h", "k": "k",
           "l": "l", "m": "m", "n": "n", "p": "p", "r": "ɾ", "s": "s",
           "sh": "ʃ", "t": "t", "v": "v", "w": "w", "y": "j", "z": "z"}
IPA_VOWELS = set("aeiou")
# Two-consonant onsets kept together when syllabifying (C1 C2 → .C1C2).
ONSETS = {a + b for a in "pbtdkɡf" for b in "lɾ"} | {"kw", "tw", "dw", "sw", "tʃ", "dz", "ts"}


def phonemes(word):
    out, i = [], 0
    while i < len(word):
        if word.startswith("sh", i):
            out.append("ʃ"); i += 2
        else:
            out.append(PHONEME[word[i]]); i += 1
    return out


def syllabify(phs):
    """Split a phoneme list into syllables: one vowel per syllable."""
    nuclei = [i for i, p in enumerate(phs) if p in IPA_VOWELS]
    if not nuclei:
        return ["".join(phs)]
    cuts = []
    for a, b in zip(nuclei, nuclei[1:]):
        cons = b - a - 1
        if cons == 0:
            cuts.append(b)
        elif cons >= 2 and phs[b - 2] + phs[b - 1] in ONSETS:
            cuts.append(b - 2)
        else:
            cuts.append(b - 1)
    sylls, start = [], 0
    for c in cuts + [len(phs)]:
        sylls.append("".join(phs[start:c])); start = c
    return sylls


def word_to_ipa(word, an, syllable_dots=True):
    """IPA for one Klarish word (lowercase, legal letters, may contain hyphens)."""
    parts = [p for p in word.split("-") if p]
    pieces = []
    for n, part in enumerate(parts):
        prefix, root = "", part
        # Stress skips a prefix only when the word really is prefix + known root.
        try:
            morphs = an.analyze(part)
        except ValueError:
            morphs = None
        if morphs and morphs[0].endswith("-"):
            prefix = morphs[0][:-1]
            root = part[len(prefix):]
        elif part in PREFIXES and n < len(parts) - 1:
            prefix, root = part, ""  # "mis-hap": bare prefix before a hyphen
        is_suffix = n > 0 and part in SUFFIXES
        pre = syllabify(phonemes(prefix)) if prefix else []
        body = syllabify(phonemes(root)) if root else []
        if body and not is_suffix:
            # first root gets primary stress, later roots (compound numbers) secondary
            body[0] = ("ˌ" if any(x[0] in "ˈˌ" for x in pieces) else "ˈ") + body[0]
        pieces.extend(pre + body)
    if len(pieces) == 1:
        pieces[0] = pieces[0].lstrip("ˈˌ")  # no stress mark on one-syllable words
    return ("." if syllable_dots else "").join(pieces).replace(".ˈ", "ˈ").replace(".ˌ", "ˌ")


def stress_on_vowel(ipa):
    """Move each stress mark from the syllable onset to just before its vowel.
    Kokoro (misaki phoneme style) expects this; with the mark before the onset
    it inserts a stray vowel ("ˈhelo" is heard as "a-hello")."""
    return re.sub(r"([ˈˌ])([^aeiouˈˌ .]+)", r"\2\1", ipa)


def text_to_ipa(text, syllable_dots=True, vowel_stress=False):
    an = Analyzer(load_lexicon())
    errors = []

    def conv(m):
        tok = m.group()
        word = tok.lower()
        probs = spelling_problems(word.replace("'", ""))
        if probs or "'" in word:
            errors.append((tok, probs[0] if probs else "apostrophe"))
            return tok
        ipa = word_to_ipa(word, an, syllable_dots)
        return stress_on_vowel(ipa) if vowel_stress else ipa

    out = re.sub(r"[A-Za-z'-]+", conv, text)
    return out, errors


def cmd_ipa(args):
    if args.file:
        text = open(args.file, encoding="utf-8").read()
    elif args.text:
        text = " ".join(args.text)
    else:
        text = sys.stdin.read()
    if args.kokoro:
        args.no_dots = args.stress_on_vowel = True
    if args.ssml:
        an = Analyzer(load_lexicon())
        from xml.sax.saxutils import escape, quoteattr
        errors, chunks = [], []
        for m in re.finditer(r"[A-Za-z'-]+|[^A-Za-z'-]+", text):
            tok = m.group()
            if re.match(r"[A-Za-z'-]", tok):
                probs = spelling_problems(tok.lower())
                if probs:
                    errors.append((tok, probs[0])); chunks.append(escape(tok)); continue
                ph = word_to_ipa(tok.lower(), an, syllable_dots=not args.no_dots)
                if args.stress_on_vowel:
                    ph = stress_on_vowel(ph)
                chunks.append(f'<phoneme alphabet="ipa" ph={quoteattr(ph)}>{escape(tok)}</phoneme>')
            else:
                chunks.append(escape(tok))
        out = "<speak>" + "".join(chunks).strip() + "</speak>"
    else:
        out, errors = text_to_ipa(text, syllable_dots=not args.no_dots,
                                  vowel_stress=args.stress_on_vowel)
    for tok, msg in errors:
        print(f"ERROR   {tok}: {msg}", file=sys.stderr)
    print(out.strip())
    return 1 if errors else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check Klarish text and lexicon.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", help="lint Klarish text")
    c.add_argument("text", nargs="*")
    c.add_argument("-f", "--file")
    c.add_argument("--strict", action="store_true", help="treat unknown words as errors")
    c.set_defaults(fn=cmd_check)
    l = sub.add_parser("lookup", help="look up English or Klarish words")
    l.add_argument("words", nargs="+")
    l.set_defaults(fn=cmd_lookup)
    a = sub.add_parser("audit", help="lint the lexicon")
    a.set_defaults(fn=cmd_audit)
    i = sub.add_parser("ipa", help="convert Klarish text to IPA (for TTS engines)")
    i.add_argument("text", nargs="*")
    i.add_argument("-f", "--file")
    i.add_argument("--ssml", action="store_true", help="wrap each word in an SSML <phoneme> tag")
    i.add_argument("--no-dots", action="store_true", help="omit syllable dots")
    i.add_argument("--stress-on-vowel", action="store_true", help="put stress marks before the vowel, not the syllable")
    i.add_argument("--kokoro", action="store_true", help="format for Kokoro TTS: --no-dots --stress-on-vowel")
    i.set_defaults(fn=cmd_ipa)
    args = ap.parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
