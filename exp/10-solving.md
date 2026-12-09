# 10. Solving Ku = f

Builds on: `03-linear-systems.md`, `08-properties-of-k.md`, `09-supports-and-rank.md`.

## Intuition

With supports in place we solve, on the free DOFs only:

$$
K_{ff}\, u = f
$$

The method is elimination from `03-linear-systems.md`, done in the smartest possible way: use the symmetry, skip the zeros, and catch an unstable structure on the way for free.

## Math

### Do not invert, factor

Computing $K_{ff}^{-1}$ is slow and inaccurate. Instead, split $K_{ff}$ once into easy pieces.

**Cholesky factorization** → for a symmetric positive definite matrix:

$$
K_{ff} = L L^\top \qquad L \text{ is lower triangular (zeros above the diagonal)}
$$

**Chain example** ($k = 1, 2, 3$, node 0 held):

$$
K_{ff} = \begin{bmatrix} 3 & -2 & 0 \cr -2 & 5 & -3 \cr 0 & -3 & 3 \end{bmatrix} = L L^\top,
\qquad
L = \begin{bmatrix} 1.732 & 0 & 0 \cr -1.155 & 1.915 & 0 \cr 0 & -1.567 & 0.739 \end{bmatrix}
$$

### Triangular solves are easy

With $L$ in hand, $K_{ff}\, u = f$ becomes two quick steps:

1. **Forward** → solve $L y = f$ from the top row down (each row has one new unknown)
2. **Backward** → solve $L^\top u = y$ from the bottom row up

Each step is just one division per row. The expensive part, factoring, is done once and can be reused for many force cases.

### The pivots are the stability test

The squared diagonal of $L$ gives the **pivots** of elimination (see `03-linear-systems.md`):

$$
\text{pivots} = 3,\ 3.667,\ 0.545 \qquad (3 \cdot 3.667 \cdot 0.545 = 6 = \det K_{ff})
$$

- **Cholesky only works when every pivot is positive** → exactly when $K_{ff}$ is positive definite
- **A zero pivot** → singular → the structure can move freely

**Free chain** (no support) → the pivots come out $1, 2, 3, 0$. The last one is zero: the slide from `09-supports-and-rank.md`, caught by the solver itself.

**Rounding** → a true zero often comes out as $10^{-16}$ instead of $0$. So the rule is

$$
\text{unstable} \quad \text{if} \quad \text{smallest pivot} \leq 10^{-10} \cdot \text{largest pivot}
$$

(`PIVOT_TOL` in `src/sss/core/settings.py`). This is safe in both directions:

- **A truly stable structure** has every pivot at least as big as its smallest eigenvalue, so it never trips the rule unless it is so close to unstable that its answers would be meaningless anyway
- **A truly unstable structure** has a pivot that is zero, up to rounding

When the rule trips, the code raises `UnstableSystemError` instead of returning nonsense.

### Sparse factoring: fill in and ordering

Factoring a sparse matrix can create new nonzeros in $L$ where $K_{ff}$ had zeros. This is **fill in**. The order in which DOFs are eliminated changes how much fill in appears, from a little to a disaster.

- **Fill reducing ordering** → reorder the DOFs first, eliminating nodes with few neighbours early (minimum degree ordering)
- **Only half the matrix** → $K_{ff}$ is symmetric, so a Cholesky factorization reads one triangle and stores only $L$

### Three backends

| Free DOFs | Backend | What it is | Why |
|---|---|---|---|
| up to 500 | **dense Cholesky** (LAPACK) | the plain Cholesky above, on a full table | tiny matrices: least overhead |
| more than 500 | **CHOLMOD** (SuiteSparse), the default | a sparse Cholesky that groups columns with the same pattern into blocks ("supernodes") and runs them with fast dense routines | the fastest for big symmetric positive definite matrices |
| more than 500 | **SuperLU** (SciPy), the fallback | a general sparse LU, run in symmetric mode with no pivoting off the diagonal, so it acts like Cholesky | always available, used when CHOLMOD is not installed |

- **The limit** → `DENSE_MAX_DOFS` in `settings.py`
- **The sparse choice** → `SPARSE_SOLVER` in `settings.py`: `"auto"` picks CHOLMOD when it is installed
- **Same stability test everywhere** → each backend refuses a matrix that is not positive definite
  - **Dense and CHOLMOD** → Cholesky stops by itself on a zero or negative pivot, plus the pivot ratio rule for rounding
  - **CHOLMOD's `rcond`** → it reports $\left(\dfrac{\min \operatorname{diag} L}{\max \operatorname{diag} L}\right)^2$, which is exactly the pivot ratio
  - **SuperLU** → the pivot ratio rule on the diagonal of its $U$
- **Tested** → every solver test runs on all three backends and checks they agree

**One factor, many solves** → `factorize_spd` returns a ready solve function. Factor once, then solve for as many force cases as needed, each for the price of two triangular solves. The eigenvalue search in `11-modes-and-stability.md` uses the same function.

### After the solve

- **Displacements** → the free DOFs get the answer, held DOFs stay $0$
- **Reactions** → $Ku - f$ at held DOFs (see `09-supports-and-rank.md`)
- **Energy** → $\tfrac{1}{2} u^\top K u$ (see `12-energy.md`)

## Code

```python
from sss import UnstableSystemError, chain, fixed_dofs, solve_static

line = chain([1.0, 2.0, 3.0])
result = solve_static(line, forces=[0, 0, 0, 6.0], fixed=fixed_dofs(line, [0]))
result.displacements[:, 0]  # [0, 6, 9, 11]
result.reactions[:, 0]  # [-6, 0, 0, 0]
result.energy  # 33.0

try:
    solve_static(line, [0, 0, 0, 6.0])  # no support
except UnstableSystemError as error:
    print(error)  # the system is unstable: K is singular on the free DOFs, ...
```

**Check by hand** → every spring in a chain carries the same 6 N, so they stretch $6/1 = 6$, $6/2 = 3$, $6/3 = 2$, and the nodes move $0, 6, 9, 11$.

## Speed

`uv run scripts/benchmark_core.py`, braced square grids held along the bottom, best of 3 runs. **Before** is SuperLU, **after** is CHOLMOD:

| Grid | DOFs | Build $K$ | Solve before → after | Faster | 6 modes before → after | Faster |
|---|---|---|---|---|---|---|
| 30 × 30 | 1,800 | 1.6 ms | 3.6 → 1.6 ms | 2.2× | 8.6 → 4.2 ms | 2.0× |
| 60 × 60 | 7,200 | 5.3 ms | 19.0 → 12.2 ms | 1.6× | 37.5 → 26.4 ms | 1.4× |
| 100 × 100 | 20,000 | 7.7 ms | 80.8 → 51.7 ms | 1.6× | 186.3 → 154.9 ms | 1.2× |
| 150 × 150 | 45,000 | 29.1 ms | 282.3 → 124.3 ms | 2.3× | 716.7 → 510.3 ms | 1.4× |

- **Solve** → CHOLMOD is about 1.6× to 2.3× faster
- **Modes gain less** → the eigenvalue search spends most of its time in its own iterations, the factorization is only one part of it
- **Build $K$** → the same for both, it does not depend on the backend

## Result

- **Never invert** → factor once ($K_{ff} = L L^\top$), then two cheap triangular solves
- **Pivots** → all positive means stable, a (near) zero pivot raises `UnstableSystemError`
- **Sparse** → fill reducing ordering keeps big solves fast
- **Three backends** → dense for small, CHOLMOD for big, SuperLU as fallback, all tested to agree
- **CHOLMOD** → about 2× faster solves than SuperLU on the same grids
