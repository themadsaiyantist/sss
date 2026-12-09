# STATE

Where the project stands and what comes next.

- **Old items are never removed** → they get marked done or dropped
- **Owners** → **User** (you), **Claude** (me), **Both** (we do it together)
- **Marks** → `[ ]` todo, `[x]` done, `[~]` dropped (reason written next to it)

## Now

- **Phase** → 4, Part 1 (content and figures done)
- **User next** → review Part 1 (step 25): `report/00-introduction.md`, `report/01-springs.md`, `slides/01-springs.md`, and the images in `figures/`
- **Claude next** → after the review, Part 2: the 2D truss bridge (step 27)
- **Both next** → nothing blocking

## Steps in order

### Phase 0: Setup

1. [x] **User** → init git in the folder
2. [x] **Claude** → create core files: `CLAUDE.md`, `STATE.md`, `LEARNED.md`, `Q0.md`, `README.md`
3. [x] **Claude** → create private GitHub repo and push
4. [x] **User** → state the topic: spring system stability, linear algebra focus
   - [x] **User** → give the minimal brief → saved in English as `docs/task-brief.md`
   - **Note** → the brief is minimum requirements only, its order does not matter

### Phase 1: Scope

5. [x] **Claude** → ask the first round of questions in `Q0.md` (when the user says go)
6. [x] **User** → answer the questions (Round 1)
7. [x] **Both** → lock the scope
   - **Priority** → math, optimization and efficiency first, 3D rendering after that
   - **Language** → PDF and slides in English
   - **Size** → no rules, Claude picks page and slide count
   - [x] **User** → share the project idea, it sets the order of all later steps
   - [x] **Both** → map every minimum requirement from `docs/task-brief.md` into the idea (see Phase 4, checked again in step 46)
   - what kind of spring systems (1D chain, 2D truss, mass spring network)
     - **Answer** → 1D chain first, then a 2D object, then 3D objects, then the Shanghai Tower
   - what "stable" means here (positive definite stiffness matrix, eigenvalues, small vibrations)
     - **Answer** → all three, introduced step by step from Part 1 to Part 4
   - what the final output is (code, report, notebook, visual demo)
     - **Answer** → a PDF report, a PowerPoint presentation and the code
8. [~] **Both** → pick the stack (language, libraries) → moved to step 15

### Phase 2: Build (draft, will change after Phase 1)

- **Note** → the real order comes from the user's project idea, the steps below are placeholders
- **Note** → replaced by Phases 3 to 8 below, built from the user's idea

9. [~] **Claude** → set up the folder structure for the chosen stack → moved to step 16
10. [~] **Claude** → build the stiffness matrix `K` for a simple spring chain → moved to step 19
11. [~] **Claude** → check stability → eigenvalues of `K`, positive definiteness → moved to steps 20 and 21
12. [~] **Both** → extend to bigger or 2D systems → replaced by Phases 5 and 6
13. [~] **Claude** → tests for the math → now part of every build step, plus step 45
14. [~] **User** → review results → now a review at the end of every part

### Phase 3: Foundations

15. [x] **Both** → confirm the stack
    - **Decision** → user asked for the most modern tools, free or very cheap → final stack below replaces the proposal
      - **Python** → latest stable version all libraries support (3.14, fallback 3.13), managed with `uv`
        - **Update** → user picked Python 3.12 (3.12.8 is already installed through `uv`), pinned as `3.12` so security patches still apply
      - **Math** → NumPy and SciPy, sparse matrices (`scipy.sparse`), sparse solvers and `eigsh` for eigenvalues
      - **Speed** → vectorized assembly of `K` (no Python loops over springs), benchmarks for big systems
      - **Code quality** → `ruff` (lint and format), `pytest` (tests)
        - **Update** → user asked for `uv` everywhere and the fastest tools everywhere → `uv run`, `uv add`, `uvx` only, never plain `pip` or `python`, tests run in parallel with `pytest-xdist`
      - **2D figures** → matplotlib
      - **3D rendering** → PyVista (later, after the math is settled)
      - **PDF** → Typst
      - **Slides** → python-pptx, a real `.pptx` file built from the same figures
      - **Cost** → everything free and open source
    - **Update** → user asked to write the PDF and slides as Markdown first, convert only after the content is locked
      - **Content** → Markdown files in `report/` and `slides/`
      - **Conversion** → tool chosen in Phase 8 (likely Pandoc to Typst for the PDF, Pandoc or python-pptx for the slides)
    - **Proposal** (Claude, first draft)
      - **Code** → Python, managed with `uv`
      - **Math** → NumPy, SciPy (sparse matrices, fast solvers, eigenvalues)
      - **Figures** → matplotlib for 2D and 3D plots, animations as GIF or MP4
      - **Tests** → pytest
      - **PDF** → Typst (simple source, strong math), LaTeX if the course asks for it
      - **Slides** → python-pptx, built from the same figures as the PDF
