---
title: How to use this book
---

A square has eight symmetries: four rotations and four reflections. Do one symmetry and then another, and the result is again one of the eight. The Rubik cube has more than $4 \times 10^{19}$ positions, and every position comes from the start by a sequence of turns. The numbers $1, 2, \dots, 12$ on a clock add with the rule $7 + 8 = 3$. All three are groups. This book teaches you to work with groups, to take a finite group apart into pieces that you can name, and to decide which groups of a given order exist. Its last chapter lists all groups with at most 15 elements and proves that the list is complete. @fig:a3-chapter-graph shows the five parts of the book and how they depend on each other.

::: figure fig:a3-chapter-graph {fig=a3-front-chapter-graph width=0.95}
The twelve chapters of this book in five parts, with short titles. Every part uses Part I, so Part I is drawn as a band under the others. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. Part II is used by Parts III, IV and V, and Part V also uses Part III.
:::

## Why read it

A group measures symmetry: of a figure, of a crystal, of an equation, of a puzzle. The same few ideas explain why the 15 puzzle has positions that you cannot reach, and why the integers modulo $n$ behave as they do. They also explain why a polynomial of degree 5 can have roots that no formula with radicals gives. Every later book of algebra starts here, and so do the books on geometry and topology that study symmetry.

When you finish the book, you can:

- work with groups given as symmetries, as permutations, as matrices, by tables and by generators and relations, and decide if two small groups are isomorphic;
- use subgroups and cosets, Lagrange's theorem, normal subgroups, quotient groups and the three isomorphism theorems;
- count with group actions: orbits and stabilizers, the class equation and Burnside's lemma;
- prove and use the three Sylow theorems;
- compute with permutations, prove that the alternating group $A_n$ is simple for $n \ge 5$, and compute the order of a group of permutations from its generators, the Rubik cube group included;
- build groups as direct and semidirect products, and classify the finitely generated abelian groups;
- break a finite group into simple pieces, and decide if it is solvable or nilpotent;
- read a presentation of a group, and find the order of the group from it by coset enumeration;
- list the 28 groups of order at most 15, and prove that the list is complete.

## Who this book is for

The book is for students in the second year of university who have finished F1 Proofs and A1 Linear Algebra. It is also for adults who learn on their own and want the group theory that the rest of mathematics uses. It is the first book of algebra in the second year. A4 Rings, A5 Galois Theory, G2 Classical Geometry and D8 Additive Combinatorics start from it.

You need all of F1: proofs, sets and functions, equivalence relations and quotient sets, induction, divisibility and congruences. You need Chapters 2 to 7 and 10 of A1: matrices and their products, subspaces, bases, linear maps with their kernels and images, determinants, the sign of a permutation and orthogonal matrices. Many readers have also read D1 Discrete Mathematics and A2 Advanced Linear Algebra. This book does not need them, but it says where they meet it. Take the test @sec:a3-are-you-ready first. It takes about 40 minutes. Each answer names the section of F1 or A1 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section starts with a picture or a small example with numbers, and then gives definitions, theorems with full proofs, and more examples. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Some sections give an algorithm, with a program in the language Go. The programs are in the folder `examples/A3` of the source of the book, with tests that check them. They compute with permutations, find subgroups, count orbits, find the order of a group of permutations, compute the Smith form of an integer matrix and enumerate cosets.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers and classic books. Every exercise has a solution or a hint at the end of its chapter.

Boxes with the name "In Lean" stand after many statements of this book. Such a box gives the name of the statement in Lean and the statement as Lean reads it, and you can skip it. Many theorems of the book are also proved in Lean, a computer program that checks every step of a proof, in the Lean library of the series. F1 teaches how to read Lean, from Section 1.6 on.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Test each definition on small groups. The symmetries of a triangle and of a square, the integers modulo 12 and the permutations of four objects show most of the ideas of the book. Write out their tables, draw their pictures, and check each new theorem on them before you read its proof.

A computer is useful to check computations with large groups, and the Go programs of the book do most of them. Do the small ones by hand first.

## Notation

The product of two elements $g$ and $h$ of a group is written $gh$, and the identity element is $e$. For groups of numbers and of matrices the identity is $1$ or $I$, and for abelian groups written with $+$ it is $0$. The integers modulo $n$ with addition are the group $\mathbb{Z}/n\mathbb{Z}$, shortened to $\mathbb{Z}/n$. F1 writes $\mathbb{Z}_n$ for the same set. $C_n$ is a cyclic group of order $n$ written with multiplication. $D_n$ is the group of the $2n$ symmetries of a regular polygon with $n$ sides. Some books write $D_{2n}$ for this group, with the order in the index. $S_n$ is the group of all permutations of $\{1, \dots, n\}$, and $A_n$ is its subgroup of even permutations. $Q_8$ is the quaternion group, and $V_4$ is the Klein four-group.

Permutations are functions, so a product of permutations acts from right to left: $\sigma\tau$ means first $\tau$, then $\sigma$, as for the composition $f \circ g$ in F1. Some books and computer programs use the other order, and Chapter 1 shows how to translate. A reference such as "F1, Section 9.5" points to a section of F1.

## The five parts

Part I, Chapters 1 to 3, gives the language: groups and their examples, subgroups and cosets with Lagrange's theorem, and homomorphisms, normal subgroups and quotient groups with the isomorphism theorems. Part II, Chapters 4 to 6, lets a group act on a set. It counts orbits, proves the class equation and the Sylow theorems, and studies the symmetric and alternating groups and the puzzles that they model. Part III, Chapters 7 and 8, builds new groups as direct and semidirect products, and classifies the finitely generated abelian groups with the Smith form of an integer matrix. Part IV, Chapters 9 and 10, breaks a group into simple pieces and asks which groups are solvable and which are nilpotent. Part V, Chapters 11 and 12, gives groups by generators and relations, and ends with the classification of the groups of order at most 15.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books.

- The core path, for one semester: Chapters 1 to 5, Sections 6.1 to 6.3 and 6.6, Sections 7.1 to 7.3, and Chapter 8.
- The path to A4 Rings: Chapters 1 to 3, Section 7.1 and Chapter 8.
- The path to A5 Galois Theory: Chapters 1 to 6, 9 and 10.
- The path to G2 Classical Geometry: Chapters 1 to 4, Sections 6.1 to 6.3, and Chapter 7.
- The computation path: Chapters 1, 2 and 4, Section 6.7, Sections 8.3 and 8.4, Section 11.4 and Chapter 12, with the Go programs.
- The counting path: Chapters 1, 2 and 4, Sections 6.1 and 6.2, and Section 8.5.
