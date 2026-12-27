# The roadmap

This folder is the map of Math 3.0: every volume that the handbook needs, from counting at school to the research of today. It replaces a first roadmap that was a single file. Each volume is one block of data plus a short plan, so that a script can build the full list, check the graph of prerequisites, and check that research covers every branch of mathematics. A new volume is one new block.

## The files

| File | What it holds |
| --- | --- |
| [README.md](README.md) | This file: how the map is built, the volume block, the rules for growing the map, the checks |
| [levels.md](levels.md) | The six levels, from elementary school to research: the reader, the voice, the size, the Lean target and the design of a volume at each level |
| [volumes.md](volumes.md) | The clean list of all volumes, by level, generated from the shelf files |
| [S-school.md](S-school.md) | Shelf S: school mathematics, elementary to high school |
| [F-foundations.md](F-foundations.md) | Shelf F: proof, logic, sets, categories, type theory, history |
| [A-algebra.md](A-algebra.md) | Shelf A: linear algebra, groups, rings, fields, modules, representations, homological algebra, K-theory |
| [N-analysis.md](N-analysis.md) | Shelf N: calculus, real, complex, functional and harmonic analysis, differential equations, dynamics |
| [G-geometry.md](G-geometry.md) | Shelf G: geometry, topology, manifolds, differential and algebraic geometry and topology |
| [T-number-theory.md](T-number-theory.md) | Shelf T: elementary, algebraic, analytic and arithmetic number theory |
| [D-discrete.md](D-discrete.md) | Shelf D: combinatorics, graphs, order, discrete geometry, theoretical computer science |
| [P-probability.md](P-probability.md) | Shelf P: probability, stochastic processes, statistics, information |
| [C-computation.md](C-computation.md) | Shelf C: numerical analysis, optimization, data and learning, mathematical physics, mathematics of the sciences |
| [X-frontiers.md](X-frontiers.md) | Shelf X: research programs that join several shelves |
| [coverage.md](coverage.md) | The branches of mathematics (MSC2020) and the volumes that cover each one at graduate and research level |
| [graph.md](graph.md) | The rules for prerequisites and levels, the homes of shared concepts, the edges between shelves, and the numbers that order the writing |
| [paths.md](paths.md) | Reading paths: the school path, the undergraduate core, and paths to each research field |
| [phases.md](phases.md) | The order of writing |
| [tools/roadmap_export.py](../../../tools/roadmap_export.py) | At the root of the handbook: exports the YAML blocks of the shelf files to `roadmap.yaml` and checks the fields, the levels, the prerequisites and the cycles ([roadmap.md](../../roadmap.md)). The other checks below and the generated parts belong to `mhb roadmap check` |

## Shelves

| Shelf | Letter | Subject | Levels |
| --- | --- | --- | --- |
| School | S | The mathematics of school, taught as one sequence: numbers, operations, fractions, measurement, shapes, data, algebra, functions, geometry with proof, trigonometry, precalculus | elementary, middle, high |
| Foundations | F | Proof, logic, sets, computability, categories, type theory, formal mathematics, the history of mathematics | undergraduate to research |
| Algebra | A | Linear algebra, groups, rings, fields, modules, Lie algebras, representations, homological algebra, K-theory | undergraduate to research |
| Analysis | N | Calculus, real and complex analysis, measure, functional and harmonic analysis, ODE and PDE, dynamical systems | undergraduate to research |
| Geometry and topology | G | Euclidean, projective and convex geometry, topology, manifolds, differential geometry, algebraic topology, algebraic geometry | high to research |
| Number theory | T | Elementary, algebraic, analytic and arithmetic number theory | undergraduate to research |
| Discrete mathematics | D | Combinatorics, graphs, order and lattices, discrete and computational geometry, algorithms and complexity | undergraduate to research |
| Probability and statistics | P | Probability, stochastic processes, statistics, information theory | undergraduate to research |
| Computation and applications | C | Numerical analysis, optimization, scientific computing, data and learning, mathematical physics, the mathematics of biology, economics and control | undergraduate to research |
| Frontiers | X | Research programs that join two or more shelves | research |

