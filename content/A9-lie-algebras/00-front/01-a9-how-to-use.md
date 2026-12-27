---
title: How to use this book
---

Take the three matrices $e = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$, $h = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$ and $f = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$. Their commutators are $[h, e] = 2e$, $[h, f] = -2f$ and $[e, f] = h$. These three rules decide every module of finite dimension of the algebra $\mathfrak{sl}_2$ that the matrices span. There is one irreducible module in each dimension $m + 1$, and on it $h$ has the eigenvalues $m, m - 2, \dots, -m$. In $\mathfrak{sl}_3$ the diagonal matrices take the part of $h$. Their eigenvalues on the six matrix units off the diagonal are the six corners of a regular hexagon, the root system $A_2$. This book shows that every semisimple Lie algebra over $\mathbb{C}$ comes from such a picture, and that the pictures are few. @fig:a9-chapter-graph shows the twelve chapters of the book and how they depend on each other.

::: figure fig:a9-chapter-graph {fig=a9-front-chapter-graph width=0.95}
The twelve chapters of this book in five parts, with short titles. Each box names its part, and the boxes of each part share a color. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses every chapter from which a path of arrows reaches it.
:::

## Why read it

A Lie algebra is a vector space with a product, the bracket, that is bilinear and alternating and obeys the Jacobi identity. Every space of matrices that is closed under the commutator $[x, y] = xy - yx$ is a Lie algebra, and so is $\mathbb{R}^3$ with the cross product. The tangent space of a group of matrices at the identity is a Lie algebra.

The first half of the book is the structure theory. A semisimple algebra over $\mathbb{C}$ has a nondegenerate Killing form and a Cartan subalgebra, which acts on the rest by commuting diagonal matrices. The eigenvalues of this action are the roots. They form a root system, and a root system has a short code, its Dynkin diagram. There are four infinite families of diagrams, $A_n$, $B_n$, $C_n$ and $D_n$, and five exceptional ones, $E_6$, $E_7$, $E_8$, $F_4$ and $G_2$. So the semisimple Lie algebras over $\mathbb{C}$ come in a list that fits on one page.

The second half is the theory of modules. By Weyl's theorem, every module of finite dimension of a semisimple algebra over $\mathbb{C}$ is a direct sum of irreducible modules. Each irreducible module has a highest weight. The Weyl character formula gives the dimension of each of its weight spaces, and the Weyl dimension formula gives its dimension as a product over the positive roots.

When you finish the book, you can:

- write down the bracket table of a small Lie algebra, check the Jacobi identity, and find its ideals, its center and its derived algebra;
- build every irreducible module of $\mathfrak{sl}_2$, decompose tensor products by the Clebsch-Gordan formula, and compute the Casimir element on each module;
- compute a Killing form, prove Cartan's criteria, and decide by the Killing form whether an algebra is semisimple;
- prove Weyl's theorem that every module of finite dimension of a semisimple Lie algebra over $\mathbb{C}$ is semisimple;
- find a Cartan subalgebra and the root space decomposition of $\mathfrak{sl}_n$, $\mathfrak{so}_n$ and $\mathfrak{sp}_{2n}$, and prove that each root space has dimension 1;
- find a base of a root system, its highest root and its Weyl group, and prove that the Weyl group acts freely and transitively on the Weyl chambers;
- prove the classification of the connected Dynkin diagrams, build each root system, and read off the dimension of each simple Lie algebra;
- build the Verma modules and their irreducible quotients, and prove that $L(\lambda)$ has finite dimension exactly when $\lambda$ is dominant integral;
- compute weight multiplicities by Freudenthal's formula, prove the Weyl character formula, and compute dimensions by the Weyl dimension formula.

## Who this book is for

The book is for students in the fourth year of university who have finished A6 Modules. A11 Algebraic Groups, A19 Quiver Representations, A20 Kac-Moody Algebras, A28 Tensor Rank, C14 Quantum Mechanics, F25 Tensor Categories and G12 Lie Groups start from this book.

From A6 you need Chapters 1, 2, 5, 8, 9 and 10, which form the reading path of A6 to this book. These give modules, exact sequences, tensor products, the tensor and symmetric algebras, length, and semisimple modules with Schur's lemma.

