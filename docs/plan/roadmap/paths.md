# Reading paths

A reading path is an ordered list of volumes for one kind of reader. The reader names one or more goal volumes; the path is the prerequisite closure of the goals, in the reading order (graph.md, section 2), so each volume comes after all its prerequisites and no volume is there without a reason. The roadmap script checks every path at each release (README.md, check 5), the web edition prints the paths on its first page, and F1 prints them in its preface.

## How to use a path

1. **Drop what you know.** A reader who already knows a subject drops its volume (D2). The prerequisite list of the next volume says what it assumes, and the "check yourself" exercises at the start of each volume say whether the reader is ready.
2. **School is assumed.** Paths 1 to 13 start at the university. They assume the school path, path 0, up to S24 Precalculus, or the same knowledge from any school system (the placement guide in S-school.md says which S volume to start from).
3. **One volume at a time, but not one shelf at a time.** The order mixes shelves on purpose: N3 Real Analysis comes before A4 Rings is finished in most paths, because a reader learns better from two lines that light each other than from one line read to the end.
4. **A path is a promise of size.** The pages column is the honest size of the road. At 10 pages a day, path 1 takes about four years, the length of a degree and a first graduate year.

## The paths

| # | Reader | Goals | Codes | Volumes | Pages |
| --- | --- | --- | --- | --- | --- |
| 0 | School mathematics, from counting to precalculus | S24 | S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, S23, S24 | 24 | 6,446 |
| 1 | Pure mathematics major, to the end of a first graduate year | A10, G8, G6, G7, T2, N8, A8, A9, F3, P3, D3 | F1, A1, N1, A2, N2, D1, P1, F3, A3, A4, N3, N5, G1, G3, T1, D3, F6, A5, A6, A8, N6, N7, G4, G5, P3, A7, A9, N8, G6, G7, T2, A10, G8 | 33 | 14,580 |
| 2 | Applied mathematics | C10, C13, N17, P6, C3, N10, C6, C24, C5 | F1, A1, N1, A2, N2, D1, P1, F3, N3, N4, N5, G1, D3, P2, C1, N6, N7, N10, G4, P3, C3, C4, C5, N8, N9, P4, C6, C8, N11, N17, P6, C10, C13, C24 | 34 | 15,026 |
| 3 | Physicist | C16, C15, G16, G11, G12, C19, N12, N14, C8 | F1, A1, N1, A2, N2, D1, P1, F3, A3, A4, N3, N4, N5, G1, G3, A6, N6, N7, G4, G5, P3, A9, N8, N9, C8, N12, N14, G8, G9, G11, G12, G16, C14, C15, C19, C16 | 36 | 16,110 |
| 4 | Computer scientist | D14, D15, F7, F5, C9, D4, C7, F6, D5, P5 | F1, A1, N1, A2, N2, D1, P1, F2, F3, F4, A3, A4, N3, N5, G1, T1, D2, D3, D12, F5, F6, F7, A5, N6, T4, P3, D4, C4, D5, P4, C9, D14, D15, P5, C7 | 35 | 15,226 |
| 5 | Data scientist | C12, P7, P8, C13, C5, P5, C17 | F1, A1, N1, A2, N2, D1, P1, F3, N3, G1, D3, P2, C1, N6, N7, P3, C3, C4, C5, P4, P5, P8, P7, C12, C13, C17 | 26 | 11,603 |
| 6 | Self-learner aiming at algebraic geometry | G22, G23, G19, G6 | F1, A1, N1, A2, N2, F3, A3, A4, N3, N4, N5, G1, G3, F6, A5, A6, A8, N6, N7, G4, G5, A7, A9, N8, N9, G6, G7, F14, A10, A11, N11, G8, G9, G11, G13, G14, G15, G19, G22, G23 | 40 | 17,896 |
| 7 | Self-learner aiming at the analysis of PDE | N18, N19, N22, N11, N13, N12, N17 | F1, A1, N1, A2, N2, F3, N3, N4, N5, G1, N6, N7, G4, N8, N9, C8, N11, N12, N13, N17, N19, N22, N18 | 23 | 10,308 |
| 8 | Number theorist aiming at the Langlands program | X3 | F1, A1, N1, A2, N2, F3, A3, A4, N3, N5, G1, T1, F6, A5, A6, A8, N6, N7, G4, G5, T4, A7, A9, N8, G6, G7, T2, F14, A10, A11, N12, G12, G13, G14, G19, T3, T5, A21, T6, T7, T11, T12, X3 | 43 | 19,272 |
| 9 | Probabilist | P9, P10, P12, P13, P14 | F1, A1, N1, A2, N2, D1, P1, F3, N3, N5, G1, D3, N6, N7, P3, P4, P6, P8, P9, P10, P12, P13, P14 | 23 | 10,064 |
| 10 | Logician | F16, F19, F20, F13, F8, F9 | F1, A1, N1, A2, N2, D1, P1, F2, F3, F4, A3, A4, N3, G1, D3, F5, F7, A5, N6, P3, D4, F8, F9, F13, D7, F16, F19, F20 | 28 | 12,399 |
| 11 | Topologist | G34, X10, G18, G32 | F1, A1, N1, A2, N2, F3, A3, A4, N3, N4, N5, G1, G3, F6, A6, N6, N7, G4, G5, N8, N9, A10, N11, G8, G9, G10, G11, G17, G18, G21, G32, G34, X1, X10 | 34 | 15,140 |
| 12 | Combinatorialist | D10, D17, D18, D21, D22 | F1, A1, N1, A2, N2, D1, P1, F2, F3, A3, A4, N3, N4, N5, G1, D2, D3, D12, F5, A5, N6, N7, N10, G5, P3, D4, N8, D5, P4, N16, D7, D14, D16, P5, D8, D10, D17, D18, D21, D22 | 40 | 17,280 |
| 13 | Olympiad student, after high school | G24, D11, T1, D2 | G24, F1, A1, D1, D11, T1, D2 | 7 | 2,827 |

