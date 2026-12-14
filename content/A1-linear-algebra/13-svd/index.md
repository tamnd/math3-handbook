---
title: The singular value decomposition
---

Chapter 12 showed that a symmetric matrix stretches the plane along two perpendicular directions. Most matrices are not symmetric, and many are not even square. Take $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$. Its eigenvectors $(0, 1)$ and $(1, -2)$ are not perpendicular, so the spectral theorem does not apply. But $A$ still maps the unit circle to an ellipse, and an ellipse has two perpendicular axes. @fig:svd-opening shows how $A$ gets there in three steps: it turns the plane, it stretches the plane along the two axes, and it turns the plane again.

::: figure fig:svd-opening {fig=a1-svd-opening width=0.95}
The matrix $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$ as three steps, applied to the unit circle and to the two perpendicular vectors $\mathbf{v}_1 = (1, 1)/\sqrt2$ (red) and $\mathbf{v}_2 = (-1, 1)/\sqrt2$ (black). (a) The circle. (b) The turn $V^{\mathsf T}$ moves $\mathbf{v}_1$ and $\mathbf{v}_2$ to the axes. (c) The stretch $\Sigma$ multiplies the first axis by $3\sqrt5$ and the second by $\sqrt5$. (d) The turn $U$ moves the axes of the ellipse into place. Panels (a) and (b) are drawn at a larger scale than (c) and (d).
:::

The three steps are the factors of the singular value decomposition $A = U\Sigma V^{\mathsf T}$. The outer factors $U$ and $V$ are orthogonal matrices, and the middle factor $\Sigma$ is diagonal with entries $\sigma_1 \ge \sigma_2 \ge \dots \ge 0$, the singular values. Every real matrix has such a factorization, of every shape and every rank. This is the main theorem of the chapter, and it follows from the spectral theorem applied to the symmetric matrix $A^{\mathsf T}A$.

The singular values answer many questions about a matrix. Their number tells the rank, and the singular vectors are orthonormal bases of the four fundamental subspaces of Chapter 5. The largest singular value is the largest stretch, the norm of the matrix. The ratio of the largest to the smallest tells how many digits a computation can lose. The pseudoinverse $A^{+}$ inverts $A$ as far as it can, and gives the shortest least squares solution of every system. The first $k$ terms of the decomposition give the nearest matrix of rank $k$, and the chapter ends with this result applied to a grey picture stored as a matrix.

## Goals

After this chapter you can:

- explain why every matrix maps the unit circle (or sphere) to an ellipse (or ellipsoid), and find its axes;
- compute the singular value decomposition of small matrices by hand, in the full and the reduced form;
- read the rank, bases of the four fundamental subspaces and the rank-one pieces from the decomposition;
- compute the spectral norm, the Frobenius norm and the condition number from the singular values, and bound the error of a solution with them;
- find the pseudoinverse and use it for the least squares solution of least length;
- state and prove the Eckart-Young theorem, and use it to compress a picture;
- compute the decomposition in Go with the one-sided Jacobi method, and say why it avoids the matrix $A^{\mathsf T}A$.

## Prerequisites

You need the [[transpose]], the [[rank-of-matrix|rank]] and the four fundamental subspaces of Chapters 3 and 5: the [[column-space|column space]], the [[null-space|null space]], the [[row-space|row space]] and the [[left-null-space|left null space]]. From Chapter 8 you need [[eigenvalue|eigenvalues]] and [[eigenvector|eigenvectors]], and from Chapter 10 [[orthonormal-basis|orthonormal bases]], [[orthogonal-matrix|orthogonal matrices]] and the [[orthogonal-projection|orthogonal projection]] with its best approximation property. Chapter 12 gives the main tool, the [[spectral-decomposition|spectral theorem]], with the [[rayleigh-quotient|Rayleigh quotient]] and the fact that $A^{\mathsf T}A$ is [[positive-semidefinite|positive semidefinite]]. @sec:pseudoinverse uses least squares solutions, which Chapter 11 treats; the section recalls what it needs.
