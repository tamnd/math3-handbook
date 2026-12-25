# Math 3.0: the plan

Math 3.0 is a handbook of all of mathematics, from the first proof to the research of today, written so that a learner can go the whole way with it, by themselves and together with others who learn. It has four repositories:

- **tamnd/math3-handbook**: the content only: the text, the translations, the concept and notation registries, the references and the small program of each figure.
- **tamnd/math3-agent**: all the tooling: the toolchain `mhb` in Go 1.27.x, the figure libraries in Go and Python, the LaTeX, EPUB and web templates, the CI scripts, and the briefs and scripts for the writing agents.
- **tamnd/math3-lean**: the formal source in Lean 4 and Mathlib. Each definition and theorem of the book that can be stated in Lean has a Lean declaration, and the book links to it. The book builds only when its links to Lean are right.
- **tamnd/math3**: the website at https://math3.tamnd.com, the web version of the books. `mhb` generates its pages from the same source as the PDF and the EPUB.

Math 3.0 starts from first principles.

The pilot is linear algebra (two volumes), then the other volumes of a first year of university mathematics.

## The files of this plan

| File | What it decides |
| --- | --- |
| [00_README.md](00_README.md) | This file: the decisions that all other files follow |
| [02_vision.md](02_vision.md) | The reader, the promise, the principles and the quality bar |
| [roadmap/](roadmap/README.md) | The map of all of mathematics: the six levels, the shelves, every volume with its prerequisites, the coverage of all branches, the reading paths and the phases |
| [04_pilot_linear_algebra.md](04_pilot_linear_algebra.md) | The pilot volumes A1 Linear Algebra and A2 Advanced Linear Algebra, chapter by chapter |
| [05_year_one.md](05_year_one.md) | The other first year volumes: F1, N1, N2, D1, P1, chapter by chapter |
| [../writing.md](../writing.md) | The writing standard: the chapter, the statement, the proof, the exercise, the voice |
| [../content-format.md](../content-format.md) | The source format: folders, front matter, the Markdown forms, the links to Lean |
| [../lean.md](../lean.md) | How a statement of the book ties to math3-lean; the full design of the Lean side is in tamnd/math3-lean |
| [10_figures.md](10_figures.md) | The figure system in Go and Python: scenes, plots, 3D, the backends |
| [../../refs/README.md](../../refs/README.md) | Sources and the bibliography |
| [12_workflow.md](12_workflow.md) | GitHub, milestones, pull requests, releases, the website deploy, servers and agents |
| [../quality.md](../quality.md) | The checks, the review, the definition of done, the measures |
| [14_risks.md](14_risks.md) | Risks, open questions and the decisions still to make |
| [15_first_milestones.md](15_first_milestones.md) | The first milestones with their issues, ready to create |
| [../languages.md](../languages.md) | Translations: English as the source, then `vi`, `zh-CN`, `ja` and others; tags and practices |
| [17_execution.md](17_execution.md) | How the plan is carried out: the Python toolchain, the deploy to Cloudflare Pages, CI, and other changes that win over the older files |

## The decisions

Each other file follows these. A change to one of them is a change to this file first.

**D1. Four repositories.** `tamnd/math3-handbook` holds the content and nothing else. `tamnd/math3-agent` holds all the tooling. `tamnd/math3-lean` holds the Lean source. `tamnd/math3` holds the website (D17). The handbook, the tooling and the Lean source are private until the release v1.0.0 of the first shelf. The handbook pins one commit of math3-lean and one release of math3-agent in its file `EDITION`, so that each release of the books can be built again exactly.

**D2. The reader.** The reader can start at counting. The school shelf S takes a child (with a parent at first), or an adult who wants to start again, from the first numbers to precalculus. The university volumes start at the end of school: F1 teaches how to read and write a proof, A1 and F1 need only school mathematics, and N1 builds on F1. Each volume names its prerequisites as volumes and chapters, and assumes nothing else. A reader who knows a subject can enter at any volume; the placement guide of the S shelf and the reading paths say where. Every volume is complete enough to learn from by yourself, and it invites the learner to study with others and to share what they learn (roadmap/levels.md, [writing.md](../writing.md) section 12).

