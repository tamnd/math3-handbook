---
title: Eigenvalues and eigenvectors
---

A matrix moves almost every vector off its line. The matrix $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ sends $(1, 0)$ to $(4, 2)$ and $(0, 1)$ to $(1, 3)$, and both images point in new directions. But it sends $(1, 1)$ to $(5, 5)$ and $(1, -2)$ to $(2, -4)$. These two vectors stay on their own lines: the first one is stretched by 5, the second one by 2. @fig:eigenvalues-opening shows the whole plane under $A$. The grid is bent into a grid of parallelograms, and only the two lines through $(1, 1)$ and $(1, -2)$ are carried into themselves.

::: figure fig:eigenvalues-opening {fig=a1-eigenvalues-opening width=1}
Two lines that do not turn. (a) The square grid, the line through $(1, 1)$ and the line through $(1, -2)$, and the vectors $\mathbf{v}_1 = (\tfrac12, \tfrac12)$, $\mathbf{v}_2 = (\tfrac12, -1)$ and $\mathbf{x} = (\tfrac12, 0)$. (b) The image of the grid under $A$. The vector $\mathbf{v}_1$ goes to $5\mathbf{v}_1$ and $\mathbf{v}_2$ goes to $2\mathbf{v}_2$, each on its own line, while $\mathbf{x}$ goes to $(2, 1)$ and leaves its line.
:::

Such a vector is an eigenvector, and its stretch factor is an eigenvalue. Why should we care about a few special directions? Because every other vector is a combination of them, and on them the matrix is a multiplication by a number. Write $(1, 0) = \tfrac23 (1, 1) + \tfrac13 (1, -2)$. Then $A^{10}$ sends $(1, 0)$ to $\tfrac23 \cdot 5^{10} (1, 1) + \tfrac13 \cdot 2^{10} (1, -2)$, with no matrix product at all. This is the question of the chapter: how do we find the directions that a matrix does not turn, and what do they tell us about the powers $A^k$? These powers describe a process that repeats one step many times.

We find the eigenvalues as the roots of a polynomial, the characteristic polynomial, built from the determinant of Chapter 7. We find the eigenvectors as null spaces. When there are enough eigenvectors to make a basis, the matrix becomes diagonal in that basis, and its powers are easy. Some matrices do not have enough eigenvectors, and some real matrices have complex eigenvalues; we meet both. At the end we use eigenvalues to find a formula for the Fibonacci numbers, and we compute the largest eigenvalue of a large matrix by repeated multiplication. Chapter 9 uses all of this for Markov chains, graphs and differential equations.

## Goals

After this chapter you can:

- decide whether a vector is an eigenvector of a matrix, and find the eigenvectors of projections, reflections, shears and rotations from a picture;
- compute the characteristic polynomial of a matrix and its eigenvalues, and use the trace and the determinant as checks;
- find a basis of each eigenspace, and prove that eigenvectors of distinct eigenvalues are independent;
- decide whether a matrix is diagonalizable, write $A = PDP^{-1}$, and compute $A^k$;
- compute the real form of a $2 \times 2$ matrix with complex eigenvalues, and read its rotation and its scaling;
- solve a linear recurrence such as the one of the Fibonacci numbers, and find the largest eigenvalue of a matrix by the power method.

## Prerequisites

You need the [[null-space|null space]] of Chapter 4 and the [[basis|bases]] and [[dimension]] of Chapter 5. From Chapter 3 you need the [[inverse-matrix|inverse]] and the test of @thm:invertible-elementary, and from Chapter 7 the [[determinant]], with @thm:det-invertible ($A$ is invertible exactly when $\det A \neq 0$) and the [[cofactor|cofactor]] expansion. Chapter 6 shows that the matrices $A$ and $P^{-1}AP$ describe one linear map in two bases; we recall what we need of it in @sec:diagonalization. @sec:complex-eigenvalues uses the complex numbers and recalls their rules. From the companion volume on proofs, the chapter uses induction.