16. [x] **Claude** → set up the folder structure, environment and dependencies
    - **Done** → `uv` package project, Python 3.12.8, all libraries installed, smoke tests pass, `ruff` clean
    - **Docs** → `docs/index.md`, `docs/getting-started.md`, `docs/project-structure.md`, `docs/versions.md`
    - **Planned tree**
      - `docs/` → project notes, like the brief
      - `report/` → PDF content as Markdown, one file per part
      - `slides/` → slide content as Markdown, one file per part
      - `figures/` → figures made by the code, used by the report and slides
      - `src/sss/` → the Python package (shared core and one module per part)
      - `scripts/` → scripts that make the figures
      - `tests/` → tests for the math
17. [x] **Claude** → shared core used by every part
    - **Done** → `src/sss/core/` (system, assembly, supports, solver, spectrum, energy, settings) and `src/sss/models/chain.py`
    - **Tests** → 57 pass in about 0.1 s, dense and sparse paths checked against each other and against exact formulas
    - **Speed** → 180,000 DOFs: build `K` 0.17 s, solve 1.5 s, 6 modes 5.2 s (`scripts/benchmark_core.py`)
    - **Explained** → `exp/`, 13 files from zero, every example runs
    - **Next upgrade** → CHOLMOD for faster sparse solves, waiting on `PERM.md`
    - **Upgrade done** → CHOLMOD is the default sparse backend (`core/factor.py`), SuperLU the fallback, 84 tests on 3 backends, solves about 2× faster (`exp/10-solving.md`)
    - assemble `K` from springs (1D, 2D, 3D with the same code)
    - fix nodes, solve `K u = f`
    - eigenvalues and eigenvectors, rank, symmetry check
    - elastic energy `E = ½ uᵀ K u`
    - tests for each piece

### Phase 4: Part 1, springs and spring systems (zero level)

Goal → anyone can follow, no prior knowledge needed. Covers every minimum requirement.

18. [x] **Claude** → one spring: Hooke's law `F = k x`, stored energy `½ k x²`, everyday examples
19. [x] **Claude** → a 1D chain of springs → build `K` and `f`, solve `K u = f`, predict displacements
20. [x] **Claude** → inspect `K` → symmetry, rank, free chain vs fixed end node
21. [x] **Claude** → eigenvalues and eigenvectors → soft and stiff modes, what a zero eigenvalue means
22. [x] **Claude** → elastic energy with the quadratic form → compare different forces
23. [x] **Claude** → what "stable" means in matrix language → positive definite `K`
24. [x] **Claude** → figures, report section and slides for Part 1
    - **Update** → written as Markdown in `report/` and `slides/`, no conversion yet
    - [x] **Report** → `report/00-introduction.md` (added: the zero start, roadmap, where each requirement is answered) and `report/01-springs.md`
    - [x] **Slides** → `slides/01-springs.md`, 17 slides with speaker notes
    - [x] **Figures** → 9 PNG figures and 1 GIF animation in `figures/`, made by `scripts/make_part1_figures.py`, each one opened and checked by eye
    - **Units** → `k` in kN/m and forces in N, so motions come out in mm
    - **Extra finding** → fixing the right end (next to the stiff spring) makes the chain stiffer than fixing the left end, both ends almost 7 times stiffer
