# Explanations

Everything behind the code, explained from zero. No prior knowledge needed: not physics, not matrices, not programming.

## How to read

- **In order** → each file builds only on the files before it
- **Each idea is explained once** → later files link back to it instead of explaining it again
- **Every idea follows the same path** → intuition → picture → math → code → result
- **Numbers are real** → every example number was computed with the project's own code
- **Math is written in LaTeX** → it renders on GitHub and in the VS Code Markdown preview. Code names stay in `code font`

## Reading order

### Part A: the math toolbox

1. [`01-vectors.md`](01-vectors.md) → a list of numbers that describes a position or a motion
2. [`02-matrices.md`](02-matrices.md) → a table of numbers that turns one vector into another
3. [`03-linear-systems.md`](03-linear-systems.md) → solving $Ax = b$: one answer, no answer or endless answers
4. [`04-eigenvalues.md`](04-eigenvalues.md) → the special directions of a matrix, and the "bowl" test for positive definite

### Part B: springs

5. [`05-one-spring.md`](05-one-spring.md) → Hooke's law and the energy stored in one spring
6. [`06-spring-systems.md`](06-spring-systems.md) → nodes, springs, degrees of freedom, the vectors $u$ and $f$
7. [`07-stiffness-matrix.md`](07-stiffness-matrix.md) → building $K$ so that $Ku = f$, in 1D, 2D and 3D

### Part C: what $K$ tells us

8. [`08-properties-of-k.md`](08-properties-of-k.md) → symmetric, rows sum to zero, never negative, almost all zeros
9. [`09-supports-and-rank.md`](09-supports-and-rank.md) → why a free structure floats away, and how supports fix it
10. [`10-solving.md`](10-solving.md) → how the computer solves $Ku = f$ fast, and spots an unstable system on the way
11. [`11-modes-and-stability.md`](11-modes-and-stability.md) → eigenvalues of $K$ as soft and stiff shapes, and the stability test
12. [`12-energy.md`](12-energy.md) → energy as a quadratic form, and comparing different forces

### Part D: the code

13. [`13-code-map.md`](13-code-map.md) → which file does what, a full worked example, tests and speed

## Where each term is defined

A lookup table. The explanation lives only in the linked file.

| Term | Defined in |
|---|---|
| vector, length, unit vector, dot product | `01-vectors.md` |
| matrix, shape, transpose, symmetric, identity, outer product | `02-matrices.md` |
| sparse matrix, COO, CSR | `02-matrices.md` |
| linear system, pivot, singular, null space, rank, inverse | `03-linear-systems.md` |
| eigenvalue, eigenvector, quadratic form, positive (semi)definite | `04-eigenvalues.md` |
| stiffness $k$, Hooke's law, linear behaviour, spring energy | `05-one-spring.md` |
| node, spring, DOF, DOF numbering, $u$, $f$, small displacements | `06-spring-systems.md` |
| stiffness matrix $K$, assembly, spring block $B$ | `07-stiffness-matrix.md` |
| reciprocity, rigid shift | `08-properties-of-k.md` |
| rigid motion, support, pin, roller, reduced matrix, reaction, mechanism, interlacing | `09-supports-and-rank.md` |
| Cholesky, fill in, ordering, triangular solve, CHOLMOD, SuperLU | `10-solving.md` |
| mode, soft mode, stiff mode, stability, shift invert | `11-modes-and-stability.md` |
| elastic energy $E$, energy per mode | `12-energy.md` |

## Symbols

| Symbol | Meaning | Defined in |
|---|---|---|
| $k$ | stiffness of one spring | `05-one-spring.md` |
| $n$ | number of nodes | `06-spring-systems.md` |
| $d$ | number of directions a node can move in (1, 2 or 3), `dim` in the code | `06-spring-systems.md` |
| $u$ | displacements of all nodes, one long vector | `06-spring-systems.md` |
| $f$ | outside forces on all nodes, one long vector | `06-spring-systems.md` |
| $e$ | unit vector along a spring | `07-stiffness-matrix.md` |
| $B$ | the $d \times d$ block of one spring, $k\,e e^\top$ | `07-stiffness-matrix.md` |
| $K$ | stiffness matrix of the whole system | `07-stiffness-matrix.md` |
| $K_{ff}$ | $K$ with the fixed rows and columns removed | `09-supports-and-rank.md` |
| $\lambda$ (lambda) | an eigenvalue | `04-eigenvalues.md` |
| $v$ | an eigenvector (a mode shape) | `04-eigenvalues.md` |
| $\sigma$ (sigma) | the shift in shift invert | `11-modes-and-stability.md` |
| $E$ | stored elastic energy | `12-energy.md` |
| $^\top$ | transpose | `02-matrices.md` |
