# 11. Modes and stability

Builds on: `04-eigenvalues.md`, `09-supports-and-rank.md`, `10-solving.md`.

## Intuition

Every structure has a few **natural shapes** it deforms into. Some are easy to push into (soft), some are very hard (stiff). These shapes are the eigenvectors of $K_{ff}$, and their eigenvalues say how stiff each one is.

- **Soft shape** → small eigenvalue → the structure gives way easily in this shape
- **Stiff shape** → big eigenvalue → the structure fights this shape hard
- **Zero eigenvalue** → a shape that costs nothing → the structure is **unstable**

## Picture

Chain $k = 1, 2, 3$, node 0 held. The three modes (how far each node moves):

| Mode | $\lambda$ | Node 0 | Node 1 | Node 2 | Node 3 | Shape |
|---|---|---|---|---|---|---|
| 1 (softest) | $0.258$ | $0$ | $0.44$ | $0.61$ | $0.66$ | all move the same way |
| 2 | $3.000$ | $0$ | $0.83$ | $0.00$ | $-0.55$ | |
| 3 (stiffest) | $7.742$ | $0$ | $-0.34$ | $0.80$ | $-0.50$ | neighbours move opposite |

- **Mode 1** → the whole chain stretches together, and the soft spring ($k = 1$) takes most of it
- **Mode 3** → neighbouring nodes fight each other, squeezing the stiff springs

## Math

### A mode is a shape with its own stiffness

For a mode shape $v$ (length 1) with eigenvalue $\lambda$:

$$
K_{ff}\, v = \lambda\, v
$$

**In words** → to hold the structure in shape $v$, you need a force in the very same shape, $\lambda$ times bigger. The eigenvalue is the stiffness of that shape, just like $k$ is the stiffness of one spring.

### Any load is a mix of modes

Split the force into mode parts (see `04-eigenvalues.md`):

$$
f = c_1 v_1 + c_2 v_2 + \dots
\qquad
c_i = v_i \cdot f
$$

Solving $K_{ff}\, u = f$ then splits into one tiny problem per mode:

$$
u = \frac{c_1}{\lambda_1} v_1 + \frac{c_2}{\lambda_2} v_2 + \dots
$$

**This one line explains everything**

- **Soft modes win** → dividing by a small $\lambda$ makes a big motion, so soft modes dominate how a structure deforms
- **A zero eigenvalue** → dividing by zero → endless motion → no equilibrium → **unstable**

**Example** → pull the held chain at node 3 with 6 N. The mode parts give motions $15.38$, $-1.11$ and $-0.39$. The softest mode does almost all the work.

### What "stable" means in this project

All of these say the same thing. Each is explained in the linked file, this table only puts them side by side.

| Test | Stable when | Explained in |
|---|---|---|
| Eigenvalues of $K_{ff}$ | all $> 0$ | `04-eigenvalues.md` |
| Positive definite | $u^\top K_{ff}\, u > 0$ for every motion | `04-eigenvalues.md` |
| Energy | every motion stores energy | `12-energy.md` |
| Rank | $\operatorname{rank}(K_{ff})$ = number of free DOFs | `09-supports-and-rank.md` |
| Zero modes | none: no rigid motion, no mechanism | `09-supports-and-rank.md` |
| Cholesky pivots | all $> 0$ | `10-solving.md` |

The bowl from `04-eigenvalues.md` is the picture: a stable structure sits at the bottom of an energy bowl, an unstable one sits in a flat valley and can roll.

**How unstable is "almost unstable"?** → the smallest eigenvalue measures it. A tiny $\lambda_1$ means a very soft shape: stable on paper, but it will deform a lot.

### Exact formulas as a check

For a chain of equal springs $k$, the eigenvalues are known exactly. The tests compare the code against them.

- **No supports, $n$ nodes** (the $j = 0$ one is the zero slide):

$$
\lambda_j = 2k\left(1 - \cos\frac{j\pi}{n}\right), \qquad j = 0, 1, \dots, n - 1
$$

- **One end held, $n$ free nodes**:

$$
\lambda_j = 2k\left(1 - \cos\frac{(2j - 1)\pi}{2n + 1}\right), \qquad j = 1, \dots, n
$$

### How the computer finds them

**Small matrices** (up to 500 free DOFs) → dense LAPACK `eigh` finds all of them at once.

**Big matrices** → we only need the few smallest, and finding all of them would be far too slow. The trick is **shift invert**:

1. **Pick a shift** $\sigma$ a little below zero
2. **Look at the matrix $(K_{ff} - \sigma I)^{-1}$** (never formed, only factored once with `factorize_spd`, see `10-solving.md`). Its eigenvalues are

$$
\frac{1}{\lambda - \sigma}
$$

3. **The smallest $\lambda$ become the largest** $\frac{1}{\lambda - \sigma}$, and the Lanczos method (ARPACK `eigsh`) is very fast at finding the largest ones

**Why the shift is below zero** → $K_{ff} - \sigma I$ is then positive definite even when $K_{ff}$ is singular, so it can always be factored. The zero modes still come out.

**Counting all zero modes on a big system** → ask for 12 eigenvalues, and if all of them are zero, ask for twice as many, until a nonzero one shows up.

### Looking ahead: vibration

Give the nodes mass, and the eigenvalue problem becomes

$$
K v = \omega^2 M v
$$

Each mode then vibrates at its own frequency $\omega$. This is how wind and earthquakes shake a tower, and it comes in Part 4 (the Shanghai Tower).

## Code

```python
from sss import chain, fixed_dofs, modes, stability

line = chain([1.0, 2.0, 3.0])
held = fixed_dofs(line, [0])

result = modes(line, held)
result.values  # [0.258, 3.0, 7.742]
result.shapes[0, :, 0]  # [0, 0.44, 0.61, 0.66], the softest mode

report = stability(line, held)
report.stable  # True
report.smallest_eigenvalue  # 0.258
```

Mode shapes come back at full size (held DOFs are $0$), with length 1 and their biggest entry positive, so plots always look the same.

## Result

- **Mode** → an eigenvector of $K_{ff}$, a natural shape, with the eigenvalue as its stiffness
- **Response** → $u = \sum_i \frac{c_i}{\lambda_i} v_i$, soft modes dominate
- **Stable** → all eigenvalues positive, and five other tests say the same
- **Smallest eigenvalue** → how close to unstable
- **Big systems** → shift invert Lanczos finds the smallest eigenvalues fast
