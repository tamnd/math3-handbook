---
title: How to use this book
---

Draw four lines in the plane. They cut the plane into regions, and some of the regions are bounded. How many regions are there, and how many of them are bounded?

The answer depends on how the lines meet. The table has five ways to draw four lines, and one row with three lines. In the last column, $n$ is the number of lines, and $c$ is a sum over the points where lines cross. Each point adds the number of lines through it, less 1.

| Lines | Regions | Bounded regions | $t^2 - n t + c$ |
| --- | --- | --- | --- |
| 4 lines, no two parallel and no three through a point | 11 | 3 | $t^2 - 4t + 6$ |
| 4 lines through one point | 8 | 0 | $t^2 - 4t + 3$ |
| 2 parallel lines and 2 other parallel lines, a grid | 9 | 1 | $t^2 - 4t + 4$ |
| 3 lines through one point, and one more line | 10 | 2 | $t^2 - 4t + 5$ |
| 3 parallel lines, and one more line | 8 | 0 | $t^2 - 4t + 3$ |
| 3 lines, no two parallel and not through one point | 7 | 1 | $t^2 - 3t + 3$ |

Put $t = -1$ into the polynomial of a row. You get the number of regions. Put $t = 1$, and you get the number of bounded regions. The polynomial knows only which lines go through which points, and not the angles or the distances. The second and the fifth rows have different pictures and the same polynomial, so they have the same counts. This is a case of the milestone of this book, the theorem that Zaslavsky published in 1975. In higher dimensions signs appear, and Chapter 13 proves the theorem for hyperplanes in a space of each dimension.

One idea runs through the book. A partial order remembers which things lie below others and forgets everything else, and this is often enough to count. The plane, the lines and their crossing points form such an order, and its Möbius function gives the polynomial. The proof of the milestone uses parts of Chapters 4, 6, 8, 9, 12 and 13. @fig:d13-chapter-graph shows the thirteen chapters and how they depend on each other.

::: figure fig:d13-chapter-graph {fig=d13-front-chapter-graph width=0.95}
The thirteen chapters of this book, with short titles. The boxes of each part share a color, and the thick frame marks Chapter 13, which has the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter can also use a chapter from which a path of arrows leads to it, and no arrow is drawn for such a use. A chapter often needs only a few sections of an earlier one, and the reading paths below take this into account.
:::

## Why read it

A poset is a set with an order in which two elements need not be comparable. The divisors of a number form a poset, and so do the subsets of a set, the tasks of a project and the flats of a set of vectors. A lattice is a poset in which each two elements have a least upper bound and a greatest lower bound. A matroid keeps from a set of vectors only the knowledge of which subsets are independent. The same three notions describe the cycles of a graph, the subspaces of a vector space and the faces of an arrangement of hyperplanes.

The book starts with the order and nothing more. A large poset must contain a long chain or a large antichain, and the theorems of Mirsky and Dilworth say exactly how. Then come lattices and their Möbius functions. Each finite distributive lattice comes from a poset, and a Möbius function is an Euler characteristic. Matroids follow, with the greedy algorithm, the Tutte polynomial and the colorings of graphs. At the end the same tools count the regions of an arrangement.

When you finish the book, you can:

- compute the width of a poset with a certificate, and prove the theorems of Mirsky and Dilworth;
- count linear extensions, and say what the 1/3-2/3 conjecture says and for which posets it is proved here;
- find the dimension of a small poset, and bound it by the width and by the number of elements;
- recognize distributive, modular and semimodular lattices from a picture, and prove the criteria with $N_5$ and $M_3$;
- write a finite distributive lattice as a lattice of down-sets;
- compute Möbius functions with the theorems of Weisner and Crapo and with crosscuts;
- read a Möbius function as an Euler characteristic, and compute it by counting falling chains;
- go from each of the descriptions of a matroid to each other, and prove that the greedy algorithm is correct exactly for matroids;
- pass between simple matroids and geometric lattices;
- compute duals and minors, and decide if a small matroid comes from vectors over a given field;
- compute a Tutte polynomial, and read from it the numbers of bases, colorings, orientations and flows;
- compute the characteristic polynomial of an arrangement by counting points over a finite field;
- count the regions, the bounded regions and the faces of a real arrangement.

## Who this book is for

The book is for students in the first or second year of a graduate program who have finished D2 Combinatorics and D3 Graph Theory. Students of combinatorics, of algebra and of computer science can all use it. Adults who study at home can use it too, since every exercise has a solution. Two later books start from this one: D20 Linear Extensions and Order Dimension and X11 Combinatorial Hodge Theory.

You need these parts of earlier books.

