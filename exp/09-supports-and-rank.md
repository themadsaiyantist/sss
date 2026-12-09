# 09. Supports and rank

Builds on: `03-linear-systems.md`, `08-properties-of-k.md`.

## Intuition

A structure floating in space has no reason to stay put. Push it and it drifts away forever, without stretching a single spring. There is no resting position, so $Ku = f$ has no single answer.

**Supports** (a wall, the ground, a bolt) hold some nodes in place and take that freedom away.

## Picture

```
free chain:     o--k1--o--k2--o--k3--o      push → the whole thing slides
held chain:  |--o--k1--o--k2--o--k3--o      push → springs stretch, then it stops
```

## Math

### Rigid motions

A **rigid motion** moves a body without changing any spring length. They are exactly the null space of $K$ (see `03-linear-systems.md`), so each one is a **zero eigenvalue** (see `04-eigenvalues.md`).

| Space | Rigid motions | Which ones |
|---|---|---|
| 1D | 1 | slide along $x$ |
| 2D | 3 | slide along $x$, slide along $y$, turn |
| 3D | 6 | slide along $x$, $y$, $z$, turn around $x$, $y$, $z$ |

The code confirms it: a free triangle has 3 zero eigenvalues, a free tetrahedron has 6 (`tests/test_spectrum.py`).

### Rank of a free structure

$$
\operatorname{rank}(K) = \text{number of DOFs} - \text{number of zero modes}
$$

**Free chain $k = 1, 2, 3$** → 4 DOFs, 1 zero mode (the slide) → rank 3.

### Supports: removing rows and columns

Fixing a DOF means its displacement is $0$. Then:

1. **Its column in $K$ is multiplied by 0** → drop the column
2. **Its row is no longer an unknown equation** → drop the row (it is used afterwards for the reaction)

What remains is the **reduced matrix $K_{ff}$** ($f$ for "free").

**Chain with node 0 held**

$$
K = \begin{bmatrix} 1 & -1 & 0 & 0 \cr -1 & 3 & -2 & 0 \cr 0 & -2 & 5 & -3 \cr 0 & 0 & -3 & 3 \end{bmatrix}
\quad \longrightarrow \quad
K_{ff} = \begin{bmatrix} 3 & -2 & 0 \cr -2 & 5 & -3 \cr 0 & -3 & 3 \end{bmatrix}
$$

3 DOFs, rank 3 → **full rank** → exactly one answer.

### The influence of a fixed end node

Holding node 0 changes all the eigenvalues, not only the zero one:

| | Eigenvalues |
|---|---|
| Free chain | $0,\ 0.936,\ 3.305,\ 7.759$ |
| Node 0 held | $0.258,\ 3.000,\ 7.742$ |

- **The zero is gone** → the slide is blocked
- **The rest shift** → each new eigenvalue sits between two old ones:

$$
0 \leq 0.258 \leq 0.936 \leq 3.000 \leq 3.305 \leq 7.742 \leq 7.759
$$

This always happens when one row and column are removed from a symmetric matrix. It is called **interlacing**.

### Reactions

The support pushes back on the node it holds. That push is the **reaction**:

$$
\text{reaction} = (K u - f) \text{ at the fixed DOFs}
$$

**Chain held at node 0, pulled with 6 N at node 3** → reaction at node 0 is $-6$: the wall pulls back with 6 N, and the forces balance.

### Kinds of support in 2D

| Support | Holds | Picture |
|---|---|---|
| **Pin** | $x$ and $y$ | `▲` |
| **Roller** | only one direction (say $y$) | `○` |

A triangle on a pin and a roller has exactly 3 held DOFs, which blocks exactly the 3 rigid motions. It is the classic textbook bridge support.

### Mechanisms: enough supports is not enough

Supports block rigid motions. But a badly braced structure can still have a **mechanism**: an inner motion that stretches nothing.

```
   3-------2          3-------2
   |       |    →      \       \       sways: no side changes length
   |       |            \       \
   0-------1             0-------1
   ▲       ▲             ▲       ▲
```

- **Square, four sides, nodes 0 and 1 pinned** → 4 free DOFs, rank 3 → **1 zero mode**: it sways sideways
- **Free square** → 4 zero modes = 3 rigid motions + 1 sway
- **Add the diagonal 0 to 2** → rank 4 of 4 → rigid

**Counting does not tell the truth, rank does.** In the pinned square, the spring 0 to 1 joins two held nodes and adds no stiffness to any free DOF. It looks like a brace but braces nothing. The rank sees through it.

## Code

```python
from sss import chain, fixed_dofs, stability

line = chain([1.0, 2.0, 3.0])
stability(line)  # rank 3, zero_modes 1, stable False
stability(line, fixed_dofs(line, [0]))  # rank 3, zero_modes 0, stable True

# a pin at node 0 and a roller (y only) at node 5, combined with |
# fixed = fixed_dofs(bridge, [0]) | fixed_dofs(bridge, [5], "y")
```

`fixed_dofs` makes a True / False mask over all DOFs. `reduced_stiffness` keeps the free rows and columns.

## Result

- **Free structure** → rigid motions → zero eigenvalues → singular $K$
- **1D, 2D, 3D** → 1, 3, 6 rigid motions
- **Supports** → drop the held rows and columns → $K_{ff}$
- **Fixed end node** → removes the zero eigenvalue and shifts the rest (interlacing)
- **Reaction** → what the support pushes back with, $Ku - f$ at held DOFs
- **Mechanism** → an inner zero mode, only the rank reveals it
