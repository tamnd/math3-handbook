---
title: Where to go next
---

You can now ask what is left of two matrices when only their eigenvalues are known. You have seen the answer for a sum, for a compression, for a small error and for a random choice. These questions lead to several other books.

## C3 Numerical Linear Algebra

Chapter 6 said how far an eigenvalue can move when a matrix has an error. C3 asks how a computer finds the eigenvalue. It proves that the usual algorithms give the exact answer for a matrix near the given one, and then the bounds of Chapter 6 finish the argument. It also looks at matrices that are far from normal, for which these bounds are weak. It needs C1.

## C4 Optimization and C17 Convex Analysis

The positive semidefinite matrices of Chapter 7 form a cone. C4 finds the smallest value of a linear function on a slice of this cone, which is a semidefinite program. C17 measures how far a matrix is from the boundary of the cone. It has the hyperbolic polynomials, which are close relatives of the real stable polynomials of Chapter 12. C4 also needs N2, and C17 needs C4 and N7. The planned volume C32 goes on to sums of squares of polynomials.

## P8 High-Dimensional Probability

In Chapters 12 and 13 a random matrix had few values, and we asked if one of them is good. P8 asks how large a sum of many random matrices usually is. It uses the trace inequalities that end Chapter 8, and it applies the theorem of Davis and Kahan from Chapter 6 to data. It needs P3 and N7. The planned volume P9 studies the whole list of the eigenvalues of a large random matrix.

## G16 Symplectic Geometry and G26 Convex Geometry

The Schur-Horn theorem of Chapter 4 says that the possible diagonals form a polytope. G16 proves that this is no accident. The Hermitian matrices with given eigenvalues form a symplectic manifold, and the map to the diagonal is one of a large class of maps whose images are polytopes. The same idea shows that the possible eigenvalues of a sum of two matrices form a polytope. G16 needs G5 and C8. G26 studies the polytopes themselves, and volumes of sums of convex bodies. It needs N6.

## F14 Monoidal Categories and A11 Algebraic Groups

The number $c_{\lambda \mu}^{\nu}$ of Chapter 11 counts something. If two irreducible representations of the group of the invertible matrices are multiplied, it says how often a third one occurs in the product. F14 studies such products as a structure of its own. The planned volume A11 has the representations of this group and of its relatives. F14 needs F6 and A8.

## D14 Computational Complexity

The graphs of Chapter 12 have few edges, and a walk in them soon forgets its start. D14 uses such graphs, which are called expanders, to save random bits and memory. It needs F5, D4 and D12. The planned volume D22 is about these graphs from start to end. D9 has the full proof of the sensitivity theorem, whose main step is Section 2.8.

## N7 Functional Analysis and N12 Spectral Theory

A matrix acts on a space of finite dimension. N7 and N12 take a Hilbert space, where an operator can have a spectrum without eigenvalues. Many theorems of this book remain true there with "sup" in place of "max". The problem of Kadison and Singer was asked in this setting, about the algebras of operators that the planned volume N14 studies. N7 also needs N6, and N12 needs N8.

## Other books

These books cover much of the ground of this one, each with its own order and taste.

- R. Bhatia, *Matrix Analysis*, is the closest to this book. It has majorization, invariant norms, perturbation and matrix monotone functions, with more variants of each theorem.
- R. A. Horn and C. R. Johnson, *Matrix Analysis* and *Topics in Matrix Analysis*, are the large references. Look there first for a fact about a special class of matrices.
- A. W. Marshall, I. Olkin and B. C. Arnold, *Inequalities: Theory of Majorization and Its Applications*, collects what is known about majorization and where it is used.
- W. Fulton, *Young Tableaux*, has the tableaux of Chapter 11 and their meaning for representations and for geometry.

Reread your own notes with one matrix in mind. Take the matrix with the rows $(2, 1)$ and $(1, 2)$, and write one line on it for each chapter. Say what its numerical range is, which diagonals it can have in another orthonormal basis, and how its eigenvalues move. Then do the same for a nilpotent matrix with two rows, and look for the first chapter in which the two lines look different.
