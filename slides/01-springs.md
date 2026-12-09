# Part 1: Springs and stability

## Everything is a spring

- **Steel bars, beams, columns** → all stretch a little under load
- **They push back like springs** → so any structure is a network of springs
- **One equation describes it all** → $K u = f$

<figure: p0-structure-as-springs | A small truss bridge, and the same bridge drawn as dots joined by springs>

::: notes
Start from the everyday picture. A bridge or a tower looks rigid, but every part of it stretches a tiny bit. That tiny stretch is what lets us model it as springs, and that is what makes linear algebra the right tool.
:::

## One spring: Hooke's law

$$
F = k\, x
$$

- **$k$** → stiffness, newtons per metre of stretch
- **Linear** → double the force, double the stretch
- **Example** → $k = 1$ kN/m, $F = 6$ N → $x = 6$ mm

<figure: p1-hooke | A spring at rest and stretched, next to a straight force against stretch line>

::: notes
The straight line is the key word: linear. Real materials behave like this for small motions, which is all a healthy structure ever makes.
:::

## One spring: stored energy

$$
E = \tfrac{1}{2}\, k\, x^2
$$

- **The area under the line** → force grows from $0$ to $kx$
- **Never negative**
- **Double the stretch → four times the energy**

::: notes
Energy comes back at the end of the part. Keep in mind it is never negative: that fact later becomes the stability test.
:::

## Our example: a chain of three springs

<figure: p1-chain-setup | Wall, then springs of 1, 2 and 3 kN/m in a row, nodes 0 to 3, a 6 N pull at node 3>

- **4 nodes**, each can move along the line → 4 unknowns
- **Displacements** $u = (u_0, u_1, u_2, u_3)$
- **Forces** $f = (0, 0, 0, 6)$ N

::: notes
This one small example carries every requirement of the project. Everything later is the same ideas on bigger structures.
:::

## Building K: add the springs up

<figure: p1-assembly | Three coloured 4 by 4 spring blocks adding up to the final matrix K>

$$
K = \begin{bmatrix} 1 & -1 & 0 & 0 \cr -1 & 3 & -2 & 0 \cr 0 & -2 & 5 & -3 \cr 0 & 0 & -3 & 3 \end{bmatrix} \text{ kN/m}
$$

- **Diagonal** → total stiffness touching a node
- **Off diagonal** → $-k$ if two nodes share a spring

::: notes
Each spring drops a small two by two block into the big matrix at its own two nodes. Where blocks overlap, the numbers add. That is called assembly, and the same rule works in 2D and 3D.
:::

## Solving: where does everything move?

- **Wall holds node 0** → remove its row and column
- **Solve** $K_{ff}\, u = f$

$$
u = (0,\ 6,\ 9,\ 11) \text{ mm}
$$

<figure: p1-displacements | The chain before and after the pull, nodes shifted by 0, 6, 9 and 11 mm>

::: notes
Check it by hand: every spring carries the same 6 newtons, so they stretch 6, 3 and 2 millimetres, and the nodes move by the running total. The wall pushes back with 6 newtons, so the forces balance.
:::

## Inside K: symmetric

$$
K = K^\top
$$

- **A spring pulls both ends equally**
- **Reciprocity** → push A, measure at B equals push B, measure at A
- **Bonus** → faster solvers that use only half the matrix

## Inside K: rank and the free chain

- **No wall** → the chain slides away, nothing stretches
- **So** $K$ sends a nonzero motion to zero → **singular**

| Chain | Unknowns | Rank | Free motions |
|---|---|---|---|
| no wall | 4 | 3 | 1 |
| wall at node 0 | 3 | 3 | 0 |

::: notes
Rank counts the truly independent equations. If it is lower than the number of unknowns, something can move for free, and there is no single answer.
:::

## Which end you fix matters

| Held | Softest stiffness (kN/m) |
|---|---|
| nothing | $0$ |
| left end | $0.258$ |
| right end | $0.416$ |
| both ends | $1.764$ |

<figure: p1-interlacing | Eigenvalues of the free chain and the held chain on two number lines, each held value sitting between two free values>

::: notes
Fixing the right end puts the softest spring at the free end, where it only affects one node. Fixing both ends makes the chain almost seven times stiffer than fixing the left end alone.
:::

## Stiffness modes

$$
K_{ff}\, v = \lambda\, v
$$

- **$v$** → a natural shape of the structure, a **mode**
- **$\lambda$** → the stiffness of that shape

<figure: p1-modes | The three mode shapes of the held chain, with eigenvalues 0.258, 3.000 and 7.742 kN/m>

::: notes
A mode is a shape that comes back unchanged, only scaled. To hold the chain in that shape, you need a force in the very same shape. So each mode behaves like a spring of its own.
:::

## Soft modes rule

$$
u = \frac{c_1}{\lambda_1} v_1 + \frac{c_2}{\lambda_2} v_2 + \frac{c_3}{\lambda_3} v_3
$$

- **Small $\lambda$ → big motion**
- **The softest mode** holds 93% of the energy of the 6 N pull
- **$\lambda = 0$** → division by zero → the structure moves without limit

<animation: p1-modes-animated | The chain oscillating in each of its three mode shapes>

## What stable means

| Test | Stable when |
|---|---|
| eigenvalues | all positive |
| rank | full |
| free motions | none |
| energy | every motion costs energy |
| Cholesky | succeeds |

::: notes
These five tests are the same statement in five languages. The last one is a gift: the computer learns whether a structure is stable while it is solving it.
:::

## Elastic energy as a quadratic form

$$
E = \tfrac{1}{2}\, u^\top K u = \tfrac{1}{2}\, f^\top u
$$

- **6 N pull** → $E = \tfrac{1}{2} \cdot 6 \text{ N} \cdot 11 \text{ mm} = 33$ mJ
- **The softest spring stores the most** → 18 of 33 mJ

## Comparing forces

| Load | Energy (mJ) |
|---|---|
| 6 N at node 3 | $33.0$ |
| 6 N at node 1 | $18.0$ |
| 2 N on each of nodes 1 to 3 | $22.7$ |
| 12 N at node 3 | $132.0$ |

<figure: p1-energy-compare | Stacked bar chart of the four load cases, split by spring>

::: notes
Same total force, different energy: where the load sits matters. And doubling the force gives four times the energy, because energy is quadratic.
:::

## The energy bowl

<figure: p1-energy-bowl | Left: a bowl with one lowest point, stable. Right: a flat bottomed valley with a ball that can roll, unstable>

- **Bowl** → every motion costs energy → stable
- **Flat valley** → some motion is free → unstable

## Part 1 in one slide

- $Ku = f$ → built by adding springs, solved by factoring
- **Symmetric**, **rank** shows free motions
- **Fixed end** → removes the slide, and where you fix matters
- **Modes** → eigenvectors, the softest one dominates
- **Stable** ⟺ all eigenvalues positive
- **Energy** → $\tfrac{1}{2} u^\top K u$, grows with the square of the force
