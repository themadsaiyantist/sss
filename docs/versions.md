# Versions

The exact versions used in the project.

- **Source of truth** → `uv.lock`, this page is a readable summary
- **Update rule** → when a library is added or upgraded, update this page in the same go
- **All tools are free and open source**

## Runtime

| Tool | Version | Why |
|---|---|---|
| Python | 3.12.8 (pinned to `3.12`) | Chosen by the user, stable, every library supports it |
| uv | 0.13.0 | Fastest Python package and project manager |

## Math (installed by default)

| Library | Version | Used for |
|---|---|---|
| NumPy | 2.5.5 | Vectors, matrices, dense linear algebra |
| SciPy | 1.18.1 | Sparse matrices, sparse solvers, `eigsh` for eigenvalues |
| matplotlib | 3.11.2 | 2D figures and simple animations |
| scikit-sparse | 0.5.1 | CHOLMOD sparse Cholesky, the default solver for big systems |

- **BLAS and LAPACK** → OpenBLAS 0.3.34 (comes with NumPy and SciPy, uses every CPU core)
- **SuiteSparse** → 7.12.2, a system library (installed with `apt`, see `getting-started.md`), used by scikit-sparse

## Dev tools (group `dev`, installed by default)

| Tool | Version | Used for |
|---|---|---|
| ruff | 0.17.6 | Lint and format, very fast |
| pytest | 9.2.0 | Tests |
| pytest-xdist | 3.8.0 | Run tests in parallel (`-n auto`) |

## 3D rendering (group `render`)

| Library | Version | Used for |
|---|---|---|
| PyVista | 0.49.3 | 3D rendering of objects and the Shanghai Tower |
| VTK | 9.7.2 | The engine under PyVista |

## Deliverables (group `docs`)

| Tool | Version | Used for |
|---|---|---|
| Pandoc (`pypandoc-binary`) | 3.9 (package 1.17) | Converts Markdown to Typst and to `.pptx` |
| Typst (`typst`) | package 0.15.2, bundles the Typst compiler | Compiles the PDF |
| python-pptx | 1.0.2 | Fine control over the `.pptx` slides |

## Build backend

- **`uv_build`** → builds the `sss` package, comes with `uv`, the fastest option
