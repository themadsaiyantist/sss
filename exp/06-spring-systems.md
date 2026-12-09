# 06. Spring systems

Builds on: `01-vectors.md`, `05-one-spring.md`.

## Intuition

Connect many springs and you get a **spring system**. Almost any structure can be seen as one.

- **A bridge** → its steel bars are stiff springs, the joints where bars meet are the points
- **A building** → columns and beams are springs, floors and joints are the points
- **Why it works** → a steel bar stretches a tiny bit under load, exactly like a very stiff spring

## Picture

A 1D chain: a wall, then three springs in a row.

```
 wall
  |
  |--k1--o--k2--o--k3--o
  0      1      2      3     ← node numbers
```

A 2D triangle: three points, three springs.

```
        2
       / \
      /   \
     0-----1
```

## Math

### Nodes and springs

- **Node** → a point that can move, where springs meet
- **Spring** → joins two nodes, has a stiffness $k$ (see `05-one-spring.md`)
- **$n$** → the number of nodes

### Degrees of freedom (DOFs)

A **degree of freedom** is one direction one node can move in.

| Space | Directions per node ($d$) | DOFs |
|---|---|---|
| 1D (a line) | 1 ($x$) | $n$ |
| 2D (a plane) | 2 ($x$, $y$) | $2n$ |
| 3D (space) | 3 ($x$, $y$, $z$) | $3n$ |

### Numbering the DOFs

All DOFs get one number each, node by node:

$$
\text{DOF number} = \text{node} \cdot d + \text{axis}
\qquad (x = 0,\ y = 1,\ z = 2)
$$

**Example in 2D** → node 1, direction $y$ → $1 \cdot 2 + 1 = 3$.

```
2D:   node 0      node 1      node 2
      x   y       x   y       x   y
DOF:  0   1       2   3       4   5
```

### The two long vectors

- **$u$** (displacements) → how far every DOF moves, all stacked into one vector of length $n \cdot d$
- **$f$** (forces) → the outside force on every DOF, stacked the same way

**Example, 1D chain above** → $u = (u_0, u_1, u_2, u_3)$, and pulling node 3 with 6 N is $f = (0, 0, 0, 6)$.

### Small displacements

The project assumes every motion is **tiny compared to the spring lengths**. Two things follow:

1. **Each spring follows Hooke's law** → linear (see `05-one-spring.md`)
2. **The shape is measured from the rest position** → spring directions do not change while things move

Together they make the whole system linear: double all forces, all motions double. Real bridges and towers move millimetres compared to lengths of metres, so this is accurate for them.

### Equilibrium

A node is in **equilibrium** when all forces on it add up to zero: the pulls of its springs plus the outside force. The structure is at rest when every node is in equilibrium.

Writing this down for all nodes at once gives one matrix equation, $Ku = f$. Building $K$ is the topic of `07-stiffness-matrix.md`.

## Code

```python
from sss import SpringSystem, chain

line = chain([1.0, 2.0, 3.0])  # 4 nodes on the x axis, springs k = 1, 2, 3

triangle = SpringSystem(
    nodes=[[0, 0], [2, 0], [1, 1.5]],  # positions
    springs=[[0, 1], [1, 2], [2, 0]],  # which nodes each spring joins
    stiffness=[3.0, 1.0, 2.0],  # k of each spring
)
triangle.n_dofs  # 6
triangle.dof(1, "y")  # 3
```

## Result

- **Spring system** → nodes joined by springs, a model of any structure
- **DOF** → one direction one node can move in, $n \cdot d$ in total
- **$u$ and $f$** → all motions and all outside forces, each in one long vector
- **Small displacements** → everything stays linear
- **Equilibrium** → forces on every node add to zero, which leads to $Ku = f$
