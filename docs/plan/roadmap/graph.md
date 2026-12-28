# The graph

This file gives the rules of the two graphs of Math 3.0: the graph of volumes, whose edges are the prerequisites of the shelf files, and the finer graph of concepts under it (D5). It also gives the edges between shelves and the numbers that order the writing. The tables marked "generated" come from the roadmap script and must match the shelf files.

## 1. Prerequisites

1. **Prerequisites are volumes.** The field `prereqs` lists the direct prerequisites of a volume. The prerequisites of a prerequisite are implied and are not listed again; the check fails on a redundant entry. The volume plan can narrow a prerequisite to chapters ("G13 needs F6 chapters 1 to 5 and 10"), never widen it.
2. **Closure.** A volume uses a concept only if its home is in the volume itself or in its prerequisite closure (its prerequisites, their prerequisites, and so on).
3. **Lean follows the book.** By D8, `Math3/<code>/` imports only Mathlib, `Math3.Core` and the libraries of volumes in its prerequisite list. An edge may have no import (the edges from university volumes to the school shelf have none); an import without an edge fails.
4. **Pointers forward are not edges.** A volume can name a later volume in a "Where this goes" paragraph, a remark or its last chapter. Such a pointer has no proof, no exercise and no Lean import.
5. **Link sections.** A section marked `{link=<code>}` may use the concepts of one volume outside the closure, when the link is worth a few pages and a full edge would delay the volume (05_year_one.md uses them from D1 and P1 to A1, N1 and N2). Nothing in the volume depends on a Link section, it has no Lean import, and its exercises are optional and never at ★. A volume with more than three Link sections to the same volume should take that volume as a prerequisite instead.

## 2. Levels and the absence of cycles

**Rule L (levels).** Each prerequisite of a volume has a level at most the level of the volume, in the order elementary, middle, high, undergraduate, graduate, research. Inside the undergraduate level, a prerequisite has a `year` at most the year of the volume.

**Rule A (acyclic).** The graph has no cycle. The check runs Kahn's algorithm and prints a cycle if it finds one.

The first roadmap used a stronger rule, a total order of the keys (level, shelf, number), which forbade an edge from a later shelf to an earlier one at the same level. The six levels and the field `year` make that rule too strict: A2 (year 1) needs N1 (year 1), and the shelf order puts A before N. Rule L and Rule A together are what a reader needs: a prerequisite is never harder than the volume, and some order of reading always exists. The script prints one such order, the **reading order**: the topological order that takes, among the volumes whose prerequisites are done, the one with the smallest (level, year, shelf, number).

## 3. Concepts across volumes

The roadmap is the graph of volumes; the concept graph of D5 is the finer graph under it. `mhb check` enforces these rules:

1. **Closure.** If a section of volume v uses concept c, the home of c is in v (in an earlier section), in the closure of v, or in the volume named by the Link attribute of the section.
2. **Concept prerequisites respect the roadmap.** If concept c has prerequisite concept d, the home volume of d is the home volume of c or in its closure.
3. **One home.** Each concept id has exactly one home label. A later volume that needs the concept in a more general form defines a new concept with its own id and the relation `generalizes: <old id>`, and proves in Lean that the old definition is a special case.
4. **Moving a home.** If a volume needs a concept whose home is outside its closure, the fix is a new prerequisite (if Rule L allows it), a Link section, or a move of the home to a volume in the closure of both. The move is one pull request that changes both volumes and leaves a recall at the old place.
5. **School and university.** A concept that a school volume teaches at school depth and a university volume defines in full has its home in the university volume; the school volume is its `first_met` (D5). The university volume does not assume the school volume: it defines the concept again in full, with a sentence for the reader who met it at school.

The topics below appear in more than one volume. Their homes are fixed now so that the volume plans do not define them twice. The chapter is set by the volume plan.

| Topic | Home | Other volumes, and how they treat them |
| --- | --- | --- |
| Function, relation, induction, binomial coefficient | F1 | First met in S14, S17, S20 and S21; A1 does not have F1 in its closure, so it uses them at school depth and its first chapter is a Link section to F1 |
| Real numbers as a complete ordered field | N1 | First met in S10 and S24 as the number line; F1 stops at the rationals with a preview |
| Spectral theorem, finite dimension, real symmetric | A1 | A2 proves the normal case with `generalizes`; N7 (compact self-adjoint) and N12 (unbounded) are separate concepts with `generalizes` |
| Singular value decomposition | A1 | A2 and the numerical volumes of shelf C recall it |
| Tensor product of vector spaces | A2 | A6 defines the tensor product of modules with `generalizes` |
| Finite probability space | D1 | P1 defines the general probability space with `generalizes` |
| Markov chain, finite and countable states | P1 | P4 generalizes to general state spaces and continuous time |
| Characteristic function of a random variable | P3 | P1 names it in a Link section to P3; the Fourier transform of N8 is a separate concept, and P3 notes the link |
| Metric space | N3 | G1 recalls it and generalizes to topological spaces |
| Sheaf on a topological space | F6 | G7 works with functions on open sets without the word; G13 recalls F6 and adds ringed spaces |
| Distribution | N7 | N8 defines tempered distributions as a subclass |
| Lie group | G4 | G12 recalls it |
| Simplicial set | G10 | X1 recalls it |
| Dedekind domain | A7 | T2 recalls it |
| p-adic numbers | N3 | T2 recalls them and adds the p-adic integers, expansions and Hensel's lemma; T5 builds local fields |
| Group cohomology and Galois cohomology of a profinite group | A10 (chapter 6) | T6 adds the cohomology of local and global fields and Tate duality; A11 and G19 recall A10 |
| Hodge decomposition | G6 (surfaces) | G15 (compact Kähler manifolds) with `generalizes` |
| Brownian motion | P3 | P4 constructs it in general and proves the strong Markov property; P6 recalls it |
| Elliptic curve | T4 | T10, T12 and C9 recall it; G7 meets plane cubics as examples without the group law |
| Geometric Satake equivalence | A12 | X4 recalls it |
| Bun_G of a curve | G23 | X4 recalls it |
| Coxeter group | G25 (chapter 10) | The Weyl group of a root system is a separate concept with its home in A9; A9 names Coxeter groups as a pointer forward, and A20 recalls A9 |
| Howe-Moore theorem | X8 (chapter 2) | G30 recalls it through its prerequisite X8 and derives Moore's ergodicity theorem |

