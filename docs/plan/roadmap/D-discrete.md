# Shelf D: Discrete mathematics

Shelf D holds the mathematics of finite and discrete structures: counting, graphs, order and lattices, matroids, designs and codes, extremal, probabilistic, algebraic and additive combinatorics, discrete geometry, and the theory of computation (algorithms, complexity and pseudorandomness, MSC 68Q, 68R and 68W). It starts with D1 in the first year and a problem-solving volume for strong school students, goes through the undergraduate core of combinatorics, graph theory and algorithms, reaches eight graduate volumes, and ends with eleven research volumes, each on one active field. Codes D1 to D10 come from the first roadmap; D11 to D26 are new. Inside each level the volumes are in code order; the level is always read from the block, never from the code.

## Summary

| Code | Title | Level | Year | Prerequisites | Pages |
| --- | --- | --- | --- | --- | --- |
| D1 | Discrete Mathematics | undergraduate | 1 | F1 | 450 |
| D2 | Combinatorics | undergraduate | 2 | D1, A1 | 400 |
| D3 | Graph Theory | undergraduate | 2 | D1, A1 | 400 |
| D4 | Probabilistic Method | undergraduate | 3 | D3, P3 | 400 |
| D5 | Coding Theory | undergraduate | 4 | D2, A5 | 350 |
| D6 | Algebraic Combinatorics | graduate | | D2, A8 | 400 |
| D7 | Extremal Combinatorics | graduate | | D4 | 518 |
| D8 | Additive Combinatorics | graduate | | D7, N8, N16, A3, P5 | 400 |
| D9 | Boolean Functions | graduate | | D4 | 350 |
| D10 | Structural Graph Theory | research | | D7, G5 | 400 |
| D11 | Olympiad Combinatorics | undergraduate | 1 | D1 | 350 |
| D12 | Algorithms | undergraduate | 2 | P1 | 450 |
| D13 | Posets, Lattices and Matroids | graduate | | D2, D3 | 400 |
| D14 | Computational Complexity | graduate | | F5, D4, D12 | 482 |
| D15 | Randomized Algorithms | graduate | | D4, D12, P4 | 400 |
| D16 | Pseudorandomness | graduate | | D5, D14 | 400 |
| D17 | Ramsey Theory | research | | D7 | 350 |
| D18 | Random Graphs | research | | D7, P4 | 400 |
| D19 | Designs and Decompositions | research | | D5, D7 | 350 |
| D20 | Linear Extensions and Order Dimension | research | | D13, D15 | 350 |
| D21 | Higher-Order Fourier Analysis | research | | D8 | 400 |
| D22 | Spectral Graph Theory and Expanders | research | | D16 | 400 |
| D23 | Incidence Geometry and the Polynomial Method | research | | D7, G5 | 350 |
| D24 | Circuit and Proof Complexity | research | | D9, D14 | 400 |
| D25 | Probabilistically Checkable Proofs | research | | D9, D16 | 400 |
| D26 | Fine-Grained Complexity | research | | D14, D15 | 350 |

Totals: 26 volumes, 10,300 pages; by level: undergraduate 7 volumes and 2,800 pages (year 1: 2 volumes, 800 pages; year 2: 3 volumes, 1,250 pages; year 3: 1 volume, 400 pages; year 4: 1 volume, 350 pages), graduate 8 volumes and 3,350 pages, research 11 volumes and 4,150 pages.

## Undergraduate

### D1 Discrete Mathematics

```yaml
code: D1
title: Discrete Mathematics
slug: discrete-mathematics
level: undergraduate
year: 1
prereqs: [F1]
pages: 450
msc: [05A, 05C, 68R]
status: released
```

**Why read it.** Most objects that a computer handles are finite: lists, networks, schedules, codes. This volume teaches you to count them, to solve the recurrences they give, to prove the first theorems on graphs, trees, matchings and colourings, to compute with finite probability, and to say how long an algorithm on them takes. Every later volume of this shelf and of shelf P uses these tools.

**Milestone.** The last chapter of the plan in 05_year_one.md: the analysis of simple algorithms in O-notation, with the master theorem in its simple form proved and Dijkstra's algorithm proved correct.

**Chapters.** See 05_year_one.md.

**Sources.** Lovász, Pelikán and Vesztergombi, Discrete Mathematics: Elementary and Beyond (2003); Graham, Knuth and Patashnik, Concrete Mathematics (2nd ed., 1994); Lehman, Leighton and Meyer, Mathematics for Computer Science (2017).

**Mathlib.** `Mathlib/Combinatorics/Enumerative`, `Mathlib/Combinatorics/Pigeonhole.lean`, `Mathlib/Combinatorics/SimpleGraph` (`Acyclic`, `Connectivity`, `DegreeSum`), `Mathlib/Computability/AkraBazzi`.

### D2 Combinatorics

```yaml
code: D2
title: Combinatorics
slug: combinatorics
level: undergraduate
year: 2
prereqs: [D1, A1]
pages: 400
msc: [05A, 06A]
status: released
```

**Why read it.** D1 taught you to count with bijections, recurrences and simple generating functions. This volume turns those tools into a method: a counting problem becomes an equation for a power series, and you solve the equation, invert it or read its singularities. After it you can count trees, partitions, permutations by their statistics, paths that do not cross and necklaces up to symmetry, and estimate how fast such counts grow.

**Milestone.** The Lagrange inversion formula, with the counts of labelled forests, plane trees and trees with given degrees as its first uses, and a second proof of Cayley's formula n^(n-2) (D1 proves it by Prüfer codes).

**Chapters.** 1 Bijections and sign-reversing involutions; 2 Non-crossing lattice paths and the Lindström-Gessel-Viennot lemma; 3 Permutation statistics: inversions, descents and the Eulerian numbers; 4 q-analogues and the Gaussian binomial coefficients; 5 Partition identities: Euler's pentagonal number theorem and the Jacobi triple product; 6 Rational generating functions and the transfer matrix method; 7 The symbolic method for unlabelled structures; 8 Labelled structures and the exponential formula; 9 Posets, incidence algebras and Möbius inversion; 10 Counting up to symmetry: Burnside's lemma and Pólya's theorem; 11 Asymptotics of coefficients: poles, saddle points and a first look at singularity analysis; 12 Lagrange inversion and the enumeration of trees.

**Sources.** Stanley, Enumerative Combinatorics, Volume 1 (2nd ed., 2012); Flajolet and Sedgewick, Analytic Combinatorics (2009); Wilf, generatingfunctionology (3rd ed., 2006).

**Mathlib.** `Mathlib/Combinatorics/Enumerative` (`Catalan`, `Partition`, `Pentagonal`, `InclusionExclusion`, `IncidenceAlgebra.lean`, `Stirling.lean`, `Bell.lean`), `Mathlib/RingTheory/PowerSeries`, `Mathlib/GroupTheory/GroupAction` for Burnside's lemma.

### D3 Graph Theory

```yaml
code: D3
title: Graph Theory
slug: graph-theory
level: undergraduate
year: 2
prereqs: [D1, A1]
pages: 400
msc: [05C]
status: released
```

**Why read it.** D1 gave you graphs, trees, Hall's theorem, the five colour theorem and Euler's formula. This volume proves the theorems that D1 only states (Tutte, Brooks, the matrix-tree theorem), goes on to connectivity, edge and list colouring, extremal graphs and planarity, and shows how the eigenvalues of a matrix from A1 tell you facts about a graph.

**Milestone.** Kuratowski's theorem: a finite graph is planar if and only if it contains no subdivision of K5 or K3,3.

**Chapters.** 1 Connectivity: blocks, ear decompositions and Menger's theorem; 2 Matchings in general graphs: Tutte's theorem and the Gallai-Edmonds decomposition; 3 Factors and Petersen's theorem; 4 Hamiltonian cycles beyond Dirac: the closure, Chvátal-Erdős and toughness; 5 Vertex colouring: Brooks's theorem, Mycielski's graphs and critical graphs; 6 Edge colouring and Vizing's theorem; 7 List colouring and Thomassen's five choosability theorem; 8 Mantel's and Turán's theorems; 9 Directed graphs and tournaments; 10 Graphs and matrices: the matrix-tree theorem and bounds from eigenvalues; 11 Strongly regular graphs and the friendship theorem; 12 Kuratowski's theorem, with the formal proof of the four colour theorem (Gonthier, 2005) as an epilogue.

**Sources.** Diestel, Graph Theory (5th ed., 2017); Bondy and Murty, Graph Theory (2008); West, Introduction to Graph Theory (2nd ed., 2001).

**Mathlib.** `Mathlib/Combinatorics/SimpleGraph` (`Matching.lean`, `Tutte.lean`, `Hall.lean`, `Coloring`, `Hamiltonian`, `Extremal/Turan.lean`, `AdjMatrix.lean`, `LapMatrix.lean`), `Mathlib/Combinatorics/Hall`; planarity has little support.

### D4 Probabilistic Method

```yaml
code: D4
title: Probabilistic Method
slug: probabilistic-method
level: undergraduate
year: 3
prereqs: [D3, P3]
pages: 400
msc: [05D, 05C, 60C]
status: released
```

**Why read it.** To show that a graph with some property exists, you often cannot build it, but you can choose a graph at random and prove that the property holds with positive probability. This volume teaches that method and its tools (moments, the local lemma, concentration), and it ends with a theorem from 2022 whose proof you can read in full.

