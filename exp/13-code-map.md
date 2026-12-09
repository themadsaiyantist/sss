# 13. Code map

Builds on: all files before. This page only maps ideas to code, the ideas themselves live in the linked files.

## Files and what they do

```
src/sss/
├── __init__.py          → everything public, so `from sss import ...` just works
├── core/                → the engine, the same for 1D, 2D and 3D
│   ├── settings.py      → every tolerance and size limit, in one place
│   ├── system.py        → SpringSystem: nodes, springs, stiffness, DOF numbering
│   ├── assembly.py      → builds K, vectorized and sparse
│   ├── supports.py      → fixed DOFs and the reduced matrix K_ff
│   ├── factor.py        → factor once, solve many: dense, CHOLMOD or SuperLU
│   ├── solver.py        → solves K u = f, catches unstable systems
│   ├── spectrum.py      → eigenvalues, modes, symmetry, rank, stability
│   └── energy.py        → elastic energy, total and per spring
├── models/              → ready made structures, one file each
│   └── chain.py         → a 1D chain of springs
└── viz/                 → figures: shared style and drawing helpers
    ├── style.py         → validated palette, ink colours, matplotlib defaults
    └── draw.py          → springs, walls, nodes, forces, matrices
```

| File | Idea | Explained in |
|---|---|---|
| `system.py` | nodes, springs, DOFs, stretch | `06-spring-systems.md`, `07-stiffness-matrix.md` |
| `assembly.py` | $K$, spring block $B = k\, e e^\top$ | `07-stiffness-matrix.md` |
| `supports.py` | supports, $K_{ff}$ | `09-supports-and-rank.md` |
| `factor.py` | Cholesky, CHOLMOD, SuperLU, pivots | `10-solving.md` |
| `solver.py` | $Ku = f$, reactions | `10-solving.md` |
| `spectrum.py` | symmetry, rank, modes, stability | `08-properties-of-k.md`, `09-supports-and-rank.md`, `11-modes-and-stability.md` |
| `energy.py` | quadratic form, energy per spring | `12-energy.md` |
| `chain.py` | the 1D chain | `06-spring-systems.md` |

## The flow

```
SpringSystem(nodes, springs, stiffness)
        │
        ├── .stiffness_matrix          → K (built once, then cached)
        │
fixed_dofs(system, nodes, axes)        → which DOFs are held (combine with |)
        │
        ├── solve_static(system, f, fixed)   → displacements, reactions, energy
        ├── modes(system, fixed, count)      → eigenvalues and mode shapes
        └── stability(system, fixed)         → rank, zero modes, stable or not
```

## One full example

```python
from sss import chain, fixed_dofs, modes, solve_static, spring_energies, stability

line = chain([1.0, 2.0, 3.0])  # 4 nodes, springs k = 1, 2, 3
held = fixed_dofs(line, [0])  # hold node 0

stability(line)  # free: rank 3, 1 zero mode, not stable
stability(line, held)  # held: rank 3 of 3, stable

result = solve_static(line, [0, 0, 0, 6.0], held)
result.displacements[:, 0]  # [0, 6, 9, 11]
result.reactions[:, 0]  # [-6, 0, 0, 0]
result.energy  # 33.0
spring_energies(line, result.displacements)  # [18, 9, 6]

modes(line, held).values  # [0.258, 3.0, 7.742]
```

## Design choices

- **Immutable systems** → a `SpringSystem` never changes after it is made. Its arrays are read only, so the cached `K` can never go stale. A changed structure (a node added or removed) is a new `SpringSystem`
- **Same DOF layout everywhere** → displacements, forces and reactions are always shaped `(nodes, dim)`, and flat DOF vectors follow `06-spring-systems.md`
- **Errors over nonsense** → bad input raises `ValueError`, an unstable system raises `UnstableSystemError`
- **One place for numbers** → all tolerances and limits live in `settings.py`

## Settings

| Name | Value | Used for | Explained in |
|---|---|---|---|
| `DENSE_MAX_DOFS` | 500 | dense or sparse methods | `10-solving.md` |
| `SPARSE_SOLVER` | `"auto"` | CHOLMOD when installed, else SuperLU | `10-solving.md` |
| `PIVOT_TOL` | $10^{-10}$ | zero pivot means unstable | `10-solving.md` |
| `ZERO_EIGEN_TOL` | $10^{-9}$ | zero eigenvalue | `08-properties-of-k.md` |
| `SYMMETRY_TOL` | $10^{-12}$ | symmetry check | `08-properties-of-k.md` |

## Tests: the proofs

`uv run pytest` runs 84 tests in about 0.1 s. Many run three times, once per backend (dense, SuperLU, CHOLMOD), and must agree.

| File | What it proves |
|---|---|
| `test_system.py` | bad input is refused, DOF numbering, stretch only counts along the spring |
| `test_assembly.py` | $K$ by hand, 45° block by hand, rows sum to zero, rotation does not change eigenvalues, the fast build equals a plain loop |
| `test_supports.py` | pin and roller masks, $K_{ff}$ by hand |
| `test_factor.py` | backend choice, shifted factors, singular and indefinite matrices refused, failures print nothing, one factor for many loads |
| `test_solver.py` | chain answer by hand, reactions balance the forces, slanted spring, unstable systems are caught, all backends agree |
| `test_spectrum.py` | exact eigenvalue formulas, rigid modes (3 in 2D, 6 in 3D), fixed end makes the chain stable, the square sways until braced, a big system on the sparse path |
| `test_energy.py` | three energy formulas agree, double force means four times energy, a rigid shift stores nothing |

## Speed

`uv run scripts/benchmark_core.py` times the engine on grids up to 45,000 DOFs, SuperLU against CHOLMOD. Results are in `10-solving.md`.
