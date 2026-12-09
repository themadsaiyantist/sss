# Task brief

The minimal guide for the project, given by the user on 2026-12-09 (translated to English).

- **Minimum only** → these are the least the project must cover, not the whole project
- **No fixed order** → the order and shape come from the user's own project idea
- **Every requirement must be covered** somewhere in the final work

## Minimum requirements (unordered)

- **Displacements** → predict how connected springs move when forces act on them
- **Equilibrium** → build the stiffness matrix `K` and the force vector `f`, then solve static equilibrium `K u = f`
- **Inspect `K`** → symmetry, rank, and what changes when an end node is fixed
- **Modes** → eigenvalues and eigenvectors of `K` (the stiffness modes)
- **Energy** → elastic energy with the quadratic form `E = ½ uᵀ K u`, compare different forces

## Math notes

Short notes on what each requirement means in linear algebra.

### Symbols

- **`u`** → vector of node displacements (how far each node moves)
- **`f`** → vector of forces on each node
- **`K`** → stiffness matrix, built by adding one small `2 x 2` block per spring

### Equilibrium

- **Equation** → `K u = f`
- **Solve** → only works when `K` is invertible (see below)

### Symmetry, rank, fixed node

- **Symmetry** → `K = Kᵀ`, because a spring pulls equally on both of its nodes
- **Free system** → `K` is singular, `rank(K) = n - 1`
  - **Why** → moving all nodes by the same amount stretches nothing → that shift is in the null space
- **Fix an end node** → remove its row and column → reduced `K` is invertible → unique `u`

### Eigenvalues and modes

- **Eigenvalues** → all `≥ 0`, because `K` is positive semidefinite
- **Zero eigenvalue** → the rigid shift mode (free system only)
- **After fixing a node** → all eigenvalues `> 0` → `K` is positive definite → the system is stable
- **Eigenvectors** → the basic deformation shapes, small eigenvalue = soft mode, big eigenvalue = stiff mode

### Elastic energy

- **Formula** → `E = ½ uᵀ K u`
- **At equilibrium** → also `E = ½ fᵀ u`, a good check that the solve is right
- **Compare forces** → same system, different `f` → see which loads store more energy
