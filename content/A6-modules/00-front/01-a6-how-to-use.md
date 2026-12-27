---
title: How to use this book
---

A module is a vector space whose scalars come from a ring. With the ring $\mathbb{Z}$ a module is an abelian group, and with the ring $k[x]$ it is a vector space together with one linear map. A4 used these two cases to classify the finite abelian groups and to put a matrix into its rational and Jordan forms. This book takes the ring to be any ring, and in particular a ring that is not commutative, such as the matrices $M_n(k)$, the quaternions $\mathbb{H}$ or the group algebra $k[G]$ of a finite group. Its main theorem, the Artin-Wedderburn theorem, says that a ring whose modules all split into simple pieces is a product of matrix rings over division rings. For example $\mathbb{Q}[S_3] \cong \mathbb{Q} \times \mathbb{Q} \times M_2(\mathbb{Q})$, and $\mathbb{C}[G]$ is a product of rings $M_{n_i}(\mathbb{C})$ for every finite group $G$. On the way the book builds the tools that the rest of algebra uses every day: exact sequences, projective, injective and flat modules, the tensor product and Hom, and length. It ends with the central simple algebras, the Brauer group and Morita equivalence. @fig:a6-chapter-graph shows the five parts of the book and how they depend on each other.

::: figure fig:a6-chapter-graph {fig=a6-front-chapter-graph width=0.95}
The fourteen chapters of this book in five parts, with short titles. Every part uses Part I, so Part I is drawn as a band under the others. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. A part also uses every part from which a path of arrows reaches it, so Part V uses Part III through Part IV.
:::

## Why read it

Modules are the common language of algebra. A representation of a group is a module over its group algebra, and an ideal of a ring is a module over the ring. A system of linear equations with integer coefficients is a map of free $\mathbb{Z}$-modules. Exact sequences and the snake lemma are the first steps of homological algebra and of algebraic topology. The tensor product makes a real vector space complex, multiplies two fields, and builds the exterior algebra of A2 over any ring. The Artin-Wedderburn theorem is the base of the theory of characters of finite groups, and the quaternion algebras and the Brauer group lead to number theory. Each of these ideas is also a computation that you can do by hand on a small case, and the book shows how.

When you finish the book, you can:

- work with left modules, right modules and bimodules over rings that are not commutative, such as $M_n(k)$, $k[G]$ and $\mathbb{H}$, and compute rings of endomorphisms;
- read and chase commutative diagrams, and prove and use the five lemma and the snake lemma;
- decide whether a module is free, projective, injective or flat in the standard cases, and build free resolutions;
- compute the Smith and Hermite normal forms by hand, and use them to solve linear systems over $\mathbb{Z}$, to find the critical group of a graph and to find the canonical forms of a matrix;
- compute tensor products and groups of homomorphisms, use right exactness and left exactness, and prove the tensor-Hom adjunction;
- compute tensor products of fields and of matrix algebras, localize a module, and use local properties;
- work with the tensor, symmetric, exterior and Clifford algebras, and prove the Cayley-Hamilton theorem over any commutative ring;
- compute the length of a module, and prove the Jordan-Hölder and Krull-Schmidt theorems for modules of finite length;
- prove Schur's lemma, decide whether a module is semisimple, and decompose semisimple modules and rings;
- prove the Artin-Wedderburn theorem and decompose the group algebras of small groups;
- compute the Jacobson radical, and prove and use Nakayama's lemma;
- work with quaternion algebras and central simple algebras, prove the Skolem-Noether theorem, the double centralizer theorem, Frobenius's theorem and Wedderburn's little theorem, and compute $\operatorname{Br}(\mathbb{R})$;
- prove that $R$ and $M_n(R)$ have the same modules, and state and use the Morita theorem.

## Who this book is for

The book is for students in the third year of university who have finished A2 Advanced Linear Algebra and A4 Rings. It is also for adults who work through it on their own, with a pencil and a computer, and often with a study group. It is one of the books of algebra in the third year, beside A5 Galois Theory and A8 Representations of Finite Groups. A8 starts from it, and so do A7 Commutative Algebra, A9 Lie Algebras, A10 Homological Algebra and A18 Noncommutative Rings.

You need Chapters 1, 2, 3, 4, 7, 8, 9, 10 and 11 of A4. They cover rings, ideals and quotient rings, rings of fractions, principal ideal domains, the Chinese remainder theorem, and modules over a commutative ring. They also cover the Smith normal form and the structure theorem, the rational and Jordan forms, and the chain conditions. This book recalls these results by their names and labels, and does not prove them again. You need Chapters 2, 7, 11 and 12 of A2, on quotient spaces, the Jordan form, the tensor product of vector spaces and exterior powers. You need the class equation and the Jordan-Hölder theorem for groups from A3, Chapters 4 and 9. Take the test @sec:a6-are-you-ready first. It takes about 45 minutes. Each answer names the section of A2, A3 or A4 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section starts with a module that you can compute in by hand, such as a finite abelian group, a vector space with a matrix, or a module over a ring of $2 \times 2$ matrices. Then it gives definitions, theorems with full proofs, and more examples. A long proof starts with its plan in numbered steps and a diagram of the proof. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Some sections give an algorithm, with a program in the language Go. The programs are in the folder `examples/A6` of the source of the book, with tests that check them. They compute Smith and Hermite normal forms, homology of complexes of free $\mathbb{Z}$-modules, critical groups of graphs, and tensor products and groups of homomorphisms of finite abelian groups. They also compute products in Clifford algebras, the decomposition of group algebras, Jacobson radicals and quaternion algebras. Each one prints numbers that you can check by hand on a small case.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from classic papers and books. Every exercise has a solution or a hint at the end of its chapter.