25. [ ] **User** → review Part 1

### Phase 5: Part 2, a 2D object

Goal → same ideas, now in a plane. Each node moves in `x` and `y`.

26. [x] **Both** → pick the 2D object (for example a simple truss, a small bridge or a square grid)
    - **Decision** → a small truss bridge (see `docs/decisions.md`)
27. [ ] **Claude** → 2D `K` → 2 values per node, springs point in any direction
28. [ ] **Claude** → scenarios
    - force on a single node
    - force on a group of nodes
    - remove a node
    - add a node
29. [ ] **Claude** → for each scenario → displacements, rank, eigenvalues, energy → stable or not
    - **Key idea** → removing a part can create a zero eigenvalue → the object can move freely → unstable
30. [ ] **Claude** → figures, report section and slides for Part 2
    - **Update** → written as Markdown in `report/` and `slides/`, no conversion yet
31. [ ] **User** → review Part 2

### Phase 6: Part 3, 3D objects

Goal → the jump to space. Each node moves in `x`, `y` and `z`.

32. [ ] **Claude** → intro to 3D → what changes, why matrices get big, why sparse solvers matter
33. [ ] **Claude** → a simple 3D object (for example a cube frame or a small lattice tower) with the same scenarios as Part 2
34. [ ] **Claude** → figures, report section and slides for Part 3
    - **Update** → written as Markdown in `report/` and `slides/`, no conversion yet
35. [ ] **User** → review Part 3

### Phase 7: Part 4, the Shanghai Tower

Goal → a real building, designed against wind and earthquakes, explained with everything from Parts 1 to 3.

36. [ ] **Claude** → research the tower → shape (twist and taper), structure, wind and earthquake design, with cited sources
37. [ ] **Both** → decide how to model it as a simplified spring system
38. [ ] **Claude** → wind as a static load → compare a twisted tower model with a straight one
39. [ ] **Claude** → add masses → natural frequencies from `K v = ω² M v` → why these matter for wind and earthquakes
40. [ ] **Claude** → the damper idea (tuned mass damper) with a simple model
41. [ ] **Claude** → figures, report section and slides for Part 4
    - **Update** → written as Markdown in `report/` and `slides/`, no conversion yet
42. [ ] **User** → review Part 4

### Phase 8: Final deliverables

43. [ ] **Claude** → finish and export the PDF report
    - **Update** → first the user locks the Markdown content, then Claude converts `report/` to PDF
44. [ ] **Claude** → finish and export the PowerPoint presentation
    - **Update** → converted from `slides/` only after the content is locked
45. [ ] **Claude** → clean the code, full test run, README with how to run everything
46. [ ] **Both** → checklist → every minimum requirement from `docs/task-brief.md` is covered
47. [ ] **User** → final review

### Phase 9: Interactive explorer

Goal → the user can play with the spring systems live. Starts only after the math (Phases 3 to 7) is done.

48. [ ] **Both** → pick the tool
    - **Candidate 1** → marimo, a reactive Python notebook that reuses `src/sss/` directly and exports to a web page
    - **Candidate 2** → a custom web UI, built with help from Codex if needed
49. [ ] **Claude** → sliders and clicks → change forces, stiffness, fixed nodes, add or remove nodes → see displacements, modes and energy update live
    - **Single node** → add, remove, move (drag) and tweak (stiffness of its springs, force, support)
    - **Group of nodes** → a selector (box or lasso) → apply a force, move, delete or change stiffness for the whole group
50. [ ] **Claude** → one view per part: 1D chain, 2D bridge, 3D object, Shanghai Tower
51. [ ] **Both** → decide how it shows up in the presentation (live demo, video or link)
52. [ ] **User** → review the explorer

### Phase 10: Edge cases

Goal → cover interesting edge cases, in 2D and 3D.

- **When** → after the math, the explanations and everything else are done. It is the last thing before the conclusion of the report and slides (the conclusion itself is written in Phase 8)
- **Trigger** → the user says when and on what, Claude does not start it alone

