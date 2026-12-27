# Phases and the order of writing

This file sets the order in which the 302 volumes are written. The phases 0 to 3 are those of 00_README.md and 15_first_milestones.md. After them, the university track runs one phase for each undergraduate year, then graduate, then research, and the school track runs beside it from phase 4. Each volume is one milestone and one minor release (D15). Inside a phase the work runs on parallel tracks, one for each group of shelves that the writers and agents can hold at once.

## The phases

| Phase | Releases | Volumes | Count | Pages |
| --- | --- | --- | --- | --- |
| 0. Tools | v0.1.0 to v0.3.0 | none (toolchain, format, one sample chapter) | 0 | 0 |
| 1. Pilot | v0.4.0, v0.5.0 | A1, A2 | 2 | 1,010 |
| 2. First year | v0.6.0 to v0.9.0 | F1, N1, N2, D1, P1 | 5 | 2,313 |
| 3. Review | v1.0.0 | second reading of the seven first-year volumes | 0 | 0 (revision) |
| 4. Year two | v1.x, then v2.0.0 | the 17 year 2 volumes and D11 | 18 | 7,221 |
| 5. Year three | v2.x, then v3.0.0 | the 17 year 3 volumes | 17 | 7,280 |
| 6. Year four | v3.x, then v4.0.0 | the 12 year 4 volumes | 12 | 5,022 |
| 7. Graduate | v4.x, then v5.0.0 | the 86 graduate volumes | 86 | 37,816 |
| 8. Research | v5.x, then v6.0.0 | the 137 research volumes, with shelf X | 137 | 55,600 |
| S. School track | beside phases 4 to 8 | G24, then high, middle and elementary | 25 | 6,796 |
| Total | | | 302 | 122,724 |

The major release `vN.0.0` marks a stage of the university track that is complete and read by a second reader: v1.0.0 the first year, v2.0.0 the second year, v3.0.0 the third, v4.0.0 the fourth, v5.0.0 graduate and v6.0.0 research. The minor numbers assume one release for each volume; a split or a merge changes them. A school volume takes the next minor number of the series in which it is released, and the release notes mark the end of each school level ("high school complete").

The page totals are budgets, and books tend to grow past their plans as they are written. With the D14 check a volume can pass its budget by at most 25 percent, so the hard upper bound of the map is about 153,000 pages; the plan is to stay within 10 percent, about 135,000 pages.

## Rules of the order

1. **The graph comes first.** A university volume is released after its university prerequisites. The pilot is the one exception: A2 comes before F1 and N1, with open promises (C009) that phase 2 closes (graph.md, section 5).
2. **Then the dependents.** Inside a wave, the volume with more dependents comes first, so that the volumes above can start their plans early. The dependents of each volume are in graph.md, section 5.
3. **A wave starts when its prerequisites are in review.** A volume of wave k needs volumes of the waves before it; it starts its plan when those are in review, not when they are released.
4. **The applied volumes give way.** Outside itself, shelf C gives almost only to shelf X (graph.md, section 4). When a C volume and a volume with many dependents compete for a writer, the other volume goes first, except where a path of paths.md needs the C volume early.
5. **Research is written last and dated.** Each research volume carries `state: YYYY-MM` in its front matter, the month its survey of the literature was closed. `mhb check` warns when a released research volume is more than three years past that date, and the yearly review renews its "Recent research" part.

## Phase 4: year two

Two tracks run in parallel. The first holds algebra, logic and discrete mathematics; the second holds analysis, geometry and computation.

