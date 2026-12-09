# Comment categories

## tautology: delete
```
i += 1  # increment i
# loop over items
for item in items:
```
Test: remove it and the code says the same thing. Commented-out code is a tautology too (git has it).

## excuse: fix the code, then delete
```
# hack: sleep so the race doesn't show up
# for now we swallow the error
# don't touch, it works
```
Fixes: rename so the name says it, extract a function, replace the sleep with the real wait, handle the error. A comment that excuses ugly code lets the agent leave the ugly code behind.

## decision record: move to an ADR, then delete
```
# 3 retries: payment API times out ~2% of calls; a 4th retry tripled duplicate charges.
```
It answers "why this and not the obvious alternative". Goes to `docs/adr/NNNN-payment-retries.md`.
Ponytail `shortcut: <limit>, <when to upgrade>` comments are decision records too.

## Not counted
Lint/type directives, license headers, shebangs. `scan.py` skips them. Docstrings are not scanned.