- From D2: posets, chains, antichains and graded posets in Section 9.1, lattices and the partition lattice in Section 9.2, and the incidence algebra in Section 9.3. The Möbius function and its value for the subsets of a set are in Section 9.4. Its values for divisors, subspaces and partitions are in Section 9.5, and Philip Hall's theorem on chains is in Section 9.6. The subspaces of a vector space over $\mathbb{F}_p$ are counted in Section 4.4.
- From D3: the chromatic polynomial with deletion and contraction, and Stanley's theorem on acyclic orientations, in Section 5.6. Perfect graphs are in Section 5.7. Plane graphs and their duals are in Section 12.1, and Wagner's theorem is in Section 12.3.
- From D1: the theorem of Erdős and Szekeres in Section 4.5, the theorems of Hall and Kőnig in Sections 12.2 and 12.3, and augmenting paths in Section 12.4. Spanning trees are in Chapter 11, with Kruskal's algorithm in Section 11.4 and Cayley's formula in Section 11.6.
- From A1: fields other than the real numbers in Section 4.7, dimension in Chapter 5, the rank-nullity theorem in Section 6.3, and determinants in Chapter 7. Sections 4.4 and 4.6 and Chapters 8, 10, 12 and 13 of this book need them, and Part I does not.

You do not need topology, the theory of fields or convex polytopes. Chapter 7 names homology groups, and Section 9.8 names a theorem that uses algebraic geometry, but no proof needs them. If a proof uses one more fact from an earlier book, the text names its place. Take the test @sec:d13-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A question with small numbers, such as the numbers 1 to 10 or four lines in the plane. You can check the facts by hand or with a few lines of a program. The chapter explains the answer.
2. Goals: what you can do after the chapter.
3. The sections. A general notion is first seen on an example that you can compute by hand. Then come the definitions, the theorems with full proofs, and more examples. A long proof starts with its plan in four lines.
4. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
5. Programs. They are written in the language Go, in the folder `examples/D13` of the source of the book, with tests that check the numbers of the text. Each chapter has one package. The package of Chapter 1 finds a least cover of a poset by chains, together with an antichain that proves that no smaller cover exists.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has chains and antichains, lattices, the incidence algebra with the Möbius function, and matroids with duals and minors. In December 2026 we did not find the theorems of Dilworth and Mirsky there, nor the Tutte polynomial, the matroid of a graph or hyperplane arrangements. So many theorems of this book still wait for a formal proof. Each chapter has one exercise in Lean.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Between 12 and 18 exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) mark a longer problem that goes in steps to a theorem beyond the text. Every exercise has a solution.

## Three kinds of statements

A few theorems of this subject need tools from other fields, and some questions are still open. So the book sorts its statements into three kinds.

- Most theorems have a complete proof here, or in an earlier book that the text names.
- Some theorems are stated without a proof. The text marks them with the word "stated", names the source, and says at this place that the book does not prove them. No proof of this book rests on such a theorem. The theorem of Greene and Kleitman in Section 1.8 and the log-concavity theorem in Section 9.8 are examples.
- Some questions are open. The word "open" always has a date. A result that exists only as a preprint is called a claim. The text gives its date, and no proof uses it. The 1/3-2/3 conjecture of Section 2.8 is an example: in December 2026 preprints claimed proofs of it.

## How to read

Every poset, lattice, matroid and arrangement of this book is finite, unless a sentence says "locally finite" or names another case. The first section of each chapter says this again.

Test each theorem on small cases. A few of them come back in many chapters.

- The numbers 1 to 10, ordered by divisibility.
- The subsets of a set with $n$ elements, ordered by inclusion.
- The poset $2 + 1$: a chain of two elements, and one more element that is comparable to neither.
- The standard example $S_3$, with the six elements $a_1, a_2, a_3, b_1, b_2, b_3$, where $a_i < b_j$ exactly when $i \neq j$.
- The pentagon $N_5$ and the diamond $M_3$, the two lattices with five elements that are not distributive.
- The lattice $\Pi_4$ of the 15 partitions of a set with 4 elements.
- The complete graph $K_4$ and the Fano plane, with 7 points and 7 lines of 3 points each.
- The braid arrangement in dimension 3, the planes $x_i = x_j$, which cut space into 6 regions. The Shi arrangement adds the planes $x_i - x_j = 1$ for $i < j$, and it has 16 regions.

Three habits help. First, draw the Hasse diagram of a small poset before you read a theorem about it, and test the theorem on it. Second, test each statement on the border cases: the empty poset, one element, a chain, an antichain and a poset in two parts. Third, count the elements of a chain. D2 measures a chain by its steps, so a chain with $k + 1$ elements has length $k$. The height of a poset counts the elements of a longest chain. The text says "elements" or "length" each time, because an error of 1 in such a count is easy to make.

## Notation

$P$ and $Q$ are posets, and $n$ is the number of elements of a poset, or the dimension of the space of an arrangement. Each chapter says which. The least and the greatest element are $\hat 0$ and $\hat 1$, as in D2. The width $w(P)$ is the size of a largest antichain, and the height $h(P)$ is the number of elements of a longest chain. The number of linear extensions is $e(P)$. The order polynomial is $\Omega(P, m)$, and the strict order polynomial is $\Omega^\circ(P, m)$. The lattice of down-sets of $P$ is $J(P)$.