| Order | Volume | Track | Dependents | Why here |
| --- | --- | --- | --- | --- |
| 1 | A3 Groups | 1 | 145 | Continues the pilot: the A1 and A2 writers and their Lean style carry over, and Mathlib `GroupTheory` is mature |
| 2 | N3 Real Analysis | 2 | 238 | The most needed volume after the first year: every analysis, geometry and probability volume above it depends on it |
| 3 | A4 Rings | 1 | 141 | Needed by A5, A6, F6 and G5, so by all of algebra, algebraic geometry and number theory |
| 4 | G1 Topology | 2 | 222 | Needed by measure, manifolds, algebraic topology, varieties and category theory |
| 5 | F4 Formal Mathematics | 1 | 8 | Few dependents, but every reader meets the Lean marks from A1 on; written after four volumes, when the Lean style of math3-lean is stable enough to teach |
| 6 | N5 Complex Analysis | 2 | 119 | Needed by number theory, Riemann surfaces, Fourier analysis and several complex variables |
| 7 | D3 Graph Theory | 1 | 38 | Opens the probabilistic method, extremal combinatorics and the data volumes |
| 8 | N4 Ordinary Differential Equations | 2 | 82 | Needed by PDE, dynamics and mechanics |
| 9 | T1 Elementary Number Theory | 1 | 31 | Opens shelf T; small, and a good volume for a new writer |
| 10 | G3 Curves and Surfaces | 2 | 37 | Needed by Riemannian geometry; the figure library gets its first heavy 3D use here |
| 11 | F2 Logic | 1 | 29 | Opens computability, type theory, model theory and forcing |
| 12 | D12 Algorithms | 2 | 15 | Opens complexity, randomized algorithms and combinatorial optimization |
| 13 | F3 Set Theory | 1 | 225 | Needed by topology (filters, Zorn and the ordinal spaces of G1), so by all of geometry and analysis above G1, and by model theory, forcing, topos theory and proof theory |
| 14 | C1 Numerical Analysis | 2 | 14 | Opens the numerical line of shelf C |
| 15 | D2 Combinatorics | 1 | 11 | Needed by coding theory and algebraic combinatorics |
| 16 | P2 Statistics | 2 | 12 | Needed by data analysis and mathematical statistics |
| 17 | D11 Olympiad Combinatorics | 1 | 0 | A year 1 volume with no dependents, written when the first track has room; path 13 needs it |
| 18 | G2 Classical Geometry | 2 | 3 | Needs G24 Olympiad Geometry, the first volume of the school track, so it comes last |

The first track has 9 volumes and 3,417 pages; the second has 9 volumes and 3,804 pages.

## Phase 5: year three

1. **Wave 1, the spine (11 volumes, 4,814 pages):** N6 Measure, A6 Modules, G4 Manifolds, A5 Galois Theory, F6 Category Theory, G5 Algebraic Topology, N10 Dynamical Systems, C4 Optimization, F5 Computability, C3 Numerical Linear Algebra, F7 Type Theory. N6 by itself is in the closure of 159 later volumes.
2. **Wave 2 (5 volumes, 2,066 pages):** N7 Functional Analysis, P3 Probability Theory, T4 Elliptic Curves, A8 Representations of Finite Groups, C5 Data Analysis.
3. **Wave 3 (1 volume, 400 pages):** D4 Probabilistic Method, which needs P3.

## Phase 6: year four

1. **Wave 1 (8 volumes, 3,423 pages):** N8 Fourier Analysis, A7 Commutative Algebra, A9 Lie Algebras, G6 Riemann Surfaces, P4 Stochastic Processes, C8 Classical Mechanics, D5 Coding Theory, C9 Cryptography.
2. **Wave 2 (4 volumes, 1,717 pages):** N9 Partial Differential Equations, G7 Algebraic Varieties, T2 Algebraic Number Theory, C6 Signal Processing.

## Phase 7: graduate

1. **Wave 1a, the graduate spine (14 volumes, 6,425 pages):** A10 Homological Algebra, N11 Elliptic Equations, G8 Riemannian Geometry, G13 Schemes, N13 Harmonic Analysis, N12 Spectral Theory, T3 Analytic Number Theory, N16 Ergodic Theory, G12 Lie Groups, T5 Local Fields, P8 High-Dimensional Probability, G9 Differential Topology, G17 Geometric Group Theory, D7 Extremal Combinatorics. Each has at least 10 dependents; A10 has 58.
2. **Wave 1b (35 volumes, 15,391 pages):** the other graduate volumes whose prerequisites are all undergraduate, N15, which also needs A10 of wave 1a, N20, which also needs N11 of wave 1a, and P7, which also needs P8 of wave 1a: D14, P6, N20, T8, P5, P7, F9, F14, N23, N24, G16, C7, F8, F13, A15, N15, G26, D9, D13, D15, C17, F10, F11, F12, A14, A18, A20, G27, C13, C21, C23, C24, A17, G25, D6.
3. **Wave 2 (25 volumes, 10,800 pages):** G14, G11, A11, G10, T6, T7, N17, C14, N14, N19, G18, N22, C18, C12, N27, N29, C10, D16, D8, A16, A19, N25, C15, C22, G29.
4. **Wave 3 (11 volumes, 4,700 pages):** G19, G15, A21, C19, A13, T10, T16, C20, N28, N26, G28.
5. **Wave 4 (1 volume, 500 pages):** T11 Automorphic Forms, which needs A21 and T7.

