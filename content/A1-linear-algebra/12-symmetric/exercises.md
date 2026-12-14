---
title: Exercises
---

::: exercise exr:sym-diagonalize-two {level=1}
Find a spectral decomposition $A = Q\Lambda Q^{\mathsf T}$ of each matrix, and check it by multiplying out.

1. $\begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$
2. $\begin{bmatrix} 4 & -2 \\ -2 & 1 \end{bmatrix}$
:::

::: exercise exr:sym-diagonalize-three {level=1}
Find the eigenvalues and an orthonormal basis of eigenvectors of $A = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 0 \\ 1 & 0 & 1 \end{bmatrix}$. Write $A$ as a spectral sum @eq:spectral-sum.
:::

::: exercise exr:sym-classify-forms {level=1}
Decide whether each quadratic form is positive definite, positive semidefinite, negative definite or indefinite.

1. $2x^2 + 2xy + y^2$
2. $x^2 - 6xy + y^2$
3. $4x^2 + 4xy + y^2$
4. $-x^2 + 2xy - 3y^2$
:::

::: exercise exr:sym-real-condition {level=1}
Let $A = \begin{bmatrix} 1 & a \\ b & 1 \end{bmatrix}$ with real $a$ and $b$.

1. For which $a$, $b$ are the eigenvalues of $A$ real?
2. For which $a$, $b$ does $A$ have two orthogonal eigenvectors?
:::

::: exercise exr:sym-five-tests {level=2}
Let $A = \begin{bmatrix} 1 & 1 & 1 \\ 1 & 2 & 2 \\ 1 & 2 & 3 \end{bmatrix}$. Show that $A$ is positive definite by tests 4 and 5 of @thm:positive-definite-tests. Then find a matrix $R$ with $A = R^{\mathsf T}R$, write the energy $\mathbf{x}^{\mathsf T}A\mathbf{x}$ as a sum of three squares, and find the product and the sum of the eigenvalues without computing them.
:::

::: exercise exr:sym-conic {level=2}
Find the principal axes and name each curve. Give the semi-axes of the ellipse and the asymptotes of the hyperbola.

1. $3x^2 + 2xy + 3y^2 = 8$
2. $2x^2 - 4xy - y^2 = 6$
:::

::: exercise exr:sym-cholesky-hand {level=2}
1. Find the Cholesky factorization of $A = \begin{bmatrix} 1 & 2 & 3 \\ 2 & 8 & 10 \\ 3 & 10 & 22 \end{bmatrix}$ with @alg:cholesky.
2. Use it to solve $A\mathbf{x} = (4, 12, 25)$.
3. Run the algorithm on $\begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & 2 \\ 1 & 2 & 3 \end{bmatrix}$ and explain where it stops. Find a vector with negative energy for this matrix.
:::

::: exercise exr:sym-spectral-powers {level=2}
Let $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$, the matrix of @ex:sym-ellipse.

1. Write $A = 6P_1 + P_2$ with the projections $P_k = \mathbf{q}_k\mathbf{q}_k^{\mathsf T}$, as $2 \times 2$ matrices.
2. Give a formula for $A^m$, and find $A^{-1}$ from the spectral sum.
3. Find the symmetric matrix $B$ with positive eigenvalues and $B^2 = A$.
:::

::: exercise exr:sym-skew {level=2}
Let $A$ be a real skew-symmetric matrix, $A^{\mathsf T} = -A$.

1. Show that $\mathbf{x}^{\mathsf T}A\mathbf{x} = 0$ for every real vector $\mathbf{x}$.
2. Adapt the proof of @thm:symmetric-real-eigenvalues to show that every eigenvalue of $A$ has the form $bi$ with real $b$.
3. Check part 2 on $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$.
:::

::: exercise exr:sym-rayleigh-bounds {level=2}
Let $K$ be the matrix of @ex:sym-second-difference. Compute the Rayleigh quotient at $\mathbf{x} = (1, -1, 1)$ and at $\mathbf{x} = (1, 1.4, 1)$. What do the two numbers say about the eigenvalues of $K$? Compare with the true eigenvalues, and explain why the second estimate is so close.
:::

::: exercise exr:sym-hessian {level=2}
When the first derivatives of $f$ are zero at the origin, then near the origin $f(\mathbf{x}) \approx f(\mathbf{0}) + \tfrac12 \mathbf{x}^{\mathsf T}H\mathbf{x}$, where $H$ is the symmetric matrix of the second derivatives at the origin. The first derivatives of each function below are zero at $(0, 0)$. Use $H$ to decide whether $(0, 0)$ is a local minimum, a local maximum or a saddle point.

1. $f(x, y) = x^2 + 3xy + y^2$
2. $g(x, y) = x^2 + xy + y^2 + x^4$
3. $h(x, y) = -x^2 + xy - y^2$
:::

