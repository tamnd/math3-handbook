---
title: Symmetric matrices and the spectral theorem
---

Take the matrix $S = \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}$ and apply it to every point of the unit circle. The image is an ellipse, as @fig:symmetric-opening shows. Its long axis points along $(1, 1)$ and its short axis along $(-1, 1)$, and these two directions are at a right angle. A point on the long axis goes to four times itself, and a point on the short axis goes to twice itself. Every other point turns as well as stretches: $\mathbf{x} = (1, 0)$ goes to $(3, 1)$, which is not on the line of $\mathbf{x}$.

::: figure fig:symmetric-opening {fig=a1-symmetric-opening width=0.95}
A symmetric matrix stretches the plane along two perpendicular directions. (a) The unit circle with the unit eigenvectors $\mathbf{q}_1 = (1, 1)/\sqrt2$ and $\mathbf{q}_2 = (-1, 1)/\sqrt2$ of $S = \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}$, and the vector $\mathbf{x} = (1, 0)$. (b) The image of the circle is an ellipse with the semi-axes $4\mathbf{q}_1$ and $2\mathbf{q}_2$. The vector $S\mathbf{x} = (3, 1)$ is not on the line of $\mathbf{x}$. The grey circle is the unit circle at the scale of (b).
:::

The two directions are eigenvectors of $S$, and the stretch factors 4 and 2 are its eigenvalues. Chapter 8 showed that many matrices have eigenvectors that are not perpendicular, and some real matrices have no real eigenvalues at all. A symmetric matrix has neither problem. Its eigenvalues are real, and it has a full set of perpendicular eigenvectors. This is the spectral theorem, the main result of the chapter. It says that in the right orthonormal basis, a symmetric matrix is a diagonal matrix.

The theorem has many uses, and this chapter takes up four of them. It turns a quadratic expression such as $5x^2 + 4xy + 2y^2$ into a sum of squares, and so it identifies the curve $5x^2 + 4xy + 2y^2 = 6$. It gives five tests for the matrices whose energy $\mathbf{x}^{\mathsf T}A\mathbf{x}$ is always positive, the matrices of minimum problems in physics, statistics and optimization. For these matrices, elimination becomes the Cholesky factorization $A = LL^{\mathsf T}$, which costs half as much as $LU$. Finally the Rayleigh quotient finds the largest and the smallest eigenvalue as a maximum and a minimum, and the Jacobi method computes all the eigenvalues with a sequence of rotations.

## Goals

After this chapter you can:

- prove that a real symmetric matrix has real eigenvalues and that its eigenvectors for different eigenvalues are perpendicular;
- diagonalize a symmetric matrix with an orthogonal matrix, $A = Q\Lambda Q^{\mathsf T}$, also when an eigenvalue repeats;
- write a symmetric matrix as a sum of rank-one projections, one for each eigenvalue;
- find the principal axes of a quadratic form and name the curve $\mathbf{x}^{\mathsf T}A\mathbf{x} = 1$ in the plane;
- decide whether a symmetric matrix is positive definite by five equivalent tests, and say which test to use when;
- compute the Cholesky factorization by hand and in Go, and use it to solve a system;
- bound the eigenvalues with the Rayleigh quotient, and run the Jacobi method.

## Prerequisites

You need [[symmetric-matrix|symmetric matrices]] and the [[transpose]] from Chapter 3, in particular the rule $(A\mathbf{x}) \cdot \mathbf{y} = \mathbf{x} \cdot (A^{\mathsf T}\mathbf{y})$ of @eq:transpose-dot, and the [[lu-factorization|LU factorization]] and the [[pivot|pivots]] of elimination. From Chapter 7 you need the [[determinant]] and its product rule. From Chapter 8 you need eigenvalues, eigenvectors and the characteristic polynomial, and from Chapter 10 orthonormal bases, orthogonal matrices and the Gram-Schmidt process. @sec:real-eigenvalues uses complex numbers $a + bi$ and their conjugates $a - bi$, and it recalls what it needs. From the companion volume on proofs, the chapter uses proofs by induction.