Waves 1b to 4 run on four tracks, one for each group of shelves: F and A; N and C; G and T; D and P. A track takes its volumes in the order of the list.

## Phase 8: research

1. **Wave 1a, the research volumes that other research volumes need (17 volumes, 7,200 pages):** T12 Galois Representations, X1 Higher Categories, G23 Stacks and Moduli, A12 Geometric Representation Theory, N21 Optimal Transport, C16 Quantum Field Theory, F25 Tensor Categories, G21 Gauge Theory, P9 Random Matrices, F24 Large-Scale Formalization, N18 Nonlinear Dispersive and Wave Equations, N32 Nonlinear Elliptic and Parabolic Regularity, N48 Quantum Chaos and Scattering Resonances, G22 Birational Geometry, G34 Homotopy Groups of Spheres, P10 Percolation and Lattice Models, X8 Homogeneous Dynamics.
2. **Wave 1b, the research shelves (92 volumes, 36,800 pages):** the other research volumes whose prerequisites are all graduate. By shelf: F15 to F23 (9); A22 to A26, A28 to A32 (10); N30, N31, N34, N36 to N47, N49 to N52 (19); G20, G30, G31, G33, G36, G37, G39, G42, G43, G44 (10); T9, T17, T19 to T22 (6); D10, D17 to D26 (11); P11, P14 to P19 (7); C25 to C34, C36 to C39, C41 to C44 (18); X6, X9 (2).
3. **Wave 2 (25 volumes, 10,350 pages):** T14, X2, X3, X7, N33, N35, G32, G35, G38, G40, G41, T13, T15, T18, P12, P13, C35, C40, A33, X5, X10, X11, X13, X14, X15.
4. **Wave 3 (3 volumes, 1,250 pages):** A27 The Homological Conjectures (needs T14), X4 Geometric Langlands (needs X2 and X3), X12 Quantum Topology (needs X7).

Research volumes are written last because they describe research that moves; a research volume written in phase 8 is closer to the research of its release year. A writer who knows a field well may write its research volume earlier, as soon as its prerequisites are released: the order is a default, not a gate.

## The school track

The school track starts with phase 4 and runs beside the university track to the end. It has its own writers: a school volume needs a writer who has taught that age, and its own design (levels.md).

| Order | Volumes | Count | Pages | Why in this order |
| --- | --- | --- | --- | --- |
| 1 | G24 Olympiad Geometry | 1 | 350 | G2 of phase 4 needs it, so it is first; it is a high-level volume for strong students in grades 10 to 12 |
| 2 | High school: S15 to S24 | 10 | 3,260 | Closest to the university volumes and to the readers that the first releases reach; S24 is the prerequisite of A1 and F1 |
| 3 | Middle school: S9 to S14 | 6 | 1,640 | Written down from S15: the writers know what high school needs from middle school |
| 4 | Elementary: S1 to S8 | 8 | 1,546 | Last, because a book for a child of six is the hardest craft of the project: it needs the notes for parents and teachers ([content-format.md](../../content-format.md), `note` blocks), the most figures per page, and testing with children |

Inside each level the track follows the reading order: S15, S16, S17, S18, S19, S20, S21, S22, S23, S24, then S9 to S14, then S1 to S8. The school track carries the Lean ties of the hidden facts only ([lean.md](../../lean.md)), so it is light on Lean and heavy on figures and exercises. The second reading of a school level runs when its last volume is written, with a reader who teaches that level.

## The pace

The plan has no pace yet: the review of the pilot measures the cost of a chapter of text and of Lean (04_pilot_linear_algebra.md, section 9), and this section gets its dates from that measure. The arithmetic is simple. If a volume takes m months on one track, a phase of n volumes on t tracks takes about n times m divided by t months. For example, at m = 4, phase 4 (18 volumes, two tracks) takes three years, and phase 7 (86 volumes, four tracks) takes about seven years.

These numbers are there to be honest, not to discourage. The map is complete from the start, each released volume is useful on its own, and the paths of paths.md reach a reader's goal long before the map is full. The yearly review (README.md) resets the pace from the measured cost of the volumes released that year, and adds tracks when there are writers for them.