::: exercise exr:sym-jacobi-rotation {level=2}
Let $A = \begin{bmatrix} 4 & 1 & 0 \\ 1 & 3 & 1 \\ 0 & 1 & 2 \end{bmatrix}$.

1. Find $\tau$, $t$, $c$ and $s$ of @eq:jacobi-angle for the rotation that makes the entry $(1, 2)$ zero.
2. Compute $J^{\mathsf T}AJ$ to three decimals, and check that $\operatorname{off}(A)^2$ fell from 4 to 2.
3. The entry $(1, 3)$ was zero before the rotation. What is it after, and why did it change?
:::

::: exercise exr:sym-cholesky-tridiagonal {level=2 compute=true}
Let $K_n$ be the $n \times n$ second difference matrix, with 2 on the diagonal and $-1$ next to it.

1. Show that its Cholesky factor has only two nonzero diagonals, with $l_{kk} = \sqrt{(k + 1)/k}$ and $l_{k+1,k} = -\sqrt{k/(k + 1)}$. Use @eq:pivot-minors and $\det K_k = k + 1$.
2. Write a Go test for the package `chol` that factors $K_{100}$ and checks these entries and the zeros.
:::

::: exercise exr:sym-ata {level=3 lean=true}
Let $A$ be an $m \times n$ real matrix.

1. Show that $A^{\mathsf T}A$ is positive semidefinite.
2. Show that $A^{\mathsf T}A$ is positive definite if and only if the columns of $A$ are independent.
3. When is $AA^{\mathsf T}$ positive definite? Can $A^{\mathsf T}A$ and $AA^{\mathsf T}$ both be positive definite when $m \neq n$?
:::

::: exercise exr:sym-sum-pd {level=3 lean=true}
Let $A$ and $B$ be positive definite $n \times n$ matrices.

1. Show that $A + B$ is positive definite.
2. Show that $A^{-1}$ is positive definite.
3. Let $C$ be $n \times k$. Show that $C^{\mathsf T}AC$ is positive definite if and only if the columns of $C$ are independent.
4. Is $AB$ positive definite? Try $A = \begin{bmatrix} 1 & 0 \\ 0 & 4 \end{bmatrix}$ and $B = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$.
:::

::: exercise exr:sym-square-root {level=3}
Let $A$ be positive semidefinite. Show that there is exactly one positive semidefinite matrix $B$ with $B^2 = A$.
:::

::: exercise exr:sym-courant-fischer {level=4 source=hornjohnson2013}
Let $A$ be symmetric with eigenvalues $\lambda_1 \ge \dots \ge \lambda_n$ and orthonormal eigenvectors $\mathbf{q}_1, \dots, \mathbf{q}_n$. Prove the minimax principle of Courant and Fischer:
$$ \lambda_k = \max_{\dim V = k} \; \min_{\mathbf{x} \in V, \, \mathbf{x} \neq \mathbf{0}} R(\mathbf{x}) , $$
where $V$ runs over the subspaces of $\mathbb{R}^n$ of dimension $k$. For $k = 1$ this is @thm:rayleigh. Use it to show that the eigenvalues of $A + E$ differ from those of $A$ by at most the largest $|\lambda|$ of $E$, when $E$ is symmetric.
:::

::: exercise exr:sym-sylvester-semidefinite {level=4 source=hornjohnson2013}
A [principal minor]{.idx} of $A$ is the determinant of the submatrix with rows and columns $i_1 < \dots < i_k$, for any choice of the indices.

1. Show that a positive semidefinite matrix has all its principal minors at least 0.
2. Find a symmetric $3 \times 3$ matrix that is not positive semidefinite but whose leading principal minors are all at least 0.
3. Prove the converse of part 1. Use that $\det(tI + A) = t^n + E_1t^{n-1} + \dots + E_n$, where $E_k$ is the sum of the principal minors of size $k$.
:::

## Talk about it

- Explain to a partner why a symmetric matrix can move from one side of a dot product to the other, and how this single rule gives both parts of @thm:symmetric-real-eigenvalues. Then try to find a matrix that is not symmetric but still has orthogonal eigenvectors.
- With a friend, draw the curves $ax^2 + 2xy + cy^2 = 1$ for several points $(a, c)$ of @fig:conic-classification, one of you choosing the point and the other guessing the curve before computing it.
- Discuss which of the five tests of @thm:positive-definite-tests you would use for a $2 \times 2$ matrix, for a $10 \times 10$ matrix by hand, and for a matrix of order 1000 on a computer.
- A small project: time the Go function `Cholesky` and the elimination of Chapter 3 on the same positive definite matrices of order 200, 400 and 800. Compare the ratio of the times with the ratio of the operation counts.
