---
title: How to use this book
---

Merge sort puts a million numbers in order with fewer than 19 million comparisons, and no method that only compares numbers can do it with fewer than 18.4 million in the worst case. A program reads a large text once and builds an index. After that, it finds every place where a word occurs in a time that grows with the length of the word and only as the logarithm of the length of the text. A program finds the largest flow of oil that a network of pipes can carry, and the same program proves that no larger flow exists. For other problems, such as the colouring of a map with three colours, nobody knows a fast method. The last chapter of this book shows why: a fast method for one of them gives a fast method for each of them. This book teaches how to design an algorithm, how to prove that it is correct, and how to prove a bound on its cost. Its milestone is the Cook-Levin theorem, which says that the satisfiability of Boolean formulas is NP-complete. @fig:d12-chapter-graph shows the five parts of the book and how they depend on each other.

::: figure fig:d12-chapter-graph {fig=d12-front-chapter-graph width=0.95}
The twelve chapters of this book in five parts, with short titles. Every part uses Part I, so Part I is drawn as a band under the others. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. Part II is used by Part III, and Part III by Parts IV and V.
:::

## Why read it

D1 Discrete Mathematics ends with a first look at algorithms: binary search, merge sort, the master theorem, Dijkstra's algorithm and the lower bound for sorting by comparisons. This book continues from there. Each algorithm comes with a proof that it gives the correct answer and with a proof of its cost. The costs are of four kinds. They are the cost in the worst case, the mean cost over random inputs, the expected cost of an algorithm that makes random choices, and the amortized cost of a sequence of operations. The book uses the probability of P1 for the second and third kinds and the potential method of Chapter 1 for the fourth. The methods of the book are the tools of each programmer who works with large data. The theory of NP-completeness at the end of the book tells you when to stop the search for a fast exact method.

When you finish the book, you can:

- state the cost model of an algorithm, prove it correct with an invariant and a variant, and bound its cost in the worst case, on average, in expectation and amortized;
- sort and select with heaps, quicksort, counting sort, radix sort and the median of medians, and prove that $\log_2 n!$ comparisons are necessary in the worst case and on average;
- solve divide-and-conquer recurrences with the Akra-Bazzi theorem, multiply integers by Karatsuba's method, and multiply polynomials with the fast Fourier transform;
- choose and analyse a dictionary or a priority queue: binary heaps, balanced search trees and hash tables;
- prove the bound $O(m\,\alpha(n))$ for union-find with union by rank and path compression;
- find the strong components and a topological order of a directed graph, and shortest paths with negative weights, from one source and between all pairs;
- design greedy algorithms, prove them optimal by an exchange argument, and say when a greedy algorithm works;
- design dynamic programs, prove their recurrences, and find the optimal solutions from the tables;
- compute a maximum flow and a minimum cut, prove the max-flow min-cut theorem, and solve matching and path problems with flows;
- find all occurrences of a pattern in a text in linear time, and build and use a suffix array;
- define P, NP and polynomial-time reductions, prove the Cook-Levin theorem, and prove that a problem is NP-complete by a reduction from 3-SAT;
- read the Lean statements of the main results of the book in Mathlib.

## Who this book is for

The book is for students in the second year of university who have finished P1 Probability, and so D1 Discrete Mathematics, N1 Calculus and F1 Proofs. It is also for programmers who want the proofs behind the algorithms that they use. D14 Computational Complexity, D15 Randomized Algorithms and C7 Combinatorial Optimization start from it.

You need P1, and through it D1, N1 and F1. This book uses some chapters of them most. From D1 it uses Chapter 16 on asymptotics and algorithms, Chapters 9 to 13 on graphs, trees, matchings and colorings, and Chapter 15 on discrete probability. From P1 it uses Chapters 4 and 5 on expectation and the geometric distribution. From N1 it uses sums and integrals, and from F1 the proofs by induction of Chapter 7. From school you need the roots of unity in the complex plane (S23, Chapter 10) for Chapter 3. Many readers have also read D3 Graph Theory, F2 Logic and A1 Linear Algebra. This book does not need them, but it says where they meet it. Take the test @sec:d12-are-you-ready first. It takes about 40 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section starts with a small run of an algorithm that you can do by hand: eight numbers to sort, a graph with six vertices, a network with five nodes. Then it gives definitions, algorithms, theorems with full proofs, and more examples. A box with the name "Pitfall" names an error that is easy to make. A box with the name "In Lean" gives the Lean name of the statement above it and the statement as Lean reads it, and you can skip it. Lean is a computer program that checks every step of a proof, and F1 teaches how to read it, from Section 1.6 on.
5. Algorithms. Each algorithm is written in pseudocode, and most of them also as a program in the language Go. The programs are in the folder `examples/D12` of the source of the book, with tests that check them against slower methods on many random inputs.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. A section in Lean at the end of the chapter. It shows how Mathlib states some results of the chapter, and the text explains each line. You can read it without running Lean, and you can skip it with no loss for the rest of the book. Each listing was checked with Lean 4 and Mathlib.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers and classic books. Some exercises ask you to compute with a program. Every exercise has a solution or a hint at the end of its chapter.

