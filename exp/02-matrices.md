# 02. Matrices

Builds on: `01-vectors.md`.

## Intuition

A matrix is a table of numbers. Its job: **take a vector in, give a vector out**.

In this project the matrix $K$ takes in "how far each point moved" and gives out "which forces are needed to hold them there". Before getting there, the basic rules.

## Picture

$$
A = \begin{bmatrix} 2 & 1 \cr 1 & 2 \end{bmatrix}
\qquad
\begin{matrix} \leftarrow \text{row 1} \cr \leftarrow \text{row 2} \end{matrix}
$$

## Math

### Shape and entries

- **Shape** → rows × columns, the matrix above is $2 \times 2$
- **Entry** → $A_{ij}$ is the number in row $i$, column $j$, above $A_{12} = 1$
- **Square** → same number of rows and columns, every matrix in the project is square

### Matrix times vector

Each entry of the result is **one row dotted with the vector**.

$$
\begin{bmatrix} 2 & 1 \cr 1 & 2 \end{bmatrix}
\begin{bmatrix} 1 \cr 0 \end{bmatrix} =
\begin{bmatrix} 2 \cdot 1 + 1 \cdot 0 \cr 1 \cdot 1 + 2 \cdot 0 \end{bmatrix} =
\begin{bmatrix} 2 \cr 1 \end{bmatrix}
$$

A second way to see the same thing: the result is a **mix of the columns**, using the vector's entries as amounts.

$$
1 \cdot \begin{bmatrix} 2 \cr 1 \end{bmatrix} + 0 \cdot \begin{bmatrix} 1 \cr 2 \end{bmatrix} = \begin{bmatrix} 2 \cr 1 \end{bmatrix}
$$

So **column $j$ is what comes out when you put in a 1 at position $j$ and 0 everywhere else**. This idea gives every column of $K$ a physical meaning later (see `07-stiffness-matrix.md`).

### Transpose

The transpose $A^\top$ flips the table over its diagonal: rows become columns.

$$
A = \begin{bmatrix} 1 & 2 \cr 3 & 4 \end{bmatrix}
\qquad
A^\top = \begin{bmatrix} 1 & 3 \cr 2 & 4 \end{bmatrix}
$$

A vector can be transposed too. Then $a^\top b$ is just another way to write the dot product $a \cdot b$.

### Symmetric

A matrix is **symmetric** when $A = A^\top$: the entry at row $i$, column $j$ equals the entry at row $j$, column $i$. The matrix in the picture above is symmetric. Why $K$ is always symmetric is shown in `08-properties-of-k.md`.

### Identity

The identity $I$ has 1 on the diagonal and 0 elsewhere. $I v = v$ for every vector: it changes nothing.

### Outer product

A column times a row gives a whole matrix. For a vector $e$, the outer product $e e^\top$ has entry $e_i e_j$ at row $i$, column $j$.

$$
e = (0.6, 0.8)
\qquad
e e^\top =
\begin{bmatrix} 0.6 \cdot 0.6 & 0.6 \cdot 0.8 \cr 0.8 \cdot 0.6 & 0.8 \cdot 0.8 \end{bmatrix} =
\begin{bmatrix} 0.36 & 0.48 \cr 0.48 & 0.64 \end{bmatrix}
$$

**What it does** → when $e$ is a unit vector,

$$
(e e^\top)\, v = (e \cdot v)\, e
$$

- **In words** → it measures how much of $v$ points along $e$ (the dot product), then gives back a vector of that size along $e$
- **The rest is thrown away** → the part of $v$ across $e$ disappears

This is exactly how a spring behaves: it only feels and only pushes along its own line. The spring block in `07-stiffness-matrix.md` is built from it.

### Sparse matrices

Most matrices in this project are huge and **almost all zeros**. A sparse format stores only the nonzero entries.

- **COO** (coordinate) → a plain list of (row, column, value) triplets
  - **Handy for building** → the same (row, column) may appear many times, and the values get **added up** when the matrix is finished
- **CSR** (compressed sparse row) → the nonzeros stored row by row, packed tight
  - **Fast for using** → matrix times vector touches only the nonzeros

The project builds $K$ in COO, then converts it to CSR (see `07-stiffness-matrix.md`). How much space this saves is shown in `08-properties-of-k.md`.

## Code

```python
import numpy as np
import scipy.sparse as sp

A = np.array([[2.0, 1.0], [1.0, 2.0]])
A @ np.array([1.0, 0.0])  # [2, 1], matrix times vector
A.T  # transpose
np.outer([0.6, 0.8], [0.6, 0.8])  # outer product e eᵀ

# COO: two triplets land on (0, 0), so they add up to 5
S = sp.coo_array(([2.0, 3.0, 1.0], ([0, 0, 1], [0, 0, 1])), shape=(2, 2)).tocsr()
S.toarray()  # [[5, 0], [0, 1]]
```

## Result

- **A matrix** → turns one vector into another, row by row
- **Column $j$** → the output for a 1 at position $j$
- **Symmetric** → equal to its own transpose
- **$e e^\top$** → keeps only the part of a vector along $e$
- **Sparse** → store only the nonzeros, build in COO, use in CSR
