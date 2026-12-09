# Getting started

How to set up the project and run everything. Every command goes through `uv`.

## Needed once

- **`uv`** → the only tool to install by hand, see [docs.astral.sh/uv](https://docs.astral.sh/uv/)
- **Python** → not needed by hand, `uv` installs Python 3.12 by itself
- **SuiteSparse and a C compiler** → needed to build `scikit-sparse` (the fast CHOLMOD solver). In WSL or Ubuntu, from any folder:
  ```
  sudo apt update && sudo apt install -y build-essential libsuitesparse-dev
  ```
  - **Without them** → the code still works and falls back to SciPy's SuperLU, only slower. To install without it: `uv sync --all-groups --no-install-package scikit-sparse`

## Setup

1. **Clone** → `git clone git@github.com:themadsaiyantist/sss.git`
2. **Enter** → `cd sss`
3. **Install everything** → `uv sync --all-groups`

`uv sync` alone installs the math libraries and the dev tools. `--all-groups` also adds 3D rendering and the PDF and slide tools.

## Everyday commands

| Task | Command |
|---|---|
| Run a script | `uv run scripts/<name>.py` |
| Run the tests | `uv run pytest` |
| Run a big test suite in parallel | `uv run pytest -n auto` |
| Check code style | `uv run ruff check` |
| Fix code style | `uv run ruff check --fix` → `uv run ruff format` |
| Compare SuperLU and CHOLMOD speed | `uv run scripts/benchmark_core.py` |
| Run every code example in `exp/` | `uv run scripts/check_exp_examples.py exp` |
| Check GitHub renders all math (allowed macros only) | `uv run scripts/check_math_render.py exp report slides` |
| Add a library | `uv add <name>` |
| Add a dev tool | `uv add --dev <name>` |

## Rules

- **Never** use plain `pip`, `python` or `venv` → always `uv run`, `uv add`, `uv sync`
- **Parallel tests** → use `-n auto` only for big suites, for a few tests it is slower (start up costs about 1 second)
- **Lock file** → `uv.lock` is committed, so everyone gets the exact same versions
