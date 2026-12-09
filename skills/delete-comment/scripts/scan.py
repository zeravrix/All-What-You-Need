#!/usr/bin/env python3
"""Count, list and ratchet code comments. Usage: scan.py [scope] [--list|--adopt|--check|--update]"""
import io, json, os, re, sys, tokenize

BASE = ".comment-baseline.json"
SKIP_DIRS = {".git", "node_modules", "vendor", "dist", "build", ".venv", "__pycache__"}
PRAGMA = re.compile(r"(eslint|prettier|istanbul|c8 |@ts-|noqa|type:|pylint|pragma|nolint|go:|#region|#endregion|"
                    r"license|copyright|spdx|@preserve|<reference|-\*-|fmt:|isort:|mypy:|shellcheck)", re.I)
STR = r"\"(?:\\.|[^\"\\\n])*\"|'(?:\\.|[^'\\\n])*'|`(?:\\.|[^`\\])*`"
C = re.compile(rf"({STR})|(//[^\n]*|/\*.*?\*/)", re.S)
HASH = re.compile(rf"({STR})|(#[^\n]*)", re.S)
KIND = {**dict.fromkeys("c cc cpp h hpp js jsx ts tsx mjs cjs go java kt rs swift cs css scss php".split(), C),
        **dict.fromkeys("sh bash zsh rb yml yaml toml r pl".split(), HASH)}


def comments(path):
    """Yield (line, text, own_line, n_lines) for each non-pragma comment."""
    ext = path.rsplit(".", 1)[-1].lower()
    src = open(path, encoding="utf-8", errors="replace").read()
    lines = src.split("\n")
    found = []
    if ext == "py":
        try:
            found = [(t.start[0], t.string.lstrip("# "), 1, t.line.lstrip().startswith("#"))
                     for t in tokenize.generate_tokens(io.StringIO(src).readline) if t.type == tokenize.COMMENT]
        except (tokenize.TokenError, IndentationError):
            return
    elif ext in KIND:
        for m in KIND[ext].finditer(src):
            if m.group(2) is None:
                continue
            start = src.count("\n", 0, m.start()) + 1
            bol = src.rfind("\n", 0, m.start()) + 1
            eol = src.find("\n", m.end())
            after = src[m.end():eol if eol >= 0 else len(src)]
            own = not src[bol:m.start()].strip() and not after.strip()
            found.append((start, m.group(2).strip("/*# \n"), m.group(2).count("\n") + 1, own))
    for line, text, n, own in found:
        if PRAGMA.search(text) or (line == 1 and text.startswith("!")):
            continue
        yield line, text.split("\n")[0], own, n


def scan(scope):
    files = [scope] if os.path.isfile(scope) else []
    for d, ds, fs in os.walk(scope if not files else os.devnull):
        ds[:] = [x for x in ds if x not in SKIP_DIRS]
        files += [os.path.join(d, f) for f in fs]
    out, total = {}, 0
    for f in sorted(files):
        if f.rsplit(".", 1)[-1].lower() not in KIND and not f.endswith(".py"):
            continue
        total += open(f, encoding="utf-8", errors="replace").read().count("\n") + 1
        if c := list(comments(f)):
            out[os.path.relpath(f)] = c
    return out, total


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flag = next((a for a in sys.argv[1:] if a.startswith("--")), "")
    found, total = scan(args[0] if args else ".")
    counts = {f: len(c) for f, c in found.items()}
    if flag == "--list":
        for f, cs in found.items():
            for line, text, *_ in cs:
                print(f"{f}:{line}: {text}")
    elif flag == "--adopt":
        json.dump(counts, open(BASE, "w"), indent=1, sort_keys=True)
        print(f"baseline written: {sum(counts.values())} comments in {len(counts)} files")
    elif flag in ("--check", "--update"):
        old = json.load(open(BASE))
        bad = {f: n for f, n in counts.items() if n > old.get(f, 0)}
        if flag == "--check":
            for f, n in bad.items():
                print(f"FAIL {f}: {n} comments, baseline {old.get(f, 0)}")
            sys.exit(bool(bad))
        if bad:
            sys.exit("refusing to raise baseline for: " + ", ".join(bad))
        json.dump(counts, open(BASE, "w"), indent=1, sort_keys=True)
        print(f"baseline lowered to {sum(counts.values())} comments")
    else:
        allc = [x for cs in found.values() for x in cs]
        shed = sum(k for _, _, own, k in allc if own)
        print(f"comments: {len(allc)} in {len(found)} files\nlines shed: ~{shed} of {total} ({shed * 100 // max(total, 1)}%)"
              f"\ntrailing comments (chars only, 0 lines): {sum(1 for _, _, own, _ in allc if not own)}")


main()
