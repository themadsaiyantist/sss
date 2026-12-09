# Project structure

Where every file goes and why. If a file has no clear home here, the structure gets updated first.

## Tree

```
sss/
├── docs/                 → how the project works (tools, structure, decisions)
│   ├── decisions.md
│   ├── getting-started.md
│   ├── index.md
│   ├── project-structure.md
│   ├── task-brief.md
│   └── versions.md
├── exp/                  → the math and code explained from zero
│   ├── index.md          → reading order, term lookup, symbols
│   └── 01-vectors.md ... 13-code-map.md
├── figures/              → images and animations made by the code (`p0-*`, `p1-*` and so on)
├── report/               → PDF content as Markdown, one file per part
│   ├── 00-introduction.md
│   └── 01-springs.md
├── scripts/              → scripts that make figures and results
│   ├── benchmark_core.py      → SuperLU vs CHOLMOD timing
│   ├── check_exp_examples.py  → runs every code example in a Markdown folder
│   ├── check_math_render.py   → checks GitHub renders all LaTeX in Markdown folders, allowed macros only
│   └── make_part1_figures.py  → every Part 1 figure and animation
├── slides/               → slide content as Markdown (Pandoc slide format)
│   └── 01-springs.md
├── src/
│   └── sss/              → the Python package
│       ├── __init__.py   → the public API
│       ├── core/         → the engine: system, assembly, supports, factor, solver, spectrum, energy, settings
│       ├── models/       → ready made structures: chain.py
│       └── viz/          → figure style (validated palette) and drawing helpers (springs, walls, nodes, forces, matrices)
├── tests/                → tests for the math, one file per core module
│   ├── conftest.py       → shared test systems, dense and sparse switch
│   └── test_*.py
├── .gitignore
├── .python-version       → Python version for uv (3.12)
├── CLAUDE.md
├── LEARNED.md
├── PERM.md
├── pyproject.toml        → project settings, libraries, tool config
├── Q0.md
├── README.md
├── STATE.md
└── uv.lock               → exact versions of every library
```

## What goes where, and why

### Root

- **Core files** → `CLAUDE.md`, `STATE.md`, `LEARNED.md`, `PERM.md`, `Q0.md`, `README.md`
  - **Why** → they guide the whole project, so they sit on top where they are seen first
- **Config** → `pyproject.toml`, `uv.lock`, `.python-version`, `.gitignore`
  - **Why** → tools look for them at the root
- **Nothing else** at the root

### `src/sss/`

- **What** → all reusable Python code
  - `core/` → the shared engine: build `K`, fix nodes, solve, eigenvalues, energy
  - `models/` → one module per structure: 1D chain, 2D bridge, 3D object, Shanghai Tower
- **Why `src/`** → the tests run against the installed package, not loose files, which catches import mistakes early

### `scripts/`

- **What** → short scripts that use `src/sss/` to make figures and numbers
- **Why** → keeps the package clean, scripts are the "run this to get that" layer
- **Rule** → one script per figure group, named after the part, for example `make_part1_figures.py`
- **Figures come only from scripts** → never edit a figure by hand, change the script and run it again

### `tests/`

- **What** → `pytest` tests, one file per module in `src/sss/`
- **Why** → the math must be proven right before it goes into the report
- **Naming** → `test_<module>.py`

### `figures/`

- **What** → every image and animation, made by `scripts/`
- **Why** → the report and slides both point here, so one figure serves both
- **Naming** → the placeholder ID, for example `p1-spring-chain.png` (see `CLAUDE.md`, visual placeholders)

### `report/`

- **What** → the PDF content as Markdown, one file per part
- **Why** → content is locked as Markdown first, converted to PDF at the end
- **Naming** → `NN-topic.md`, the number is the order in the PDF: `00-introduction.md`, `01-springs.md`, `02-bridge.md`, `03-3d-objects.md`, `04-shanghai-tower.md`, `05-edge-cases.md`, `06-conclusion.md`

### `slides/`

- **What** → the slide content as Markdown, one file per part
- **Why** → same as `report/`, converted to `.pptx` at the end
- **Naming** → same names as `report/`
- **Format** → `##` starts a slide, `::: notes` holds the speaker notes

### `exp/`

- **What** → the math and the code explained from zero, one idea per file, numbered in reading order
- **Why** → anyone can learn the whole project step by step, and every idea has exactly one home
- **Naming** → `NN-topic.md`, the number is the reading order
- **Different from `report/`** → `exp/` is for understanding the work, `report/` is the polished deliverable

### `docs/`

- **What** → explains how the project works (this file and its neighbours)
- **Why** → anyone, human or Claude, can find their way without reading the code

## Naming rules

- **Folders and most files** → lowercase `kebab-case`, for example `project-structure.md`
- **Python files** → `snake_case`, for example `stiffness_matrix.py`, because Python cannot import names with hyphens
- **Core files at the root** → `UPPERCASE.md`
- **Empty folders** → hold a `.gitkeep` file until real files arrive, so git keeps them