**D3. Shelves, levels and volume codes.** The book is split into shelves by subject. A volume has a code: the letter of its shelf and a number, as `A1`. The level of a volume is a separate attribute, one of six: `elementary` (school years 1 to 5), `middle` (years 6 to 8), `high` (years 9 to 12), `undergraduate` (with a field `year` from 1 to 4), `graduate` and `research`. roadmap/levels.md defines each level: the reader, the voice, the size, the design and the Lean target.

| Shelf | Letter | Subject |
| --- | --- | --- |
| School | S | The mathematics of school as one sequence, from counting to precalculus |
| Foundations | F | Proof, logic, sets, categories, type theory, the foundations of mathematics |
| Algebra | A | Linear algebra, groups, rings, fields, modules, representations, homological algebra |
| Analysis | N | Calculus, real and complex analysis, measure, functional and harmonic analysis, differential equations |
| Geometry and topology | G | Euclidean and projective geometry, topology, manifolds, differential and algebraic topology, algebraic geometry |
| Number theory | T | Elementary, algebraic and analytic number theory, arithmetic geometry |
| Discrete mathematics | D | Combinatorics, graphs, discrete structures, additive and extremal combinatorics |
| Probability and statistics | P | Probability, stochastic processes, statistics, information |
| Computation and applications | C | Numerical analysis, optimization, scientific computing, the mathematics of data and learning, mathematical physics |
| Frontiers | X | Volumes that join shelves at the research level: the Langlands program, mirror symmetry, condensed mathematics and others |

The pilot and the first year: **A1 Linear Algebra**, **A2 Advanced Linear Algebra**, **F1 Proofs**, **N1 Calculus**, **N2 Multivariable Calculus**, **D1 Discrete Mathematics**, **P1 Probability**. The roadmap gives the codes of all other volumes. A code never changes once a volume is released; a volume that is split gets new codes and the old code becomes a redirect in the roadmap.

**D4. Titles and files.** A volume title is the plain name of its subject, as short as the subject allows ("Linear Algebra", "Measure", "Schemes"). The folder of a volume is `content/<code>-<slug>/`, as `content/A1-linear-algebra/`. The files of a release are `<code>-<slug>-<version>.pdf` and `.epub`, as `A1-linear-algebra-0.4.0.pdf`. The series title is "Math 3.0" on each cover, with the author Duc-Tam Nguyen.

**D5. One concept, one home.** Each concept has one home: the section that defines it. The file `concepts/<shelf>.yaml` lists the concepts of the book with their home, their prerequisite concepts, their Lean name and their Mathlib name. A later volume recalls a concept with a reference to its home and does not define it again. The concept graph drives the checks of prerequisites, the reading paths, the glossary and the index. The concepts are data, not a document, so a program can check them. School and university meet once: many concepts (function, induction, the binomial theorem, the limit) are met first in a school volume of shelf S and defined in full in a university volume. The university volume is the home, because a reader may come to it without shelf S; the school volume is recorded in the registry as the place of first meeting (`first_met`), teaches the idea at school depth, and points forward to the home. A volume may also have optional Link sections, marked `{link=<code>}`, that use a concept of a volume outside its prerequisites (for example a matrix from A1 in D1): nothing else in the volume depends on them, they have no Lean import, and their exercises are optional (roadmap/graph.md).

