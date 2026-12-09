# 12. Elastic energy

Builds on: `04-eigenvalues.md`, `05-one-spring.md`, `11-modes-and-stability.md`.

## Intuition

Every stretched or squeezed spring stores energy, like a drawn bow. The energy of the whole structure is the energy of all its springs added up. One matrix formula gives that total in one go.

## Math

### Three formulas, one number

**1. Add up the springs** (see `05-one-spring.md`)

```
E = sum over springs of ½ k × stretch²
```

**2. The quadratic form of K** (see `04-eigenvalues.md`)

```
E = ½ uᵀ K u
```

**Why they agree** → `K` is the sum of the spring blocks (see `07-stiffness-matrix.md`), and for one spring `uᵀ [[B, -B], [-B, B]] u = k × stretch²`. Sum over the springs and you get formula 1.

**3. Work done by the forces** (at equilibrium only)

```
E = ½ fᵀ u
```

**Why** → at equilibrium `K u = f`, so `½ uᵀ K u = ½ uᵀ f`. The `½` is the same as for one spring: the forces grow from zero while the structure deforms.

The tests check that all three give the same number (`tests/test_energy.py`).

### Energy per mode

Using the mode split from `11-modes-and-stability.md`, `u = Σ (ci / λi) vi`:

```
E = ½ Σ ci² / λi
```

**Soft modes store the most energy.** For the held chain pulled with 6 N at node 3, the three modes store `30.56`, `1.85` and `0.59`: the softest mode holds **93%** of the total.

### Comparing different forces

Chain `k = 1, 2, 3`, node 0 held:

| Force | Displacements | Energy |
|---|---|---|
| 6 N at node 3 | `0, 6, 9, 11` | 33.0 |
| 6 N at node 1 | `0, 6, 6, 6` | 18.0 |
| 2 N at each of nodes 1, 2, 3 | `0, 6, 8, 8.67` | 22.7 |
| 12 N at node 3 | `0, 12, 18, 22` | 132.0 |

**What the table teaches**

- **Where the load sits matters** → the same 6 N stores 33 at the far end but only 18 at node 1. At node 1 only the first spring stretches, the other two just ride along
- **Spreading the load** → 2 N on each node lands in between (22.7)
- **Double the force, four times the energy** → 12 N stores `4 × 33 = 132`. Displacements double and energy is quadratic in them

### Energy per spring

Where does the energy sit? For 6 N at node 3:

| Spring | `k` | Stretch | Energy |
|---|---|---|---|
| 0 to 1 | 1 | 6 | 18 |
| 1 to 2 | 2 | 3 | 9 |
| 2 to 3 | 3 | 2 | 6 |

All springs carry the same force, so the **softest spring stores the most**. In a real structure the springs storing the most energy are the ones working hardest, which is useful for spotting weak points.

### Zero energy means trouble

A rigid shift stretches nothing, so it stores **zero** energy (see `08-properties-of-k.md`). A motion that stores no energy meets no resistance. That is the energy view of an unstable structure (see `11-modes-and-stability.md`).

## Code

```python
from sss import chain, elastic_energy, fixed_dofs, solve_static, spring_energies

line = chain([1.0, 2.0, 3.0])
result = solve_static(line, [0, 0, 0, 6.0], fixed_dofs(line, [0]))

result.energy  # 33.0
elastic_energy(line.stiffness_matrix, result.displacements)  # 33.0, quadratic form
spring_energies(line, result.displacements)  # [18, 9, 6]
```

## Result

- **Total energy** → `½ uᵀ K u` = sum of spring energies = `½ fᵀ u`
- **Per mode** → `½ Σ ci² / λi`, soft modes store the most
- **Where the load sits** → changes the energy, even for the same total force
- **Quadratic** → double the force, four times the energy
- **Zero energy motion** → no resistance → unstable