## Notes on the paths

0. **School mathematics.** All 24 S volumes in order: number and place value (S1 to S4), fractions and the four operations (S5 to S8), the middle school road from integers and ratio to linear functions (S9 to S14), and the high school road through algebra, geometry, trigonometry, sequences, counting and statistics to precalculus (S15 to S24). S22 Statistics is the one S volume that no later volume needs; it is on the path because a citizen needs it. G24 Olympiad Geometry is a high-level volume that a strong student reads beside S19 to S24.
1. **Pure mathematics major.** The first-year core, then the second-year and third-year spine of algebra, analysis and geometry, then the first graduate volumes A10 Homological Algebra and G8 Riemannian Geometry. A reader who goes on picks a research shelf and follows its goals from this file or from the shelf file.
2. **Applied mathematics.** Analysis and differential equations to elliptic equations, manifolds and classical mechanics for the calculus of variations, numerical analysis to the finite element method, optimization, signal processing, data analysis, stochastic processes to Itô calculus, Monte Carlo methods and control. It skips abstract algebra after A2.
3. **Physicist.** The mathematics of classical mechanics, quantum mechanics, statistical mechanics, general relativity and quantum field theory, with Lie theory, Riemannian geometry, characteristic classes, symplectic geometry and operator algebras. A physicist who wants topological field theory adds X7, which brings A8, F6, F14, F25, A10, G9, G10, G17, G18 and X1.
4. **Computer scientist.** Logic, Lean and type theory, discrete mathematics to the probabilistic method, algorithms to complexity and randomized algorithms, algebra and number theory to cryptography and coding theory, information theory and combinatorial optimization. F4 Formal Mathematics comes early: a computer scientist often meets Lean before abstract algebra.
5. **Data scientist.** Linear algebra, probability and statistics, numerical linear algebra, optimization and convex analysis, data analysis, information theory, measure-theoretic and high-dimensional probability, mathematical statistics, Monte Carlo methods and the mathematics of machine learning.
6. **Algebraic geometry.** The algebra line to schemes and their cohomology (A1 to A7, F6, A10, G7, G13, G14), the complex line to complex geometry (N5, G4, G5, G6, G8, G11, G15), then étale cohomology, birational geometry, and stacks and moduli. Stacks and moduli need A11 Algebraic Groups, which brings A8 and F14 Monoidal Categories. The shortest road to schemes, with nothing more, is the closure of G14: 17 volumes and 7,569 pages, with no analysis after N3.
7. **Analysis of PDE.** Real, complex, measure, functional and Fourier analysis, then classical PDE, elliptic theory, harmonic analysis, spectral theory, classical mechanics and the calculus of variations, evolution equations, microlocal analysis, and nonlinear dispersive and wave equations at research level.
8. **The Langlands program.** It reaches X3 through both of its sides: automorphic forms (T7, G12, N12, A21, T11) and Galois representations (T5, T6, G19, T12), with A11 for the dual group; A11 brings A8 and F14. Adding X2 Derived Algebraic Geometry and A12 Geometric Representation Theory then gives X4 Geometric Langlands.
9. **Probabilist.** Measure-theoretic probability, stochastic processes and calculus, and high-dimensional probability, then five research volumes: random matrices, percolation, SLE and Liouville quantum gravity, KPZ universality and mixing times.
10. **Logician.** Logic, set theory, computability, type theory and proof theory, then model theory and forcing, then large cardinals, stability theory and reverse mathematics. Stability theory needs D7 Extremal Combinatorics, because neostability uses Ramsey-type results; that brings D4 and P3 into the path.
11. **Topologist.** Algebraic and differential topology, homotopy theory, characteristic classes, geometric group theory and low-dimensional topology, then gauge theory, knot homology, the homotopy groups of spheres, and chromatic homotopy theory through X1 Higher Categories.
12. **Combinatorialist.** Graph theory, combinatorics, the probabilistic method, extremal and additive combinatorics, and pseudorandomness, then structural graph theory, Ramsey theory, random graphs, higher-order Fourier analysis and expanders. Higher-order Fourier analysis needs ergodic theory (N16), so the path goes deep into analysis.
13. **Olympiad student.** For a strong student at the end of high school: olympiad geometry, then proofs, discrete mathematics and olympiad combinatorics, elementary number theory and combinatorics. A1 is on the path because D2 Combinatorics uses linear algebra.

## Adding a path

A new path is one row: the reader, the goal volumes, and the codes and counts that `mhb roadmap paths` prints for the goals. A path that adds volumes to the closure for the sake of the reader (as path 0 has S22) says so in its note. Change the goals, not the codes, when the graph changes: the script rebuilds the codes, and check 5 fails until the row matches.
