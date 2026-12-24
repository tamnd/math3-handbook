---
title: Exercises
---

::: exercise exr:svd-two-by-two {level=1}
Find the singular value decomposition of $A = \begin{bmatrix} 2 & 2 \\ -1 & 1 \end{bmatrix}$. Draw the unit circle, the vectors $\mathbf{v}_1$, $\mathbf{v}_2$, and the ellipse with the vectors $\sigma_1\mathbf{u}_1$, $\sigma_2\mathbf{u}_2$.
:::

::: exercise exr:svd-rank-one {level=1}
Let $A = \mathbf{a}\mathbf{b}^{\mathsf T}$ with $\mathbf{a} = (1, 2, 2)$ and $\mathbf{b} = (1, 2)$.

1. Write out $A$ and find its rank.
2. Find the reduced SVD of $A$. What is $\sigma_1$ in terms of $\mathbf{a}$ and $\mathbf{b}$?
3. Complete it to a full SVD: find $\mathbf{v}_2$ and two vectors $\mathbf{u}_2$, $\mathbf{u}_3$.
:::

::: exercise exr:svd-diagonal {level=1}
Find an SVD of each matrix. Watch the order and the signs.

1. $\begin{bmatrix} 3 & 0 \\ 0 & -5 \end{bmatrix}$
2. $\begin{bmatrix} 0 & -2 \\ 1 & 0 \end{bmatrix}$
:::

::: exercise exr:svd-read {level=1}
A $4 \times 3$ matrix has an SVD $A = U\Sigma V^{\mathsf T}$ with the singular values $6$, $2$, $0$, the columns $\mathbf{u}_1, \dots, \mathbf{u}_4$ of $U$ and $\mathbf{v}_1, \mathbf{v}_2, \mathbf{v}_3$ of $V$. Answer in terms of these vectors.

1. What is the rank of $A$? Give a basis of each of its four subspaces.
2. Find $\lVert A \rVert$ and $\lVert A \rVert_F$.
3. Find all solutions of $A\mathbf{x} = \mathbf{0}$ and of $A\mathbf{x} = \mathbf{u}_1$. Does $A\mathbf{x} = \mathbf{u}_3$ have a solution?
:::

::: exercise exr:svd-norm-condition {level=2}
Let $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, the shear of Chapter 3.

1. Find the singular values of $A$. Show that they are $\varphi$ and $1/\varphi$, where $\varphi = (1 + \sqrt5)/2$.
2. Find $\lVert A \rVert$, $\lVert A \rVert_F$ and $\kappa(A)$, and check @thm:norm-sigma for the Frobenius norm.
3. The eigenvalues of $A$ are both 1. Why do they say nothing about the stretch of $A$?
:::

::: exercise exr:svd-pinv-small {level=2}
Find the pseudoinverse of each matrix from its SVD, and check $AA^{+}A = A$.

1. $\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$
2. the column $\begin{bmatrix} 1 \\ 1 \end{bmatrix}$
3. the row $\begin{bmatrix} 1 & 2 & 2 \end{bmatrix}$
4. $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$
:::

::: exercise exr:svd-symmetric {level=2}
Let $A$ be symmetric with the spectral decomposition $A = Q\Lambda Q^{\mathsf T}$.

1. Show that the singular values of $A$ are the numbers $|\lambda_i|$, in decreasing order.
2. Find an SVD of $A$ from $Q$ and $\Lambda$. When can you take $U = V = Q$?
3. Do this for $A = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$.
:::

::: exercise exr:svd-orthogonal {level=2}
1. Find the singular values of an orthogonal matrix $Q$, and an SVD of $Q$.
2. Show that a square matrix whose singular values are all 1 is orthogonal.
3. What are the singular values of $cQ$, for a number $c$?
:::

