# 01. Vectors

## Intuition

A vector is a short list of numbers that belong together.

- **A position** → "3 steps right, 4 steps up" is the vector $(3, 4)$
- **A motion** → "move 0.1 to the right" is the vector $(0.1, 0)$
- **A force** → "push 2 to the right and 5 down" is the vector $(2, -5)$

The order matters. The first number is always the $x$ direction, the second is $y$, the third (in 3D) is $z$.

## Picture

```
  y
  4 |          * (3, 4)
  3 |        /
  2 |      /
  1 |    /
  0 +---+---+---+---> x
    0   1   2   3
```

The arrow from the origin to the point $(3, 4)$ is the vector.

## Math

### Size of a vector

- **Entries** → the numbers inside, $v = (v_1, v_2)$ in 2D, $(v_1, v_2, v_3)$ in 3D
- **Dimension** → how many entries it has

A vector can also be long. All the motions of 1000 points in 2D fit in one vector with 2000 entries. The project does exactly this (see `06-spring-systems.md`).

### Adding and scaling

- **Add** → add entry by entry: $(1, 2) + (3, 1) = (4, 3)$
  - **Meaning** → do one motion, then the other
- **Scale** → multiply every entry by one number: $2 \cdot (3, 4) = (6, 8)$
  - **Meaning** → same direction, twice as long
  - **Negative number** → flips the direction: $-1 \cdot (3, 4) = (-3, -4)$

### Length

The length comes from Pythagoras:

$$
\lVert v \rVert = \sqrt{v_1^2 + v_2^2} \qquad \text{(in 3D add } v_3^2 \text{)}
$$

$$
\lVert (3, 4) \rVert = \sqrt{9 + 16} = 5
$$

### Unit vector

A unit vector has length exactly 1. It only says "which way", not "how far".

- **Make one** → divide a vector by its length
- **Example** → $(3, 4) / 5 = (0.6, 0.8)$, and $\sqrt{0.36 + 0.64} = 1$

Every spring in the project has a unit vector $e$ that points along it.

### Dot product

The dot product of two vectors multiplies them entry by entry and adds the results. The answer is one number.

$$
a \cdot b = a_1 b_1 + a_2 b_2 \qquad \text{(in 3D add } a_3 b_3 \text{)}
$$

$$
(2, 1) \cdot (3, 4) = 6 + 4 = 10
$$

**What it means** → when $e$ is a unit vector, $a \cdot e$ is **how much of $a$ points along $e$**.

- **Same direction** → $(0.1, 0) \cdot (1, 0) = 0.1$ → all of the motion counts
- **Across** → $(0, 0.1) \cdot (1, 0) = 0$ → none of it counts, the two are perpendicular
- **Slanted** → $(0.1, 0.1) \cdot (1, 0) = 0.1$ → only the $x$ part counts
- **Backwards** → $(-0.1, 0) \cdot (1, 0) = -0.1$ → negative means it points the other way

```
          a
         /|
        / |
       /  |
  ----*---+------> e
      |---|
      a · e   (the "shadow" of a on the line of e)
```

This one idea is how a slanted spring knows how much it is stretched (see `07-stiffness-matrix.md`).

## Code

```python
import numpy as np

v = np.array([3.0, 4.0])
np.linalg.norm(v)  # 5.0, the length
v / np.linalg.norm(v)  # [0.6, 0.8], the unit vector
np.array([2, 1]) @ np.array([3, 4])  # 10, the dot product
```

NumPy arrays are the vectors of the project. `@` is the dot product.

## Result

- **A vector** → a list of numbers for a position, motion or force
- **Length and unit vector** → "how far" and "which way"
- **Dot product with a unit vector** → the part of a vector that points along a line
