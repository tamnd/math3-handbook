---
title: How to use this book
---

There are 14 ways to walk from $(0, 0)$ to $(4, 4)$ with steps east and north without going above the diagonal. There are 6 necklaces of four beads in two colours, when two necklaces that differ by a turn are the same. The number of partitions of 200 is $3\,972\,999\,029\,388$, and a short program finds it in a fraction of a second from a theorem of Euler. D1 Discrete Mathematics taught you to count. This book teaches the methods that count families of objects with a structure: bijections and involutions, determinants, generating functions as a language, partial orders and symmetry. Its last chapter inverts a power series and counts trees with it, and proves Cayley's formula a second time. @fig:d2-chapter-graph shows the twelve chapters and how they depend on each other.

::: figure fig:d2-chapter-graph {fig=d2-front-chapter-graph width=0.95}
The twelve chapters of this book with short titles, coloured by part. An arrow from one chapter to another says that the second chapter uses the first directly. The upper rows hold the bijective and algebraic chapters, and the bottom row holds the chapters on generating functions and asymptotics. Chapter 10 uses both rows.
:::

## Why read it

A count is often the first fact that you learn about a new family of objects, and a good proof of a count often explains the objects. The same few methods count lattice paths, tilings of a hexagon, permutations by their inversions, partitions of numbers, words that avoid a pattern, trees and graphs, and colourings up to symmetry. The analysis of algorithms, statistical physics, the theory of codes and representation theory use these methods every day. The book also prepares you for D5 Coding Theory, D6 Algebraic Combinatorics and D13 Posets, Lattices and Matroids.

When you finish the book, you can:

- prove an identity by a bijection or by a sign-reversing involution, and read an inclusion-exclusion count or a determinant as a count of fixed points;
- count families of paths that do not cross with a determinant, by the Lindström-Gessel-Viennot lemma, with plane partitions and lozenge tilings as examples;
- compute the distribution of inversions, descents and the major index on permutations, and prove MacMahon's theorem that inversions and the major index have the same distribution;
- compute with q-analogues, count subspaces of a vector space over a finite field, and read a Gaussian binomial coefficient as a count of partitions in a box;
- prove Euler's pentagonal number theorem by Franklin's involution and the Jacobi triple product, and use them to compute the number of partitions fast;
- solve a counting problem with a transfer matrix or a finite automaton, and read the growth rate from the largest eigenvalue;
- translate a class of objects into an equation for its generating function by the symbolic method, for unlabelled and for labelled objects, and use the exponential formula;
- compute the Möbius function of a partial order, and use Möbius inversion on sets, divisors, subspaces and set partitions;
- count objects up to symmetry with Burnside's lemma and Pólya's theorem;
- estimate the coefficients of a generating function from its poles, with the saddle point bound, and with the first rules of singularity analysis;
- invert a power series with the Lagrange inversion formula, and count plane trees, labelled trees and forests, and trees with given degrees with it.

## Who this book is for

The book is for students in the second year of university who have finished D1 Discrete Mathematics and A1 Linear Algebra. It is also for adults who learn on their own and want the combinatorics that computer science and algebra use. Olympiad students who have finished D11 Olympiad Combinatorics find the theory behind many of its tricks here.

You need Chapters 1 to 8 and 11 of D1. They teach counting principles, binomial coefficients and lattice paths, inclusion and exclusion, recurrences and generating functions. They also teach the Catalan numbers, integer and set partitions, the Stirling numbers, and trees with Cayley's formula. You need Chapters 3, 4, 7 and 8 of A1: matrices and their powers, vector spaces, determinants with the sign of a permutation, and eigenvalues. You need F1 Proofs for proofs by induction and for sets, functions and relations. This book does not teach these topics again. Each chapter starts with a short paragraph that recalls the results of D1 and A1 that it uses, with a reference, and then goes on.

Take the test @sec:d2-are-you-ready first. It takes about 45 minutes. Each answer names the section of D1 or A1 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section starts with a picture or a count of a small case, and then gives definitions, theorems with full proofs, and more examples. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Many sections give an algorithm, with a program in the language Go. The programs are in the folder `examples/D2` of the source of the book, with tests that check them. They compute permutation statistics, Gaussian binomials, the number of partitions, transfer matrices, power series and their compositions, Möbius functions, cycle indices and the coefficients that Lagrange inversion gives.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers and classic books. Every exercise has a solution or a hint at the end of its chapter.