School mathematics is one shelf because a child learns it as one sequence, grade after grade, with numbers, shapes and data together. From high school on, the subject shelves take over: a high school student who wants more can read the olympiad level volumes on the shelves G, T and D.

## Where Mathlib has each shelf

The Lean source of each shelf builds on these folders of Mathlib (tag v4.36.0). The `Mathlib` part of each volume block names the files.

| Shelf | Main Mathlib folders |
| --- | --- |
| S | `Mathlib/Data/Nat`, `Mathlib/Data/Int`, `Mathlib/Data/Rat`, `Mathlib/Data/Real`, `Mathlib/Geometry/Euclidean`, `Mathlib/Analysis/SpecialFunctions/Trigonometric`; the school volumes tie only their hidden facts to Lean ([lean.md](../../lean.md)) |
| F | `Mathlib/Logic`, `Mathlib/Order`, `Mathlib/SetTheory/{Cardinal,Ordinal,ZFC}`, `Mathlib/ModelTheory`, `Mathlib/Computability`, `Mathlib/CategoryTheory` (including `Sites`, `Topos`, `Monad`) |
| A | `Mathlib/LinearAlgebra`, `Mathlib/GroupTheory`, `Mathlib/Algebra` (including `Algebra/Lie`, `Algebra/Homology`), `Mathlib/RingTheory`, `Mathlib/FieldTheory`, `Mathlib/RepresentationTheory`, `Mathlib/CategoryTheory/Abelian`, `Mathlib/CategoryTheory/Triangulated` |
| N | `Mathlib/Analysis` (including `Calculus`, `Complex`, `Fourier`, `ODE`, `Distribution`, `CStarAlgebra`, `VonNeumannAlgebra`, `InnerProductSpace`), `Mathlib/MeasureTheory`, `Mathlib/Dynamics` |
| G | `Mathlib/Topology`, `Mathlib/Geometry/{Euclidean,Manifold,RingedSpace}`, `Mathlib/AlgebraicTopology`, `Mathlib/AlgebraicGeometry` |
| T | `Mathlib/NumberTheory` (including `NumberField`, `Padics`, `LSeries`, `ModularForms`, `Cyclotomic`, `LocalField`, `FLT`), `Mathlib/AlgebraicGeometry/EllipticCurve` |
| D | `Mathlib/Combinatorics` (including `SimpleGraph`, `Additive`, `SetFamily`, `Enumerative`) |
| P | `Mathlib/Probability` (including `Martingale`, `Kernel`, `Independence`, `Process`, `BrownianMotion`), `Mathlib/InformationTheory` |
| C | `Mathlib/Analysis/Convex`, `Mathlib/Analysis/Matrix`, `Mathlib/Computability`, `Mathlib/InformationTheory/Coding`; much of this shelf is outside Mathlib and is new work in math3-lean |
| X | `Mathlib/Condensed`, `Mathlib/AlgebraicTopology/Quasicategory`, `Mathlib/CategoryTheory/Monoidal`; most of this shelf is stated with a written reason (D6) |

## Codes

- A code is the shelf letter and a number: `S4`, `A1`, `G13`. Numbers are given in the order of the catalogue and are never given twice.
- The level is an attribute of the volume, never read from the code.
- The codes of the pilot and the first year are fixed: A1, A2, F1, N1, N2, D1, P1.
- Before its first release a volume can be renumbered freely. After its first release a code never changes; a split or a merge gives new codes, and the old code becomes a redirect.

## The volume block

Each volume in a shelf file is a level-3 heading with the code and the title, then one YAML block, then the plan in prose. A script reads the YAML blocks of all shelf files to build `volumes.md`, to check the graph and the coverage, and later to write `roadmap.yaml` of math3-handbook.

````markdown
### G13 Schemes

