# Klarish — A Clear Language

**Klarish** is a constructed language built from English. It keeps English vocabulary but removes every irregularity:
- one letter per sound
- no irregular verbs or plurals
- no homophones
- stress always on the first syllable of the root

> Da tshaildes bi pleiing in da garden. — *The children are playing in the garden.*
> Mi no kan faind mi su kies. — *I can't find my keys.*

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

`audit` checks the lexicon for homophones and illegal letters. Run it after every lexicon edit.

## Editing the language

The spec and the lexicon must stay in agreement. When you add a word:
1. Respell it with spec §3.
2. Make sure its form is unused, or apply the §4 tie-break.
3. Add a row to `lexicon.tsv`.
4. Run `audit`.

Welcome to Klarish. **Welkom to Klarish.**
