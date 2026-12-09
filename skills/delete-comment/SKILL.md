---
name: delete-comment
description: Audit every code comment in a scope, classify each one (tautology, excuse, decision record), delete or relocate it, add a no-comments lint rule with a ratchet baseline, and report the lines shed. Use for /delete-comment, "remove comments", "ban comments", "comment cleanup".
argument-hint: "[path or section; default: whole repo]"
---

# delete-comment

Scope = the argument, else the whole codebase. Code edits follow ponytail (smallest complete change, delete dead code). Paths below are relative to this skill's folder.

## 1. Estimate first
`python3 scripts/scan.py <scope>` prints comments found, lines shed and % of code. Show it to the user before touching anything.

## 2. Inventory
`python3 scripts/scan.py <scope> --list` prints `file:line: text` for every comment. Pragmas (lint/type directives, license, shebang) are skipped and stay. Read each comment with the code around it. Skip none.

## 3. Classify
Exactly one label per comment (examples: `references/categories.md`):

| Label | Meaning | Action |
|---|---|---|
| tautology | repeats what the code already shows | delete |
| excuse | apologizes for hacky code ("workaround", "for now", "don't touch") | fix the code (rename, extract, remove the hack), then delete |
| decision record | why a choice was made: constraint, tradeoff, rejected option | move to `docs/adr/NNNN-title.md` (`references/adr-template.md`), then delete |

Tie-break: if a newcomer would lose a reason, it is a decision record; if they would lose nothing, it is a tautology. An excuse you cannot fix in this PR stays and is baselined (step 5).

Write the audit to `comment-audit.md`: `file:line | label | action`.

## 4. Apply
Edit in place, remove comment-only lines, collapse leftover blank lines, run formatter and tests. Behavior must not change: the diff is comment removals plus excuse fixes. Excuse fixes go in their own commit.

## 5. Ban comments, with a ratchet
Not every comment goes this PR, so the rule fails on new comments and tolerates old ones until they are removed (`references/lint-rules.md`):
- JS/TS: local ESLint rule + ESLint bulk suppressions.
- Any language: `scan.py <scope> --adopt` once, `--check` in CI, `--update` after each deletion. The baseline only goes down.

## Final report
Counts per label, files touched, ADRs created, lint/baseline files added, lines shed (estimated vs actual), what stays baselined and why.

## Improving this skill
`evals/check.sh` runs the scanner against `evals/sample.js` and asserts the expected counts; `evals/evals.json` holds test prompts with expected labels. Re-run after changing `scan.py`.