::: exercise exr:svd-tall-full {level=2}
Find the full SVD of $A = \begin{bmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 1 \end{bmatrix}$, with $U$ of order 3. Which column of $U$ spans the left null space? Check your answer against $A^{\mathsf T}\mathbf{y} = \mathbf{0}$.
:::

::: exercise exr:svd-ellipse {level=2}
Let $A$ be an invertible $2 \times 2$ matrix.

1. Show that $\mathbf{y} = A\mathbf{x}$ has $\lVert \mathbf{x} \rVert = 1$ exactly when $\mathbf{y}^{\mathsf T}(AA^{\mathsf T})^{-1}\mathbf{y} = 1$.
2. Write this equation for $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$, and check that $\sigma_1\mathbf{u}_1$ satisfies it.
3. Use @cor:principal-axes to read the semi-axes of the ellipse from the equation. Compare with @prop:ellipse.
:::

::: exercise exr:svd-condition-sensitivity {level=2 compute=true}
Let $A = \begin{bmatrix} 1 & 1 \\ 1 & 1.001 \end{bmatrix}$.

1. Solve $A\mathbf{x} = (2, 2.001)$ and $A\mathbf{x} = (2, 2.002)$. Compare the relative change of $\mathbf{b}$ with the relative change of $\mathbf{x}$.
2. Compute the singular values and $\kappa(A)$, by hand or with the Go package. Is the bound @eq:condition-bound close to sharp here?
3. Explain the result with the picture of the ellipse.
:::

::: exercise exr:svd-jacobi-step {level=2}
Apply one rotation of @alg:svd-jacobi to the columns of $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$. Find $\alpha$, $\beta$, $\gamma$, $\zeta$, $t$, $c$, $s$ and the new columns. Show that one rotation gives the whole SVD, and compare with @ex:svd-square.
:::

::: exercise exr:svd-best-rank-one {level=2}
For $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$:

1. Find $A_1$ and the errors $\lVert A - A_1 \rVert$ and $\lVert A - A_1 \rVert_F$.
2. The matrix $B = \begin{bmatrix} 0 & 0 \\ 4 & 5 \end{bmatrix}$ also has rank one. Find $\lVert A - B \rVert$, and check that it is larger than $\lVert A - A_1 \rVert$.
:::

::: exercise exr:svd-transpose {level=3 lean=true}
Show that $A$ and $A^{\mathsf T}$ have the same positive singular values, with the roles of the left and right singular vectors switched. Conclude that $\lVert A^{\mathsf T} \rVert = \lVert A \rVert$, and $\kappa(A^{\mathsf T}) = \kappa(A)$ for square invertible $A$.
:::

::: exercise exr:svd-norm-sigma {level=3 lean=true}
Prove the Frobenius part of @thm:norm-sigma: $\lVert A \rVert_F^2 = \sigma_1^2 + \dots + \sigma_p^2$.
:::

::: exercise exr:svd-polar {level=3}
1. Show that every square matrix is a product $A = QS$ of an orthogonal matrix $Q$ and a symmetric positive semidefinite matrix $S$. This is the polar decomposition. Use $Q = UV^{\mathsf T}$ and $S = V\Sigma V^{\mathsf T}$.
2. Find $Q$ and $S$ for $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$.
3. Show that $S^2 = A^{\mathsf T}A$. Use @exr:sym-square-root to show that $S$ is unique, and that $Q$ is unique when $A$ is invertible.
:::

::: exercise exr:svd-penrose {level=3}
Check that $X = A^{+}$ satisfies the four equations of @rem:penrose. Then show that a matrix $X$ with these four properties is unique: if $X$ and $Y$ both have them, show that $X = XAX = \dots = Y$.
:::

::: exercise exr:svd-eigen-bound {level=3}
Let $A$ be square with a real eigenvalue $\lambda$.

1. Show that $\sigma_n \le |\lambda| \le \sigma_1$.
2. Show that $|\det A| = \sigma_1\cdots\sigma_n$ equals the product of the $|\lambda_i|$ when all eigenvalues are real.
3. For $A = \begin{bmatrix} 1 & 10 \\ 0 & 1 \end{bmatrix}$, compare the eigenvalues with the singular values. What does this say about $A^k$ against $\sigma_1^k$?
:::

::: exercise exr:svd-randomized {level=4 compute=true source=halko2011}
The function `Randomized(a, k, p, q, rng)` of the Go package estimates the $k$ largest singular values. It multiplies $A$ by an $n \times (k + p)$ matrix $\Omega$ of random numbers, makes the columns of $Y = A\Omega$ orthonormal, and returns the singular values of the small matrix $Q^{\mathsf T}A$.

1. Run it on the test picture with $k = 20$, $p = 10$ and $q = 0, 1, 2$ power steps, and compare with `SVD`. The test `TestRandomized` prints the worst relative error.
2. The $q$ power steps replace $A$ by $(AA^{\mathsf T})^qA$. What are the singular values of this matrix? Explain with them why the error falls with $q$.
3. Count the multiplications of one run against those of one sweep of @alg:svd-jacobi for an $m \times n$ matrix.
:::

::: exercise exr:svd-interlacing {level=4 source=hornjohnson2013}
Let $A$ be $m \times n$ with $m \ge n$, and let $B$ be $A$ with its last column removed. Show that the singular values interlace:
$$ \sigma_1(A) \ge \sigma_1(B) \ge \sigma_2(A) \ge \sigma_2(B) \ge \dots \ge \sigma_{n-1}(B) \ge \sigma_n(A) . $$
Check it for $A = \begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 1 \end{bmatrix}$.
:::

## Talk about it

- Explain to a partner, with a drawing, the three steps of @fig:svd-opening for a matrix of your choice. Then let your partner pick a matrix and guess which of the three steps changes the most.
- Discuss why the singular values of a matrix are often more useful than its eigenvalues. Find a matrix where the two are far apart, and a class of matrices where they agree.
- Talk with a friend about what is lost when a picture of rank 128 is kept at rank 20. Which parts of a picture survive a low rank, and which do not? Try to design a picture that compresses badly.
- A small project: write a Go program that reads a gray picture in PGM format, keeps $k$ singular values, and writes the result. Try it on a photograph converted to PGM, and compare the errors with @fig:eckart-young-error.
