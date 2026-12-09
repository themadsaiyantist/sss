# CLAUDE.md

Rules for Claude in this project. Read this first, every session.

## Project

- **Name** → sss
- **Topic** → stability of spring systems
- **Focus** → linear algebra (matrices, eigenvalues, definiteness), physics comes second
- **Repo** → private GitHub repo `themadsaiyantist/sss`
- **Stack** → Python 3.12 with `uv`, NumPy, SciPy (sparse), matplotlib, PyVista, Typst, python-pptx, `ruff`, `pytest` with `pytest-xdist` (details in step 15 of STATE.md)
- **`uv` everywhere** → `uv run`, `uv add`, `uvx` only, never plain `pip`, `python` or `venv`
- **Fastest tools** → always pick the fastest option for each job (Rust based tools like `uv` and `ruff`, compiled libraries, vectorized code)
- **Cost** → only free or very cheap tools, prefer the most modern option
- **Deliverables** → a PDF report, a PowerPoint presentation and the code, all in English

## Deliverables workflow

1. **Write** → all PDF and slide content as Markdown first (`report/` and `slides/`)
2. **Lock** → the user approves the content
3. **Convert** → only then turn the Markdown into the PDF and the `.pptx`

- **Never** edit the PDF or `.pptx` by hand → change the Markdown and convert again

### Visual placeholders

Images and other visuals are described in `<>` inside the Markdown until the real files exist.

- **Format** → `<type: id | description>`
- **Example** → `<figure: p1-spring-chain | Three blocks in a row joined by springs, left end fixed to a wall>`
- **Types** → `figure`, `animation`, `diagram`, `photo`
- **ID** → part prefix plus short `kebab-case` name, unique across the project, for example `p2-bridge-node-removed`
- **File** → the ID becomes the file name in `figures/`, for example `figures/p1-spring-chain.png`
- **Why the colon right after the type** → Markdown previews never mistake `<figure: ...>` for an HTML tag, so the text stays visible
- **Photos** → only free to use images (for example Wikimedia Commons), with the credit written in the description
- **Conversion** → every placeholder is swapped for its real file

## Priorities

1. **Math first** → correct, optimized and efficient linear algebra matters most
2. **Then rendering** → 3D visuals only after the math is settled
3. **Then interactive** → a live explorer of the spring systems (Phase 9 in STATE.md)
4. **Then polish** → design of the PDF and slides

## Project idea (the user's order)

1. **Part 1** → springs, spring systems and stability, as simple as possible
2. **Part 2** → a 2D object under forces → force on one node or a group, remove or add a node
3. **Part 3** → intro to 3D, then 3D objects with the same scenarios
4. **Part 4** → the Shanghai Tower, built to resist wind and earthquakes

## Figures

- **Made by code** → `scripts/make_partN_figures.py` writes into `figures/`, file names equal the placeholder IDs
- **One look** → `src/sss/viz/style.py`: the validated categorical palette in fixed order, ink colours for all text, thin marks
- **Numbers from the engine** → a figure never hardcodes a result, it computes it with `sss`
- **Look before commit** → open every new or changed figure and check for overlaps, cut off labels and hidden marks

## Helpers

- **Codex** → may be used through the Codex plugin when a polished UI or generated images are needed
- **LaTeX** → pretty math: formulas in `report/` and `slides/` are written in LaTeX (`$...$` inline, `$$...$$` display), Pandoc carries them into Typst and PowerPoint
- **Generated images** → only for illustrations and diagrams, never as fake photos of the real Shanghai Tower
- **Real photos** → free to use sources only, with credit

## Explanations (`exp/`)

- **Zero knowledge** → assume the reader knows nothing, not even what a vector is
- **No repeats inside `exp/`** → each idea is explained in exactly one file, other files link to it
- **Real numbers** → every example number comes from running the project's code
- **Runnable** → every Python block in `exp/` must run as is
- **Map** → `exp/index.md` holds the reading order, the term lookup and the symbol table
- **Checks before commit** → `uv run scripts/check_exp_examples.py exp` and `uv run scripts/check_math_render.py exp report slides` both pass

## LaTeX in Markdown (hard rule)

GitHub mangles some LaTeX silently (see `LEARNED.md`). In every Markdown file:

- **Inline** → `$...$` only for simple math: no `&`, no matrices, no row breaks
- **Display** → `$$` on its own line, math, `$$` on its own line
- **Row breaks** → `\cr`, never `\\`
  - **Pandoc does not know `\cr`** → the PDF and slide build swaps `\cr` for `\\` inside math just before Pandoc runs. The Markdown sources always keep `\cr`
- **Inside `$$`** → no blank lines, no line holding only an operator like `=` or `+`
- **Labels under math** → `\underset{label}{...}`, never `\underbrace{...}_{...}`
- **Tables** → no `|` inside math, use `\lvert` and `\rVert` style commands
- **Spacing** → never `\;` (it holds a semicolon), use `\,` or `\quad`
- **Allowed macros only** → GitHub refuses some macros in the browser (for example `\operatorname`), and no API shows it
  - **Allowlist** → `ALLOWED_MACROS` in `scripts/check_math_render.py`, anything else fails the check
  - **Function names** → `\text{rank}`, never `\operatorname{rank}`
  - **New macro** → see it render on github.com first, then add it to the allowlist
