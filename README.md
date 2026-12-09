# sss

A project on the **stability of spring systems**, with the focus on **linear algebra**.

## Idea

- **Spring system** → masses connected by springs
- **Model** → the system becomes a stiffness matrix `K`
- **Stability** → read from the matrix: eigenvalues, positive definiteness

## Plan (zero to hero)

1. **Part 1** → springs and spring systems, as simple as possible
2. **Part 2** → a 2D object under forces, adding and removing nodes
3. **Part 3** → 3D objects
4. **Part 4** → the Shanghai Tower against wind and earthquakes

## Deliverables

- **PDF** report
- **PowerPoint** presentation
- **Code** that produces every number and figure

## Minimum requirements

- **Displacements** → predict how connected springs move under forces
- **Equilibrium** → build `K` and `f`, solve `K u = f`
- **Inspect `K`** → symmetry, rank, effect of a fixed end node
- **Modes** → eigenvalues and eigenvectors of `K`
- **Energy** → `E = ½ uᵀ K u`, compare different forces

Full notes in `docs/task-brief.md`.

## Status

- **Phase 4** → the shared math core is done and tested, Part 1 content next
- See `STATE.md` for the full plan and progress

## Quick start

```
uv sync --all-groups
uv run pytest
```

## Files

- `CLAUDE.md` → rules for Claude
- `STATE.md` → plan and progress
- `LEARNED.md` → big mistakes and their fixes
- `PERM.md` → what Claude needs from outside to do better
- `Q0.md` → open questions
- `docs/index.md` → map of all docs, start here for setup, structure and versions
- `exp/index.md` → the math and code explained from zero
- `docs/task-brief.md` → minimum requirements with math notes