## 4. Edges between shelves (generated)

The graph has 598 direct edges: 360 inside a shelf and 238 across shelves. A row is the shelf of the prerequisite, a column the shelf of the dependent volume.

| From \ to | S | F | A | N | G | T | D | P | C | X |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S | 28 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| F | 0 | 30 | 4 | 1 | 3 | 1 | 2 | 0 | 0 | 2 |
| A | 0 | 7 | 37 | 5 | 13 | 4 | 5 | 1 | 3 | 6 |
| N | 0 | 3 | 3 | 73 | 14 | 6 | 2 | 9 | 20 | 3 |
| G | 0 | 7 | 11 | 13 | 59 | 6 | 2 | 0 | 8 | 12 |
| T | 0 | 1 | 2 | 0 | 0 | 28 | 0 | 0 | 1 | 5 |
| D | 0 | 2 | 3 | 0 | 0 | 0 | 33 | 3 | 5 | 2 |
| P | 0 | 1 | 0 | 5 | 1 | 2 | 5 | 22 | 14 | 0 |
| C | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 43 | 3 |
| X | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 7 |

Three facts stand out. Shelf C takes from shelves A, N, G, T, D and P and gives almost only to X, so the applied volumes can be written late and block little. The two exceptions are the edges from C8 Classical Mechanics to N17 and G16. Shelves N, G and A carry most cross edges: they are the core that the other shelves stand on. Shelf S enters the university shelves only through S24 (to F1, A1 and G24 Olympiad Geometry), so the school track and the university track can be written in parallel.

## 5. Numbers that order the writing (generated)

The longest chain of prerequisites has 31 volumes: S1, S2, S3, S4, S5, S6, S7, S8, S9, S11, S12, S14, S15, S17, S18, S20, S21, S24, F1, N1, N3, G1, N6, N7, N8, N12, C14, C19, C16, X7, X12.

The volumes with the most dependents (volumes that have them in their prerequisite closure), by level:

| Level | Volumes (dependents) |
| --- | --- |
| elementary | S1 (301), S2 (300), S3 (299), S4 (298), S5 (297), S6 (296), S7 (295), S8 (294) |
| middle | S9 (292), S10 (291), S11 (290), S12 (289), S13 (289), S14 (288) |
| high | S15 (287), S17 (285), S18 (283), S20 (282), S16 (281), S19 (280), S21 (280), S23 (279) |
| undergraduate | F1 (275), A1 (261), N1 (261), N3 (238), A2 (231), F3 (225), G1 (222), N2 (202) |
| graduate | A10 (58), N11 (46), G8 (31), G13 (28), G14 (26), N13 (22), G11 (20), N12 (20) |
| research | T12 (6), X1 (6), G23 (4), A12 (3), C16 (3), N21 (3), F25 (2), G21 (2) |

The largest prerequisite closures, in pages (the honest size of the road to a volume):

- X12 Quantum Topology: 75 volumes, 29,362 pages before it.
- X14 Arithmetic Quantum Chaos: 74 volumes, 28,731 pages before it.
- X4 Geometric Langlands: 71 volumes, 27,618 pages before it.
- X3 The Langlands Program: 65 volumes, 24,918 pages before it.
- X11 Combinatorial Hodge Theory: 64 volumes, 24,335 pages before it.

The longest chain sets the pace of the writing. A university volume is not released before its university prerequisites, so the 13 university volumes of the chain (F1 to X12) need 13 releases in sequence. The pilot is the one exception: A2 is released before F1 and N1, and its references to them stay open promises (C009) until phase 2. The edges from S24 to A1, F1 and G24 carry no Lean import and do not order the writing ([lean.md](../../lean.md)): the school track and the university track run in parallel (phases.md). The dependents column sets the order inside a phase: F1, A1 and N1 first, as more than 250 volumes stand on each. The closure sizes are the honest promise to a reader who starts from zero: more than 28,000 pages lie before the deepest research volumes.
