---
title: Where to go next
---

You can now look at a problem on a graph and ask three questions. Which polytope do its solutions span? Which inequalities describe it, or at least a part of it? What does the dual program say? For the easy problems the answers give an algorithm and a proof that its result is the best. For the hard ones they give a bound, and a good algorithm stays close to the bound. These questions lead to several other books.

## C32 Semidefinite Programming and Sums of Squares

Chapter 11 rounded one semidefinite program. C32 starts from polynomials: if a polynomial is a sum of squares, it is nowhere negative, and a semidefinite program can find the squares. This gives a sequence of relaxations that become better step by step. The relaxation of Section 11.2 is the first of them for the largest cut. The milestone of C32 is the theorem of Putinar and the convergence of this sequence. It also needs C17 and G7.

## C33 Integer Programming

Chapter 7 cut corners off a polyhedron, and Section 7.8 put a price on the hard conditions. C33 builds the full theory of cuts, and it combines them with branching. It then adds lattices to the method. Its milestone is Lenstra's theorem: for a fixed number of variables, an integer program can be solved in polynomial time.

## C34 Mechanism Design

Many dual variables of this book are prices. In C34 the goods and the values belong to people who may not tell the truth, and the rules of the game have to make honesty the best choice. Assignments and duality come back there, first in auctions for one thing and then in auctions for many. It also needs C21.

## D13 Posets, Lattices and Matroids

Chapter 8 used matroids to optimize. D13 studies their structure: the lattice of the flats, which matroids come from vectors, and the polynomials that count. Its milestone is Zaslavsky's theorem, which counts the regions of an arrangement of hyperplanes.

## D14 Computational Complexity

Chapters 10, 11 and 12 stated that some ratios cannot be reached unless P = NP, or unless a conjecture fails. D14 proves the first results of this kind. Its milestone is the PCP theorem: each "yes" of a problem in NP has a proof that a verifier can test at a constant number of random places.

## D15 Randomized Algorithms and P8 High-Dimensional Probability

Chapter 10 rounds with coins, and Chapter 11 rounds with a random plane. D15 is the book for algorithms that use chance. It begins with smallest cuts by contraction and ends with a random walk on matchings, which counts them approximately. P8 has the probability in many dimensions behind Chapter 11. Its Section 2.8 proves the inequality of Grothendieck, which says how much a maximum can grow if numbers become vectors.

## Other books

Four books cover much of the ground of this one, each with its own order and taste.

- A. Schrijver, *Combinatorial Optimization: Polyhedra and Efficiency*, is the large reference in three volumes. It has almost every theorem of Chapters 3 to 9 with its full history. Look there first if you want to know who proved a result.
- B. Korte and J. Vygen, *Combinatorial Optimization: Theory and Algorithms*, is the closest to this book. It treats most of the algorithms of Chapters 3 to 12, with exact bounds for their time.
- D. P. Williamson and D. B. Shmoys, *The Design of Approximation Algorithms*, orders the subject of Chapters 10 to 12 by method: greedy, rounding, primal-dual and semidefinite.
- V. Traub and J. Vygen, *Approximation Algorithms for Traveling Salesman Problems*, goes on from Chapter 12. It has the results below 3/2 and those for costs that depend on the direction.

Reread your own notes with one question in mind: what is the certificate? Make a table with a row for each problem of the book. Write in the first column the inequalities, in the second the dual variables, and in the third what they mean on the map: distances, moats, prices or cuts. Some rows end with a gap between the two programs. In these rows write the best ratio that you know, and the name of the theorem that proves it.