From A2 Advanced Linear Algebra you need Chapters 4, 5, 10, 11 and 12. These give commuting operators, the Jordan-Chevalley decomposition, bilinear forms, tensor products and the symmetric and exterior powers. Lie's theorem in Chapter 3 extends the common eigenvector of A2, Chapter 4 from commuting operators to a solvable algebra of operators.

From A3 Groups you need Chapters 10 and 11, with Section 7.6. These give the derived series and the lower central series, solvable and nilpotent groups, presentations and the symmetries of the cube. Chapter 3 of this book copies the two series of A3 for Lie algebras. The dihedral groups and the symmetries of the cube return in Chapter 8 as the Weyl groups of $A_2$, $B_2$, $G_2$ and $B_n$.

From A1 Linear Algebra you need the cross product, the trace, the reflections in a hyperplane and the tests for a positive definite matrix. The closure of this book also holds A4, F1, N1 and the school volumes except S22. G4 Manifolds, A8 Representations of Finite Groups and D2 Combinatorics are not in the closure. Four sections link to them, and you can skip these: Section 1.9 to G4, Section 2.9 to D2, and Sections 5.8 and 12.10 to A8. Take the test @sec:a9-are-you-ready first. It takes about 45 minutes. Each answer names the section of A2, A3 or A6 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and an opening question about one of the algebras of @sec:a9-algebras, such as which matrices of $\mathfrak{sl}_2$ commute with $h$. The chapter answers the question by hand on that algebra before it states a theorem for all algebras.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section gives definitions, theorems with full proofs, and worked examples. A long proof starts with its plan in numbered steps, and the proof follows the plan.
5. Programs. Each chapter has a package in the language Go, in the folder `examples/A9` of the source of the book, with tests that check it. Each chapter also has 9 to 11 figures, each drawn by a program in the folder `figs/A9`.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Eighteen exercises on a ladder of four steps. One star (★) is a direct use of a section, and four stars (★★★★) are harder problems, some of them from classic papers. One exercise asks you to compute with the program of the chapter, and one asks you to write a proof in Lean. Every exercise has a solution or a hint.

A few theorems are stated without proof, because their proofs need more than this book can hold. Among them are the theorems of Levi and Ado in Chapter 5, the conjugacy of Cartan subalgebras in Chapter 6 and Serre's theorem in Chapter 9. The text marks each of them, says where to find its proof, and checks it on the algebras of the book.

Lean is a computer program that checks every step of a proof, and F1 teaches how to read it, from Section 1.6 on. A box with the name "In Lean" gives the Lean name of the statement above it and the statement as Lean reads it, and you can skip it. The library of the series has a module for each chapter of this book. The Lean library Mathlib has Lie algebras, Engel's and Lie's theorems, the Killing form, root systems and the Weyl group. It has no Weyl theorem on complete reducibility, no PBW theorem and no Weyl character formula, so these results have no Lean proof yet.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read the proof of a general theorem, check the theorem by hand on one of the algebras. After you read the proof, close the book and write it again in your own words.

The book keeps three rules.

- The same algebras run through the book, and @sec:a9-algebras lists them. The root systems $A_2$, $B_2$ and $G_2$ in the plane come back in every chapter from Chapter 6 on, and Chapter 9 adds $E_8$ in $\mathbb{R}^8$.
- A picture or a worked bracket comes before each abstract step, and each theorem is followed by a check on one of the algebras.
- A Go program computes again every bracket table, Killing form, root system, Weyl group order and character of the text, with exact rational arithmetic.

You can check some numbers of the book now. In the basis $e, h, f$ of $\mathfrak{sl}_2$ the Killing form has $\kappa(e, f) = 4$ and $\kappa(h, h) = 8$. So $\kappa(x, y) = 4 \operatorname{tr}(xy)$, and the determinant of its matrix is $-128$. On $\mathfrak{sl}_3$ the Killing form is $6 \operatorname{tr}(xy)$, and on $\mathfrak{so}_3$ it is $-2$ times the dot product. The module of $\mathfrak{sl}_3$ with highest weight $(2, 2)$ has dimension 27, and its weight space of weight 0 has dimension 3. The root system $E_8$ has 240 roots, and its Weyl group has order 696729600. Chapters 4, 8, 9 and 12 explain these numbers.

## Notation