**Milestone.** The Park-Pham theorem (2022), which proves the Kahn-Kalai conjecture: the threshold of every monotone property is at most a factor O(log l) above its expectation threshold, where l is the size of a largest minimal element.

**Chapters.** 1 The first moment method: tournaments, property B and the Ramsey bound of D1 seen again; 2 Alterations and deletion; 3 The second moment method; 4 Random graphs G(n, p) and their first thresholds; 5 The Lovász local lemma; 6 Dependent random choice; 7 Exposure martingales and the bounded differences inequality; 8 Janson's inequality and the clique number of G(n, 1/2); 9 Correlation inequalities: Harris, FKG and the four functions theorem; 10 Discrepancy and Spencer's six standard deviations theorem; 11 Derandomization by conditional expectations; 12 Thresholds, spread families and the proof of the Kahn-Kalai conjecture.

**Sources.** Alon and Spencer, The Probabilistic Method (4th ed., 2016); Molloy and Reed, Graph Colouring and the Probabilistic Method (2002); Park and Pham, A proof of the Kahn-Kalai conjecture (J. Amer. Math. Soc., 2024).

**Mathlib.** `Mathlib/Probability/Combinatorics/BinomialRandomGraph` (the definition only), `Mathlib/Probability/Moments`, `Mathlib/Combinatorics/SetFamily` (`HarrisKleitman.lean`, `FourFunctions.lean`); the local lemma and Janson's inequality have little support.

### D5 Coding Theory

```yaml
code: D5
title: Coding Theory
slug: coding-theory
level: undergraduate
year: 4
prereqs: [D2, A5]
pages: 350
msc: [94B, 05B]
status: released
```

**Why read it.** Every phone call, disk and QR code corrects errors with the codes of this volume. You learn how to build codes from finite fields and polynomials, how far they can be pushed (the bounds), and how to decode them fast, up to list decoding beyond half the minimum distance.

**Milestone.** The Guruswami-Sudan algorithm: a Reed-Solomon code of rate R can be list decoded in polynomial time from a fraction 1 - sqrt(R) of errors.

**Chapters.** 1 Codes, distance and the noisy channel; 2 Linear codes and syndrome decoding; 3 Hamming and Golay codes; 4 Bounds: Singleton, Hamming, Plotkin and Gilbert-Varshamov; 5 Finite fields for coding (recall of A5); 6 Cyclic codes; 7 Reed-Solomon and BCH codes; 8 Decoding Reed-Solomon codes: the Berlekamp-Welch algorithm; 9 Reed-Muller codes; 10 Weight enumerators and the MacWilliams identity; 11 Designs from codes: the Assmus-Mattson theorem; 12 Expander codes and linear-time decoding; 13 List decoding: the Sudan and Guruswami-Sudan algorithms.

**Sources.** MacWilliams and Sloane, The Theory of Error-Correcting Codes (1977); Roth, Introduction to Coding Theory (2006); Guruswami, Rudra and Sudan, Essential Coding Theory (book draft, 2023).

**Mathlib.** `Mathlib/InformationTheory/Hamming.lean`, `Mathlib/FieldTheory/Finite`; linear and algebraic codes have little support and are new work in math3-lean.

### D11 Olympiad Combinatorics

```yaml
code: D11
title: Olympiad Combinatorics
slug: olympiad-combinatorics
level: undergraduate
year: 1
prereqs: [D1]
pages: 350
msc: [05A, 05C, 91A]
status: released
```

**Why read it.** Olympiad problems in combinatorics have no formula to look up: each needs an idea. This volume teaches the ideas that solve most of them (invariants, extremal choices, double counting, colourings, games) through about 400 problems from national olympiads and the IMO, with full solutions, so that you learn to find a proof and not only to read one. A strong school student who has read F1 and D1 can read it.

**Milestone.** The Sprague-Grundy theorem: every finite impartial game is equivalent to a Nim heap, so a sum of such games is solved by the nim-sum of their Grundy values.

**Chapters.** 1 How to attack a problem: small cases, patterns and conjectures; 2 Invariants; 3 Monovariants and processes that must stop; 4 The extremal principle; 5 Pigeonhole arguments at olympiad strength; 6 Double counting and incidence matrices; 7 Bijections and combinatorial identities; 8 Colouring and tiling arguments; 9 Graphs in olympiad problems; 10 Combinatorial geometry: convex hulls, general position and lattice points; 11 Constructions and algorithms as proofs; 12 Games, strategy stealing and the Sprague-Grundy theorem.

**Sources.** Engel, Problem-Solving Strategies (1998); Zeitz, The Art and Craft of Problem Solving (2nd ed., 2007); Andreescu and Feng, A Path to Combinatorics for Undergraduates (2004).

**Mathlib.** `Mathlib/Combinatorics/Pigeonhole.lean`, `Mathlib/Combinatorics/Enumerative/DoubleCounting.lean`, `Mathlib/Combinatorics/Tiling`; impartial games and nimbers left Mathlib for the separate CombinatorialGames project, so the Sprague-Grundy chapter has little support in Mathlib itself.

### D12 Algorithms

```yaml
code: D12
title: Algorithms
slug: algorithms
level: undergraduate
year: 2
prereqs: [P1]
pages: 450
msc: [68W, 68Q, 05C]
status: released
```

**Why read it.** An algorithm is a proof that a problem can be solved, together with a bound on the cost. D1 gave you merge sort, Dijkstra, Kruskal and the O-notation; this volume teaches you to design algorithms yourself (divide and conquer, greedy, dynamic programming, flows), to prove them correct and fast with amortized and probabilistic analysis, and to recognise the problems that are probably not solvable fast at all.

**Milestone.** The Cook-Levin theorem: satisfiability is NP-complete, with Karp's reductions that carry hardness to cliques, colourings, Hamiltonian cycles and subset sum.

**Chapters.** 1 The RAM model, invariants and amortized analysis; 2 Sorting and selection: quicksort, heapsort, linear-time selection and the comparison lower bound proved; 3 Divide and conquer: the Akra-Bazzi theorem, fast multiplication and the fast Fourier transform; 4 Data structures: heaps, balanced search trees and hashing; 5 Union-find with path compression and the inverse Ackermann bound; 6 Graph algorithms: strong components, topological order, Bellman-Ford and Floyd-Warshall; 7 Greedy algorithms and exchange arguments; 8 Dynamic programming; 9 Network flows and the max-flow min-cut theorem; 10 String algorithms: Knuth-Morris-Pratt and suffix arrays; 11 Polynomial time, NP and reductions; 12 The Cook-Levin theorem and Karp's reductions.

**Sources.** Cormen, Leiserson, Rivest and Stein, Introduction to Algorithms (4th ed., 2022); Kleinberg and Tardos, Algorithm Design (2005); Erickson, Algorithms (2019).

**Mathlib.** `Mathlib/Computability/AkraBazzi` (the master theorem in general form), `Mathlib/Data/List/Sort.lean`, `Mathlib/Combinatorics/SimpleGraph/Connectivity`; running times and data structures have little support and are new work in math3-lean.

## Graduate

### D6 Algebraic Combinatorics

```yaml
code: D6
title: Algebraic Combinatorics
slug: algebraic-combinatorics
level: graduate
prereqs: [D2, A8]
pages: 400
msc: [05E, 05A, 20C]
status: planned
```

**Why read it.** Young tableaux, symmetric functions and the representations of the symmetric and general linear groups are one subject seen from three sides. This volume teaches the combinatorial side well enough that you can compute characters, tensor products and induced representations by moving boxes in tableaux.

**Milestone.** The Littlewood-Richardson rule, proved by jeu de taquin: the coefficient of s_nu in s_lambda s_mu counts Littlewood-Richardson tableaux, and it is the multiplicity in tensor products of representations of GL_n and in induced representations of symmetric groups.

**Chapters.** 1 Partitions, tableaux and the hook length formula; 2 Symmetric polynomials and the ring of symmetric functions; 3 The classical bases and the Hall inner product; 4 Schur functions: tableaux and alternants; 5 Quasisymmetric functions and P-partitions; 6 The RSK correspondence; 7 Jeu de taquin and the plactic monoid; 8 The Frobenius characteristic map and the characters of S_n; 9 The Murnaghan-Nakayama rule; 10 Schur functions as characters of GL_n; 11 Hall-Littlewood polynomials and the charge statistic; 12 The Littlewood-Richardson rule and its three meanings.

**Recent research.** The shuffle conjecture on diagonal harmonics was proved by Carlsson and Mellit (2018). A proof of the Stanley-Stembridge conjecture on the e-positivity of chromatic symmetric functions of unit interval graphs was posted by Hikita in 2024. Deciding the positivity of Kronecker coefficients is NP-hard (Ikenmeyer, Mulmuley and Walter, 2017), and occurrence obstructions cannot separate the permanent from the determinant in geometric complexity theory (Bürgisser, Ikenmeyer and Panova, 2019). A combinatorial rule for the Kronecker coefficients and for plethysm coefficients is still open, and the question of which such coefficients are counted by a #P function drives a line of work by Pak and coauthors.

