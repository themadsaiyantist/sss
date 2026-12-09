# 04. Eigenvalues and positive definite matrices

Builds on: `03-linear-systems.md`.

## Intuition

A matrix usually **turns and stretches** the vectors it acts on. But some special directions only get **stretched**, never turned.

- **Eigenvector** → one of those special directions
- **Eigenvalue** → how much that direction gets stretched

For a structure, these special directions are its natural shapes of bending and stretching, and the eigenvalues say how stiff each shape is (see `11-modes-and-stability.md`).

## Picture

With

$$
A = \begin{bmatrix} 2 & 1 \cr 1 & 2 \end{bmatrix}
$$

| In | Out | What happened |
|---|---|---|
| $(1, 0)$ | $(2, 1)$ | turned: not special |
| $(1, 1)$ | $(3, 3)$ | same direction, 3 times longer: eigenvector, eigenvalue $3$ |
| $(1, -1)$ | $(1, -1)$ | same direction, same length: eigenvector, eigenvalue $1$ |

## Math

### The equation

$$
A v = \lambda v \qquad (v \neq 0)
$$

$v$ is the eigenvector, $\lambda$ (lambda) is the eigenvalue.

### Zero eigenvalue means singular

If $\lambda = 0$ then $A v = 0$: the vector $v$ is in the null space (see `03-linear-systems.md`). So:

- **$A$ has an eigenvalue $0$** ⟺ **$A$ is singular**
- **For a symmetric matrix** → the number of zero eigenvalues equals size minus rank

### Symmetric matrices are the friendly kind

For a symmetric matrix (and $K$ is one):

1. **All eigenvalues are real numbers**
2. **Eigenvectors of different eigenvalues are perpendicular** (their dot product is 0)
3. **There is a full set** → an $n \times n$ matrix has $n$ of them, and they can be scaled to length 1

So any vector $x$ can be split into eigenvector parts:

$$
x = c_1 v_1 + c_2 v_2 + \dots + c_n v_n
\qquad \text{with} \qquad c_i = v_i \cdot x
$$

and the matrix acts on each part on its own:

$$
A x = \lambda_1 c_1 v_1 + \lambda_2 c_2 v_2 + \dots + \lambda_n c_n v_n
$$

**In words** → split into special directions → stretch each one by its eigenvalue → add back up.

### Quadratic form

For a vector $x$, the number $x^\top A x$ is the **quadratic form** of $A$.

$$
A = \begin{bmatrix} 2 & 1 \cr 1 & 2 \end{bmatrix},
\quad
x = \begin{bmatrix} x \cr y \end{bmatrix}
\qquad \Longrightarrow \qquad
x^\top A x = 2x^2 + 2xy + 2y^2
$$

With the eigenvector split it becomes a clean sum:

$$
x^\top A x = \lambda_1 c_1^2 + \lambda_2 c_2^2 + \dots + \lambda_n c_n^2
$$

Every $c_i^2$ is zero or positive, so **the signs of the eigenvalues decide the sign of the quadratic form**.

### Positive definite and semidefinite

| Name | Quadratic form | Eigenvalues |
|---|---|---|
| **Positive definite** | $x^\top A x > 0$ for every nonzero $x$ | all $> 0$ |
| **Positive semidefinite** | $x^\top A x \geq 0$ for every $x$ | all $\geq 0$, some may be $0$ |

### The bowl picture

Plot the quadratic form as a height above the plane.

```
positive definite              positive semidefinite (one λ = 0)

   \           /                  \                /
    \         /                    \              /
     \       /                      \____________/
      \_____/                     flat along one direction
   one lowest point            a valley: a ball can roll along it
```

- **Positive definite** → a bowl with one lowest point
- **Semidefinite with a zero eigenvalue** → a valley with a flat floor along the zero eigenvector

Hold on to this picture: for a structure the height is its stored energy, the ball is the structure, and "can roll along the floor" means **unstable** (see `11-modes-and-stability.md`).

## Code

```python
import numpy as np

A = np.array([[2.0, 1.0], [1.0, 2.0]])
values, vectors = np.linalg.eigh(A)  # eigh: for symmetric matrices
values  # [1, 3], smallest first
vectors  # columns: (-0.707, 0.707) and (0.707, 0.707), each of length 1
```

How the computer finds eigenvalues of huge matrices is explained in `11-modes-and-stability.md`.

## Result

- **Eigenvector** → a direction the matrix only stretches, **eigenvalue** → by how much
- **Zero eigenvalue** → singular
- **Symmetric matrix** → real eigenvalues, perpendicular eigenvectors, a full set
- **Quadratic form** → $x^\top A x$, its sign set by the eigenvalues
- **Positive definite** → all eigenvalues positive → a bowl with one bottom
