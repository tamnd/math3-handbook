---
title: How to use this book
---

Turn a ball about its center. Its positions form the group $SO(3)$, since one turn after another is again a turn. The positions also form a space. Near each position three numbers describe the others, no position is missing, and a path leads from each one to each other. The product of two turns depends smoothly on both of them. Which other spaces are groups in this way?

In dimension 1 there is only the circle, and in dimension 2 only the torus. In dimension 3 there are three. They are the torus $T^3$, the group $SO(3)$, and the group $SU(2)$, whose space is the sphere $S^3$. The dimensions 4 and 5 have four such groups each, and dimension 6 has eight. Your list may miss one that nobody has thought of. How can you be sure that it does not?

The answer is a picture that you can draw with a pencil. Each compact connected Lie group holds a largest torus, and the torus gives a lattice, a regular pattern of points. In the lattice lies a finite set of vectors, the roots. The lattice, the roots and their dual vectors determine the group. Each such picture that satisfies a few short rules comes from a group. So a question about curved spaces becomes a question about finite sets of vectors.

The same picture lists all the ways in which the group acts by matrices on a complex vector space. For $SU(2)$ there is one irreducible action in each dimension $d = 1, 2, 3, \dots$. An element with the eigenvalues $e^{it}$ and $e^{-it}$ acts there with the trace $\sin(dt)/\sin t$. Hermann Weyl found the formula that replaces these fractions for each compact connected group. The classification and Weyl's formula are the milestone of this book. @fig:g12-chapter-graph shows the twelve chapters of the book in four parts and how they depend on each other.