**Sources.** Stanley, Enumerative Combinatorics, Volume 2 (1999); Sagan, The Symmetric Group (2nd ed., 2001); Fulton, Young Tableaux (1997).

**Mathlib.** `Mathlib/Combinatorics/Young` (`YoungDiagram.lean`, `SemistandardTableau.lean`), `Mathlib/RingTheory/MvPolynomial/Symmetric` (including `FundamentalTheorem.lean`, `NewtonIdentities.lean`), `Mathlib/RepresentationTheory`; Schur functions and RSK have little support.

### D7 Extremal Combinatorics

```yaml
code: D7
title: Extremal Combinatorics
slug: extremal-combinatorics
level: graduate
prereqs: [D4]
pages: 518
msc: [05D, 05C]
status: released
```

**Why read it.** How many edges can a graph have with no triangle? How large can a family of sets be if any two meet? Extremal combinatorics answers such questions, and its methods (regularity, removal, linear algebra, polynomials, containers) are the toolkit of modern combinatorics that the research volumes of this shelf use.

**Milestone.** The hypergraph container theorem (Balogh, Morris and Samotij; Saxton and Thomason, 2015), with its uses: the number of H-free graphs, and Turán's theorem in random graphs.

**Chapters.** 1 Turán's theorem again: stability and the removal of edges; 2 The Erdős-Stone-Simonovits theorem; 3 Bipartite Turán problems and the Kővári-Sós-Turán bound; 4 Szemerédi's regularity lemma; 5 Counting and removal lemmas; 6 Set systems: Sperner, LYM, Erdős-Ko-Rado and Kruskal-Katona; 7 Sunflowers (D7 recalls the concept `sunflower` and the Erdős-Rado bound from D4 Section 12.6, and does not home them again); 8 The linear algebra method: Fisher's inequality and the Frankl-Wilson theorem; 9 The polynomial method and the cap set problem; 10 Flag algebras; 11 Graph limits and Sidorenko's conjecture; 12 Hypergraph containers.

**Recent research.** The container method (2015) became a standard tool for counting problems in sparse random settings. The cap set problem was solved by Ellenberg and Gijswijt (2017), after Croot, Lev and Pach. Alweiss, Lovett, Wu and Zhang (2021) improved the sunflower bound to (C log k log log k)^k for a fixed number of petals. Rao (2020) and Bell, Chueluecha and Warnke (2021) reached (C log k)^k. Gilmer (2022) proved that some element lies in a constant fraction of the sets of any union-closed family, and several groups improved the constant to (3 - sqrt 5)/2 within weeks. Sidorenko's conjecture is known for many classes of bipartite graphs. As of December 2026 no refereed proof settles it in general; a preprint of OpenAI of September 2026 claims a counterexample with 35 vertices. The Turán density of the complete 3-graph on four vertices is still unknown, and flag algebra computations give the best upper bounds.

**Sources.** Jukna, Extremal Combinatorics (2nd ed., 2011); Zhao, Graph Theory and Additive Combinatorics (2023); Lovász, Large Networks and Graph Limits (2012).

**Mathlib.** `Mathlib/Combinatorics/SimpleGraph/Extremal` (`Turan.lean`, `ErdosStoneSimonovits.lean`, `Zarankiewicz.lean`), `Mathlib/Combinatorics/SimpleGraph/Regularity`, `Mathlib/Combinatorics/SimpleGraph/Triangle` (`Removal.lean`), `Mathlib/Combinatorics/SetFamily` (`LYM.lean`, `KruskalKatona.lean`, `Intersecting.lean`), `Mathlib/Combinatorics/Extremal/RuzsaSzemeredi.lean`; containers and flag algebras have little support.

### D8 Additive Combinatorics

```yaml
code: D8
title: Additive Combinatorics
slug: additive-combinatorics
level: graduate
prereqs: [D7, N8, N16, A3, P5]
pages: 400
msc: [11B, 05D, 11P]
status: planned
```

**Why read it.** If a set of integers has a small sumset, it must look like a progression; if it is dense, it must contain long progressions. This volume proves both kinds of theorem with Fourier analysis, graph theory and ergodic theory, and it ends with a theorem of 2023 whose proof was checked in Lean within weeks of its posting.

**Milestone.** The polynomial Freiman-Ruzsa theorem over F_2^n (Gowers, Green, Manners and Tao, 2023): if |A + A| is at most K|A|, then A is covered by at most 2K^12 cosets of a subgroup of size at most |A|.

**Chapters.** 1 Sumsets and the Cauchy-Davenport theorem; 2 The Plünnecke-Ruzsa inequalities and Ruzsa covering; 3 Approximate groups and the Balog-Szemerédi-Gowers theorem; 4 Fourier analysis on finite abelian groups; 5 Roth's theorem by density increment; 6 Behrend's construction; 7 Bogolyubov's lemma and Freiman's theorem; 8 The sum-product phenomenon; 9 Szemerédi's theorem from the hypergraph removal lemma; 10 Furstenberg's correspondence principle and multiple recurrence; 11 Gowers norms and the U^3 inverse theorem; 12 Entropy methods and the polynomial Freiman-Ruzsa theorem.

**Recent research.** Bloom and Sisask (2020) broke the logarithmic barrier for Roth's theorem, and Kelley and Meka (2023) proved a quasi-polynomial bound for sets without three-term progressions. Gowers, Green, Manners and Tao proved the polynomial Freiman-Ruzsa conjecture over F_2^n and other groups of bounded torsion (2023), and a team led by Tao checked the proof in Lean in about three weeks. Leng, Sah and Sawhney (2024) gave the first quasi-polynomial inverse theorem for all Gowers norms and new bounds for Szemerédi's theorem. The sum-product exponent was raised past Solymosi's 4/3 (2009) by a series of small gains. The polynomial Freiman-Ruzsa conjecture over the integers is open.

**Sources.** Tao and Vu, Additive Combinatorics (2006); Zhao, Graph Theory and Additive Combinatorics (2023); Gowers, Green, Manners and Tao, On a conjecture of Marton (2023).

**Mathlib.** `Mathlib/Combinatorics/Additive` (`PluenneckeRuzsa.lean`, `CauchyDavenport.lean`, `FreimanHom.lean`, `ApproximateSubgroup.lean`, `Energy.lean`, `RuzsaCovering.lean`, `AP/Three/Behrend.lean`, `Corner/Roth.lean`), `Mathlib/Analysis/Fourier/FiniteAbelian`; the PFR proof is formalized in the separate project `teorth/pfr` on GitHub.

### D9 Boolean Functions

```yaml
code: D9
title: Boolean Functions
slug: boolean-functions
level: graduate
prereqs: [D4]
pages: 350
msc: [06E, 68Q, 60C]
status: writing
```

**Why read it.** A Boolean function on n bits has a Fourier expansion, and its coefficients tell you how stable the function is to noise, which bits matter, and how hard the function is to compute or to learn. This volume teaches that analysis and its uses in voting theory, random graphs and complexity.