Some sections have the mark of another book, as "Link: N1". These Link sections use calculus from N1 Calculus or probability from P1 Probability, which this book does not need. They show where a result goes when the series are functions of a complex or real variable. Chapter 11 has three of them, for the radius of convergence, the saddle point and singularities, and Chapter 12 has one on random trees. You can skip a Link section, and no section without the mark depends on it.

Boxes with the name "In Lean" stand after many statements of this book. Such a box gives the name of the statement in Lean and the statement as Lean reads it, and you can skip it. Many theorems of the book are also proved in Lean, a computer program that checks every step of a proof, in the Lean library of the series. F1 teaches how to read Lean, from Section 1.6 on.

## How to read

Check every count on a small case. Before you read the proof of a formula, list the objects for $n = 3$ or $n = 4$ by hand and compare. The lists are short, and they show you why the proof works. Most figures of the book draw such a list.

Before you read a proof, try to find the idea yourself for a few minutes. Many proofs in this book are bijections, and a bijection is easier to find than to follow. After you read a proof, close the book and write it again in your own words.

A computer is useful to check a formula on many values of $n$. The Go programs of the book compute the first terms of most sequences in it. Do the small cases by hand first.

## Notation

The book uses the notation of D1. The variable of a formal power series is $x$, and $[x^n] F(x)$ is the coefficient of $x^n$ in $F(x)$. An ordinary generating function is $A(x) = \sum a_n x^n$, and an exponential one is $\hat{A}(x) = \sum a_n x^n / n!$. In the symbolic method a class of objects has a script letter and its generating function has the same letter in italic, as $\mathcal{A}$ and $A(x)$. The letter $z$ is a complex variable, and it appears only in Chapter 11 and in the Link sections. The letter $q$ is the variable of the q-analogues in Chapters 4 and 5, and $u$ marks a second parameter in a generating function of two variables.

A permutation is a word $w = w_1 w_2 \cdots w_n$ in one-line notation, so $w_i$ is the image of $i$. Chapters 8 and 10 also use the cycle notation of D1, Chapter 8. Chapter 4 defines $[n]_q = 1 + q + \dots + q^{n-1}$, the q-factorial and the Gaussian binomial coefficient. The Möbius function of a partial order is $\mu(s, t)$, and Chapter 9 shows that the Möbius function $\mu(n)$ of number theory is $\mu(1, n)$ in the order of the divisors. A reference such as "D1, Section 7.4" points to a section of D1.

## The five parts

Part I, Chapters 1 and 2, gives the bijective methods: bijections, sign-reversing involutions and the involution principle, and the count of paths that do not cross by a determinant. Part II, Chapters 3 to 5, studies statistics on permutations and words, their q-analogues, and the identities for partitions of Euler, Jacobi and Rogers and Ramanujan. Part III, Chapters 6 to 8, uses generating functions as a method: rational functions and transfer matrices, then the symbolic method for unlabelled and for labelled objects. Part IV, Chapters 9 and 10, adds order and symmetry: partial orders with their Möbius functions, and counting up to symmetry with Burnside's lemma and Pólya's theorem. Part V, Chapters 11 and 12, estimates coefficients and inverts power series, and ends with the enumeration of trees.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books. Section 10.6 is the only part of Chapter 10 that uses Part III, so a path without Part III stops at Section 10.5.

- The core path, for one semester: Chapters 1, 3, 6, 7, 8 and 12, with Sections 4.1 to 4.3, 5.1 to 5.3 and 9.1 to 9.4.
- The generating function path: Chapters 1, 6, 7, 8, 11 and 12.
- The algebraic path, toward D6 Algebraic Combinatorics: Chapters 1 to 5 and 9, and Sections 10.1 to 10.5.
- The computer science path, toward the analysis of algorithms: Chapters 1, 3, 6, 7, 8, 11 and 12, with the Go programs.
- The order path, toward D13 Posets, Lattices and Matroids: Chapter 1, Sections 3.1 and 3.2, Sections 4.1 to 4.4, Chapter 9, and Sections 10.1 to 10.5.
- The olympiad path, after D11 Olympiad Combinatorics: Chapters 1, 3, 4 and 5, and Sections 10.1 to 10.5.