All Lie algebras are over a field $k$, and from Chapter 4 on over $\mathbb{C}$ unless a section says otherwise. $L$ is a Lie algebra and $\mathfrak{g}$ a semisimple one. $[x, y]$ is the bracket, and $\operatorname{ad} x$ is the map $y \mapsto [x, y]$. $\mathfrak{n}_n$ and $\mathfrak{b}_n$ are the strictly upper triangular and the upper triangular $n \times n$ matrices. $V(m)$ is the irreducible module of $\mathfrak{sl}_2$ of dimension $m + 1$. $L^{(i)}$ is the derived series, $L^i$ the lower central series, $Z(L)$ the center and $\kappa$ the Killing form.

$\mathfrak{h}$ is a Cartan subalgebra, $\Phi$ the set of roots and $L_\alpha$ the root space of a root $\alpha$. $\langle \beta, \alpha \rangle = 2(\beta, \alpha)/(\alpha, \alpha)$, and $s_\alpha$ is the reflection in $\alpha$. $\alpha_1, \dots, \alpha_\ell$ are the simple roots, $\Phi^+$ the positive roots, $W$ the Weyl group, $\omega_1, \dots, \omega_\ell$ the fundamental weights and $\rho$ the Weyl vector. $U(L)$ is the universal enveloping algebra, $M(\lambda)$ the Verma module and $L(\lambda)$ its irreducible quotient.

Roots are written in the basis of simple roots, and weights in the basis of fundamental weights, as $(2, 2)$ for $2\omega_1 + 2\omega_2$. Cartan matrices and the numbering of simple roots follow Bourbaki: the entry $(i, j)$ is $\langle \alpha_i, \alpha_j \rangle$. The letter $h$ names the element of $\mathfrak{sl}_2$, and $\mathfrak{h}$ a Cartan subalgebra. A reference such as "A2, Theorem 5.4" points to a result of A2.

## The five parts

Part I, Chapters 1 and 2, is Lie algebras and $\mathfrak{sl}_2$. Chapter 1 builds the bracket, the classical algebras, ideals, derivations and modules, and proves that $\mathfrak{sl}_2$ is simple. Chapter 2 builds every irreducible module of $\mathfrak{sl}_2$ from a ladder of monomials.

Part II, Chapters 3 to 5, is about solvable and semisimple algebras. Chapter 3 proves the theorems of Engel and of Lie. Chapter 4 builds the Killing form and proves Cartan's criteria. Chapter 5 builds the abstract Jordan decomposition and the Casimir element, and proves Weyl's theorem.

Part III, Chapters 6 to 8, is the theory of roots. Chapter 6 finds the root space decomposition and a copy of $\mathfrak{sl}_2$ for each root. Chapter 7 states the axioms of a root system and draws the four root systems of rank 2. Chapter 8 builds the Weyl group and its action on the chambers.

Part IV, Chapter 9, is the classification, the milestone of the book. It proves that the connected Dynkin diagrams are the nine types $A_n$, $B_n$, $C_n$, $D_n$, $E_6$, $E_7$, $E_8$, $F_4$ and $G_2$. Then it returns from the root systems to the simple Lie algebras.

Part V, Chapters 10 to 12, is about modules. Chapter 10 builds the universal enveloping algebra and proves the Poincaré-Birkhoff-Witt theorem. Chapter 11 builds the Verma modules and matches the irreducible modules of finite dimension with the dominant weights. Chapter 12 proves Freudenthal's formula and the formulas of Weyl for the character and the dimension.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books. The program of @fig:a9-chapter-graph checks that each path holds every chapter that its chapters use.

- The core, for every reader: Chapters 1 to 6.
- The path to the milestone, and to A11 Algebraic Groups and A19 Quiver Representations: the core, then Chapters 7, 8 and 9. Section 9.7 states what a Lie algebra with generators and relations is, and Section 10.6 builds the free Lie algebra behind it.
- The path to G12 Lie Groups: the core, then Chapters 7 to 12. G12 uses the list of all types in Chapter 9 to classify the compact groups.
- The path to A20 Kac-Moody Algebras, F25 Tensor Categories, A28 Tensor Rank and C14 Quantum Mechanics: Chapters 1 to 12, in order.
- The path for a reader who wants the theory of $\mathfrak{sl}_2$ first: Chapters 1 and 2, then Sections 10.1 to 10.5 on the universal enveloping algebra of $\mathfrak{sl}_2$.
- A course of one semester: Chapters 1 to 7.
