# PERM

Things Claude needs from outside (a service, an install, an access) to make the project better, and what each one would improve compared to now.

- **Never deleted** → entries are marked done or dropped, never removed
- **Grouped by date** → newest date at the bottom
- **Each entry says** → what is needed, how to get it, what it improves over the current state, and its status
- **Always the best choice** → only the most efficient, highest quality option is listed

## Status marks

- `[ ]` → open, waiting
- `[x]` → done
- `[~]` → dropped (reason written next to it)

## 2026-12-09

### [x] CHOLMOD sparse Cholesky (SuiteSparse)

- **Needed** → a C compiler and the SuiteSparse library on the system, so the Python package `scikit-sparse` can be built
- **How** (needs `sudo`, so the user runs it)
  1. `sudo apt install build-essential libsuitesparse-dev`
  2. then Claude runs `uv add scikit-sparse`
- **Now** → big systems are solved with SciPy's SuperLU in symmetric mode: 180,000 DOFs take about 1.5 s to solve and 5.2 s for 6 modes (`exp/10-solving.md`)
- **With it**
  - **Faster** → CHOLMOD is a supernodal sparse Cholesky built for exactly this kind of matrix, usually several times faster than SuperLU on large symmetric positive definite systems (to be measured with `scripts/benchmark_core.py` after install)
  - **Less memory** → stores only `L`, not both `L` and `U`
  - **Cleaner stability test** → Cholesky itself fails on a matrix that is not positive definite, so the instability check becomes exact instead of a pivot ratio rule
  - **Faster modes too** → the shift invert eigenvalue search factors a matrix at every call, and would use CHOLMOD for that
- **Tried already** → `scikit-sparse` cannot be built now: no C compiler (`cc` missing) and no SuiteSparse headers, and `sudo` needs a password
- **Done** → the user ran the `apt` install, Claude added `scikit-sparse` 0.5.1 (SuiteSparse 7.12.2), CHOLMOD is now the default sparse backend, SuperLU stays as the fallback
- **Measured** (`scripts/benchmark_core.py`, grids up to 45,000 DOFs)
  - **Solve** → 1.6× to 2.3× faster
  - **6 smallest modes** → 1.2× to 2.0× faster
  - **Stability test** → now exact: CHOLMOD refuses a matrix that is not positive definite by itself

## Checked and already fine

Not needs, listed so they are not checked again.

- **3D rendering** → PyVista renders off screen on this machine (EGL and Mesa present)
- **Codex** → `codex` CLI 0.174.0 installed and logged in with the user's ChatGPT Codex plan, ready for UI and image work
- **GitHub** → `gh` logged in, private repo `themadsaiyantist/sss` pushes over SSH
