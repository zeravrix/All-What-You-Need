# Banning comments with a ratchet

## JS/TS (ESLint 9.24+)
Local rule `rules/no-comments.js`:
```js
const PRAGMA = /^\s*(eslint|prettier|istanbul|c8|@ts-|@vite|global |jshint|#region|#endregion|!|\*?\s*@license|\*?\s*@preserve|\/\s*<reference)/;
export default {
  meta: { type: "problem", schema: [] },
  create: (ctx) => ({
    Program() {
      for (const c of ctx.sourceCode.getAllComments())
        if (!PRAGMA.test(c.value)) ctx.report({ loc: c.loc, message: "Comments are banned: rename the code, or write an ADR." });
    },
  }),
};
```
Register it in `eslint.config.js` as a plugin rule, set `"local/no-comments": "error"`, then ratchet:
```
npx eslint --suppress-rule local/no-comments .   # writes eslint-suppressions.json
npx eslint --prune-suppressions                  # run after deleting comments
```
New comments fail; old ones are tolerated until removed, and pruning only lowers the file.

## Any other language (Python, Go, Rust, shell, ...)
```
python3 scripts/scan.py <scope> --adopt    # once: writes .comment-baseline.json (per-file counts)
python3 scripts/scan.py <scope> --check    # CI / pre-commit: exit 1 if any file has more than its baseline
python3 scripts/scan.py <scope> --update   # after deleting: lowers the baseline, never raises it
```
Baseline is per file, not per line, so unrelated edits do not shift it. Commit the baseline.