A lattice is $L$, with the join $x \vee y$ and the meet $x \wedge y$, as in D2. We write $x \lessdot y$ when $y$ covers $x$. The rank function of a graded poset is $\rho$, as in D2. The Möbius function and the zeta function are $\mu$ and $\zeta$, with one or two arguments: $\mu(x) = \mu(\hat 0, x)$. A simplicial complex is $\Delta$, and $\tilde\chi(\Delta)$ is its reduced Euler characteristic.

A matroid is $M$, with the ground set $E$, the independent sets $\mathcal{I}$, the bases $\mathcal{B}$ and the circuits $\mathcal{C}$. Its rank and closure are $r(A)$ and $\operatorname{cl}(A)$. The rank of a flat $F$ in the lattice of flats is $\rho(F) = r(F)$. The dual is $M^*$, the deletion is $M \setminus e$ and the contraction is $M / e$. We write $G \setminus e$ for graphs too, where D3 writes $G - e$. The lattice of flats is $L(M)$. The characteristic polynomials are $\chi(M, t)$ and $\chi(\mathcal{A}, t)$, the Tutte polynomial is $T(M; x, y)$, and the beta invariant is $\beta(M)$.

An arrangement of hyperplanes is $\mathcal{A}$, and $L(\mathcal{A})$ is its poset of intersections. $R(\mathcal{A})$ is the number of its regions, and $B(\mathcal{A})$ is the number of its bounded regions. A field is $\mathbb{K}$, and $\mathbb{F}_p$ is the field with $p$ elements, for a prime $p$.

Two warnings. The chromatic polynomial of D3 is $P(G, t)$, with two arguments, and the text never writes $P(t)$, so the letter $P$ for a poset is safe. The chromatic number of a graph $G$ is always written in words, "the chromatic number of $G$", since $\chi$ is a polynomial in this book. A reference such as "D2, Section 9.4" points to a section of D2.

## The four parts

Part I, Chapters 1 to 3, has posets. Chapter 1 proves the theorems of Mirsky and Dilworth on chains and antichains, and finds a least cover by chains with a matching. Chapter 2 counts the ways to put the elements of a poset in one line, and proves Linial's theorem on sorting. Chapter 3 writes a poset as the intersection of a few linear orders, and proves Hiraguchi's bound on the dimension.

Part II, Chapters 4 to 7, has lattices. Chapter 4 sorts lattices into distributive, modular and semimodular ones, with $N_5$ and $M_3$ as the tests. Chapter 5 proves Birkhoff's theorem: each finite distributive lattice is the lattice of down-sets of a poset. Chapter 6 computes Möbius functions with the theorems of Weisner and Crapo. Chapter 7 reads a Möbius function as the Euler characteristic of a complex, and computes it with labellings of the chains.

Part III, Chapters 8 to 11, has matroids. Chapter 8 gives the descriptions by independent sets, bases, circuits, rank and closure, and proves that the greedy algorithm works exactly for matroids. Chapter 9 shows that simple matroids and geometric lattices are the same thing. Chapter 10 has duals and minors, matroids over a field, and Whitney's theorem on planar graphs. Chapter 11 builds the Tutte polynomial, the universal invariant of deletion and contraction.

Part IV, Chapters 12 and 13, has arrangements of hyperplanes. Chapter 12 defines the characteristic polynomial and computes it by counting points over a finite field. Chapter 13 proves Zaslavsky's theorem, which counts the regions and the bounded regions, as in the table at the start.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that the proofs of its sections use, and the program of @fig:d13-chapter-graph checks this section by section. The paths leave out the first section of each chapter, which has the opening question. Read it too: it needs nothing, and it says why the chapter exists.

- The shortest path to the milestone: Sections 4.2 to 4.7, 6.2 and 6.5. Then come Sections 8.2 to 8.5, 8.8, 9.2, 9.3, 12.2 to 12.4, 13.2 and 13.3.
- Posets: Chapters 1 to 3, then Sections 4.2, 4.4 to 4.7 and 5.2 to 5.6.
- Lattices and Möbius functions: Sections 2.2, 2.3, 2.5, 4.2 to 4.7, 5.2, 5.3, 5.6 and 6.2 to 6.8, then Chapter 7.
- Matroids: Sections 4.2 to 4.7 and 6.2 to 6.5, then Chapters 8 to 10.
- The Tutte polynomial: Sections 4.2 to 4.7, 6.2 to 6.5, 8.2 to 8.5 and 8.8. Then come Sections 9.2 to 9.4, 10.2, 10.3, 10.5, 10.6, 10.8 and 11.2 to 11.8.
- Arrangements: the shortest path to the milestone, with Sections 6.3, 6.4, 9.4 to 9.6, 12.5 to 12.8, 13.4 to 13.6 and 13.8.
- A course of one semester: Sections 1.2 to 1.4, 1.6, 2.2, 2.3, 4.2 to 4.7, 5.2, 5.3 and 6.2 to 6.5. Then come Sections 8.2 to 8.6, 8.8, 9.2 to 9.5, 10.2, 10.3 and 10.8. Last come Sections 11.2 to 11.4, 12.2 to 12.7 and 13.2 to 13.5.
