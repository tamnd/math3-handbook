---
title: Where to go next
---

You can now decide the type of a generalized Cartan matrix and name its diagram when it is of finite or affine type. You can build the algebra of a matrix, its invariant form and its Casimir operator. You can list the real and the imaginary roots of an affine algebra and write its Weyl group as a semidirect product. You can pass between an affine algebra and a loop algebra. You have proved the Weyl-Kac formula and found the identities of Euler, Jacobi and Macdonald in it. You can compute central charges, transform characters under $\tau \mapsto -1/\tau$, and build the basic representation by vertex operators. These skills open several roads. None of the volumes below has a link here, since none of them is in the closure of this book.

## A31 Quantum Groups

Drinfeld and Jimbo deformed the universal enveloping algebra of a Kac-Moody algebra into a quantum group $U_q(\mathfrak{g})$, with a parameter $q$. Its relations are those of Chapter 2 with $q$-numbers in place of integers. A31 studies these algebras, their crystal bases and their canonical bases, and the categorification of $U_q(\mathfrak{n}_-)$ by the algebras of Khovanov, Lauda and Rouquier, which Chapter 12 states. A31 needs from this book the algebra of a symmetrizable matrix and its form, from Chapters 2 and 3. It needs the Weyl group and the real roots of Chapter 4, and the theorem of Gabber and Kac of Chapter 7. It needs A11 Algebraic Groups as well.

## A11 Algebraic Groups and A12 Geometric Representation Theory

A9 and this book build algebras from matrices. A11 builds groups from root data over every field, with tori, Borel subgroups and the Bruhat decomposition. A Kac-Moody algebra has a group too, and its flag variety has a Bruhat decomposition indexed by the Weyl group of Chapter 4. A12 uses flag varieties and perverse sheaves to prove character formulas. The theorem of Kumar and Mathieu, which Chapter 7 states, removes the hypothesis that the matrix is symmetrizable from the Weyl-Kac formula by this geometry. Chapters 4 and 7 of this book are the ones that help most.

## G25 Incidence Geometry and Buildings

Chapter 4 proves that the Weyl group of every generalized Cartan matrix has a presentation by its simple reflections, so it is a Coxeter group. Its Tits cone is the cone of a Coxeter group acting by reflections. G25 studies Coxeter groups and chamber systems, and the buildings of Tits, which are made of copies of the complex of a Coxeter group. Its last chapter treats the tree of $\mathrm{SL}_2$ over a field with a discrete valuation. The apartments of this tree are lines. The group that acts on each line is the infinite dihedral group, which is the Weyl group of the affine matrix $(2, -2; -2, 2)$ of Chapter 1. Chapter 4 is the one that helps most.

## N5 Complex Analysis, T4 Elliptic Curves and T7 Modular Forms

Chapter 10 makes the characters of the integrable modules into holomorphic functions on the upper half plane. It states three facts of analysis and does not prove them. N5 proves the fact on holomorphic functions, and it treats Laurent series, residues and elliptic functions. N5 also has the theta function with its law $\theta(1/t) = \sqrt{t}\,\theta(t)$ in Section 12.7, and the modular group $\mathrm{SL}_2(\mathbb{Z})$ with its fundamental domain in Section 13.7. T4 defines modular forms and cusp forms of weight $2$ for the congruence subgroups $\Gamma_0(N)$, in Section 12.4. Its first example is the cusp form $q \prod_{n \ge 1} (1 - q^n)^2 (1 - q^{11n})^2$ of level $11$. This is $\eta(\tau)^2 \eta(11\tau)^2$ for the function $\eta$ of Chapter 8. T7, which is planned, treats modular forms of all weights, theta functions and the function $\eta$ for their own sake. Chapters 8 and 10 of this book are the ones that help most.

## D2 Combinatorics

Chapter 8 proves Jacobi's triple product and Euler's pentagonal number theorem from the denominator identity of the smallest affine algebra. D2 treats partitions, $q$-series and product identities by counting. Lepowsky and Wilson proved the identities of Rogers and Ramanujan in the same way, from modules of the affine algebra of $\mathfrak{sl}_2$. Chapter 8 states their theorem. Chapters 6 and 8 are the ones that help most.

## C16 Quantum Field Theory and X15 Vertex Algebras and Moonshine

In a conformal field theory of dimension $2$, the energy forms a Virasoro algebra. The currents of a field with values in a compact group form an affine algebra. Chapter 9 builds the first from the second by the construction of Sugawara, and Chapter 10 states the formula of Verlinde for the matrix $S$. C16 treats quantum fields as mathematics, and its chapter on Liouville theory uses the Virasoro algebra of Chapter 9. X15 starts where Chapters 11 and 12 stop. It builds lattice vertex algebras and the moonshine module, and it proves the conjecture of Conway and Norton by the Monster Lie algebra. Borcherds built this algebra from a matrix like those of Chapter 1, except that some of its diagonal entries are not $2$. Chapters 9, 11 and 12 are the ones that help most.

## Proofs in Lean

In the version that we use, Mathlib has the Cartan matrices of finite type and the Lie algebra of a matrix by Serre's relations. It has loop algebras and the pentagonal number theorem. It has no predicate for generalized Cartan matrices of all types, no Weyl group of a Kac-Moody algebra and no Weyl-Kac formula. The three types of Chapter 1 and the lists of Section 1.6 are a project for a reader who has finished F1 and this book.

## Books

Kac, Infinite-Dimensional Lie Algebras, is the reference for the whole subject, and this book follows its conventions [@kac1990]. Carter, Lie Algebras of Finite and Affine Type, leads from the algebras of A9 to the affine algebras in one language [@carter2005]. Kac and Raina, Bombay Lectures on Highest Weight Representations of Infinite Dimensional Lie Algebras, is a short book on the Heisenberg and Virasoro algebras and the boson-fermion correspondence [@kacraina1988]. Frenkel, Lepowsky and Meurman, Vertex Operator Algebras and the Monster, builds the moonshine module that Chapter 12 states [@frenkellepowskymeurman1988]. Kac, Vertex Algebras for Beginners, goes on from Chapter 11 to vertex algebras [@kac1998]. Gannon, Moonshine beyond the Monster, surveys moonshine and the mathematics around it [@gannon2006].
