---
title: Where to go next
---

You can now write the bracket table of a small Lie algebra and find its ideals, its center and its derived series. You can build every irreducible module of $\mathfrak{sl}_2$ and decompose a tensor product of two of them. You have proved the theorems of Engel, Lie, Cartan and Weyl. You can find the roots of $\mathfrak{sl}_n$, $\mathfrak{so}_n$ and $\mathfrak{sp}_{2n}$, draw a root system of rank 2 and compute its Weyl group. You have proved that the connected Dynkin diagrams are the nine types from $A_n$ to $G_2$. You can compute in the universal enveloping algebra, build a Verma module and compute a character by the formulas of Freudenthal and Weyl. These skills open several roads.

## G12 Lie Groups

Section 1.9 linked a group of matrices to its Lie algebra, the tangent space at the identity. G12 makes this link exact. It treats the exponential map, closed subgroups, the correspondence between Lie subalgebras and connected subgroups, Haar measure and the Peter-Weyl theorem. A compact connected group has a maximal torus, and its roots and Weyl group are those of Chapters 6 to 8. The Weyl character formula of Chapter 12 returns as an integral over the group, by the Weyl integration formula. The first examples are $\mathrm{SU}(2)$ and $\mathrm{SO}(3)$, whose Lie algebras both become $\mathfrak{sl}_2$ over $\mathbb{C}$. The map from $\mathrm{SU}(2)$ onto $\mathrm{SO}(3)$ has a kernel of order 2, so the two groups differ, and only the first has the modules $V(m)$ with $m$ odd. Its milestone is the classification of the compact connected Lie groups by their root data. It needs G4 Manifolds as well.

## A11 Algebraic Groups

The groups $\mathrm{GL}_n$, $\mathrm{SL}_n$ and the orthogonal and symplectic groups are cut out by polynomial equations, so they exist over every field. A11 studies such groups. It treats tori, Borel subgroups, the Bruhat decomposition and the reductive groups. The root systems of Chapter 7 become root data, which also record the lattice of characters of a maximal torus. Its milestone is that the split reductive groups over a field correspond one to one to the reduced root data. Over a field of prime characteristic the modules of these groups are not all semisimple, and Weyl's theorem of Chapter 5 fails. The characters of their simple modules are still not known for small primes. It needs A10 Homological Algebra and G7 Algebraic Varieties as well.

## A19 Quiver Representations

A quiver is a directed graph, and a representation puts a vector space at each vertex and a linear map on each arrow. Gabriel found that a connected quiver has finitely many indecomposable representations exactly when its graph is a Dynkin diagram of type A, D or E from Chapter 9. Then the dimension vectors of the indecomposable representations are the positive roots of Chapter 7. For the quiver with two vertices and one arrow, the indecomposable representations have the dimension vectors $(1, 0)$, $(0, 1)$ and $(1, 1)$. These are the three positive roots $\alpha_1$, $\alpha_2$ and $\alpha_1 + \alpha_2$ of $A_2$. A19 proves this theorem with reflection functors, which copy the simple reflections of Chapter 8. It needs A10 Homological Algebra as well.

## A20 Kac-Moody Algebras

Serre's theorem in Chapter 9 builds a semisimple algebra from its Cartan matrix by generators and relations. A20 keeps the relations and drops the condition that the matrix is positive definite. The result is a Kac-Moody algebra, of infinite dimension, with real and imaginary roots and an infinite Weyl group. The untwisted affine algebras among them are built from central extensions of algebras of loops in a simple Lie algebra. The smallest one comes from $\mathfrak{sl}_2 \otimes \mathbb{C}[t, t^{-1}]$, and its Cartan matrix $\begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix}$ has determinant 0, so it is not on the list of Chapter 9. Its milestone is the Weyl-Kac character formula, which extends Chapter 12, and its denominator identities are the Macdonald identities.

## C14 Quantum Mechanics