**Milestone.** The majority is stablest theorem (Mossel, O'Donnell and Oleszkiewicz, 2010), proved by the invariance principle: among functions with small influences, majority is the most stable to noise.

**Chapters.** 1 The Fourier expansion on the cube; 2 Influences and the Poincaré inequality; 3 Degree, sensitivity and Huang's theorem; 4 Noise stability and Arrow's theorem; 5 Testing and learning; 6 Hypercontractivity; 7 The theorems of Kahn, Kalai and Linial and of Friedgut; 8 Sharp thresholds: Russo-Margulis and Friedgut-Kalai; 9 Gaussian space and the invariance principle; 10 Majority is stablest.

**Recent research.** Huang (2019) proved the sensitivity conjecture with a two-page argument on signed adjacency matrices of the cube. Eldan and Gross (2022) proved Talagrand's conjecture on the sum of square roots of influences by stochastic analysis. The Kahn-Kalai conjecture was proved by Park and Pham (2022). Khot, Minzer and Safra (2018) used the analysis of functions on the Grassmann graph to prove the 2-to-2 games theorem. On 29 December 2026 the Fourier entropy-influence conjecture is open. For the Aaronson-Ambainis conjecture there is a claimed proof (Turturean, arXiv 2611.09773, 6 November 2026) that is not refereed.

**Sources.** O'Donnell, Analysis of Boolean Functions (2014); Garban and Steif, Noise Sensitivity of Boolean Functions and Percolation (2014).

**Mathlib.** `Mathlib/Analysis/Fourier/FiniteAbelian`; Boolean Fourier analysis and hypercontractivity have little support.

### D13 Posets, Lattices and Matroids

```yaml
code: D13
title: Posets, Lattices and Matroids
slug: posets-lattices-matroids
level: graduate
prereqs: [D2, D3]
pages: 400
msc: [06A, 06B, 06C, 05B, 52C]
status: writing
```

**Why read it.** A poset is the right setting for chains, antichains and Möbius inversion; a lattice of flats is the right setting for independence in linear algebra and graphs. This volume develops both, and it ends with a theorem that counts the regions cut out by hyperplanes using only the lattice of their intersections.

**Milestone.** Zaslavsky's theorem: an arrangement of hyperplanes in real n-space has (-1)^n chi(-1) regions, where chi is the characteristic polynomial of its intersection poset. If the normals span the space, |chi(1)| of the regions are bounded.

**Chapters.** 1 Chains and antichains: the theorems of Dilworth and Mirsky; 2 Linear extensions and the 1/3-2/3 conjecture; 3 The dimension of a poset; 4 Lattices: distributive, modular and semimodular; 5 Birkhoff's representation theorem for finite distributive lattices; 6 Möbius functions of lattices: the theorems of Weisner and Crapo; 7 Order complexes and Philip Hall's theorem; 8 Matroids: independence, rank, circuits and closure; 9 Geometric lattices and lattices of flats; 10 Minors, duality and representability; 11 The Tutte polynomial and deletion-contraction invariants; 12 Hyperplane arrangements and the characteristic polynomial; 13 Zaslavsky's theorem.

**Recent research.** Adiprasito, Huh and Katz (2018) proved the log-concavity of the coefficients of the characteristic polynomial of every matroid (X11 Combinatorial Hodge Theory). Geelen, Gerards and Whittle announced (2013) a proof of Rota's conjecture that matroids representable over a fixed finite field have finitely many excluded minors; the write-up is in progress. Pokrovskiy (2025) proved an asymptotic form of Rota's basis conjecture. The best refereed constant for the 1/3-2/3 conjecture on linear extensions is that of Brightwell, Felsner and Trotter (1995). Preprints of December 2026 claim a proof of the conjecture (for example arXiv 2612.27594); none was refereed on 2026-12-29, and the volume states it as a conjecture.

**Sources.** Stanley, Enumerative Combinatorics, Volume 1, chapter 3 (2nd ed., 2012); Davey and Priestley, Introduction to Lattices and Order (2nd ed., 2002); Oxley, Matroid Theory (2nd ed., 2011); Stanley, An introduction to hyperplane arrangements (2007).

**Mathlib.** `Mathlib/Order` (`Lattice.lean`, `ModularLattice.lean`, `Birkhoff.lean`, `Atoms`, `Grade.lean`, `Extension/Linear.lean`, `Antichain.lean`), `Mathlib/Combinatorics/Matroid` (`Rank`, `Minor`, `Dual.lean`, `Closure.lean`, `Circuit.lean`), `Mathlib/Combinatorics/Enumerative/IncidenceAlgebra.lean`; Dilworth's theorem, the Tutte polynomial and arrangements have little support.

### D14 Computational Complexity

```yaml
code: D14
title: Computational Complexity
slug: computational-complexity
level: graduate
prereqs: [F5, D4, D12]
pages: 482
msc: [68Q, 03D]
status: released
```

**Why read it.** Complexity theory asks what can be computed with bounded time, space, randomness or interaction, and why some problems resist every algorithm. This volume takes you from Turing machines to the PCP theorem, the result that shows why approximation is often as hard as exact solution.

**Milestone.** The PCP theorem, NP = PCP(log n, 1), by Dinur's gap amplification (2007), and its first consequence: unless P = NP, MAX-3SAT has no polynomial-time approximation scheme.

**Chapters.** 1 Turing machines, time and the hierarchy theorems; 2 P, NP and NP-completeness revisited; 3 Space: Savitch's theorem and the Immerman-Szelepcsényi theorem; 4 The polynomial hierarchy and oracles; 5 Randomized classes: BPP, RP and ZPP; 6 Boolean circuits, P/poly and the Karp-Lipton theorem; 7 Counting: #P, the permanent and Toda's theorem; 8 Quantum computation and BQP; 9 Barriers: relativization, natural proofs and algebrization; 10 Interactive proofs and IP = PSPACE; 11 The PCP theorem by gap amplification; 12 Hardness of approximation.

**Recent research.** Babai (2016) put graph isomorphism in quasi-polynomial time. Raz and Tal (2019) gave an oracle relative to which BQP is not in the polynomial hierarchy. Ji, Natarajan, Vidick, Wright and Yuen (2020) proved MIP* = RE, which answers Tsirelson's problem and the Connes embedding problem in the negative. Cook and Mertz (2024) solved tree evaluation in space O(log n log log n), and Williams (2025) used their method to show that time t can be simulated in space about sqrt(t log t). Huang (2019) proved the sensitivity conjecture. P versus NP, P versus PSPACE and BPP versus P are open.

**Sources.** Arora and Barak, Computational Complexity: A Modern Approach (2009); Goldreich, Computational Complexity: A Conceptual Perspective (2008); Sipser, Introduction to the Theory of Computation (3rd ed., 2012).

**Mathlib.** `Mathlib/Computability` (`TuringMachine`, `TuringMachine/Computable.lean` with polynomial-time computability, `Encoding.lean`, `Reduce.lean`); complexity classes beyond this have little support.

### D15 Randomized Algorithms

```yaml
code: D15
title: Randomized Algorithms
slug: randomized-algorithms
level: graduate
prereqs: [D4, D12, P4]
pages: 400
msc: [68W, 68Q, 60J]
status: writing
```

**Why read it.** Coin flips make many algorithms simpler and faster: hashing, sketching, testing identities, sampling. This volume teaches the probabilistic analysis of such algorithms and leads you to a problem where randomness is the only known road to an efficient answer: approximating the permanent.

**Milestone.** The fully polynomial randomized approximation scheme for the permanent of a matrix with nonnegative entries (Jerrum, Sinclair and Vigoda, 2004). It is built on the equivalence of approximate counting and sampling, on a Markov chain on perfect and near-perfect matchings with weights on the holes, on canonical paths for that chain, and on annealing from the complete bipartite graph.

**Chapters.** 1 Las Vegas and Monte Carlo: minimum cuts by contraction; 2 Balls into bins and the power of two choices; 3 Hashing: universal, perfect and cuckoo hashing; 4 Fingerprints and polynomial identity testing; 5 Random walks on graphs: hitting times, cover times and electrical networks; 6 Streaming and sketching; 7 Dimension reduction and nearest neighbour search; 8 The algorithmic local lemma: entropy compression, resampling and exact sampling; 9 Markov chain Monte Carlo: the Metropolis rule and Glauber dynamics, with the coupling and conductance bounds of P4; 10 Approximate counting and its equivalence with sampling; 11 Canonical paths and the matching chain; 12 Approximating the permanent.

**Recent research.** Moser and Tardos (2010) made the local lemma algorithmic (D4 proves it), and Guo, Jerrum and Liu (2019) turned resampling into exact sampling. Anari, Liu and Oveis Gharan (2020) introduced spectral independence, which gave fast mixing of Glauber dynamics for the hardcore model below the uniqueness threshold; Sly (2010) had shown that approximate counting is hard beyond it, and Chen, Chen, Yin and Zhang (2025) proved polynomial mixing at the threshold. Anari, Liu, Oveis Gharan and Vinzant (2019) proved the Mihail-Vazirani conjecture on the bases-exchange walk and counted bases of matroids approximately. Chen, Feng, Ju and Miao (2025) showed that the chain of Jerrum and Sinclair on matchings mixes in about Δ²m steps, up to factors of log. Preprints of 2026 claim faster schemes for the permanent of 0-1 matrices (arXiv 2608.26599 and 2609.20717) and a scheme for the number of perfect matchings of every graph (a preprint of OpenAI of September 2026); none was refereed on 2026-12-29. Derandomizing polynomial identity testing is open on 2026-12-29.

**Sources.** Motwani and Raghavan, Randomized Algorithms (1995); Mitzenmacher and Upfal, Probability and Computing (2nd ed., 2017); Jerrum, Counting, Sampling and Integrating: Algorithms and Complexity (2003).

**Mathlib.** `Mathlib/Probability/ProbabilityMassFunction` (the monad of finite distributions, a base for randomized programs), `Mathlib/LinearAlgebra/Matrix/Permanent.lean`; the analysis of randomized algorithms has little support.

### D16 Pseudorandomness

```yaml
code: D16
title: Pseudorandomness
slug: pseudorandomness
level: graduate
prereqs: [D5, D14]
pages: 400
msc: [68Q, 05C, 94B]
status: planned
```

**Why read it.** Expander graphs, randomness extractors, list-decodable codes and pseudorandom generators look like four subjects, but they are one object seen four ways. This volume shows the link, and it uses expanders to settle a question about memory: you can decide whether two vertices of a graph are connected with logarithmic space.

**Milestone.** Reingold's theorem SL = L (2008): undirected s-t connectivity is decidable in deterministic logarithmic space, by the zig-zag product.

**Chapters.** 1 What randomness buys in computation; 2 Limited independence and small-bias spaces; 3 Expander graphs: spectral, vertex and edge expansion; 4 Random walks on expanders and error reduction; 5 Explicit expanders: Margulis graphs and the zig-zag product; 6 List-decodable codes as pseudorandom objects; 7 Randomness extractors; 8 Extractors from codes: Trevisan's construction; 9 Pseudorandom generators and the hybrid argument; 10 Hardness versus randomness: the Nisan-Wigderson generator; 11 Pseudorandom generators for space-bounded computation; 12 Undirected connectivity in logarithmic space.

**Recent research.** Chattopadhyay and Zuckerman (2016) built explicit two-source extractors for polylogarithmic min-entropy and, from them, explicit Ramsey graphs far better than earlier ones; later work brought the entropy close to optimal. Ta-Shma (2017) built explicit small-bias codes of near-optimal rate. Locally testable codes with constant rate, distance and locality (2022) came from high-dimensional expanders and square Cayley complexes. Whether BPP = P without hardness assumptions is open. As of December 2026 no refereed proof is known of BPL = L; a preprint of OpenAI of September 2026 claims one.

**Sources.** Vadhan, Pseudorandomness (2012); Hoory, Linial and Wigderson, Expander graphs and their applications (Bull. Amer. Math. Soc., 2006).

**Mathlib.** `Mathlib/Combinatorics/SimpleGraph/AdjMatrix.lean`, `Mathlib/Combinatorics/SimpleGraph/LapMatrix.lean`, `Mathlib/Analysis/Matrix/Spectrum.lean`; expanders, extractors and generators have little support.

## Research

### D10 Structural Graph Theory

```yaml
code: D10
title: Structural Graph Theory
slug: structural-graph-theory
level: research
prereqs: [D7, G5]
pages: 400
msc: [05C]
status: planned
```

**Why read it.** Which graphs are excluded is a strong hint about what a graph looks like. This volume follows the two great structure programs, for induced subgraphs (perfect graphs, chi-boundedness, Erdős-Hajnal) and for minors (treewidth, surfaces, the structure theorem), to the point where you can read the papers of 2020 to 2026.

**Milestone.** The Robertson-Seymour theorem: finite graphs are well-quasi-ordered by the minor relation, so every minor-closed class is defined by finitely many excluded minors; the structure of the proof is given from the graph minor structure theorem.

**Chapters.** 1 Perfect graphs and the weak perfect graph theorem; 2 The strong perfect graph theorem, in outline; 3 Chi-boundedness; 4 The Erdős-Hajnal conjecture; 5 Tree decompositions and treewidth; 6 Brambles and the excluded grid theorem; 7 Graphs on surfaces; 8 The graph minor structure theorem; 9 Hadwiger's conjecture and the bounds on it; 10 Algorithms from structure: Courcelle's theorem, twin-width and minor testing; 11 Well-quasi-ordering and the Robertson-Seymour theorem.

**Recent research.** Chekuri and Chuzhoy (2016) proved the excluded grid theorem with polynomial bounds. Norin, Postle and Song (2019) broke the t sqrt(log t) barrier for Hadwiger's conjecture, and Delcourt and Postle (2021) improved the bound to O(t log log t). Bonnet, Kim, Thomassé and Watrigant (2020) introduced twin-width, which unifies many tractable classes. Dujmović, Joret, Micek, Morin, Ueckerdt and Wood (2020) proved the product structure theorem for planar graphs and solved the queue number problem with it. Nguyen, Scott and Seymour proved the Erdős-Hajnal conjecture for graphs with no induced five-vertex path (2023). Briański, Davies and Walczak (2023) found chi-bounded classes that are not polynomially chi-bounded. An almost-linear-time algorithm for minor testing appeared in 2024. The Erdős-Hajnal conjecture is open. As of December 2026 no refereed proof settles Hadwiger's conjecture; a preprint of OpenAI of September 2026 claims counterexamples.

**Sources.** Diestel, Graph Theory (5th ed., 2017), chapters 7 and 12; Scott and Seymour, A survey of chi-boundedness (J. Graph Theory, 2020); Robertson and Seymour, Graph Minors I to XXIII (J. Combin. Theory Ser. B, 1983 to 2012).

**Mathlib.** Little support: `Mathlib/Combinatorics/SimpleGraph` has colourings, cliques and subgraphs but no minors or tree decompositions.

### D17 Ramsey Theory

```yaml
code: D17
title: Ramsey Theory
slug: ramsey-theory
level: research
prereqs: [D7]
pages: 350
msc: [05D, 05C]
status: planned
```

**Why read it.** Ramsey's theorem says that complete disorder is impossible, but the size at which order must appear is one of the hardest questions in combinatorics. For 75 years the bound 4^k for the diagonal Ramsey number did not move by an exponential factor; this volume brings you to the 2023 proof that it does.

**Milestone.** The exponential improvement of the diagonal Ramsey bound (Campos, Griffiths, Morris and Sahasrabudhe, 2023): R(k, k) is at most (4 - epsilon)^k for some epsilon > 0, by the book algorithm.

**Chapters.** 1 From D1 to the open problems: the Erdős-Szekeres bound and Erdős's random bound; 2 Arithmetic Ramsey theory: van der Waerden, Hales-Jewett and Rado; 3 Small Ramsey numbers and computer searches; 4 Hypergraph Ramsey numbers and the stepping-up lemma; 5 Ramsey numbers of sparse graphs and the Burr-Erdős conjecture; 6 Ramsey multiplicity and Goodman's bound; 7 Multicolour Ramsey numbers; 8 R(3, k): the triangle-free process and Shearer's bound; 9 R(4, k) and pseudorandom constructions; 10 The random lower bound and why it has stood since 1947; 11 The book algorithm; 12 The exponential improvement of the diagonal bound.

**Recent research.** Campos, Griffiths, Morris and Sahasrabudhe (2023) proved R(k, k) at most (4 - epsilon)^k, and later work in 2024 raised epsilon. Mattheus and Verstraete (2024) proved that R(4, t) grows as t^3 up to logarithmic factors. Conlon and Ferber (2021) improved the lower bound for multicolour diagonal Ramsey numbers, with further gains by Wigderson and by Sawin. Lee (2017) proved the Burr-Erdős conjecture on graphs of bounded degeneracy. For R(3, k) the triangle-free process (Bohman and Keevash; Fiz Pontiveros, Griffiths and Morris) gave a lower bound within a factor 4 of Shearer's upper bound. Angeltveit and McKay (2024) proved R(5, 5) at most 46 by computer. The lower bound sqrt(2)^k for R(k, k) has not been improved by an exponential factor since Erdős (1947).

**Sources.** Graham, Rothschild and Spencer, Ramsey Theory (2nd ed., 1990); Conlon, Fox and Sudakov, Recent developments in graph Ramsey theory (Surveys in Combinatorics, 2015); Campos, Griffiths, Morris and Sahasrabudhe, An exponential improvement for diagonal Ramsey (2023).

**Mathlib.** `Mathlib/Combinatorics/HalesJewett.lean`, `Mathlib/Combinatorics/Hindman.lean`, `Mathlib/Combinatorics/SimpleGraph/Coloring/EdgeLabeling.lean`; graph Ramsey numbers have little support.

### D18 Random Graphs

```yaml
code: D18
title: Random Graphs
slug: random-graphs
level: research
prereqs: [D7, P4]
pages: 400
msc: [05C, 60C, 68Q]
status: planned
```

**Why read it.** A random graph is the simplest model of a large network, and it shows sharp phase transitions: a giant component, connectivity and Hamilton cycles all appear suddenly. This volume takes you from the classical thresholds to the questions of statistics and computing on random structures: when can you find hidden communities, and when does a random formula stop being satisfiable?

**Milestone.** The Kesten-Stigum threshold for the stochastic block model with two communities (Mossel, Neeman and Sly; Massoulié): the communities can be detected better than chance if and only if (a - b)^2 > 2(a + b).

**Chapters.** 1 G(n, p), G(n, m) and thresholds revisited; 2 Small subgraphs and Poisson approximation; 3 The giant component and branching processes; 4 Connectivity, hitting times and perfect matchings; 5 Hamilton cycles and Pósa rotations; 6 Spread measures and spanning structures at the expectation threshold; 7 The chromatic number of G(n, 1/2): concentration and non-concentration; 8 Random regular graphs and the configuration model; 9 Sharp thresholds and random k-SAT; 10 The cavity method and the satisfiability threshold for large k; 11 Belief propagation on trees and the reconstruction problem; 12 The stochastic block model and the Kesten-Stigum threshold.

**Recent research.** Frankston, Kahn, Narayanan and Park (2021) proved the fractional expectation threshold conjecture, and Park and Pham (2022) proved the Kahn-Kalai conjecture and Talagrand's selector process conjecture. Ding, Sly and Sun (2015) determined the satisfiability threshold of random k-SAT for large k. Heckel (2021) proved that, for some n, the chromatic number of G(n, 1/2) is not concentrated on fewer than n^(1/4 - epsilon) values, and Heckel and Riordan raised this to n^(1/2 - epsilon). The detection threshold of the stochastic block model was settled between 2014 and 2018 by Mossel, Neeman and Sly and by Massoulié, and the case of more communities led to computational and statistical gaps. Bordenave (2020) gave a new proof of Friedman's theorem that random regular graphs are almost Ramanujan.

**Sources.** Janson, Łuczak and Ruciński, Random Graphs (2000); Frieze and Karoński, Introduction to Random Graphs (2016); Abbe, Community detection and stochastic block models (Found. Trends Commun. Inf. Theory, 2018).

**Mathlib.** `Mathlib/Probability/Combinatorics/BinomialRandomGraph` (the definition only); little support beyond it.

### D19 Designs and Decompositions

```yaml
code: D19
title: Designs and Decompositions
slug: designs-and-decompositions
level: research
prereqs: [D5, D7]
pages: 350
msc: [05B, 05C]
status: planned
```

**Why read it.** Can the triples of a set be arranged so that every pair lies in exactly one? Can the edges of a complete graph be split into copies of a given tree? Questions of this kind were open for 150 years, and from 2014 a mix of randomness and absorption answered many of them. This volume teaches those methods.

**Milestone.** The existence of designs (Keevash, 2014; a second proof by Glock, Kühn, Lo and Osthus by iterative absorption): for fixed q, r and k, every large enough set whose size satisfies the divisibility conditions carries a Steiner system and, more generally, a design with these parameters.

**Chapters.** 1 Designs, Steiner systems and Kirkman's schoolgirls; 2 Algebraic constructions: finite geometries and difference sets; 3 Fisher's inequality and the Bruck-Ryser-Chowla theorem; 4 Latin squares and transversals; 5 The Rödl nibble and approximate designs; 6 Random greedy processes; 7 The absorption method; 8 Ringel's conjecture and packing trees; 9 Transversals in Latin squares: the Ryser-Brualdi-Stein conjecture; 10 Iterative absorption and graph decompositions; 11 High-girth Steiner triple systems; 12 The existence of designs.

**Recent research.** Keevash (2014) proved the existence conjecture for designs, and Glock, Kühn, Lo and Osthus gave a proof by iterative absorption. Montgomery, Pokrovskiy and Sudakov (2021) proved Ringel's conjecture for large n. Glock, Joos, Kim, Kühn and Osthus (2021) solved the Oberwolfach problem for large n. Kang, Kelly, Kühn, Methuku and Osthus (2023) proved the Erdős-Faber-Lovász conjecture for large n. Kwan, Sah, Sawhney and Simkin (2022) proved Erdős's conjecture on Steiner triple systems of high girth. Simkin (2021) found the asymptotics of the number of n-queens configurations. Montgomery (2023) proved that every large Latin square of order n has a partial transversal of size n - 1.

**Sources.** Colbourn and Dinitz (eds.), Handbook of Combinatorial Designs (2nd ed., 2007); Keevash, The existence of designs (2014); Glock, Kühn, Lo and Osthus, The existence of designs via iterative absorption (Mem. Amer. Math. Soc., 2023).

**Mathlib.** `Mathlib/Combinatorics/Design/Defs.lean`, `Mathlib/Combinatorics/Hypergraph/Basic.lean`; little support beyond the definitions.

### D20 Linear Extensions and Order Dimension

```yaml
code: D20
title: Linear Extensions and Order Dimension
slug: linear-extensions-and-dimension
level: research
prereqs: [D13, D15]
pages: 350
msc: [06A, 05A, 68Q, 52A]
status: planned
```

**Why read it.** A finite poset is the simplest structure of incomplete information: some pairs are compared, others are not. How many ways are there to complete it to a total order, how fast can you sample one, how many comparisons finish the sort, and how many total orders are needed to describe it? This volume follows these questions to work of 2013 to 2025, where convex geometry and complexity theory meet.

**Milestone.** Stanley's inequality and its equality cases: the number N_k of linear extensions that put a fixed element in position k is log-concave in k (Stanley, 1981, by the Alexandrov-Fenchel inequality), and the cases of equality are those found by Shenfeld and van Handel (2023).

**Chapters.** 1 Counting linear extensions is #P-complete; 2 Sampling linear extensions and approximate counting; 3 Sorting under partial information; 4 Correlation inequalities for linear extensions: the XYZ inequality; 5 Dimension theory: the theorems of Dushnik-Miller and Hiraguchi; 6 Dimension and the cover graph: planarity and treewidth; 7 Local and Boolean dimension; 8 Antichains in the Boolean lattice and the Dedekind numbers; 9 Mixed volumes and the Alexandrov-Fenchel inequality, as far as needed; 10 Stanley's inequality; 11 Equality cases of Stanley's inequality.

**Recent research.** Cardinal, Fiorini, Joret, Jungers and Munro (2013) gave a polynomial algorithm for sorting under partial information with a number of comparisons within a constant factor of the information bound. Streib and Trotter (2014) proved that posets of bounded height with planar cover graphs have bounded dimension, and Joret, Micek, Milans, Trotter, Walczak and Wang (2016) extended this to cover graphs of bounded treewidth. Shenfeld and van Handel (2023) found the extremals of the Alexandrov-Fenchel inequality for polytopes and with them the equality cases of Stanley's inequality, and Chan and Pak (2023) showed that the equality cases of some Stanley-type inequalities cannot be described in the polynomial hierarchy unless it collapses. The ninth Dedekind number, the number of antichains in the Boolean lattice on nine elements, was computed in 2023 by two independent groups. The 1/3-2/3 conjecture is open.

**Sources.** Trotter, Combinatorics and Partially Ordered Sets: Dimension Theory (1992); Stanley, Two combinatorial applications of the Aleksandrov-Fenchel inequalities (J. Combin. Theory Ser. A, 1981); Shenfeld and van Handel, The extremals of the Alexandrov-Fenchel inequality for convex polytopes (Acta Math., 2023).

**Mathlib.** `Mathlib/Order/Extension/Linear.lean`, `Mathlib/Order/Antichain.lean`; linear extension counts and dimension have little support.

### D21 Higher-Order Fourier Analysis

```yaml
code: D21
title: Higher-Order Fourier Analysis
slug: higher-order-fourier-analysis
level: research
prereqs: [D8]
pages: 400
msc: [11B, 05D, 37A]
status: planned
```

**Why read it.** Fourier analysis counts three-term progressions, but it cannot see four-term ones: for those you need quadratic and higher phases, which live on nilmanifolds. This volume builds that theory and uses it to count solutions of linear equations in the primes.

**Milestone.** Linear equations in primes (Green and Tao, 2010, with the inverse theorem of Green, Tao and Ziegler, 2012 and the Möbius-nilsequences theorem): every finite-complexity system of linear forms takes prime values at all coordinates the number of times predicted by the Hardy-Littlewood heuristic.

**Chapters.** 1 Why linear Fourier analysis fails for four-term progressions; 2 Gowers norms and the generalized von Neumann theorem; 3 The U^3 inverse theorem and quadratic Fourier analysis; 4 Nilsequences and nilmanifolds; 5 The inverse theorem for all Gowers norms; 6 Arithmetic regularity and counting lemmas; 7 Quantitative bounds for Szemerédi's theorem; 8 Three-term progressions: the bounds of Bloom and Sisask and of Kelley and Meka; 9 Polynomial progressions; 10 Pseudorandom majorants, transference and the Green-Tao theorem; 11 The Möbius function and nilsequences; 12 Linear equations in primes.

**Recent research.** Green, Tao and Ziegler (2012) proved the inverse theorem for all Gowers norms, which completed the program of linear equations in primes. Manners (2018) gave the first inverse theorem for all Gowers norms with explicit bounds, and Leng, Sah and Sawhney (2024) gave quasi-polynomial bounds and with them improved bounds for Szemerédi's theorem for all progression lengths. Kelley and Meka (2023) proved a quasi-polynomial bound for three-term progressions. Peluse (2020) proved power-saving bounds for polynomial progressions with distinct degrees. Tao (2016) proved the logarithmic Chowla conjecture for two-point correlations and with it the Erdős discrepancy problem. The right bounds for four-term progressions are open.

**Sources.** Tao, Higher Order Fourier Analysis (2012); Green and Tao, Linear equations in primes (Ann. of Math., 2010); Host and Kra, Nilpotent Structures in Ergodic Theory (2018).

**Mathlib.** `Mathlib/Combinatorics/Additive/AP`, `Mathlib/Combinatorics/Additive/Corner`; Gowers norms and nilsequences have little support.

### D22 Spectral Graph Theory and Expanders

```yaml
code: D22
title: Spectral Graph Theory and Expanders
slug: spectral-graph-theory
level: research
prereqs: [D16]
pages: 400
msc: [05C, 15A, 46L, 68R]
status: planned
```

**Why read it.** The eigenvalues of a graph control how fast random walks mix, how well the graph can be cut and how far it is from random. This volume follows spectral graph theory from Cheeger's inequality to the method of interlacing polynomials, which solved the Kadison-Singer problem of operator theory in 2013.

**Milestone.** The solution of the Kadison-Singer problem (Marcus, Spielman and Srivastava, 2015): Weaver's conjecture KS_2 holds, proved by interlacing families and the multivariate barrier method.

**Chapters.** 1 The Laplacian and its quadratic form; 2 Cheeger's inequality; 3 Eigenvalue interlacing and the Alon-Boppana bound; 4 Ramanujan graphs: the Lubotzky-Phillips-Sarnak construction; 5 Friedman's theorem: random regular graphs are almost Ramanujan; 6 Electrical networks and effective resistance; 7 Spectral sparsification; 8 Laplacian solvers in nearly linear time; 9 Real stable polynomials and interlacing families; 10 Bipartite Ramanujan graphs of every degree; 11 High-dimensional expanders; 12 The Kadison-Singer problem.

**Recent research.** Marcus, Spielman and Srivastava (2015) built bipartite Ramanujan graphs of every degree and solved the Kadison-Singer problem. Batson, Spielman and Srivastava (2012) proved that every graph has a spectral sparsifier with a linear number of edges. Bordenave (2020) gave a new proof of Friedman's theorem. Anari, Liu, Oveis Gharan and Vinzant (2019) used high-dimensional expanders to prove the Mihail-Vazirani conjecture. Huang (2019) proved the sensitivity conjecture through the spectrum of a signed cube. High-dimensional expanders gave locally testable codes with constant rate, distance and locality and good quantum LDPC codes (2022). As of December 2026 no refereed construction is known of explicit Ramanujan graphs of every degree that are not bipartite; a preprint of OpenAI of September 2026 claims one.

**Sources.** Spielman, Spectral and Algebraic Graph Theory (book draft, 2019); Chung, Spectral Graph Theory (1997); Lubotzky, High dimensional expanders (Proc. ICM, 2018).

**Mathlib.** `Mathlib/Combinatorics/SimpleGraph/LapMatrix.lean`, `Mathlib/Combinatorics/SimpleGraph/AdjMatrix.lean`, `Mathlib/Analysis/Matrix/Spectrum.lean`, `Mathlib/LinearAlgebra/Matrix/Hermitian.lean`; interlacing families have little support.

### D23 Incidence Geometry and the Polynomial Method

```yaml
code: D23
title: Incidence Geometry and the Polynomial Method
slug: polynomial-method
level: research
prereqs: [D7, G5]
pages: 350
msc: [52C, 05D, 05B]
status: planned
```

**Why read it.** How many distinct distances must n points in the plane determine? How many incidences can n points and n lines have? Polynomials that vanish on the configuration answer such questions, and the method solved Erdős's distinct distances problem and the finite field Kakeya problem. This volume teaches the method from its simplest case to its main theorem.

**Milestone.** The distinct distances theorem (Guth and Katz, 2015): n points in the plane determine at least c n / log n distinct distances, by the Elekes-Sharir framework and polynomial partitioning in R^3.

**Chapters.** 1 The Szemerédi-Trotter theorem and the crossing lemma; 2 Unit distances and distinct distances: the problems of Erdős; 3 Dvir's proof of the finite field Kakeya conjecture; 4 Slice rank and the cap set problem revisited; 5 The joints problem; 6 Polynomial partitioning; 7 The real algebraic geometry that is needed: Bézout and Milnor-Thom; 8 Incidences in three dimensions; 9 The Elekes-Sharir framework; 10 Lines in R^3: the Guth-Katz incidence bound; 11 The distinct distances theorem.

**Recent research.** Dvir (2009) proved the finite field Kakeya conjecture with a short polynomial argument. Guth and Katz solved the joints problem (2010) and the Erdős distinct distances problem (2015). Ellenberg and Gijswijt (2017) solved the cap set problem. Suk (2017) proved that the Erdős-Szekeres number for convex n-gons is 2^(n + o(n)). Cohen, Pohoata and Zakharov (2023) improved the upper bound in Heilbronn's triangle problem. Wang and Zahl (2025) proved the Kakeya conjecture in R^3. Tóth (2015) proved the Szemerédi-Trotter theorem over the complex numbers with the same exponents as over the real numbers. In May 2026 OpenAI announced a counterexample to the Erdős unit distance conjecture (`openai2026d`), and Alon and others explained the construction in a preprint (`alonbloom2026`). A preprint of OpenAI of September 2026 claims an upper bound with an exponent below 4/3 (`openai2026c`). As of December 2026 these three texts are not refereed.

**Sources.** Guth, Polynomial Methods in Combinatorics (2016); Matoušek, Lectures on Discrete Geometry (2002); Pach and Agarwal, Combinatorial Geometry (1995).

**Mathlib.** `Mathlib/Combinatorics/Nullstellensatz.lean` (Alon's combinatorial Nullstellensatz), `Mathlib/Combinatorics/SimpleGraph/UnitDistance`, `Mathlib/Analysis/Convex/Radon.lean`; polynomial partitioning has little support.

### D24 Circuit and Proof Complexity

```yaml
code: D24
title: Circuit and Proof Complexity
slug: circuit-and-proof-complexity
level: research
prereqs: [D9, D14]
pages: 400
msc: [68Q, 03F, 94C]
status: planned
```

**Why read it.** To prove P different from NP you must show that some function needs large circuits, and after 70 years the best general lower bound is linear. This volume shows what we can prove (lower bounds for restricted circuits, formulas and proof systems), why the known methods stop (the barriers), and the route that gave the strongest results since 2010: turning faster algorithms into lower bounds.

**Milestone.** Williams's theorem (2011): NEXP does not have polynomial-size ACC^0 circuits, proved from a faster-than-brute-force algorithm for ACC^0 satisfiability.

**Chapters.** 1 Boolean circuits and Shannon's counting bound; 2 Formula lower bounds: Subbotovskaya, Khrapchenko and Andreev; 3 Constant-depth circuits and Håstad's switching lemma; 4 Razborov-Smolensky: lower bounds for AC^0 with parity gates; 5 Monotone circuits and Razborov's clique bound; 6 Communication complexity and the Karchmer-Wigderson game; 7 Proof systems: resolution and the Cook-Reckhow program; 8 Lower bounds for resolution and cutting planes; 9 Algebraic circuits: VP, VNP and Valiant's conjecture; 10 Lower bounds for constant-depth algebraic circuits; 11 Natural proofs and the other barriers; 12 From algorithms to lower bounds: NEXP is not in ACC^0.

**Recent research.** Williams (2011) proved NEXP not in ACC^0, and Murray and Williams (2018) extended it to NQP. Limaye, Srinivasan and Tavenas (2021) proved the first superpolynomial lower bounds for constant-depth algebraic circuits over fields of characteristic zero. Chen, Hirahara and Ren, and then Li (2023), proved that symmetric exponential time needs circuits of near-maximum size. Atserias and Müller (2019) proved that automating resolution is NP-hard. Oliveira and Santhanam (2018) found hardness magnification: weak lower bounds for some problems would imply strong ones. Superpolynomial lower bounds for general Boolean circuits, and for Frege proofs, are open. As of December 2026 no refereed proof is known of Valiant's conjecture that VP and VNP differ; a preprint of OpenAI of November 2026 claims one over every field.

**Sources.** Jukna, Boolean Function Complexity (2012); Krajíček, Proof Complexity (2019); Saptharishi and others, A selection of lower bounds for arithmetic circuits (online survey, updated to 2021).

**Mathlib.** Little support: `Mathlib/Computability` has Turing machines but no circuits or proof systems.

### D25 Probabilistically Checkable Proofs

```yaml
code: D25
title: Probabilistically Checkable Proofs
slug: probabilistically-checkable-proofs
level: research
prereqs: [D9, D16]
pages: 400
msc: [68Q, 68W, 94B]
status: planned
```

**Why read it.** A proof can be written so that a verifier who reads three random bits of it catches any error with good probability. This fact, the PCP theorem, explains why so many optimization problems are hard to approximate. This volume builds PCPs from codes, tests and expanders and brings you to the 2-to-2 games theorem and the Unique Games Conjecture.

**Milestone.** The 2-to-2 games theorem (Khot, Minzer and Safra, 2018, after Dinur, Khot, Kindler and Minzer): it is NP-hard to tell a 2-to-2 game of value near 1 from one of value near 0, which is the imperfect-completeness form of the 2-to-2 conjecture, proved by expansion of the Grassmann graph.

**Chapters.** 1 Proofs, verifiers and constraint satisfaction; 2 Linearity testing and the Hadamard PCP; 3 Low-degree testing and the Reed-Muller PCP; 4 Composition of proofs; 5 Gap amplification; 6 Locally testable codes with constant rate, distance and locality; 7 Parallel repetition; 8 The long code and Håstad's 3-bit PCP; 9 Label cover and hardness of approximation; 10 The Unique Games Conjecture; 11 Semidefinite programs and Raghavendra's theorem; 12 The 2-to-2 games theorem.

**Recent research.** Arora, Barak and Steurer (2010) gave a subexponential algorithm for Unique Games. Khot, Minzer and Safra (2018) proved the 2-to-2 games theorem. Ji, Natarajan, Vidick, Wright and Yuen (2020) proved MIP* = RE. Dinur, Evra, Livne, Lubotzky and Mozes, and Panteleev and Kalachev (2022), built locally testable codes with constant rate, distance and locality. Gap-ETH gave tight inapproximability results in parameterized complexity. PCPs of linear size with constant queries are open. As of December 2026 no refereed proof is known of the Unique Games Conjecture; a preprint of OpenAI of September 2026 claims one.

**Sources.** Arora and Barak, Computational Complexity (2009), chapters 11, 18 and 22; Dinur, The PCP theorem by gap amplification (J. ACM, 2007); Khot, On the Unique Games Conjecture (Proc. CCC, 2010).

**Mathlib.** Little support.

### D26 Fine-Grained Complexity

```yaml
code: D26
title: Fine-Grained Complexity
slug: fine-grained-complexity
level: research
prereqs: [D14, D15]
pages: 350
msc: [68Q, 68W, 68R]
status: planned
```

**Why read it.** P is too coarse for practice: an n^2 algorithm and an n^1.5 algorithm differ by a factor of a thousand on a million inputs. Fine-grained complexity asks for the exact exponent of each problem, proves the best algorithms (for flows and shortest paths, almost linear since 2022), and links the problems that resist improvement through a small set of conjectures.

**Milestone.** The subcubic equivalences of Vassilevska Williams and Williams (2010, J. ACM 2018): all-pairs shortest paths, negative triangle detection, the min-plus product and several other problems either all have truly subcubic algorithms or none does.

**Chapters.** 1 Exponents of problems: what is known; 2 Matrix multiplication as a black box: what the exponent omega gives (its theory is in A28); 3 Triangles and all-pairs shortest paths; 4 Shortest paths with negative weights in near-linear time; 5 Maximum flow in almost-linear time; 6 SETH and the orthogonal vectors problem; 7 Edit distance and longest common subsequence; 8 3SUM and its reductions in geometry; 9 Dynamic problems and the OMv conjecture; 10 Parameterized complexity and the exponential time hypothesis; 11 The subcubic equivalences.

**Recent research.** Backurs and Indyk (2015) showed that edit distance has no strongly subquadratic algorithm unless SETH fails. Chen, Kyng, Liu, Peng, Probst Gutenberg and Sachdeva (2022) computed maximum flows in almost-linear time. Bernstein, Nanongkai and Wulff-Nilsen (2022) computed single-source shortest paths with negative weights in near-linear time. Duan, Mao, Mao, Shu and Yin (2025) broke the sorting barrier for directed single-source shortest paths. The bound on omega was lowered below 2.372 by work of 2023 and 2024. As of December 2026 no refereed proof settles whether omega = 2 or whether SETH holds. A preprint of OpenAI of October 2026 claims that ETH is false, and then SETH is false too. Another, of November 2026, claims omega = 9/4.

**Sources.** Vassilevska Williams, On some fine-grained questions in algorithms and complexity (Proc. ICM, 2018); Cygan and others, Parameterized Algorithms (2015).

**Mathlib.** Little support.

## Coverage

| MSC2020 class | Graduate volumes | Research volumes |
| --- | --- | --- |
| 05 Combinatorics | D6 (05E, 05A), D7 (05D, 05C), D8 (05D), D13 (05B), D16 (05C) | D10 (05C), D17 (05D), D18 (05C), D19 (05B), D20 (05A), D21 (05D), D22 (05C), D23 (05D, 05B) |
| 06 Order, lattices, ordered algebraic structures (combinatorial side) | D9 (06E), D13 (06A, 06B, 06C) | D20 (06A) |
| 68 Computer science (theory: 68Q, 68R, 68W) | D14 (68Q), D15 (68W, 68Q), D16 (68Q) | D18 (68Q), D22 (68R), D24 (68Q), D25 (68Q, 68W), D26 (68Q, 68W, 68R) |

Additive combinatorics is covered from the combinatorial side by D8 and D21 (11B, 11P); shelf T may also list them in its coverage. Discrete geometry (52C) is covered by D13 and D23.

## Changes from the first roadmap

- **Re-levelled.** D1 stays undergraduate year 1. D2 and D3 (old level 2) become undergraduate year 2. D4 (old level 3) becomes undergraduate year 3, and its prerequisite P1 becomes P3, read earlier in the same year: chapter 7 uses martingales, whose home is P3, and P1 does not have them. D5 (old level 3) becomes undergraduate year 4 because it needs finite fields from A5, which shelf A may place in year 3. D6, D7, D8 and D9 (old level 4) become graduate. D10 (old level 5) stays research.
- **D6 Algebraic Combinatorics narrowed and its prerequisite D3 dropped.** It now ends at the Littlewood-Richardson rule. Its old chapters on matroids, the Tutte polynomial and hyperplane arrangements move to the new D13, and its chapters on Hodge theory for matroids and Lorentzian polynomials leave shelf D for X11 Combinatorial Hodge Theory, which shelf X already holds. The chapter on Coxeter groups leaves for shelf A, and Macdonald polynomials become a pointer in chapter 11. Each subject now has one home and one milestone. Budget unchanged (400). Since matroids now have their home in D13, the editor should change the prerequisite D6 of X11 to D13.
- **D2 Combinatorics and D3 Graph Theory rewritten above D1.** 05_year_one.md now gives D1 sixteen chapters that cover the basic counts, the Catalan numbers, Stirling numbers, trees with Cayley's formula, Hall's and König's theorems, the five colour theorem, Euler's formula and small Ramsey theory. The old chapters 1 to 3 of D2 and chapters 1, 7 and 8 of D3 repeated these, so D2 now starts at bijective methods and goes to the symbolic method and singularity analysis, and D3 starts at connectivity and proves what D1 only states (Tutte, Brooks, the matrix-tree theorem). The Ramsey chapter of D3 leaves (D1 has the basics, D17 the research). The matroid chapter of D3 moves to D13 (one home for matroids); the first look at random graphs is left to D4, which is its home. The milestone of D3 is now Kuratowski's theorem; Turán's theorem has its home in D3, and D7 recalls it.
- **D4 Probabilistic Method.** The entropy chapter leaves: the home of entropy is P5, and D8 now lists P5 as a prerequisite for its entropy proof of the polynomial Freiman-Ruzsa theorem. Chernoff bounds leave too (their home is P1, chapter 10). D4 gains chapters on dependent random choice and on correlation inequalities.
- **D7 Extremal Combinatorics.** The chapter on the 2023 Ramsey bound moves to the new research volume D17; D7 gains a chapter on flag algebras and now ends with the container theorem.
- **D8 Additive Combinatorics.** The chapters on the Kelley-Meka bound and the Green-Tao theorem move to the new research volume D21; D8 now ends with the polynomial Freiman-Ruzsa theorem.
- **D9 Boolean Functions.** Huang's sensitivity theorem is in chapter 3, so that the volume ends with majority is stablest.
- **D10 Structural Graph Theory.** Graph limits leave it (their home is D7); twin-width and product structure enter chapter 10.
- **D13 Posets, Lattices and Matroids.** The matroid and its dual, minors and rank function have their homes in D12 and C7, which D13 does not have as prerequisites. D13 defines them again in one sentence each and proves what it uses.
- **D15 Randomized Algorithms.** Chapter 8 does not prove the theorem of Moser and Tardos again, since its home is D4 (chapter 5). It proves the entropy compression of Moser and the partial rejection sampling of Guo, Jerrum and Liu, and its title changes. Chapters 10 to 12 share the proof of the milestone: the equivalence of counting and sampling (10), canonical paths and the chain on all matchings (11), and the hole weights with the annealing (12). Maximum flow in almost-linear time leaves the recent research of D15, since D26 has it. D15 defines again in one sentence each the words that it takes from C5, C7 and D14, which are not its prerequisites.
- **New D11 Olympiad Combinatorics, undergraduate year 1, not `high`.** A `high` volume would come before D1 in the level order and so could not recall D1. It would then have to define again the pigeonhole principle, counting, graphs and recurrences, whose homes are D1 and F1 (D5 forbids this), or become their home, which would change the fixed prerequisites of D1 ([F1]). So D11 is a problem-solving volume after D1: its concepts at home are methods (invariants, monovariants, the extremal principle, colouring arguments) and the Sprague-Grundy theory of impartial games; counting, pigeonhole and graphs are recalled from D1. A strong school student reaches it through F1 and D1, which need only school mathematics; the reading paths should say so.
- **C2 Algorithms moves to shelf D as D12, and C11 Computational Complexity moves to shelf D as D14.** The new roadmap README gives algorithms and complexity (MSC 68Q, 68R, 68W) to shelf D. D12 keeps the chapters of C2 except the chapters on approximation algorithms (their home is C7 and D25) and on randomized algorithms (home D15), starts above D1 (which has merge sort, Dijkstra, Kruskal and Prim), adds union-find and string algorithms, and ends with the Cook-Levin theorem; it is year 2 with prerequisite P1, as C2 was. D14 keeps the chapters of C11 in a new order that ends with the PCP theorem and hardness of approximation, and its prerequisite C2 becomes D12. The editor should mark C2 and C11 as redirects to D12 and D14 in the C shelf file, and change the edge C2 -> C7 and C2 -> C9 to D12 -> C7 and D12 -> C9.
- **New graduate volumes.** D13 Posets, Lattices and Matroids gives MSC 06 a graduate home (posets, lattices, lattices of flats, matroids, arrangements). D15 Randomized Algorithms and D16 Pseudorandomness give 68W and 68Q graduate volumes beyond D14.
- **New research volumes.** D17 Ramsey Theory, D18 Random Graphs, D19 Designs and Decompositions, D20 Linear Extensions and Order Dimension (the research volume of MSC 06 on this shelf; combinatorial Hodge theory is not repeated here because X11 holds it), D21 Higher-Order Fourier Analysis, D22 Spectral Graph Theory and Expanders, D23 Incidence Geometry and the Polynomial Method, D24 Circuit and Proof Complexity, D25 Probabilistically Checkable Proofs and D26 Fine-Grained Complexity. Each is one active field with results from 2010 to 2026.
- **Coding theory stays on shelf D.** D5 keeps its code. The graduate and research volumes of MSC 94 are P5 Information Theory and P19 Modern Coding Theory on shelf P, which builds on D5.
- **Budget.** The shelf grows from 10 volumes and 3,950 pages to 26 volumes and 10,150 pages at that time; 900 of these pages are the two volumes moved from shelf C (C2 grows from 400 to 450 pages as D12, to fit union-find, strings and a full proof of the Cook-Levin theorem; C11 keeps 450).
- **Budgets from the written volumes (2026-12-25).** The budget here is now the budget in `volume.yaml`: D7 518 (was 400), D14 482 (was 450, 2026-12-27).