53. [ ] **User** → say when, and which edge cases
54. [ ] **Claude** → model, solve and explain each edge case in 2D and in 3D
55. [ ] **Claude** → figures, report section and slides, written as Markdown
56. [ ] **User** → review the edge cases

## Waiting for Q0

Questions Claude will ask in `Q0.md` once the user says go.

- **Status** → asked and answered, see `docs/decisions.md`

- **Stack** → is the proposal in step 15 ok?
- **Language of the deliverables** → are the PDF and slides in English too?
- **Size** → target pages for the PDF, number of slides, length of the talk
- **Deadline** → when is it due, any checkpoints?
- **Course rules** → any required template, format or tool?
- **2D object** → any preference for step 26?
- **Animations** → allowed in the presentation?

## Log (append only)

Grouped by date, newest date at the bottom.

### 2026-12-09

- git init, core files created, private repo `themadsaiyantist/sss` created, topic set to spring system stability (linear algebra focus)
- minimal brief received, saved in English as `docs/task-brief.md` (unordered minimum requirements), rule added: everything Claude writes is in English
- project idea received → plan written as Phases 3 to 8: basics, 2D object, 3D objects, Shanghai Tower, final deliverables (PDF, PowerPoint, code), teaching style set to "zero to hero"
- Q0 Round 1 answered → English deliverables, no course rules, math efficiency first, rendering later, stack decided (modern and free), Round 2 written with defaults
- PDF and slides are written as Markdown first (`report/`, `slides/`), converted only after the user locks the content
- visuals in the Markdown are written as placeholders `<type: id | description>`, rules in `CLAUDE.md`
- Python set to 3.12, rule added: `uv` everywhere, fastest tool for every job
- dates removed from single items, log and LEARNED now grouped by date
- `uv` project set up (step 16) → Python 3.12.8, NumPy, SciPy, matplotlib, PyVista, Pandoc, Typst, python-pptx, ruff, pytest
- docs written: entry map, getting started, project structure, versions
- `Q0.md` Round 2 answered → 2D object is a truss bridge, animations yes, plus an interactive explorer after the math (Phase 9)
- rule added: Codex may help with UI and image generation when needed
- rule added: Q files hold open questions only, answers move to `docs/decisions.md` (Rounds 1 and 2 moved there)
- step 17 done → shared core in `src/sss/core/`, 57 tests, benchmark up to 180,000 DOFs
- `exp/` written → 13 files that explain the math and code from zero, no repeats inside `exp/`, every example runs
- `PERM.md` created → first entry: CHOLMOD (needs `sudo apt install build-essential libsuitesparse-dev`)
- simulator wishes recorded in step 49 → add, remove, move, tweak a node, and a group selector
- rule added: LaTeX for pretty math, Codex for images
- CHOLMOD installed (user ran `apt`) → `scikit-sparse` 0.5.1, new `core/factor.py` with three backends, 84 tests, solves about 2× faster than SuperLU
- Phase 10 added → edge cases in 2D and 3D, last before the conclusion, started only when the user says so
- rule added: every `PERM.md` need is also asked for in the **Next** section of the chat reply
- rule changed: Claude commits and pushes every meaningful change without asking
- `exp/` math converted to LaTeX, checked through GitHub's own renderer, all 14 files pass
- first `LEARNED.md` entry: GitHub silently mangles some LaTeX, fixed with `\cr` row breaks and a render check script
- new scripts: `check_exp_examples.py`, `check_math_render.py`
- Part 1 content written → introduction, Part 1 report and slides, all math checked on GitHub, figures next
- found: Pandoc does not read `\cr`, so the build will swap it for `\\` (logged in `LEARNED.md`)
- Part 1 figures done → `src/sss/viz/` (style and drawing helpers), 9 figures and 1 animation, palette validated for colour blindness
- fixed: GitHub refused `\operatorname` in `exp/` → swapped for `\text{...}`, math check now enforces a macro allowlist (logged in `LEARNED.md`)