```yaml
code: G13
title: Schemes
slug: schemes
level: graduate              # elementary | middle | high | undergraduate | graduate | research
year:                        # undergraduate only: 1 to 4, the usual year of study
grades:                      # school levels only: the school years covered, 1 to 12, as [3, 4]
prereqs: [G7, F6]            # direct prerequisites only
pages: 502                   # the budget (D14)
msc: [14A, 14F]              # MSC2020 classes that the volume covers
status: planned              # planned | writing | review | released | redirect | withdrawn
```

**Why read it.** One or two sentences for the reader: what this volume lets you do that you could not do before, and why it matters.

**Milestone.** The theorem, classification or method that the volume reaches.

**Chapters.** 1 Title; 2 Title; ... (8 to 14 chapters).

**Recent research.** (graduate and research volumes) The results and open problems of the field from about 2010 to 2026 that the volume reaches, with names and years only where they are certain.

**Sources.** Two or three core works.

**Mathlib.** The Mathlib folders that cover the volume, or "little support".
````

## Rules for growing the map

1. **One milestone, one volume.** A new volume needs a milestone that no other volume reaches, and at least the minimum pages of its level to reach it.
2. **One concept, one home (D5).** If more than a third of the concepts of a proposed volume already have a home, it is a set of chapters for existing volumes, not a new volume.
3. **Levels do not go down.** Each prerequisite of a volume has a level at most the level of the volume, in the order elementary, middle, high, undergraduate, graduate, research; inside undergraduate, at most the same year. graph.md gives the full rule.
4. **Research covers every branch.** Each MSC2020 class from 03 to 94 (coverage.md) is covered by at least one research volume and at least one graduate volume. A new branch of research is added as a new research volume on its shelf, or on X if it joins two shelves.
5. **Research stays current.** Each research volume has a field `state: YYYY-MM` when its plan is written: the month when its survey of the literature was closed. The yearly review updates the "Recent research" of each research volume, and a volume whose state is older than three years gets an issue.
6. **One pull request.** A change to the map changes the shelf file, `volumes.md` (by the script), and the paths and coverage that it touches, in one pull request with the label `roadmap`.
7. **One budget, one list of prerequisites.** When a volume has a folder in `content/`, the `budget` and the `prerequisites` of its `volume.yaml` and the `pages` and the `prereqs` of its shelf file are the same. A change of one changes the other in the same pull request, with the sums that rest on it. `scripts/roadmap_paths.py` of math3-agent reports a difference. After each change of a budget, run `python tools/roadmap_export.py sums` at the root of the handbook: it prints each count and page sum of the roadmap text that is now wrong. Both lists name only the direct prerequisites.

## The checks

The command `mhb roadmap check` of math3-agent (from phase 0) fails on:

1. a YAML block with a missing field, an unknown level, or a code that does not match its heading;
2. a code given twice;
3. a prerequisite that does not exist, or that breaks the level rule;
4. a cycle, or a redundant prerequisite (one implied by another);
5. a reading path in paths.md that leaves out a prerequisite of one of its volumes or puts it after the volume (school volumes are exempt outside the school path), or whose counts of volumes and pages differ from the data;
6. an MSC class from 03 to 94 with no research volume or no graduate volume;
7. a research volume without `state: YYYY-MM` once its plan is written (its `status` is no longer `planned`);
The generated parts of volumes.md, coverage.md and graph.md were first written by a Python prototype of these checks. `mhb roadmap check` in math3-agent takes over all the checks below, with the commands `volumes`, `coverage`, `matrix`, `numbers` and `order` for the generated parts, and must give the same output on the same files. Until it does, `tools/roadmap_export.py check` at the root of the handbook runs the checks of fields, levels, prerequisites and cycles. Check 8 also covers the generated parts. Check 8 also covers these generated parts. The Go command replaces the prototype in phase 0 and must give the same output on the same files.

## Quality of each volume

Every volume, at every level, must be a book that a self-learner can study from the page, wants to keep reading, and wants to talk about with others. The writing standard ([writing.md](../../writing.md)) gives the rules; the roadmap entry starts them. Each entry says why a reader wants the volume ("Why read it"), where the volume ends ("Milestone"), and a chapter line that tells a story from a question to its answer. levels.md gives the design of a volume at each level.
