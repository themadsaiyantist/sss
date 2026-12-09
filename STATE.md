# STATE

Where the project stands and what comes next.

- **Old items are never removed** → they get marked done or dropped
- **Owners** → **User** (you), **Claude** (me), **Both** (we do it together)
- **Marks** → `[ ]` todo, `[x]` done, `[~]` dropped (reason written next to it)

## Now

- **Phase** → 0, setup
- **User next** → tell Claude when to send the first round of questions (`Q0.md`)
- **Claude next** → wait for the go, then ask about scope, stack and deliverable
- **Both next** → agree on scope and stack

## Steps in order

### Phase 0: Setup

1. [x] **User** → init git in the folder (2026-12-09)
2. [x] **Claude** → create core files: `CLAUDE.md`, `STATE.md`, `LEARNED.md`, `Q0.md`, `README.md` (2026-12-09)
3. [x] **Claude** → create private GitHub repo and push (2026-12-09)
4. [x] **User** → state the topic: spring system stability, linear algebra focus (2026-12-09)

### Phase 1: Scope

5. [ ] **Claude** → ask the first round of questions in `Q0.md` (when the user says go)
6. [ ] **User** → answer the questions
7. [ ] **Both** → lock the scope
   - what kind of spring systems (1D chain, 2D truss, mass spring network)
   - what "stable" means here (positive definite stiffness matrix, eigenvalues, small vibrations)
   - what the final output is (code, report, notebook, visual demo)
8. [ ] **Both** → pick the stack (language, libraries)

### Phase 2: Build (draft, will change after Phase 1)

9. [ ] **Claude** → set up the folder structure for the chosen stack
10. [ ] **Claude** → build the stiffness matrix `K` for a simple spring chain
11. [ ] **Claude** → check stability → eigenvalues of `K`, positive definiteness
12. [ ] **Both** → extend to bigger or 2D systems
13. [ ] **Claude** → tests for the math
14. [ ] **User** → review results

## Log (append only)

- **2026-12-09** → git init, core files created, private repo `themadsaiyantist/sss` created, topic set to spring system stability (linear algebra focus)
