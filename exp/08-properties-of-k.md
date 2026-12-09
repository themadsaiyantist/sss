# 08. Properties of K

Builds on: `04-eigenvalues.md`, `07-stiffness-matrix.md`.

Four facts that hold for **every** stiffness matrix, no matter the structure.

## 1. K is symmetric

### Why

- **Each spring block** ($+B$ on the diagonal blocks, $-B$ on the off diagonal blocks) is symmetric, because $B = k\, e e^\top$ is symmetric ($e_i e_j = e_j e_i$)
- **Adding symmetric matrices** gives a symmetric matrix
- **So** $K = K^\top$

### What it means physically

**Reciprocity** → push node A by 1 and measure the force needed at node B. Then push node B by 1 and measure the force at node A. The two numbers are the same.

### What it buys us

Everything that is true for symmetric matrices (see `04-eigenvalues.md`): real eigenvalues, perpendicular eigenvectors, and faster solvers that work on half the matrix (see `10-solving.md`).

### Check in code

```python
from sss import chain, is_symmetric

is_symmetric(chain([1.0, 5.0, 2.0]).stiffness_matrix)  # True
```

It tests, allowing for rounding:

$$
\max \lvert K - K^\top \rvert \leq 10^{-12} \cdot \max \lvert K \rvert
$$

## 2. Rows add up to zero

### Why

Move **every** node by the same amount, the same way. That is a **rigid shift**: no spring changes length, so no force is needed.

$$
K \begin{bmatrix} 1 \cr 1 \cr 1 \cr 1 \end{bmatrix} = \begin{bmatrix} 0 \cr 0 \cr 0 \cr 0 \end{bmatrix}
\qquad \text{(1D chain)}
$$

A matrix times a vector of ones is the sum of each row, so every row adds up to zero. (In 2D and 3D the same holds per direction: shift everything along $x$ only, or $y$ only.)

### What it means

A rigid shift is a nonzero vector that $K$ sends to zero, so it is in the null space, and **$K$ of a free structure is always singular**. The full story, and how supports fix it, is in `09-supports-and-rank.md`.

## 3. K is never negative (positive semidefinite)

### Why

The quadratic form of $K$ is twice the stored energy (shown in `12-energy.md`):

$$
u^\top K u = 2E = \sum_{\text{springs}} k \cdot \text{stretch}^2 \geq 0
$$

A sum of squares times positive stiffnesses can never be negative. So $K$ is positive semidefinite, and **all its eigenvalues are $\geq 0$** (see `04-eigenvalues.md`).

**Free chain $k = 1, 2, 3$** → eigenvalues $0,\ 0.936,\ 3.305,\ 7.759$.

### A note on rounding

The computer may report the zero eigenvalue as $-1.3 \cdot 10^{-16}$. That is rounding, not a real negative value. The code treats anything below $10^{-9}$ times the largest diagonal entry as zero (`ZERO_EIGEN_TOL` in `src/sss/core/settings.py`).

## 4. K is almost all zeros (sparse)

### Why

A node only touches a few springs. Its row has nonzeros only for itself and its direct neighbours.

### How much

A 300 × 300 grid like the ones in the benchmark (180,000 DOFs):

| Storage | Entries kept | Memory |
|---|---|---|
| Dense (every entry) | 32,400,000,000 | about 259 GB |
| Sparse CSR (nonzeros only) | 1,434,004 | under 25 MB |

Only **0.004%** of the entries are nonzero. Sparse storage is what makes big structures fit in memory at all.

## Result

- **Symmetric** → reciprocity, and all the symmetric matrix tools apply
- **Rows sum to zero** → a rigid shift costs nothing, a free $K$ is singular
- **Positive semidefinite** → energy is never negative, eigenvalues $\geq 0$
- **Sparse** → only neighbours interact, big systems stay small in memory
