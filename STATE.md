# STATE

Where the project stands and what comes next.

- **Old items are never removed** → they get marked done or dropped
- **Owners** → **User** (you), **Claude** (me), **Both** (we do it together)
- **Marks** → `[ ]` todo, `[x]` done, `[~]` dropped (reason written next to it)

## Now

- **Phase** → 3, foundations (project set up with `uv`)
- **User next** → optional: answer Round 2 in `Q0.md` (defaults apply otherwise)
- **Claude next** → step 17, the shared core (build `K`, solve, eigenvalues, energy)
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
17. [ ] **Claude** → shared core used by every part
    - assemble `K` from springs (1D, 2D, 3D with the same code)
    - fix nodes, solve `K u = f`
    - eigenvalues and eigenvectors, rank, symmetry check
    - elastic energy `E = ½ uᵀ K u`
    - tests for each piece

### Phase 4: Part 1, springs and spring systems (zero level)

Goal → anyone can follow, no prior knowledge needed. Covers every minimum requirement.

18. [ ] **Claude** → one spring: Hooke's law `F = k x`, stored energy `½ k x²`, everyday examples
19. [ ] **Claude** → a 1D chain of springs → build `K` and `f`, solve `K u = f`, predict displacements
20. [ ] **Claude** → inspect `K` → symmetry, rank, free chain vs fixed end node
21. [ ] **Claude** → eigenvalues and eigenvectors → soft and stiff modes, what a zero eigenvalue means
22. [ ] **Claude** → elastic energy with the quadratic form → compare different forces
23. [ ] **Claude** → what "stable" means in matrix language → positive definite `K`
24. [ ] **Claude** → figures, report section and slides for Part 1
    - **Update** → written as Markdown in `report/` and `slides/`, no conversion yet
25. [ ] **User** → review Part 1

### Phase 5: Part 2, a 2D object

Goal → same ideas, now in a plane. Each node moves in `x` and `y`.

26. [ ] **Both** → pick the 2D object (for example a simple truss, a small bridge or a square grid)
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

## Waiting for Q0

Questions Claude will ask in `Q0.md` once the user says go.

- **Status** → asked, see `Q0.md` Round 1 (answered) and Round 2 (defaults)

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