**D6. Lean for every formal statement.** Each definition, theorem, proposition, lemma and corollary in the book has a Lean declaration in math3-lean, or a written reason why not (for example "the statement needs measure theory on manifolds, which Mathlib does not have yet"). The school levels and the undergraduate level aim at full coverage with proofs (at the elementary and middle levels the Lean layer is hidden from the reader). The graduate and research levels state in Lean what Mathlib allows, with proofs where they are in reach. A statement without a proof is a `def ... : Prop`, never an `axiom` or a `sorry`. The main branch of math3-lean has no `sorry` and uses no axioms beyond `propext`, `Classical.choice` and `Quot.sound`, with one exception: the library `Exercises` holds the Lean exercises for the reader, with `sorry` in place of the proof; nothing depends on it, and its solutions are in the library `Solutions`, which has no `sorry` ([lean.md](../lean.md)).

**D7. The book's own definitions, tied to Mathlib.** Where Mathlib's definition is too general for a beginner, the book gives its own definition in Lean (for example the matrix of a linear map between spaces $\mathbb{R}^n$), proves it equal to Mathlib's, and from then on uses Mathlib's theorems. The reader of the book sees the simple definition; the formal source stays in the main line of Mathlib.

**D8. The structure of math3-lean.** One Lake package, `Math3`, on one pinned Mathlib. Each volume is one `lean_lib` with the code of the volume as its name (`A1`), its modules under `Math3/A1/`, and the namespace `Math3.A1`. `lake build A1` builds one volume and its prerequisites, and nothing else. A volume imports only Mathlib, `Math3.Core` and the volumes that the roadmap names as its prerequisites; a check enforces this. Lean runs only on server3 and server4, never on the Mac.

**D9. The link between the book and Lean.** In Lean, the attribute `@[book "thm:rank-nullity"]` ties a declaration to a label of the book. The program `lake exe bookexport` writes `book.json`: for each tied declaration, its name, its statement as Lean prints it, its file and line, its axioms and whether its proof is complete. `mhb check` reads this file and reports each formal statement of the book without a Lean declaration, each tie to a label that does not exist, and each declaration whose proof is not complete. The PDF prints a small mark and the Lean name after each formal statement; the EPUB and the web edition can open the Lean statement in place.

**D10. The toolchain is Go, in its own repository.** (Changed by 17_execution.md, E1: the toolchain is Python.) The toolchain `mhb` is one Go 1.27.x module in `tamnd/math3-agent`, with no pandoc. It runs against a checkout of the handbook (`mhb check --root ~/math3/math3-handbook`). It parses the source, numbers it, checks it, writes LaTeX for the PDF, writes XHTML with MathML for the EPUB and the web, runs the figures, and makes the releases. External engines are allowed only where Go has no equal: Tectonic for the PDF, Lean for the formal source, and Python for the figures that need it (D11). The toolchain itself is one static binary; Python is never needed to check or build the text when the figure cache is current.

**D11. Figures are programs, in Go or Python.** Each figure is a small program in `figs/<code>/` of the handbook: a Go function that builds a scene with the library `figlib`, or a Python script that uses the package `math3fig`; both libraries live in math3-agent. Go is the default for diagrams, graphs, commutative diagrams and plane figures: one scene gives TikZ for the PDF (so that the labels use the fonts of the book) and SVG for the EPUB and the web. Python is used where it gives a better image: Matplotlib for plots and data, a 3D renderer for shaded surfaces, Manim only for optional animations on the website. Python runs through `uv` with a locked environment in math3-agent, on a pinned Python version for which every dependency has wheels on Linux and macOS. A content hash cache means that Python runs only for figures that changed. The data of a figure comes from computation, so the figure and the text agree.

**D12. The apparatus from the first chapter.** Each volume has, from its first pull request: an introduction, the summary of each chapter with its table of symbols, the solutions of the ★ and ★★ exercises and the hints of the ★★★ exercises, the notation appendix, the index from the terms in bold, the glossary data and the formal statements appendix. Adding them at the end, to volumes already written, costs far more than building them in from the start.

