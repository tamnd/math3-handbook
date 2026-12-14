---
title: Notes
---

## History

Matrices came into mathematics as a short way to write linear maps. In 1858 Arthur Cayley wrote a linear substitution $x' = ax + by$, $y' = cx + dy$ by its table of coefficients and nothing else. He found the product of two tables by doing one substitution after the other, which is @thm:composition-matrix for the standard bases [@cayley1858]. So the product of matrices was defined as the composition of maps from its first day, though the maps were written as formulas, not as functions on a space.

Giuseppe Peano gave the first axioms of a real vector space in 1888, under the name linear system [@peano2000]. In the same book he defined the linear maps between such systems, which he called distributive operations. He noted that the maps of one system to another again form a linear system, the space $\mathcal{L}(V, W)$ of @sec:maps-and-examples. Few mathematicians read this part of his book at the time. The abstract view of linear maps entered the standard course much later, together with the axioms of a vector space [@moore1995].

Homogeneous coordinates come from the projective geometry of the nineteenth century, where they give the points at infinity of a plane as vectors with the last entry 0, as in @sec:graphics. Computer graphics took them up in the 1960s, because they turn every step from a model to the screen into a matrix product. [@foley1990, Chapter 5] gives the full set of transformations in this form.

## Where it goes

Chapter 7 adds the determinant to the list of @thm:invertible-matrix, and it shows that similar matrices have the same determinant. So each operator on a space of finite dimension has a determinant, as it has a trace. Chapter 8 looks for a basis in which the matrix of an operator is diagonal, as for the map of @fig:two-bases-one-map. Its vectors are the eigenvectors, and @eq:change-of-basis becomes $A = PDP^{-1}$. Chapter 9 uses this to compute the powers $A^k$ for walks and Markov chains. Chapter 10 adds lengths and angles, and the change of basis becomes simplest for orthonormal bases, where $P^{-1} = P^{\mathsf T}$. Chapter 12 shows that each symmetric matrix is similar to a diagonal matrix by such an orthogonal $P$.

The rank-nullity theorem returns in many forms. In the theory of differential equations it counts the solutions of a linear equation. In the theory of codes it relates the length of a code to the number of its checks. In topology the same count, done along a chain of linear maps, gives the Euler characteristic of a surface.

The perspective matrix of @sec:graphics is the projection of every renderer, with two more numbers for the nearest and the farthest depth that it draws. The graphics cards of computers and phones are built to multiply $4 \times 4$ matrices by vectors with four entries, billions of times per second.

## Other books

[@axler2024, Chapter 3] treats linear maps between abstract spaces with great care, proves the rank-nullity theorem as we do, and defines the matrix of a map in two bases; its notation is $\mathcal{M}(T)$. [@halmos1958, Chapter 2] is the classic account of linear transformations of finite-dimensional spaces, with change of basis and similarity. [@treil2026, Chapters 1 and 2] writes the matrix of a map as $[T]_{\mathcal{C}\mathcal{B}}$, as this book does, and the change of coordinates in the same form. [@strang2023, Chapter 8] gives many examples of linear transformations and their matrices, with derivatives and integrals. For the graphics, [@foley1990, Chapters 5 and 6] treats the transformations and the projections of viewing in three dimensions. [@hornjohnson2013, Section 0.4] collects the facts on rank, with the inequality of @exr:sylvester-rank. The Lean library of this book builds on Mathlib [@mathlib2026], whose linear maps are the type `V →ₗ[K] W`.
