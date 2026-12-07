#!/usr/bin/env python3
"""Klarish checker — standard library only.

Usage:
  klarish_check.py check [--strict] [TEXT | -f FILE]   lint Klarish text (stdin if no TEXT)
  klarish_check.py lookup WORD [WORD ...]              look a word up (English or Klarish)
  klarish_check.py audit                               lint the lexicon itself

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
    args = ap.parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
