# CLAUDE.md

Rules for Claude in this project. Read this first, every session.

## Project

- **Name** → sss
- **Topic** → stability of spring systems
- **Focus** → linear algebra (matrices, eigenvalues, definiteness), physics comes second
- **Repo** → private GitHub repo `themadsaiyantist/sss`
- **Stack** → not decided yet (see STATE.md)

## Core files

These files are crucial. Keep them up to date at all times.

| File | What it holds | When to update |
|---|---|---|
| `CLAUDE.md` | Rules for Claude, folder tree | A rule, file or folder changes |
| `STATE.md` | Plan, progress, who does what | A step is done, added or changed |
| `LEARNED.md` | Heavy fails and how they were fixed | Right after a heavy fail is fixed |
| `Q0.md` | Questions from Claude to the user | Only when the user says to ask |
| `README.md` | Short intro for humans | The project shape changes |

## Update rules

- **Never delete** old entries in `STATE.md`, `LEARNED.md` or `Q0.md` → mark them done or dropped instead
- **Same change, same update** → when code or structure changes, update the core files in the same go
- **Dates** → always absolute, format `YYYY-MM-DD`
- **New core file** → add it to the table above and to the tree below
- **Commits** → only when the user asks

## Writing style (hard rule)

Applies to every file, comment, commit message and chat reply.

- **Human readable** → plain words, short sentences
- **Bullets** over paragraphs → one idea per bullet
- **Numbered lists** → for anything done in order
- **Arrows** → for flow, cause and effect, steps: `A → B → C`
- **Bold** the key word so a bullet can be skimmed
- **Tables** → only to compare things side by side
- **Never** use em dashes or en dashes → use a comma, colon, period or arrow
- **Never** put a semicolon inside a prose sentence → use a comma or split the sentence
- **No filler** → get to the point

## Folder structure and naming (hard rule)

Keep the structure clean at all costs.

- **Root core files** → `UPPERCASE.md` (`CLAUDE.md`, `STATE.md`, `LEARNED.md`, `Q0.md`, `README.md`)
- **Every other file and folder** → lowercase `kebab-case`, for example `stiffness-matrix.py` or `docs/setup-guide.md`
  - **Exception** → if the chosen language forces a style (Python modules use `snake_case`), follow the language and write it down here
- **One purpose per folder** → no loose files at the root besides the core files and config
- **Temp files** → never in the repo, use the scratchpad or `.gitignore`
- **Any new folder or rename** → update the tree below in the same go

## Current tree

```
sss/
├── .gitignore
├── CLAUDE.md
├── LEARNED.md
├── Q0.md
├── README.md
└── STATE.md
```