**D13. Plain English.** The text uses plain English in the style of ASD-STE100: short sentences, one meaning for each word, the active voice. No em dash and no en dash. No line break inside a sentence: one paragraph is one line. No page breaks. No words of the banned list ([writing.md](../writing.md)). The rules apply to the book, the docs, the pull requests and the comments. Source code follows the style of its language instead: Lean docstrings wrap at the 100 characters of the Mathlib linter, and `bookexport` joins their lines again.

**D14. Budgets are checked.** Each volume has a page budget in the roadmap, and each chapter a budget in its plan. `mhb check` warns at 10 percent over and fails at 25 percent over. Books grow past their plans as they are written; a budget that the tool checks keeps the volumes readable.

**D15. Releases.** One milestone for each volume. A patch release `v0.x.y` after some pull requests, a minor release `v0.x.0` at the end of a milestone. The release v1.0.0 comes when the seven volumes of the first year are reviewed.

**D16. Builds on the servers.** No build on the Mac: Go builds and tests, Lean, and the books run on server1 to server4 (Lean on server3 or server4). The Mac edits and views.

**D17. The website.** The web edition lives at https://math3.tamnd.com and is deployed from `tamnd/math3`. That repository holds only the shell of the site (the landing page, the layout, the CSS, a small script for search and for the Lean statements, the file `CNAME` and the deploy workflow) and the pages that `mhb web` generates. The pages are static XHTML with MathML and SVG figures, from the same pipeline as the EPUB: one page for each section, with stable addresses from the labels (`/A1/02-systems/row-reduction/#thm:rank-nullity`), a page for each concept (`/c/basis/`), the index, the reading paths and the downloads of the PDF and EPUB. Each formal statement can open its Lean statement in place, from `book.json`. The site shows released volumes only; `mhb release` pushes the new pages to `tamnd/math3` after each minor release. No JavaScript framework.

**D18. English first, other languages follow.** English is the only source of the text. Translations into Vietnamese (`vi`), then Chinese of mainland China (`zh-CN`), then Japanese (`ja`) and other languages follow the English text and never change its content. Translated files live in `i18n/<lang>/`, with the same paths as the English files in `content/`, and each records the hash of the English file it comes from, so the toolchain knows which files are current, stale or missing. Labels, math, figures, citations and the Lean ties are shared by all languages; the concept registry holds the term of each concept in each language. A volume is released in a language only when all its files are current. The design is in the toolchain from v0.1.0; the first translation (Vietnamese of A1) starts after the English text of A1 has had its reading of the volume ([languages.md](../languages.md)).

## The phases

| Phase | Releases | Content |
| --- | --- | --- |
| 0. Tools | v0.1.0 to v0.3.0 | math3-agent with the toolchain `mhb`, the skeleton of math3-lean, the format, the checks, one sample chapter end to end |
| 1. Pilot | v0.4.0, v0.5.0 | A1 Linear Algebra, then A2 Advanced Linear Algebra, each with full Lean coverage; the website goes live with A1 |
| 2. First year | v0.6.0 to v0.9.0 | F1 Proofs, N1 Calculus, N2 Multivariable Calculus, D1 Discrete Mathematics, P1 Probability |
| 3. Review | v1.0.0 | A second reader for each of the seven volumes, and the first public release |
| 4. Year two | v1.x, then v2.0.0 | The 17 year 2 volumes and D11, on two tracks (roadmap/phases.md) |
| 5. Year three | v2.x, then v3.0.0 | The 17 year 3 volumes, in waves across shelves |
| 6. Year four | v3.x, then v4.0.0 | The 12 year 4 volumes |
| 7. Graduate | v4.x, then v5.0.0 | The 86 graduate volumes, on four tracks |
| 8. Research | v5.x, then v6.0.0 | The 137 research volumes, with the Frontiers shelf |
| S. School track | beside phases 4 to 8 | G24, then the 24 school volumes: high school, then middle school, then elementary |

Each major release `vN.0.0` marks a stage of the university track that is complete and read by a second reader. The roadmap has 302 volumes and about 122,500 pages of budget (roadmap/volumes.md); it is reviewed each year.
