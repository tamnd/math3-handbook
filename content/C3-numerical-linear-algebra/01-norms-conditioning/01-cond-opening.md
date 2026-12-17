---
title: Why conditioning
---

Let $\delta > 0$ and let $A$ be the matrix with the rows $(1, 1)$ and $(1, 1 + \delta)$. Its determinant is $\delta$, and
$$ A^{-1} = \frac{1}{\delta} \begin{bmatrix} 1 + \delta & -1 \\ -1 & 1 \end{bmatrix} . $$ {#eq:cond-opening-inverse}
The largest row sum of $|A|$ is $2 + \delta$, and that of $|A^{-1}|$ is $(2 + \delta)/\delta$. So by @prop:man-norm-formulas
$$ \kappa_\infty(A) = \lVert A \rVert_\infty \, \lVert A^{-1} \rVert_\infty = \frac{(2 + \delta)^2}{\delta} . $$ {#eq:cond-opening-kappa}
For $\delta = 10^{-10}$ this is $4.0000000004 \cdot 10^{10}$. The test `TestOpening` of the package `norms` computes it exactly.

## What the condition number says

The solution of $Ax = b$ is $x_2 = (b_2 - b_1)/\delta$ and $x_1 = b_1 - x_2$. For $b = (2, 2 + \delta)$ it is $(1, 1)$, and for $b = (2, 2 + 2\delta)$ it is $(0, 2)$. The data changed by $\lVert \Delta b \rVert_\infty / \lVert b \rVert_\infty = \delta/(2 + \delta) \approx 5 \cdot 10^{-11}$, and the solution by $\lVert \Delta x \rVert_\infty / \lVert x \rVert_\infty = 1$. The ratio is about $2 \cdot 10^{10}$, half of $\kappa_\infty(A)$.

A computer cannot even store this problem exactly. In double precision the entry $1 + 10^{-10}$ is rounded with a relative error up to $u = 2^{-53} \approx 1.1 \cdot 10^{-16}$. By the perturbation theorem of A2 (@thm:man-perturbation), this rounding by itself can change $x$ by a relative amount near $\kappa_\infty(A) \, u \approx 4.4 \cdot 10^{-6}$. So no method can promise more than five or six correct digits for this system. A method that gives five digits has done its work. A method that gives none has failed, and the condition number lets us tell the two cases apart.

This is the main use of conditioning in this volume. Each later chapter proves that an algorithm is backward stable: it computes the exact answer of a problem with data changed by a few units of $u$. The condition number then turns the backward error into a bound on the error of the answer:
$$ \text{forward error} \lesssim \text{condition number} \times \text{backward error} . $$ {#eq:cond-rule-of-thumb}
C1 stated this rule for functions of one variable (@def:flp-condition-number). Here we make it precise for linear systems, for products and for inverses. Chapter 6 does the same for eigenvalues.

## The plan of the volume

The volume has five parts.

1. Conditioning and rounding (Chapters 1 and 2): norms and condition numbers, and the error analysis of the basic operations of linear algebra in floating point.
2. Factorizations (Chapters 3 to 5): LU and Cholesky with pivoting and condition estimation, QR and least squares, and the computation of the singular value decomposition.
3. Eigenvalues (Chapters 6 and 7): the perturbation theory of eigenvalues and invariant subspaces, and the QR algorithm with shifts.
4. Sparse matrices and classical iteration (Chapters 8 and 9): direct methods that keep the zeros, and the methods of Jacobi, Gauss-Seidel and SOR with Young's theory.
5. Krylov subspace methods (Chapters 10 to 13): Arnoldi and Lanczos, GMRES, conjugate gradients and preconditioning.

The milestone of the volume is in Chapter 12. C1 proved that conjugate gradients reduce the error in the energy norm by at least the factor $2\sigma^k$ in $k$ steps, with $\sigma = (\sqrt\kappa - 1)/(\sqrt\kappa + 1)$. Chapter 12 solves exactly the problem behind this bound: among all polynomials $p$ of degree $k$ with $p(0) = 1$, which one is smallest on an interval $[a, b]$ with $0 < a$? The answer is a scaled Chebyshev polynomial, and it gives C1's bound with its best constant. The condition number $\kappa = b/a$ of this chapter is the number that controls it.

::: check chk:cond-opening
1. Find $\kappa_\infty(A)$ for $\delta = 1$, and solve $Ax = b$ for $b = (2, 3)$ and $b = (2, 4)$.
2. For which $\delta > 0$ is $\kappa_\infty(A) \le 10$?
3. A system has $\kappa_\infty(A) = 10^{12}$ and its data are stored in double precision. How many correct digits can a method promise?
:::
