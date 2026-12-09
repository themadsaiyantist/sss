# Project structure

Where every file goes and why. If a file has no clear home here, the structure gets updated first.

## Tree

```
sss/
├── docs/                 → how the project works
│   ├── getting-started.md
│   ├── index.md
│   ├── project-structure.md
│   ├── task-brief.md
│   └── versions.md
├── figures/              → images and animations made by the code
├── report/               → PDF content as Markdown
├── scripts/              → scripts that make figures and results
├── slides/               → slide content as Markdown
├── src/
│   └── sss/              → the Python package
│       └── __init__.py
├── tests/                → tests for the math
│   └── test_package.py
├── .gitignore
├── .python-version       → Python version for uv (3.12)
├── CLAUDE.md
├── LEARNED.md
├── pyproject.toml        → project settings, libraries, tool config
├── Q0.md
├── README.md
├── STATE.md
└── uv.lock               → exact versions of every library
```

## What goes where, and why

### Root

- **Core files** → `CLAUDE.md`, `STATE.md`, `LEARNED.md`, `Q0.md`, `README.md`
  - **Why** → they guide the whole project, so they sit on top where they are seen first
- **Config** → `pyproject.toml`, `uv.lock`, `.python-version`, `.gitignore`
  - **Why** → tools look for them at the root
- **Nothing else** at the root

### `src/sss/`

- **What** → all reusable Python code
  - shared core: build `K`, fix nodes, solve, eigenvalues, energy
  - one module per part: 1D chain, 2D object, 3D object, Shanghai Tower
- **Why `src/`** → the tests run against the installed package, not loose files, which catches import mistakes early

### `scripts/`

- **What** → short scripts that use `src/sss/` to make figures and numbers
- **Why** → keeps the package clean, scripts are the "run this to get that" layer
- **Rule** → one script per figure group, named after the part, for example `make_part1_figures.py`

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
- **Naming** → `part-1-springs.md`, `part-2-2d-object.md` and so on

### `slides/`

- **What** → the slide content as Markdown, one file per part
- **Why** → same as `report/`, converted to `.pptx` at the end
- **Naming** → same names as `report/`

### `docs/`

- **What** → explains how the project works (this file and its neighbours)
- **Why** → anyone, human or Claude, can find their way without reading the code

## Naming rules

- **Folders and most files** → lowercase `kebab-case`, for example `project-structure.md`
- **Python files** → `snake_case`, for example `stiffness_matrix.py`, because Python cannot import names with hyphens
- **Core files at the root** → `UPPERCASE.md`
- **Empty folders** → hold a `.gitkeep` file until real files arrive, so git keeps them
