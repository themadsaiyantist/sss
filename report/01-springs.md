# Part 1: Springs, spring systems and stability

This part starts from a single spring and ends with a full stability test. Every requirement of the project is answered here once, on the smallest example that shows it.

## One spring

### Hooke's law

Pull a spring and it pulls back. Pull twice as hard and it stretches twice as far.

$$
F = k\, x
$$

- **$F$** → the pulling force, in newtons (N)
- **$x$** → the stretch, in metres (m)
- **$k$** → the **stiffness**: how many newtons it takes to stretch the spring by one metre

A spring with $k = 1$ kN/m pulled with $6$ N stretches by $6 / 1000 = 0.006$ m, which is $6$ mm.

<figure: p1-hooke | Left: a spring at rest, and the same spring pulled by a force F, stretched by x. Right: a graph of force against stretch, a straight line through zero with slope k. The triangle under the line is shaded and labelled "stored energy">

The line is straight: double the force, double the stretch. This is what **linear** means, and it is the reason linear algebra fits so well. Real steel and concrete behave this way for small motions, which is all a healthy structure ever makes.

### Stored energy

Stretching takes work, and the spring keeps it as **elastic energy**. The force grows from $0$ to $kx$ while stretching, so the average force is $\tfrac{1}{2} kx$, and the energy is

$$
E = \tfrac{1}{2}\, k\, x^2
$$

- **Never negative** → stretched or squeezed, $x^2 \geq 0$
- **Quadratic** → double the stretch, four times the energy

## From one spring to a system

### The example used in all of Part 1

Three springs in a row, held by a wall on the left:

<figure: p1-chain-setup | A wall on the left, then node 0, spring k1 = 1 kN/m, node 1, spring k2 = 2 kN/m, node 2, spring k3 = 3 kN/m, node 3. An arrow at node 3 points right, labelled 6 N. Node numbers under each dot>

- **Nodes** → the four points $0, 1, 2, 3$ where springs meet
- **Springs** → stiffnesses $1$, $2$ and $3$ kN/m, from left to right
- **Degrees of freedom** → each node can move along the line, so there are 4 unknowns

### Two lists of numbers

- **Displacements** $u = (u_0, u_1, u_2, u_3)$ → how far each node moves
- **Forces** $f = (f_0, f_1, f_2, f_3)$ → the outside force on each node

Pulling node 3 with $6$ N is $f = (0, 0, 0, 6)$.

### The goal

Find one matrix $K$ so that

$$
K u = f
$$

describes the whole chain: give it the motions, and it returns the forces needed to hold them.

## The stiffness matrix

### One spring between two nodes

A spring between nodes $i$ and $j$ is stretched by $u_j - u_i$. To hold both nodes still, the outside forces must be

$$
\begin{bmatrix} f_i \cr f_j \end{bmatrix}
= k \begin{bmatrix} 1 & -1 \cr -1 & 1 \end{bmatrix}
\begin{bmatrix} u_i \cr u_j \end{bmatrix}
$$

### Assembly: add the springs up

Each spring drops its little $2 \times 2$ block into the big matrix, at the rows and columns of its own two nodes. Where two springs share a node, their numbers add.

<figure: p1-assembly | Three 4 by 4 grids side by side, one per spring, each with its 2 by 2 block coloured (blue for k = 1, orange for k = 2, green for k = 3). A plus sign between them and an equals sign leading to the final 4 by 4 matrix K, where overlapping cells show both colours>

$$
K = \begin{bmatrix} 1 & -1 & 0 & 0 \cr -1 & 3 & -2 & 0 \cr 0 & -2 & 5 & -3 \cr 0 & 0 & -3 & 3 \end{bmatrix} \text{ kN/m}
$$

Two patterns make $K$ easy to read:

- **Diagonal** → the total stiffness touching a node. Node 1 touches springs of $1$ and $2$ kN/m, so its entry is $3$
- **Off diagonal** → $-k$ when two nodes share a spring, $0$ when they do not

**The same rule works in 2D and 3D** (Parts 2 and 3). Only the size of the blocks changes.

## Solving: predicting the motion

### Hold one node

The wall holds node 0, so $u_0 = 0$. Its row and column leave the problem, and what remains is the **reduced matrix**:

$$
K_{ff} = \begin{bmatrix} 3 & -2 & 0 \cr -2 & 5 & -3 \cr 0 & -3 & 3 \end{bmatrix} \text{ kN/m}
$$

### Solve

Pull node 3 with $6$ N and solve $K_{ff}\, u = f$:

$$
u = (0,\ 6,\ 9,\ 11) \text{ mm}
$$

<figure: p1-displacements | Top: the chain at rest. Bottom: the chain after the pull, each node shifted right by 0, 6, 9 and 11 mm (exaggerated), with dashed lines linking each node to its old position and the shift written next to it>

