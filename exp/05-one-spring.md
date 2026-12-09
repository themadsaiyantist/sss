# 05. One spring

Builds on: nothing. This is the physics starting point.

## Intuition

Pull a spring and it pulls back. Pull twice as hard and it stretches twice as far. That is the whole idea.

- **Stiff spring** → hard to stretch, like a car's suspension
- **Soft spring** → easy to stretch, like a slinky

## Picture

```
rest:       |~~~~~~~~|
pulled:     |~~~~~~~~~~~~|-->  F
                     |---|
                       x  (stretch)
```

## Math

### Hooke's law

```
F = k x
```

- **`F`** → the force pulling the spring, in newtons (N)
- **`x`** → how far it stretches, in metres (m)
- **`k`** → the **stiffness**, in newtons per metre (N/m), how many newtons for each metre of stretch

**Example** → `k = 200 N/m`, pulled with `F = 10 N` → `x = 10 / 200 = 0.05 m` (5 cm).

### Squeezing

Push instead of pull and `x` becomes negative. The same law holds: the spring pushes back.

### Linear means straight line

```
F
|        /
|      /    slope = k
|    /
|  /
|/__________ x
```

The force grows in a straight line with the stretch. That is what **linear** means, and it is why linear algebra fits so well.

- **Real springs, steel bars, concrete columns** → all behave like this for small stretches
- **The whole project assumes it** → every spring follows `F = k x` (more on this in `06-spring-systems.md`)

### Energy stored

Stretching a spring takes work, and the spring keeps it as **elastic energy**.

- **The force is not constant** → it grows from `0` to `k x` as you stretch
- **Work = force × distance** → with a growing force, use the average force `½ k x`
- **So the stored energy is**

```
E = ½ k x²
```

On the picture above, it is the area of the triangle under the line.

**Two things to notice**

1. **Never negative** → `x²` is never negative, so stretched or squeezed, the energy is `≥ 0`
2. **Double the stretch, four times the energy** → `x` goes to `2x`, `x²` goes to `4x²`

**Example** → `k = 4`, stretch `0.5` → `E = ½ × 4 × 0.25 = 0.5`.

### Both ends can move

When neither end is fixed, only the **difference** counts. If the left end moves by `x1` and the right end by `x2`:

```
stretch = x2 - x1
```

Both ends moving the same amount stretches nothing. This small fact makes free structures float away (see `09-supports-and-rank.md`).

## Code

```python
from sss import chain, elastic_energy

spring = chain(4.0, n_springs=1)  # one spring, k = 4, two nodes
elastic_energy(spring.stiffness_matrix, [0.0, 0.5])  # 0.5
```

## Result

- **Hooke's law** → `F = k x`, stiffness `k` in N/m
- **Linear** → force grows in a straight line with the stretch
- **Stored energy** → `½ k x²`, never negative, four times for double the stretch
- **Two moving ends** → stretch is the difference of their motions
