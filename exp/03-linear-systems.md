# 03. Linear systems

Builds on: `02-matrices.md`.

## Intuition

A matrix turns a vector $x$ into a vector $b$. Often we know $b$ and want $x$.

- **In the project** → we know the forces and want to find how far everything moves
- **The question** → which $x$ gives $Ax = b$?

With one number this is easy: $2x = 6$ means $x = 3$. With many numbers at once, it needs a method.

## Math

### A small example

$$
\begin{aligned}
2x + y &= 3 \cr
x + 2y &= 3
\end{aligned}
$$

In matrix form this is $Ax = b$ with

$$
A = \begin{bmatrix} 2 & 1 \cr 1 & 2 \end{bmatrix},
\qquad
x = \begin{bmatrix} x \cr y \end{bmatrix},
\qquad
b = \begin{bmatrix} 3 \cr 3 \end{bmatrix}
$$

### Elimination, step by step

1. **Use the first equation to clear $x$ from the second** → subtract half of the first from the second

$$
\begin{aligned}
2x + y &= 3 \cr
1.5\, y &= 1.5
\end{aligned}
$$

2. **Solve from the bottom up**
   - $y = 1.5 / 1.5 = 1$
   - $2x + 1 = 3$ → $x = 1$

### Pivots

A **pivot** is the number you divide by at each step. Above the pivots are $2$ and then $1.5$.

- **All pivots nonzero** → you can always finish, there is exactly one answer
- **A pivot is zero** → you get stuck, the system has no single answer

Pivots come back in `10-solving.md`, where the computer uses them to detect an unstable structure for free.

### Three possible outcomes

| Case | Example | What happens |
|---|---|---|
| One answer | $2x + y = 3$, $x + 2y = 3$ | Pivots $2$, $1.5$, answer $(1, 1)$ |
| Endless answers | $x + y = 1$, $2x + 2y = 2$ | Second equation says nothing new, second pivot is $0$ |
| No answer | $x + y = 1$, $x + y = 2$ | The equations contradict, second pivot is $0$ |

### Singular and the null space

A matrix with a zero pivot is **singular**. Then there is some nonzero vector $x_0$ with

$$
A x_0 = 0
$$

All such vectors together are the **null space**. For the matrix with rows $(1, 1)$ and $(2, 2)$, the vector $x_0 = (1, -1)$ gives $(0, 0)$.

**Why it kills a unique answer** → if $x$ solves $Ax = b$, then $x + t x_0$ solves it too, for every number $t$:

$$
A (x + t x_0) = A x + t A x_0 = b + 0 = b
$$

So the answer can slide along $x_0$ forever. In a structure this is literally a part that can slide or swing without resistance (see `09-supports-and-rank.md`).

### Rank

The **rank** counts how many equations really carry new information. It equals the number of nonzero pivots.

- **Full rank** → rank equals the size → not singular → exactly one answer
- **Rank lower than the size** → singular → the gap "size minus rank" is how many independent directions the null space has

| Matrix | Pivots | Rank |
|---|---|---|
| rows $(2, 1)$ and $(1, 2)$ | $2$, $1.5$ | 2 (full) |
| rows $(1, 1)$ and $(2, 2)$ | $1$, $0$ | 1 |

### Inverse

The inverse $A^{-1}$ undoes $A$: $A^{-1} A = I$. It exists exactly when $A$ is not singular, and then $x = A^{-1} b$.

**In practice nobody computes $A^{-1}$** → it costs more and loses accuracy. The computer factors $A$ into simple pieces instead (see `10-solving.md`).

## Code

```python
import numpy as np

A = np.array([[2.0, 1.0], [1.0, 2.0]])
np.linalg.solve(A, [3.0, 3.0])  # [1, 1]
np.linalg.matrix_rank([[1, 1], [2, 2]])  # 1
```

## Result

- **$Ax = b$** → find the input that gives a known output
- **Pivots** → the numbers divided by during elimination
- **Zero pivot** → singular → a null space → no single answer
- **Rank** → number of nonzero pivots, full rank means one answer
