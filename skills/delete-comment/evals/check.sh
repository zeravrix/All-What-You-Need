#!/usr/bin/env bash
# Asserts scan.py counts on the fixture, then exercises the ratchet.
set -e
root=$(cd "$(dirname "$0")/.." && pwd)
out=$(python3 "$root/scripts/scan.py" "$root/evals/sample.js")
grep -q "comments: 5 in 1 files" <<<"$out"
grep -q "lines shed: ~5" <<<"$out"
grep -q "(chars only, 0 lines): 1" <<<"$out"
t=$(mktemp -d); cp "$root/evals/sample.js" "$t/"; cd "$t"
python3 "$root/scripts/scan.py" . --adopt >/dev/null
python3 "$root/scripts/scan.py" . --check
echo "// new" >> sample.js
! python3 "$root/scripts/scan.py" . --check >/dev/null
echo ok
