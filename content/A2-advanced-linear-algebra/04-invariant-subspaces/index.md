---
title: Direct sums and invariant subspaces
---

Let $A$ be the $3 \times 3$ matrix below. It maps each vector of the plane $z = 0$ to a vector of the same plane: the third entry of $A(x, y, 0)$ is $0$. On this plane, $A$ turns each vector by $45^\circ$ and stretches it by $\sqrt{2}$. So no line of the plane goes to itself, and the plane holds no real eigenvector. The vector $e_3 = (0, 0, 1)$ leaves its line: $Ae_3 = (1, 0, 2)$. But the vector $(1, 1, 2)$ is an eigenvector with eigenvalue $2$, and its line together with the plane fills $\mathbb{R}^3$. @fig:inv-opening shows the plane, the line and the vector that leaves its line.
$$ A = \begin{bmatrix} 1 & -1 & 1 \\ 1 & 1 & 0 \\ 0 & 0 & 2 \end{bmatrix}, \qquad [A]_{\mathcal{B}} = \begin{bmatrix} 1 & -1 & 0 \\ 1 & 1 & 0 \\ 0 & 0 & 2 \end{bmatrix}. $$
In the basis $\mathcal{B} = (e_1, e_2, (1, 1, 2))$, the matrix of $A$ splits into a $2 \times 2$ block for the plane and a $1 \times 1$ block for the line. The block for the plane is the rotation-scaling matrix of A1, and the characteristic polynomial of $A$ is $(x^2 - 2x + 2)(x - 2)$.

::: figure fig:inv-opening {fig=a2-inv-opening width=0.9}
The plane $z = 0$ goes into itself under $A$: a vector $u$ of the plane and its image $Au$ both lie in it. The vector $e_3$ leaves its line, and the line of $(1, 1, 2)$ goes into itself.
:::

A matrix with a basis of eigenvectors breaks the space into lines that the matrix keeps. A rotation of the plane keeps no line, and a real matrix can have too few eigenvectors. Then we look for larger pieces: subspaces that the operator maps into themselves. These invariant subspaces are the main tool of Part II, where they lead to the Jordan form. This chapter gives the language: direct sums of many subspaces, the projections that cut a vector into its parts, invariant subspaces and the block matrices they give. Over the complex numbers, it proves that every operator has an upper triangular matrix.

## Goals

After this chapter you can:

- decide whether a sum of several subspaces is direct, with five equivalent tests;
- find a complement of a subspace, and the matrix of the projection onto a subspace along a complement;
- tell an oblique projection from an orthogonal one;
- find invariant subspaces of an operator, and the restriction of the operator to them;
- write the block triangular matrix of an operator with an invariant subspace, and factor its characteristic polynomial;
- triangularize an operator whose characteristic polynomial splits, by hand and by the deflation algorithm;
- find a common eigenvector of commuting operators, and diagonalize commuting diagonalizable operators together.

## Prerequisites

From A1 we use [[subspace-sum|sums of subspaces]] and [[direct-sum|direct sums]] of two subspaces, [[basis|bases]] and [[dimension]], and the [[matrix-of-map|matrix of a linear map]] in a basis with [[similar-matrices|similar matrices]]. We use the [[determinant]] with its cofactor expansion, the [[eigenvalue|eigenvalues]] and [[eigenspace|eigenspaces]] of a matrix, the [[characteristic-polynomial|characteristic polynomial]] and [[diagonalizable]] matrices. Section 4.2 compares with the [[orthogonal-projection|orthogonal projection]] of A1, Chapter 10. From the first chapters of this book we use vector spaces over any field $F$ and the fact that every space has a basis. We also use the quotient space $V/U$ of Chapter 2 and its basis of cosets.
