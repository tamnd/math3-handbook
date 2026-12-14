---
title: Independence, basis and dimension
---

Take three arrows in space. If the third lies in the plane of the first two, the three arrows span only that plane, and the third adds nothing to the span. If the third points out of the plane, the three arrows span all of space. @fig:dimension-opening shows the two cases. In the first case the list holds more vectors than its span needs. In the second case no vector can be left out.

::: figure fig:dimension-opening {fig=a1-dimension-opening width=0.95}
Three arrows in $\mathbb{R}^3$. (a) The arrow $\mathbf{w}$ lies in the plane of $\mathbf{u}$ and $\mathbf{v}$, so the three span only the plane. (b) The arrow $\mathbf{w}$ points out of the plane, and the three span $\mathbb{R}^3$.
:::

This chapter makes the two cases exact. A list is linearly independent when no vector of it is a combination of the others, and a basis is an independent list that spans the space. The main theorem says that all bases of a space have the same number of vectors. That number is the dimension of the space: 3 for $\mathbb{R}^3$, $n + 1$ for $\mathcal{P}_n$, $n - r$ for the null space of an $m \times n$ matrix of rank $r$. A basis gives each vector a list of coordinates, so each space of dimension $n$ works like $\mathbb{R}^n$. The chapter ends with the four subspaces of a matrix and their dimensions, and with the dimension of a sum of two subspaces.

## Goals

After this chapter you can:

- decide by elimination whether a list of vectors is linearly independent;
- state the exchange lemma and use it to compare the lengths of independent lists and spanning lists;
- find a basis of a subspace from a spanning list, and extend an independent list to a basis;
- compute the dimension of spaces of lists, matrices and polynomials, and of their subspaces;
- find the coordinates of a vector in a basis;
- find a basis and the dimension of each of the four subspaces of a matrix, and explain why the row rank equals the column rank;
- compute the dimension of a sum of two subspaces from the dimension of their intersection.

## Prerequisites

You need the [[span|spans]] of Chapter 1, the [[reduced-echelon-form|reduced echelon form]], the [[rank-of-matrix|rank]] and the [[special-solution|special solutions]] of Chapter 2, and the [[inverse-matrix|inverse]] and the [[transpose]] of Chapter 3. From Chapter 4 you need the [[vector-space|vector spaces]], the [[subspace|subspaces]], the [[column-space|column space]] and the [[null-space|null space]], and the [[subspace-sum|sum of two subspaces]]. Two results of Chapter 2 carry much of the weight. A homogeneous system with more unknowns than equations has a nonzero solution (@cor:more-unknowns), and the special solutions give each solution of $A\mathbf{x} = \mathbf{0}$ in one way (@thm:rank-nullity). From the companion volume on proofs, this chapter uses proof by contradiction and induction.
