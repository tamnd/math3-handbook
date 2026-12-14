# Math 3.0

Math 3.0 is a handbook of mathematics that starts with counting at school and goes as far as current research. Every theorem comes with a complete proof, and the formal statements are checked by the Lean proof assistant. One notation holds across all volumes, so a symbol means the same thing wherever you meet it.

This repository holds the content: the text of each volume, the translations, the registries of concepts and notation, the references, and the small program behind each figure. The tools that check and build the books live in tamnd/math3-agent.

## Who it is for

The handbook is written for self-learners. Each volume is complete enough to learn from by yourself: whatever a volume uses is either in it or in a volume it names as a prerequisite. You read it from start to end, with a reason before each new idea, worked examples you can redo, check-yourself questions with answers in the book, and exercises that climb from a few minutes of work to a hard problem.

Learning goes further when it is shared, and the books are written for that too. Each chapter ends with "Talk about it", a few prompts to discuss with a friend or a study group, one to explain the main idea in your own words, and a small project to show someone. The proofs you write in the exercises are meant to be read by another learner, and the solutions say what a careful reader looks for.

Start with the school shelf and you learn school mathematics as one connected story, ending ready for university. The first year volumes teach you to read and write proofs and show why each method of computation works. Past that, the handbook leads into graduate study and then to open questions, and every volume keeps a clear path back to the first year.

## Shelves and levels

The handbook is split into shelves by subject. A volume has a code: the letter of its shelf and a number, as `A1`.

| Letter | Shelf | Subject |
| --- | --- | --- |
| S | School | The mathematics of school as one sequence, from counting to precalculus |
| F | Foundations | Proof, logic, sets, categories, type theory |
| A | Algebra | Linear algebra, groups, rings, fields, modules, representations |
| N | Analysis | Calculus, real and complex analysis, measure, differential equations |
| G | Geometry and topology | Geometry, topology, manifolds, algebraic geometry |
| T | Number theory | Elementary, algebraic and analytic number theory |
| D | Discrete mathematics | Combinatorics, graphs, algorithms and complexity |
| P | Probability and statistics | Probability, stochastic processes, statistics, information |
| C | Computation and applications | Numerical analysis, optimization, data, mathematical physics |
| X | Frontiers | Research programs that join two or more shelves |

Each volume also has a level, which says who the reader is at the start.

| Level | Reader | Pages of a volume |
| --- | --- | --- |
| elementary | School years 1 to 5, with an adult at first | 120 to 250 |
| middle | School years 6 to 8 | 200 to 320 |
| high | School years 9 to 12 | 250 to 400 |
| undergraduate | University years 1 to 4 | 300 to 550 |
| graduate | Master's and the first years of a PhD | 350 to 550 |
| research | A PhD student or a researcher who enters a field | 300 to 500 |

The roadmap lists all 302 planned volumes with their prerequisites: see `roadmap.yaml` and `docs/roadmap.md`.

## The first volumes

The first volumes are the core of a first year of university mathematics. Linear algebra comes first, as the pilot.

| Code | Title | Prerequisites | Budget | State |
| --- | --- | --- | --- | --- |
| A1 | Linear Algebra | school mathematics | 500 pages | planned |
| A2 | Advanced Linear Algebra | A1, N1 | 450 pages | planned |
| F1 | Proofs | school mathematics | 350 pages | planned |
| N1 | Calculus | F1 | 550 pages | planned |
| N2 | Multivariable Calculus | N1, A1 | 500 pages | planned |
| D1 | Discrete Mathematics | F1 | 450 pages | planned |
| P1 | Probability | N1, D1 | 450 pages | planned |

A1 and F1 need only school mathematics, so you can start with either one.

## The four repositories

| Repository | What it holds |
| --- | --- |
| tamnd/math3-handbook | This repository: the content only |
| tamnd/math3-agent | All the tools: the builder `mhb`, the figure package, the LaTeX, EPUB and web templates, the CI scripts and the briefs for writers |
| tamnd/math3-lean | The formal source in Lean 4 and Mathlib, with one Lean declaration for each formal statement of the book |
| tamnd/math3 | The website at https://math3.tamnd.com, generated from the same source as the PDF and the EPUB |

All four repositories are public, and issues are open in each of them. If you find an error, or a sentence you had to read three times, please open an issue here; questions about the tools go to math3-agent and questions about the Lean code to math3-lean.

The file `EDITION` pins one release of math3-agent and one commit of math3-lean, so that each release of the books can be built again exactly. The handbook keeps a copy of the Lean export `book.json` in `lean/`, so you do not need Lean to check or build the books.

## Check and build

The builder `mhb` comes from tamnd/math3-agent. Install the release that `EDITION` names, with Python 3.14 and `uv`:

```sh
uv tool install git+https://github.com/tamnd/math3-agent@v0.1.0
```

Then, in the root of a checkout of this repository:

```sh
mhb check                  # all checks: structure, labels, concepts, style, budgets, Lean ties
mhb build A1               # the PDF and the EPUB of one volume
mhb build --all --draft    # a draft of every volume
```

The PDF needs Tectonic and the web pages need pandoc. `scripts/ci.sh` runs the same steps that the CI runs.

## Repository layout

| Path | What it holds |
| --- | --- |
| `content/` | `series.yaml` and one folder for each volume, as `content/A1-linear-algebra/` |
| `figs/<code>/` | One small program for each figure |
| `examples/<code>/` | Code that the text prints as listings, with tests |
| `concepts/` | The concept registry: one home for each concept |
| `notation/` | The notation registry: one meaning for each symbol |
| `refs/` | One file for each work cited |
| `style/` | The banned list of the writing standard |
| `i18n/` | The languages and the translations |
| `roadmap.yaml` | The catalogue of all volumes |
| `docs/` | The docs for writers and the plan |

## Write for Math 3.0

Read `CONTRIBUTING.md` first. It has the writing rules in short, the steps of a pull request and the checks, and it points to the full rules in `docs/`.

## Licenses

The text of the handbook is licensed under the Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International license (CC BY-NC-SA 4.0): see `LICENSE`. The figure programs in `figs/` and the code examples in `examples/` are licensed under the MIT license: see `LICENSE-CODE`.

Copyright 2026 Duc-Tam Nguyen.
