# LEARNED

Heavy fails and how they were fixed, so they never happen twice.

- **Append only** → never delete an entry
- **Only heavy fails** → bugs or mistakes that cost real time or broke something
- **Grouped by date** → one date heading, all fails of that day under it
- **Newest at the bottom**

## Template

```
### YYYY-MM-DD

#### Short title

- **What broke** → ...
- **Why** → ...
- **Fix** → ...
- **Rule from now on** → ...
```

## Entries

### 2026-12-09

#### LaTeX in Markdown looked right but GitHub broke it

- **What broke** → after converting `exp/` to LaTeX, GitHub's renderer silently mangled the math. Nothing showed it in the source, only rendering did
  - **`\\` row breaks** → Markdown ate one backslash, so matrices collapsed into a single row
  - **Inline `$...$` with `&`** → not recognized as math at all, shown as raw text
  - **A line holding only `=`** → read as a heading underline, the line above turned into a big heading
  - **Blank lines or a lone `+` line inside `$$`** → the block split into paragraphs or a list, and `&` got escaped twice
  - **`}_{` (as in `\underbrace{...}_{...}`)** → the underscores were read as italics markers
- **Why** → GitHub runs Markdown rules around math before the math renderer sees it
- **Fix**
  1. `\cr` instead of `\\` for every row break (standard LaTeX, no backslash pair for Markdown to eat)
  2. matrices and multi line math only in `$$` blocks, inline `$...$` only for simple math with no `&`
  3. no blank lines and no operator only lines inside `$$`
  4. `\underset{label}{...}` instead of `\underbrace{...}_{label}`
  5. `scripts/check_math_render.py` renders every file through GitHub's own API and fails on any math it did not pick up
- **Rule from now on** → after any change to math in Markdown, run `uv run scripts/check_math_render.py <folder>` and only commit when every file says `ok`

#### Pandoc does not understand `\cr`

- **What broke** → the `\cr` fix for GitHub makes Pandoc fail on every matrix (`unexpected "\\"`), so the PDF and slides would show raw TeX
- **Why** → Pandoc's math parser only accepts `\\` as a row break, GitHub only survives `\cr`
- **Fix** → sources keep `\cr` (GitHub previews stay right), the build step swaps `\cr` for `\\` inside math right before Pandoc. Tested: with `\\`, Pandoc turns `bmatrix`, `aligned`, `\underset`, `\lVert`, `\operatorname` and `\frac` into clean Typst math
- **Rule from now on** → the Phase 8 build script must do this swap, and the PDF build is checked for Pandoc math warnings