Boxes with the name "In Lean" stand after many statements of this book. Such a box gives the name of the statement in Lean and the statement as Lean reads it, and you can skip it. Many theorems of the book are also proved in Lean, a computer program that checks every step of a proof, in the Lean library of the series, and each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on. The Lean library Mathlib has much of the theory of modules, including exact sequences, projective and injective modules, tensor products, semisimple modules, the Artin-Wedderburn theorem, the Jacobson radical and Morita equivalence. It does not have the Krull-Schmidt theorem, the Skolem-Noether theorem, the double centralizer theorem or Frobenius's theorem, so the theorems on these have no Lean proof yet.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Four kinds of module come back in every chapter. The first two are $\mathbb{Z}$-modules, which are abelian groups, and $k[x]$-modules, which are vector spaces with a matrix. The other two are modules over the matrix ring $M_2(k)$ and modules over the group algebra $k[C_n]$ of a cyclic group. Before you read a general theorem, check it on one of them. Before you read a proof with a diagram, copy the diagram and chase one element through it. Most diagrams of the book are squares and rows of maps, and an element that you follow with your finger shows why the proof works.

A computer is useful for matrices larger than $3 \times 3$ and for group algebras of dimension more than 6, and the Go programs of the book do these. Do the small cases by hand first. The Smith normal form of a $3 \times 3$ integer matrix and the decomposition of $\mathbb{Q}[C_6]$ take a few minutes with a pencil, and they teach more than the program does.

## Notation

Rings are written $R$ and $S$. They have a $1$ and are not always commutative. A field is $k$ or $K$, and a division ring is $D$. A module is a left module unless we say otherwise. ${}_R M$ is a left $R$-module and $M_R$ is a right $R$-module, and ${}_R M_S$ is an $(R, S)$-bimodule. $R^{\mathrm{op}}$ is the opposite ring of $R$. $\operatorname{Hom}_R(M, N)$ is the group of $R$-module homomorphisms from $M$ to $N$, and $\operatorname{End}_R(M)$ is the ring of endomorphisms of $M$. $M \otimes_R N$ is the tensor product of a right module $M$ and a left module $N$. $S^{-1}M$ is the localization of a module at a multiplicative set $S$, and $M_{\mathfrak{p}}$ its localization at a prime $\mathfrak{p}$. $\ell(M)$ is the length of $M$, $\operatorname{soc}(M)$ is its socle, and $J(R)$ is the Jacobson radical of $R$. In A2 the letter $J$ is a Jordan matrix; in this book $J(R)$ is always the radical.

$M_n(R)$ is the ring of $n \times n$ matrices over $R$, and $T_n(k)$ is the ring of upper triangular matrices over $k$. $k[G]$ is the group algebra of a finite group $G$ over $k$, and $C_n$ is the cyclic group of order $n$. $\mathbb{H}$ is the ring of Hamilton's quaternions, $(a, b)_k$ is the quaternion algebra over $k$ with $i^2 = a$, $j^2 = b$ and $ij = -ji$, and $\operatorname{Br}(k)$ is the Brauer group of $k$. $\mathbb{Z}/n$, $\mathbb{Z}_{(p)}$ and $\mathbb{Z}(p^\infty)$ are the integers modulo $n$, the rationals with denominators prime to $p$, and the Prüfer group. A reference such as "A4, Section 9.3" points to a section of A4.

## The five parts

Part I, Chapters 1 to 4, gives the language: modules over any ring, bimodules and rings of endomorphisms, exact sequences with the five lemma and the snake lemma, and free and projective modules. Its last chapter puts the structure theorem of A4 to work on integer linear systems, critical groups of graphs and normal forms of matrices. Part II, Chapters 5 to 8, builds the two functors of the subject, the tensor product and Hom, and proves the adjunction between them. It uses the adjunction for injective and flat modules, for localization, and for the tensor, symmetric, exterior and Clifford algebras. Part III, Chapter 9, measures modules by their length and proves the Jordan-Hölder and Krull-Schmidt theorems. Part IV, Chapters 10 to 12, studies semisimple modules and rings, proves the Artin-Wedderburn theorem, and uses the Jacobson radical to study the rings that are not semisimple. Part V, Chapters 13 and 14, studies central simple algebras, the quaternion algebras and the Brauer group, and ends with Morita equivalence, which says when two rings have the same modules.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books.

- The core, for every reader: Chapters 1 to 3, 5 and 6.
- The path to representations of finite groups (A8): Chapters 1 to 3, 5, 6 and 9 to 13.
- The path to commutative algebra (A7): Chapters 1 to 7 and 9, and Sections 8.1 to 8.5 and 12.1 to 12.5. Chapter 8 is needed up to the Fitting ideals, and Chapter 12 for the radical, Nakayama's lemma and Artinian rings. Sections 12.4 and 12.5 quote four results on semisimple rings from Chapters 10 and 11. On this path, read their statements and take them as given.
- The path to homological algebra (A10): Chapters 1 to 3 and 5 to 8, with Chapters 13 and 14 for two of its sections.
- The path to Lie algebras and noncommutative rings (A9 and A18): Chapters 1, 2, 5, 8, 9 and 10.
- The path for computation and applications: Chapters 1 to 5.
- A course of one semester: Chapters 1 to 3, 5, 6 and 9 to 11.