The components $L_1, L_2, L_3$ of angular momentum obey the brackets of $\mathfrak{so}_3$ of @sec:a9-algebras, up to a factor $i\hbar$. Over $\mathbb{C}$ this algebra is $\mathfrak{sl}_2$, and the states of total angular momentum $j$ form the module $V(2j)$ of Chapter 2, of dimension $2j + 1$. C14 uses these modules for angular momentum and spin in its Chapters 5 and 7. The bound states of the hydrogen atom carry a hidden symmetry of $\mathfrak{so}_4 = \mathfrak{sl}_2 \times \mathfrak{sl}_2$. So the energy level $n$ is the module $V(n - 1) \otimes V(n - 1)$, of dimension $n^2$. C14 needs N12 Spectral Theory and C8 Classical Mechanics as well.

## F25 Tensor Categories

Drinfeld and Jimbo deformed the universal enveloping algebra of Chapter 10 into a quantum group $U_q(\mathfrak{g})$, with a parameter $q$. At a root of unity its modules give a fusion category, whose simple objects are labelled by a finite set of the dominant weights of Chapter 11. F25 studies these categories and the invariants of knots that they give. Its milestone is the theorem of Bruillard, Ng, Rowell and Wang that for each $n$ there are finitely many modular tensor categories of rank $n$. It needs F14 Monoidal Categories as well.

## A28 Tensor Rank

The rank of the tensor of matrix multiplication decides how fast two matrices can be multiplied. The space $\mathbb{C}^a \otimes \mathbb{C}^b \otimes \mathbb{C}^c$ is a module of $\mathfrak{gl}_a \times \mathfrak{gl}_b \times \mathfrak{gl}_c$, and so is the space of polynomials on it. A28 splits these polynomials into irreducible modules by their highest weights, and finds among them equations that bound the rank of a tensor from below. Its milestone is the theorem of Alexander and Hirschowitz on the rank of a general form. It needs G7 Algebraic Varieties and D14 Computational Complexity as well.

## A10 Homological Algebra

A10 does not need this book, but its Chapter 7 builds the cohomology of Lie algebras. For a semisimple algebra over $\mathbb{C}$ and a module of finite dimension, the first and the second cohomology groups are 0, by the lemmas of Whitehead. The first lemma gives a second proof of Weyl's theorem of Chapter 5, and the second gives Levi's theorem, which Chapter 5 states without proof.

## Proofs in Lean

Mathlib has the Lie algebras of this book, Engel's and Lie's theorems, the Killing form, root systems and the Weyl group. It has no Weyl theorem on complete reducibility, no PBW theorem and no Weyl character formula. Each of these is a project for a reader who has finished F1, Chapter 12 and this book.

## Alongside this book

G4 Manifolds builds the left-invariant vector fields whose bracket Section 1.9 uses. A8 Representations of Finite Groups treats characters and Maschke's theorem, the models of Sections 5.8 and 12.10. D2 Combinatorics treats the Gaussian binomial coefficients of Section 2.9, and Section 2.9 shows, with Section 2.4, by a module of $\mathfrak{sl}_2$ that they rise and then fall.

## Books

Humphreys, Introduction to Lie Algebras and Representation Theory, is the standard first course, and most of this book follows its order [@humphreys1972]. Erdmann and Wildon, Introduction to Lie Algebras, reaches the classification with many examples in low dimension [@erdmannwildon2006]. Fulton and Harris, Representation Theory, computes the modules of each classical algebra in full, with many pictures of weights [@fultonharris1991]. Serre, Algèbres de Lie semi-simples complexes, is a short course from nilpotent and solvable algebras through the classification and Serre's relations to the irreducible modules and Weyl's formula [@serre1966]. Bourbaki, Groupes et algèbres de Lie, Chapters 4 to 6, is the reference for root systems and Weyl groups [@bourbaki1968]. Its tables fix the numbering of the simple roots of this book. Carter, Lie Algebras of Finite and Affine Type, and Kac, Infinite-Dimensional Lie Algebras, lead from this book into A20 [@carter2005; @kac1990].