**Check by hand** → in a chain, every spring carries the same $6$ N. So the springs stretch by $6$, $3$ and $2$ mm, and the nodes move by the running total: $0$, $6$, $9$, $11$ mm.

**The wall pushes back** with $-6$ N (the **reaction**). Forces balance: $6 - 6 = 0$.

### How the computer does it

The computer never computes $K_{ff}^{-1}$. It splits $K_{ff}$ into a triangle times its mirror image (the **Cholesky factorization**, $K_{ff} = L L^\top$) and then solves two easy triangular systems. For big structures this takes a fraction of a second even with tens of thousands of unknowns.

## Inside K: symmetry and rank

### Symmetric

$K$ equals its own mirror image across the diagonal: $K = K^\top$.

- **Why** → a spring pulls both of its nodes with the same force
- **Meaning** → push node A and measure the force at node B, then push B and measure at A: the numbers are equal

### Rank: the free chain is singular

Without the wall, push the chain and it simply slides away. Moving every node by the same amount stretches nothing:

$$
K \begin{bmatrix} 1 \cr 1 \cr 1 \cr 1 \end{bmatrix} = \begin{bmatrix} 0 \cr 0 \cr 0 \cr 0 \end{bmatrix}
$$

So $K$ sends a nonzero motion to zero force. Such a matrix is **singular**, and its **rank** (the number of truly independent equations) drops:

| Chain | Unknowns | Rank | Free motions |
|---|---|---|---|
| no wall | 4 | 3 | 1 (the slide) |
| wall at node 0 | 3 | 3 | 0 |

A singular $K$ has no single answer to $Ku = f$. A full rank $K$ has exactly one.

### The influence of a fixed end node

Fixing a node does more than stop the slide. It changes how stiff the whole chain is, and **which** node is fixed matters:

| Held | Rank | Eigenvalues (kN/m) |
|---|---|---|
| nothing | 3 of 4 | $0,\ 0.936,\ 3.305,\ 7.759$ |
| left end (node 0) | 3 of 3 | $0.258,\ 3.000,\ 7.742$ |
| right end (node 3) | 3 of 3 | $0.416,\ 2.294,\ 6.290$ |
| both ends | 2 of 2 | $1.764,\ 6.236$ |

(Eigenvalues are explained in the next section. For now: the smallest one is the stiffness of the softest way the chain can deform.)

- **Fixing any end removes the zero** → the chain becomes stable
- **The right end gives a stiffer chain than the left** → with the wall at the right, the softest spring sits at the free end. Its softness then only affects one node instead of all three
- **Fixing both ends** → the softest stiffness jumps almost 7 times, from $0.258$ to $1.764$ kN/m
- **Interlacing** → removing one node's row and column always places each new eigenvalue between two old ones:

$$
0 \leq 0.258 \leq 0.936 \leq 3.000 \leq 3.305 \leq 7.742 \leq 7.759
$$

<figure: p1-interlacing | Two horizontal number lines from 0 to 8 kN/m. Top line: dots at 0, 0.936, 3.305, 7.759 labelled "free chain". Bottom line: dots at 0.258, 3.000, 7.742 labelled "left end held". Thin vertical guides show each bottom dot sitting between two top dots>

## Stiffness modes

### Special shapes

Most ways of pushing the chain make it deform in some mixed shape. But a few special shapes come back **unchanged, only scaled**:

$$
K_{ff}\, v = \lambda\, v
$$

- **$v$** → an **eigenvector**: a natural deformation shape, a **mode**
- **$\lambda$** → its **eigenvalue**: the stiffness of that shape, in kN/m

To hold the chain in shape $v$, you need a force in the very same shape, $\lambda$ times bigger. A mode is a spring of its own.

### The three modes of the held chain

| Mode | $\lambda$ (kN/m) | Node 1 | Node 2 | Node 3 | What it looks like |
|---|---|---|---|---|---|
| 1 | $0.258$ | $0.44$ | $0.61$ | $0.66$ | all nodes move together, the soft spring takes most of it |
| 2 | $3.000$ | $0.83$ | $0.00$ | $-0.55$ | node 2 stays put, nodes 1 and 3 move in opposite directions |
| 3 | $7.742$ | $-0.34$ | $0.80$ | $-0.50$ | neighbours move against each other, squeezing the stiff springs |

<figure: p1-modes | Three rows, one per mode. Each row shows the chain with arrows on nodes 1 to 3, arrow length and direction from the table. Row labels give the eigenvalue. Mode 1 arrows all point right and grow, mode 3 arrows alternate>

<animation: p1-modes-animated | The held chain shown three times, one per mode, each vibrating in its own mode shape. The softest mode moves most slowly (speeds rounded to 1, 3 and 5 so the loop is seamless)>

