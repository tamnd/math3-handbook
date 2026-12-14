---
title: Matrices
---

A computer game draws a house on the screen. The player turns the house, tilts it, and makes it larger. Each of these moves sends every point $(x, y)$ of the picture to a new point, and the program must compute millions of new points each second. For the moves of this chapter, the new point has entries that are sums of multiples of $x$ and $y$. For example, the move $(x, y) \mapsto (2x - y, x + y)$ of @fig:matrices-opening turns and stretches the plane. Four numbers describe it completely, and we write them in a table, a matrix.

::: figure fig:matrices-opening {fig=a1-matrices-opening width=0.95}
One matrix acts on the whole plane. (a) The grid, the unit square and the vectors $\mathbf{e}_1$ and $\mathbf{e}_2$. (b) After the map $(x, y) \mapsto (2x - y, x + y)$: the grid lines stay straight, parallel and evenly spaced, and the unit square goes to the parallelogram on $(2, 1)$ and $(-1, 1)$. The two columns of the matrix are these two vectors.
:::

In Chapter 2 a matrix was a short way to write a system of equations. In this chapter a matrix is an object of its own, and it acts: it takes a vector and gives a vector. Then three questions follow. What happens when we do one move and then another? Can we undo a move? Can we break a hard move into easy ones? The answers are the product of matrices, the inverse of a matrix, and the factorization $A = LU$, which is elimination written as a product. The last section counts walks in a network with the powers of one matrix.

## Goals

After this chapter you can:

- read a matrix as a map of $\mathbb{R}^n$, and find and draw the matrix of a rotation, a reflection, a shear, a stretch or a projection of the plane;
- multiply matrices in four ways, and explain why $AB$ and $BA$ are different in general;
- decide whether a square matrix is invertible, and find its inverse by Gauss-Jordan elimination;
- write a row operation as an elementary matrix, and an invertible matrix as a product of elementary matrices;
- use the rules of the transpose, and multiply matrices by blocks;
- factor a matrix as $A = LU$ or $PA = LU$, and use the factors to solve many systems with one elimination;
- count the walks of a given length in a graph with the powers of its adjacency matrix.

## Prerequisites

You need the [[vector|vectors]] and [[linear-combination|linear combinations]] of Chapter 1, and the [[matrix-vector-product|matrix-vector product]], the [[row-operation|row operations]] and the [[reduced-echelon-form|reduced echelon form]] of Chapter 2. From the companion volume on proofs, this chapter uses [[function>|functions]], their composition and their inverses, and proofs by induction.