## How to read

An algorithm has three parts to understand: what it does, why the answer is correct, and how much it costs. Before you read a proof, run the algorithm by hand on the small example of the section, and write down what stays true after each step. That statement is often the invariant of the proof. After you read a proof, close the book and write the proof again in your own words.

Then run the Go program on larger inputs, and compare the cost that it measures with the bound of the theorem. A bound such as $O(n \log n)$ hides a constant, and a measurement shows the constant. Two algorithms with the same bound can differ by a factor of ten in practice, and the notes of each chapter say which methods programmers use.

## Notation

The book writes $\log_2 n$ for the binary logarithm and $\ln n$ for the natural logarithm. Inside $O$, $\Omega$ and $\Theta$ the base does not matter, and the book writes $\log n$. The $n$-th harmonic number is $H_n = 1 + 1/2 + \dots + 1/n$. The input of a graph algorithm has $n$ vertices and $m$ edges or arcs. Pseudocode indexes arrays from 1, and the Go programs index them from 0. Costs count the steps of the word RAM of Chapter 1, unless a section says that it counts comparisons or the operations on bits.

Some symbols have a meaning in this book that differs from their meaning in other books of the series. $\Phi$ is a potential in Chapter 1, not the normal distribution function of P1. $\alpha(n)$ is the inverse of Ackermann's function in Chapter 5, and $\log^* n$ is the iterated logarithm. $\delta(u, v)$ is the weight of a shortest path from $u$ to $v$ in Chapter 6. $\pi(q)$ is the prefix function of a pattern in Chapter 10, not the number pi. P, NP and coNP are classes of problems, and $A \le_p B$ says that the problem $A$ reduces to the problem $B$ in polynomial time. A reference such as "D1, Section 16.5" points to a section of D1.

## The five parts

Part I, Chapters 1 and 2, gives the foundations. It fixes the model of computation, proves algorithms correct with invariants, and measures their cost in the worst case, on average, in expectation and amortized. Then it sorts with heaps and quicksort, proves the lower bounds for sorting, sorts integers in linear time and finds the median in linear time. Part II, Chapters 3 to 5, divides problems and stores data. It solves recurrences with the Akra-Bazzi theorem, multiplies integers and polynomials fast, builds priority queues, balanced search trees and hash tables, and proves the inverse Ackermann bound for union-find. Part III, Chapters 6 to 8, treats graphs and the two main methods of design. It finds strong components and shortest paths with negative weights, then designs greedy algorithms with exchange arguments and matroids, and dynamic programs. Part IV, Chapters 9 and 10, computes maximum flows with the max-flow min-cut theorem and its uses for matchings, and matches strings with the Knuth-Morris-Pratt algorithm and suffix arrays. Part V, Chapters 11 and 12, defines P, NP and reductions, proves the Cook-Levin theorem, and carries the hardness of satisfiability to cliques, colourings, Hamiltonian cycles and subset sum.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books.

- The core path, for one semester: Chapters 1, 2 and 6 to 8, with parts of the other chapters. From Part II it takes Sections 3.1 to 3.4, 4.1 to 4.4, 4.6 and 5.1 to 5.3. From Parts IV and V it takes Sections 9.1 to 9.6, 11.1 to 11.5 and 12.1 to 12.4.
- The path to the milestone and to D14 Computational Complexity: Sections 1.1 to 1.3, Sections 6.1 to 6.4, Sections 8.4 and 8.6, and Chapters 11 and 12.
- The data structures path: Chapter 1, Sections 2.2 and 2.6, Chapters 4 and 5, and Chapter 10.
- The path to C7 Combinatorial Optimization and D15 Randomized Algorithms: Sections 1.6, 1.7, 2.3, 2.6, 4.6 and 4.7, Chapters 7 and 9, and Section 10.2.
- The Lean path, after F1, Chapter 12: the last section of each chapter.
