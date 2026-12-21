---
title: Where to go next
---

You can now count arrangements, selections and partitions, and you can turn a count into a recurrence or a generating function and solve it. You can prove the first theorems on graphs, trees, matchings and colorings, and the first theorems of Ramsey theory. You can compute probabilities and expectations in finite spaces, and you can measure the cost of an algorithm in O-notation. These skills open several roads. Of the books below, D2, D3, D11, P1 and D12 are written, D4 is mostly written, and the books in the last section are not yet written. For those, this page says what they will treat.

## D2 Combinatorics

Chapters 1 to 8 counted with bijections, with inclusion and exclusion, and with generating functions, one problem at a time. D2 makes these methods general. The symbolic method turns a description of a class of objects into an equation for its generating function, and the exponential formula does the same for labelled objects. Möbius inversion on a poset contains the inclusion and exclusion of Chapter 5 as one case. Burnside's lemma and Pólya's theorem count up to symmetry, and Lagrange inversion counts trees again, with a second proof of Cayley's formula of @sec:cayley-formula. Chapter 11 estimates the coefficients of a generating function from its poles and saddle points, which continues the asymptotics of Chapter 16. D2 needs A1 Linear Algebra as well as this book, for determinants and for the transfer matrix method.

## D3 Graph Theory

Chapters 9 to 13 stated five theorems without a full proof. D3 proves all of them. Tutte's theorem on perfect matchings is in its Chapter 2, Brooks's theorem in Chapter 5 and Vizing's theorem in Chapter 6. The matrix-tree theorem is in Chapter 10, and Kuratowski's theorem in Chapter 12. Along the way it proves Menger's theorem on disjoint paths, Turán's theorem on graphs with no complete subgraph, and Thomassen's theorem that every planar graph can be colored from lists of size 5. It also reads the structure of a graph from the eigenvalues of its matrices. D3 needs A1 as well as this book.

## D11 Olympiad Combinatorics

The pigeonhole principle of Chapter 4, the double counting of Chapter 1 and the graphs of Chapter 9 are also the tools of olympiad competitions. D11 trains you to use them on problems that do not say which tool they need. It adds invariants and monovariants, the extremal principle, coloring and tiling arguments, combinatorial geometry and games. D11 needs only this book, and it uses Chapters 1 to 15 and one section of Chapter 16.

## P1 Probability

Chapter 15 worked in finite spaces, where every probability is a sum. P1 starts from the same axioms and goes on to countable and continuous spaces, to the classic distributions, to the laws of large numbers and to the central limit theorem. Its chapter on Markov chains uses the walks of Chapter 10 and the recurrences of Chapter 6, and its probability generating functions are the generating functions of Chapter 7 with probabilities as coefficients. P1 needs N1 Calculus as well as this book, for series and integrals.

## D12 Algorithms

Chapter 16 measured the cost of sorting and of Dijkstra's algorithm, and proved the master theorem in its simple form. D12 makes this the main subject. It treats the general methods of divide and conquer, greedy algorithms and dynamic programming, the data structures behind fast algorithms, and the union-find structure that @sec:minimum-spanning-trees used for Kruskal's algorithm. Its flows in networks give a theorem of which Kőnig's theorem of @sec:konig-theorem is one case, and its last chapters ask which problems have no fast algorithm. D12 starts from P1, for the analysis of algorithms that make random choices, so you reach it through P1.

## D4 Probabilistic Method

@sec:erdos-lower-bound proved a lower bound for Ramsey numbers with a random coloring, and @sec:probabilistic-method made the first steps of this method. D4 makes it a tool, with the first and second moment methods, alterations, random graphs and the Lovász local lemma. Its later chapters treat dependent random choice, exposure martingales, correlation inequalities, Janson's inequality and discrepancy. It needs D3 and P3 Probability Theory first. Ten of its twelve chapters are written. The other two will treat derandomization and thresholds.

## Later

D7 Extremal Combinatorics will start from D4 and will ask how many edges or sets a structure can have before a pattern must appear, as Turán's theorem does in D3. D17 Ramsey Theory will follow D7 and continue Chapter 14, where the theorem of Schur in @sec:schur was a first theorem of Ramsey type for numbers. D19 Designs and Decompositions will need D7 and D5.

D5 Coding Theory will need D2 and A5 Galois Theory. It will build the Hamming, Reed-Solomon and Reed-Muller codes over finite fields, and it will prove bounds on their size by counting. D6 Algebraic Combinatorics will need D2 and A8 Representations of Finite Groups. It will build the symmetric functions and the RSK correspondence, in which the partitions of Chapter 8 index the representations of the symmetric groups.

D13 Posets, Lattices and Matroids will need D2 and D3. The forests of a graph are the first example of a matroid, and the greedy algorithm of @sec:minimum-spanning-trees works on a matroid for the same reason that it works on a graph. C7 Combinatorial Optimization will need C4 Optimization, D3 and D12. It will treat the theorems of Kőnig and Hall in Chapter 12 as cases of the duality of linear programs. D14 Computational Complexity will need F5 Computability, D4 and D12, and its milestone will be the PCP theorem. D15 Randomized Algorithms will need D4, D12 and P4 Stochastic Processes, and it will make random choices a method for the design of algorithms. Of these other prerequisites, A5, A8, C4 and F5 are written, and P4 is not yet written.
