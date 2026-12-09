# Introduction

## Why springs

Every structure bends a little when it is loaded. A steel bar under a truck gets a fraction of a millimetre longer. A skyscraper sways in a storm. In each case the material pushes back, exactly like a spring.

That is the idea this whole project builds on:

- **Any structure can be modelled as springs** → steel bars, beams and columns become stiff springs, and the joints where they meet become points
- **Springs are simple** → one law, one number per spring
- **Many springs together are not simple** → but linear algebra handles them all at once

<figure: p0-structure-as-springs | Left: a small truss bridge drawn with solid grey bars on two supports. Right: the same bridge with every bar replaced by a blue zigzag spring and every joint by a dot. The word "model" with an arrow sits between them>

## One equation

Everything in this project comes back to one equation:

$$
K u = f
$$

- **$f$** → the forces acting on the structure (weight, wind, a person pushing)
- **$u$** → how far every point of the structure moves
- **$K$** → the **stiffness matrix**, a table of numbers that describes the whole structure

Given the forces, solve for the motion. The matrix $K$ also tells us much more, without solving anything:

- **Is the structure stable?** → or can part of it move freely and collapse?
- **What shapes does it like to deform into?** → its soft and stiff "modes"
- **Where does the energy go?** → which springs work hardest

## Roadmap

The report goes from zero to a real skyscraper, one new idea at a time.

| Part | Object | New idea |
|---|---|---|
| 1 | a chain of springs on a line | the stiffness matrix, solving, rank, eigenvalues, energy |
| 2 | a 2D truss bridge | springs in any direction, adding and removing parts, collapse |
| 3 | 3D objects | the jump to space, big sparse matrices |
| 4 | the Shanghai Tower | a real building against wind and earthquakes |
| 5 | edge cases | interesting corner cases in 2D and 3D |

Part 1 needs no background at all. Each later part reuses everything before it.

## What the project covers

The minimum requirements, and where each one is answered first:

| Requirement | Where |
|---|---|
| Predict how connected springs move under forces | Part 1, "Solving: predicting the motion" |
| Build the stiffness matrix and the force vector, solve static equilibrium | Part 1, "The stiffness matrix" and "Solving" |
| Examine symmetry, rank and the influence of a fixed end node | Part 1, "Inside K" |
| Compute eigenvalues and eigenvectors for the stiffness modes | Part 1, "Stiffness modes" |
| Compute elastic energy through the quadratic form, compare different forces | Part 1, "Elastic energy" |

Parts 2 to 4 return to every one of them on bigger and more interesting structures.

## How the numbers were made

- **Every number, table and figure** in this report comes from the project's own Python code
- **The code is tested** → over 80 automatic tests compare it against hand calculations and exact formulas
- **It is fast** → a structure with 45,000 unknowns is solved in about a tenth of a second

## Notation

| Symbol | Meaning |
|---|---|
| $k$ | stiffness of one spring, in kN/m |
| $u$ | displacements of all points, one long list |
| $f$ | forces on all points, one long list |
| $K$ | stiffness matrix of the whole structure |
| $\lambda$ | an eigenvalue (the stiffness of one mode) |
| $E$ | stored elastic energy |
