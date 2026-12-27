---
title: Where to go next
---

You can now prove an algorithm correct with an invariant, and bound its cost in the worst case, in expectation and amortized. You can solve recurrences with the Akra-Bazzi theorem, multiply with the FFT, and choose among heaps, balanced trees, hash tables and union-find. You can design greedy algorithms and dynamic programs, compute maximum flows and minimum cuts, and search texts with the prefix function and suffix arrays. You have proved the Cook-Levin theorem, and you can carry the hardness of satisfiability to other problems by gadgets. These skills open several roads.

## D14 Computational Complexity

Chapter 11 defined P and NP with Turing machines and the time they use, and it left open whether the two classes are equal. D14 goes on with space, the polynomial hierarchy, randomized classes, circuits and counting, and with the barriers that explain why the question is hard. Its milestone is the PCP theorem. It needs F5 and D4 as well as this book.

## D15 Randomized Algorithms

Randomized quicksort, randomized selection, hashing and the fingerprints of Rabin and Karp used random choices with an analysis by expectation. D15 makes randomness a method of design: the minimum cut by contraction, the power of two choices, polynomial identity testing, random walks, sketches and Markov chain Monte Carlo. It needs D4 and P4 as well.

## C7 Combinatorial Optimization

The max-flow min-cut theorem, Kőnig's theorem and the theorem of Rado and Edmonds on matroids are statements of linear programming duality in disguise. C7 makes this precise with polyhedra, total unimodularity and Edmonds's matching algorithm. For the NP-hard problems of Chapter 12 it gives approximation algorithms, up to the algorithm of Christofides and Serdyukov for the travelling salesman problem. It needs C4 and D3 as well.

## D13 Posets, Lattices and Matroids

The greedy algorithm of Chapter 7 is optimal on every weighted matroid, and only there. D13 studies matroids in their own right, with their rank, closure, minors and duality and the Tutte polynomial, together with the posets and lattices of D2. It needs D2 and D3.

## F5 Computability

Chapter 11 used Turing machines to define time, and Chapter 5 met Ackermann's function. F5 asks which functions a machine can compute at all. It proves that the halting problem is undecidable, studies the primitive recursive functions that Ackermann's function escapes, and proves Gödel's first incompleteness theorem. For the second one it takes two conditions on provability from the literature. It needs F2.

## Later

D16 Pseudorandomness asks when randomness can be removed from an algorithm. D24 Circuit and Proof Complexity seeks lower bounds that would separate the classes of Chapter 11. D25 Probabilistically Checkable Proofs shows that many NP-hard problems are also hard to approximate. D26 Fine-Grained Complexity asks why problems such as edit distance and all-pairs shortest paths resist algorithms faster than those of Chapters 6 and 8. The hardness of problems in NP is also the basis of C9 Cryptography.