### Why soft modes rule

Any force can be split into mode parts, $f = c_1 v_1 + c_2 v_2 + c_3 v_3$. Then the motion is

$$
u = \frac{c_1}{\lambda_1} v_1 + \frac{c_2}{\lambda_2} v_2 + \frac{c_3}{\lambda_3} v_3
$$

Dividing by a small $\lambda$ gives a big motion. For the 6 N pull, the softest mode alone accounts for almost the whole displacement. **A structure deforms mostly in its softest modes.**

### Stability

If an eigenvalue is **zero**, the division above is by zero: the structure moves without limit. That is the free chain sliding away.

**A structure is stable exactly when every eigenvalue of $K_{ff}$ is positive.** Equivalent ways to say the same thing:

| Test | Stable when |
|---|---|
| eigenvalues of $K_{ff}$ | all positive |
| rank of $K_{ff}$ | equal to the number of unknowns |
| free motions | none |
| energy | every motion stores some energy |
| Cholesky factorization | succeeds |

The last line is a bonus: the computer learns whether a structure is stable while solving it, for free.

## Elastic energy

### Energy as a quadratic form

The total energy is the sum over all springs of $\tfrac{1}{2} k x^2$. Written with the matrix, it becomes one compact formula, a **quadratic form**:

$$
E = \tfrac{1}{2}\, u^\top K u
$$

At equilibrium $Ku = f$, so the energy is also the work done by the forces:

$$
E = \tfrac{1}{2}\, f^\top u
$$

For the 6 N pull: $E = \tfrac{1}{2} \cdot 6 \text{ N} \cdot 11 \text{ mm} = 33$ mJ. Both formulas, and the spring by spring sum, give exactly the same number.

### Where the energy sits

| Spring | $k$ (kN/m) | Stretch (mm) | Energy (mJ) |
|---|---|---|---|
| 0 to 1 | $1$ | $6$ | $18$ |
| 1 to 2 | $2$ | $3$ | $9$ |
| 2 to 3 | $3$ | $2$ | $6$ |

Every spring carries the same force, so the **softest spring stores the most energy**. In a real structure, the members storing the most energy are the ones working hardest.

By mode, the softest mode stores $30.6$ of the $33$ mJ, which is **93%**.

### Comparing different forces

| Load | Displacements (mm) | Energy (mJ) |
|---|---|---|
| 6 N at node 3 | $0,\ 6,\ 9,\ 11$ | $33.0$ |
| 6 N at node 1 | $0,\ 6,\ 6,\ 6$ | $18.0$ |
| 2 N at each of nodes 1, 2, 3 | $0,\ 6,\ 8,\ 8.67$ | $22.7$ |
| 12 N at node 3 | $0,\ 12,\ 18,\ 22$ | $132.0$ |

<figure: p1-energy-compare | Bar chart, one bar per load case from the table. Each bar is stacked by spring (three colours for springs 0 to 1, 1 to 2, 2 to 3) and its total height is the energy in mJ>

- **Where the load sits matters** → the same 6 N stores $33$ mJ at the far end but only $18$ mJ at node 1, where the other two springs just ride along
- **Spreading the load** → lands in between, $22.7$ mJ
- **Double the force, four times the energy** → $12$ N stores $4 \cdot 33 = 132$ mJ

### The energy bowl

Plot the energy for every possible motion and you get a shape:

<figure: p1-energy-bowl | Two 3D surface plots of energy over a plane of two motions. Left: a round bowl with one lowest point, labelled "stable: every eigenvalue positive". Right: a valley with a flat floor along one direction, a ball resting on the floor, labelled "unstable: a zero eigenvalue, the ball can roll">

- **Stable** → a bowl. Every motion costs energy, the structure settles at the bottom
- **Unstable** → a valley with a flat floor. Some motion costs nothing, and the structure rolls along it

## Summary of Part 1

- **One spring** → $F = kx$, energy $\tfrac{1}{2} k x^2$
- **Many springs** → one matrix, $Ku = f$, built by adding each spring's block
- **Solving** predicts the motion: $0, 6, 9, 11$ mm for the example
- **$K$ is symmetric**, and its **rank** shows free motions. The free chain has rank 3 of 4
- **Fixing an end** removes the free motion. Which end, and how many, changes the stiffness a lot
- **Eigenvalues and eigenvectors** are the stiffness modes. The softest mode dominates
- **Stable** ⟺ every eigenvalue positive ⟺ full rank ⟺ every motion costs energy
- **Energy** $\tfrac{1}{2} u^\top K u$ depends on where the load sits and grows with the square of the force

Part 2 takes all of this into the plane, with a bridge whose bars point in every direction.
