# 07. The stiffness matrix

Builds on: `02-matrices.md`, `05-one-spring.md`, `06-spring-systems.md`.

## Intuition

We want one matrix `K` that answers: **"if the nodes move by `u`, which outside forces `f` are needed to hold them there?"**

```
K u = f
```

Once we have `K`, finding the motion for given forces is "just" solving a linear system (see `03-linear-systems.md`).

## Step 1: one spring on a line

```
  o--k--o
  1     2      (displacements u1 and u2)
```

- **Stretch** → `u2 - u1` (see `05-one-spring.md`)
- **Spring force** → `k (u2 - u1)`, it pulls node 2 back and pulls node 1 forward
- **Outside forces needed to hold the nodes** → exactly the opposite of what the spring does to them

```
f1 = k (u1 - u2) =  k u1 - k u2
f2 = k (u2 - u1) = -k u1 + k u2
```

As a matrix:

```
[ f1 ]   [  k  -k ] [ u1 ]
[ f2 ] = [ -k   k ] [ u2 ]
```

**Reading a column** (see `02-matrices.md`) → column 1 is `(k, -k)`: move node 1 by 1 while node 2 stays put, and you need `+k` on node 1 and `-k` on node 2 to hold that.

## Step 2: a chain, by adding springs up

Each spring adds its little `2 × 2` matrix into the big one, at the rows and columns of its two nodes. Where two springs share a node, their numbers **add**. This is called **assembly**.

**Example** → chain with `k = 1, 2, 3` and nodes `0, 1, 2, 3`:

```
spring 0-1 (k=1)     spring 1-2 (k=2)     spring 2-3 (k=3)
[ 1 -1  .  . ]       [ .  .  .  . ]       [ .  .  .  . ]
[-1  1  .  . ]   +   [ .  2 -2  . ]   +   [ .  .  .  . ]
[ .  .  .  . ]       [ . -2  2  . ]       [ .  .  3 -3 ]
[ .  .  .  . ]       [ .  .  .  . ]       [ .  . -3  3 ]

                  [  1  -1   0   0 ]
            K  =  [ -1   3  -2   0 ]
                  [  0  -2   5  -3 ]
                  [  0   0  -3   3 ]
```

**Patterns to spot**

- **Diagonal entry of a node** → the sum of the stiffnesses of all springs touching it (node 1: `1 + 2 = 3`)
- **Off diagonal entry** → `-k` if a spring joins the two nodes, `0` if not

## Step 3: slanted springs in 2D and 3D

A spring only feels stretching **along its own line**. Moving one end sideways barely changes its length.

```
        o  ← moved sideways: length almost the same
       /
  o---o    ← moved along: length changes fully
```

- **Unit vector along the spring** → `e`, from node `i` to node `j` (see `01-vectors.md`)
- **Stretch** → the part of the relative motion along `e`, a dot product:

```
stretch = e · (uj - ui)
```

- **Force** → `k × stretch`, acting along `e`
- **Outside force needed on node `j`** → `k (e · (uj - ui)) e = k e eᵀ (uj - ui)`, and the opposite on node `i`

Call the small `dim × dim` matrix

```
B = k e eᵀ          (the outer product, see 02-matrices.md)
```

Then one spring contributes, at the rows and columns of its two nodes:

```
[  B  -B ]
[ -B   B ]
```

**Check against Step 1** → on a line `e = ±1`, so `B = k`, the same as before.

**Example** → a spring at 45° with `k = 1`: `e = (0.707, 0.707)`, so `B = [[0.5, 0.5], [0.5, 0.5]]`.

```
        node 0      node 1
      [ 0.5  0.5  -0.5 -0.5 ]
K  =  [ 0.5  0.5  -0.5 -0.5 ]
      [-0.5 -0.5   0.5  0.5 ]
      [-0.5 -0.5   0.5  0.5 ]
```

The very same assembly rule (add each spring's blocks) works in 1D, 2D and 3D. The project has one engine for all three.

## Code

`src/sss/core/assembly.py` builds `K` for every spring **at once**, with no Python loop.

1. **All blocks at once** → an array of shape `springs × dim × dim` holds every `B = k e eᵀ`
2. **All positions at once** → arrays of row and column DOF numbers for the four blocks of each spring
3. **One sparse matrix** → all `(row, column, value)` triplets go into COO, which **adds duplicates** on conversion to CSR (see `02-matrices.md`). That addition is exactly assembly
4. **Clean up** → stored zeros are dropped (a flat spring in 2D has zeros in its `y` parts)

**Why no loop** → NumPy runs the array work in compiled code. A Python loop over a million springs would take seconds, the array version takes a fraction of that.

```python
from sss import chain

chain([1.0, 2.0, 3.0]).stiffness_matrix.toarray()  # the 4 × 4 matrix above
```

A test checks the fast version against a plain loop, entry by entry (`tests/test_assembly.py`).

## Result

- **`K u = f`** → `K` turns motions into the forces needed to hold them
- **Column `j`** → forces needed when only DOF `j` moves by 1
- **Assembly** → every spring adds `[[B, -B], [-B, B]]`, overlapping entries add up
- **`B = k e eᵀ`** → a spring only feels and pushes along its own line
- **One engine** → same code for 1D, 2D and 3D, vectorized, sparse