- **Check** → `uv run scripts/check_math_render.py exp report slides` passes before every commit that touches math

## Teaching style (hard rule)

The PDF and the slides go from zero to hero.

- **Zero start** → assume the reader knows nothing about springs or matrices
- **One new idea at a time** → each part builds only on what came before
- **Order for every idea** → intuition → picture → math → code → result
- **Plain words first** → name the formal term only after the idea is clear
- **Same thread** → every part reuses `K u = f`, eigenvalues and energy, so the reader sees them grow
- **Code** → smart and optimized, use libraries freely, the teaching happens in the PDF and slides
- **Brief** → `docs/task-brief.md` holds the minimum requirements

## Minimum requirements (unordered)

- **Minimum only** → the project must cover all of these, but they are not the whole project
- **No fixed order** → never plan by the brief's order, the order comes from the user's project idea
- **The list**
  - **Displacements** → predict how connected springs move under forces
  - **Equilibrium** → build `K` and `f`, solve `K u = f`
  - **Inspect `K`** → symmetry, rank, effect of a fixed end node
  - **Modes** → eigenvalues and eigenvectors of `K`
  - **Energy** → `E = ½ uᵀ K u`, compare different forces

## Core files

These files are crucial. Keep them up to date at all times.

| File | What it holds | When to update |
|---|---|---|
| `CLAUDE.md` | Rules for Claude, folder tree | A rule, file or folder changes |
| `STATE.md` | Plan, progress, who does what | A step is done, added or changed |
| `LEARNED.md` | Heavy fails and how they were fixed | Right after a heavy fail is fixed |
| `PERM.md` | What Claude needs from outside (service, install, access) and what it would improve | As soon as a need shows up, and when one is met |
| `Q0.md` | Open questions from Claude to the user, never answers | Only when the user says to ask, and when an answer comes in |
| `README.md` | Short intro for humans | The project shape changes |
| `docs/task-brief.md` | Minimum requirements (unordered), with math notes | The user gives new or changed requirements |
| `docs/index.md` | Map of all docs, where to start reading | A doc is added or removed |
| `docs/project-structure.md` | Folder tree, what goes where and why | Any file or folder is added, moved or renamed |
| `docs/versions.md` | Exact versions of Python, tools and libraries | A library is added or upgraded |
| `docs/getting-started.md` | Setup and everyday commands | A command or setup step changes |
| `docs/decisions.md` | Every answer the user gave, grouped by date | An answer comes in |
| `exp/` | The math and code explained from zero, one idea per file | Code or math changes |

## Update rules

- **Never delete** old entries in `STATE.md`, `LEARNED.md`, `PERM.md` or `docs/decisions.md` → mark them done or dropped instead
- **`PERM.md`** → any service, install or access Claude needs goes there right away: what is needed, how to get it, what it improves over now. Not phrased as "can I", and always the best, most efficient option
- **Asking for it** → every need written in `PERM.md` is also asked for in the **Next** section at the end of Claude's chat reply
- **Q files** (`Q0.md` and any later `Qx.md`) → open questions only, never answers → once answered, move the question and answer to `docs/decisions.md` and remove them from the Q file
- **Same change, same update** → when code or structure changes, update the core files in the same go
- **Dates** → group entries under a date heading (`### YYYY-MM-DD`), never stamp a date on every single item
- **New core file** → add it to the table above and to the tree below
- **Commits** → commit and push on every meaningful change, without asking (user rule)
  - **Message** → short summary line, a body that says what and why, and the co-author line
  - **Never** commit secrets or `.env` files

## Writing style (hard rule)

Applies to every file, comment, commit message and chat reply.

- **English only** → everything Claude writes is in English, even when the user's source material is not
- **Human readable** → plain words, short sentences
- **Bullets** over paragraphs → one idea per bullet
- **Numbered lists** → for anything done in order
- **Arrows** → for flow, cause and effect, steps: `A → B → C`
- **Bold** the key word so a bullet can be skimmed
- **Tables** → only to compare things side by side
- **Never** use em dashes or en dashes → use a comma, colon, period or arrow
- **Never** put a semicolon inside a prose sentence → use a comma or split the sentence
- **No filler** → get to the point

## Folder structure and naming (hard rule)

Keep the structure clean at all costs.

- **Root core files** → `UPPERCASE.md` (`CLAUDE.md`, `STATE.md`, `LEARNED.md`, `PERM.md`, `Q0.md`, `README.md`)
- **Every other file and folder** → lowercase `kebab-case`, for example `stiffness-matrix.py` or `docs/setup-guide.md`
  - **Exception** → if the chosen language forces a style (Python modules use `snake_case`), follow the language and write it down here
  - **Python** → every `.py` file and Python package folder uses `snake_case`, for example `stiffness_matrix.py` (Python cannot import names with hyphens)
- **One purpose per folder** → no loose files at the root besides the core files and config
- **Temp files** → never in the repo, use the scratchpad or `.gitignore`
- **Any new folder or rename** → update the tree in `docs/project-structure.md` in the same go

## Current tree

- **Lives in** → `docs/project-structure.md`, with what goes where and why
- **Any new file, folder or rename** → update that tree in the same go