::: figure fig:g12-chapter-graph {fig=g12-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the four parts. The shaded Chapters 1 to 10 hold the proof of the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses chapters from which a path of arrows reaches it. Only the arrows that no other path of arrows gives are drawn. Of Chapters 6 to 10, Chapter 11 uses only Sections 8.1 to 8.5 and 10.4, and these use nothing of Chapters 6, 7 and 9. So you can go from Chapter 5 through these six sections to Chapter 11. Chapter 12 uses only Chapters 1, 2, 3 and 5.
:::

## Why read it

A symmetry of a figure, of an equation or of a law of physics is an element of a group. When the symmetries can change little by little, the group is a Lie group. The rotations of space, the transformations of special relativity and the unitary matrices of quantum mechanics are examples. Sophus Lie saw that such a group is nearly determined by its tangent space at the neutral element, with one bracket. This turns questions about a curved space into linear algebra.

The first question of the book is how much the Lie algebra knows. It knows the product near the neutral element, by an explicit series of brackets. It does not know whether a loop in the group can be shrunk to a point. These two facts together give a full answer.

The second question is how a group acts on vectors. For a compact group you can take averages over the whole group. Then each representation splits into irreducible ones, and each continuous function on the group is a limit of sums of their matrix entries. This is the Fourier series again, with matrices in place of the numbers $e^{int}$.

When you finish the book, you can:

- find the Lie algebra, the dimension, the components and the center of a group of matrices;
- multiply two exponentials with the formula of Baker, Campbell and Hausdorff, and say how large the error is;
- decide when a subgroup is a Lie group and when a quotient is a manifold;
- compute the fundamental groups of the classical groups;
- pass from a map of Lie algebras to a map of groups, and say when this is not possible;
- integrate over a group, find its modular function, and take a random rotation with the uniform law;
- split a representation of $SU(2)$ or $SO(3)$ into irreducible ones by characters;
- expand a function on a compact group in matrix entries, and use this to study a random walk;
- find a maximal torus, the roots and the Weyl group of a compact group;
- compute characters and dimensions by Weyl's formulas;
- read off a compact group from its root datum, and list all compact connected groups with a given Lie algebra;
- factor a matrix by the decompositions of Cartan, Iwasawa and Bruhat;
- decide when a set of lattices in $\mathbb{R}^n$ has a compact closure, and prove that $SL(n, \mathbb{Z})$ has finite covolume in $SL(n, \mathbb{R})$.

## Who this book is for

The book is for students in the first year of a graduate program who know manifolds, coverings, semisimple Lie algebras and compact operators. It is also for adults who learn on their own. N26 Abstract Harmonic Analysis, N42 Smooth Ergodic Theory and Rigidity, T11 Automorphic Forms, C16 Quantum Field Theory and X8 Homogeneous Dynamics start from it.

You do not need Riemannian geometry, algebraic geometry or the representations of finite groups. You need these parts of earlier books.

- From G4 Manifolds: Chapters 1 to 5, 8, 9, 11 and 12, and Sections 10.5 and 10.6 on the degree of a map. Chapter 12, on Lie groups, is used most.
- From G5 Algebraic Topology: Chapters 1, 2 and 4. They give the fundamental group, coverings and the universal cover.
- From A9 Lie Algebras: all twelve chapters. Chapters 1 to 6 are used from the start, and Chapters 7 to 12 from Chapter 8 of this book on. This book does not prove again what A9 proves about roots.
- From N6 Measure: Chapters 1 to 8, 11 and 12, with Fubini's theorem, the change of variables and Radon measures.
- From N7 Functional Analysis: Chapters 2, 3, 9 and 10, with the spectral theorem for compact self-adjoint operators.
- From N3 Real Analysis: Ascoli's theorem and the theorem of Stone and Weierstrass.
- From A2, A4 and A6: the spectral theorem and the polar decomposition of a matrix, subgroups of $\mathbb{Z}^n$ with their bases, and Schur's lemma.

The closure of this book also holds A1, A3, F1, F3, G1, N1 and N2, and school volumes. Take the test @sec:g12-are-you-ready first. It takes about 70 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves. Most of these problems are about rotations, about small matrices or about numbers that you can compute.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. An idea is first seen on the circle, on $SU(2)$ and $SO(3)$, or on the group of the maps $x \mapsto ax + b$. Then come $U(n)$ and the other classical groups, and the general group comes last. Theorems have full proofs, and a long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the series of brackets for a product, a random rotation, the characters of a compact group, and the shortest vector of a lattice. The programs are in the folder `examples/G12` of the source of the book, with tests that check their numbers against exact values.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has the Lie algebra of a Lie group, Haar measure with the modular function, and root systems. It has no exponential map of a Lie group and no theorem of Peter and Weyl, so most theorems of this book still wait for a formal proof. Each chapter has one exercise in Lean. A box with the name "In Lean" gives the Lean name of the statement above it and the statement as Lean reads it, and you can skip it. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, many of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

Some theorems are stated without proof, because their proofs need other tools. The theorem of Gleason and Yamabe on groups with no small subgroups is one of them. The theorem of Borel and Weil is another in its usual form with holomorphic sections. Section 9.8 proves a form of it that speaks only of functions on the group. Siegel's mean value theorem in Section 12.6 is stated for all $n$ and proved for $n = 2$. The classification in Section 10.6 uses Serre's theorem for four exceptional types, and A9 states that theorem without proof. The text marks each of them and says where to find its proof. The last sections of Chapters 6 and 11 show where the chapter meets a book outside the closure. These books are A8 Representations of Finite Groups and G8 Riemannian Geometry. Section 12.10 looks ahead in the same way to G30 Lattices and Rigidity. No other section of this book uses one of these three books.

## How to read

Read with a pencil, and test each statement on a small group. A theorem on Lie groups has at least three parts that can fail, so ask three questions.

First, is the group connected? The Lie algebra sees only the component of the neutral element. $O(3)$ and $SO(3)$ have the same Lie algebra.

Second, is the group simply connected? If it is, each map of Lie algebras comes from a map of groups. $SU(2)$ is simply connected and $SO(3)$ is not, and most errors with signs come from this difference.

Third, is the group compact? For a compact group you can take averages, and the exponential map of a connected one is onto. Both can fail for $SL(2, \mathbb{R})$.

A few groups come back in many chapters. Test each new theorem on them.

- The circle $U(1)$ and the torus $T^n$, where the book becomes the theory of Fourier series and lattices.
- $SU(2)$ and $SO(3)$, the smallest compact connected groups that are not abelian.
- $SU(3)$ with its six roots, the smallest simple group for which the picture has dimension 2.
- The group of the maps $x \mapsto ax + b$ with $a > 0$, whose left and right Haar measures differ.
- The Heisenberg group of the triangular $3 \times 3$ matrices with ones on the diagonal, for which the series of brackets stops after one bracket.
- $SL(2, \mathbb{R})$, which moves the hyperbolic plane, and its subgroup $SL(2, \mathbb{Z})$.

## Notation

$G$ is a Lie group with the neutral element $e$ and the Lie algebra $\mathfrak{g}$, and each statement says whether $G$ is connected or compact. $G_0$ is the component of $e$. $H$ is a closed subgroup, $K$ a compact group and $T$ a torus, with the algebras $\mathfrak{h}$, $\mathfrak{k}$ and $\mathfrak{t}$. As in G4, the bracket of $\mathfrak{g}$ comes from left-invariant vector fields. For matrices it is $XY - YX$. $\mathrm{Ad}$ and $\mathrm{ad}$ are the adjoint representations of $G$ and of $\mathfrak{g}$.

Books differ in the name of the symplectic groups. Here $Sp(n)$ is the compact group of the quaternionic unitary $n \times n$ matrices, so $Sp(1)$ is $SU(2)$. The groups $Sp(2n, \mathbb{R})$ and $Sp(2n, \mathbb{C})$ preserve an alternating form, and the number in the name is the size of the matrix.

$\mu_G$ is a left Haar measure on $G$, and it has total mass 1 if $G$ is compact. The modular function $\Delta_G$ is defined by
$$ \mu_G(Ag) = \Delta_G(g)\,\mu_G(A) . $$
Some books write $\Delta_G$ for the inverse of this function. $V_m$ is the irreducible representation of $SU(2)$ of dimension $m + 1$, and $\chi_V$ is the character of $V$.

The roots of a compact group $G$ with a maximal torus $T$ are real on $i\mathfrak{t}$, as in A9. So $e^\lambda$ is the character of $T$ with $e^\lambda(\exp H) = e^{\lambda(H)}$ for $H \in \mathfrak{t}$. $X^*(T)$ is the lattice of these weights $\lambda$, and $X_*(T)$ is the dual lattice in $i\mathfrak{t}$. $\Phi$ is the set of the roots, $\alpha^\vee$ is the coroot of $\alpha$, $W$ is the Weyl group and $\rho$ is half the sum of the positive roots. $V(\lambda)$ is the irreducible representation of highest weight $\lambda$, which A9 writes $L(\lambda)$.

A reference such as "A9, Section 12.6" points to a section of A9.

## The four parts

Part I, Chapters 1 to 4, is about a Lie group and its Lie algebra. Chapter 1 gives the classical groups, their components and the adjoint representation. Chapter 2 finds the product of two exponentials from brackets. Chapter 3 proves that each closed subgroup is a Lie group and that its cosets form a manifold. Chapter 4 says which maps and which subgroups come from the algebra.

Part II, Chapters 5 to 7, is about integration and representations. Chapter 5 builds the measure that a group preserves, and it takes averages over a compact group. Chapter 6 finds all representations of $SU(2)$ and $SO(3)$. Chapter 7 proves the theorem of Peter and Weyl, the Fourier series of a compact group.

Part III, Chapters 8 to 10, proves the milestone. Chapter 8 shows that all maximal tori of a compact connected group are conjugate, and it finds the roots and the Weyl group. Chapter 9 computes the integral over the group by an integral over the torus, and Weyl's character formula follows. Chapter 10 classifies the groups by their root data, and it builds the group $G_2$ from the octonions.

Part IV, Chapters 11 and 12, leaves the compact groups. Chapter 11 factors a semisimple group into a compact group, a group of diagonal matrices and a group of triangular ones. Chapter 12 studies discrete subgroups with a quotient of finite volume. Its main example is $SL(n, \mathbb{Z})$, and Mahler's criterion says which sets of lattices have a compact closure.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that its sections use, and the program of @fig:g12-chapter-graph checks this section by section. Two proofs also use the result of an exercise. The proof in Section 3.7 uses @exr:gliea-un-quotient, and the one in Section 12.7 uses @exr:mahl-cocompact.

- The milestone. For Parts I and II read Sections 1.1 to 1.7, 2.1 to 2.6, 3.1 to 3.8, 4.1 to 4.6 and 4.8. Go on with Sections 5.1 to 5.3, 5.5, 5.6, 6.1 to 6.3, 7.1 to 7.4 and 7.6. For Part III read Sections 8.1 to 8.8, 9.1 to 9.6 and 10.1 to 10.7.
- Harmonic analysis on compact groups, with no roots. Read Sections 1.1 to 1.7, 2.1 to 2.7, 3.1 to 3.8, 4.1 to 4.4 and 4.8. Then read Sections 5.1 to 5.4, 5.6, 6.1 to 6.4, 7.1 to 7.6 and 7.9.
- The path to N26 Abstract Harmonic Analysis. Read Sections 1.1 to 1.7, 2.1 to 2.6, 3.1 to 3.8, 4.1 to 4.4, 4.8 and 5.1 to 5.6. Then read Sections 6.1 to 6.4, 6.6, 6.7, 7.1 to 7.4, 7.6 to 7.8, 8.1 to 8.5, 10.4 and 11.1 to 11.6.
- The path to X8 Homogeneous Dynamics and G30 Lattices and Rigidity. Read Sections 1.1 to 1.7, 2.1 to 2.6, 3.1 to 3.8 and 4.1 to 4.4. Then read Sections 5.1 to 5.6, 8.1 to 8.5, 10.4, 11.1 to 11.7 and 12.1 to 12.8.
- The path to T11 Automorphic Forms: Chapters 1 to 7, Sections 8.1 to 8.5 and 10.4, and Chapters 11 and 12.
- The path to C16 Quantum Field Theory: Chapters 1 to 10, and Sections 11.1 to 11.4 and 11.8.
- The path to N42 Smooth Ergodic Theory and Rigidity. Read Sections 1.1 to 1.6, 2.1 to 2.5, 3.1, 3.2 and 3.4 to 3.6. Then read Sections 5.1 to 5.3 and 5.5.
- A course of one semester. Start with Sections 1.1 to 1.8, 2.1 to 2.6, 3.1 to 3.8, 4.1 to 4.4 and 4.8. Then come Sections 5.1 to 5.6, 6.1 to 6.4, 7.1 to 7.4, 7.6, 8.1 to 8.8 and 9.1 to 9.6.
