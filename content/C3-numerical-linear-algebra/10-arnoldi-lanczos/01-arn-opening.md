---
title: A few eigenvalues of a large matrix
---

Let $A$ be the 5-point matrix of the $100 \times 100$ grid of @sec:spm-opening, with $n = 10{,}000$. By @prop:itm-laplacian-eigen its eigenvalues are
$$ \lambda_{ij} = 4 - 2 \cos i \pi h - 2 \cos j \pi h , \qquad 1 \le i, j \le 100 , \quad h = 1/101 . $$
They fill the interval $[4 - 4 \cos \pi h, \, 4 + 4 \cos \pi h] = [0.0019, 7.9981]$. In a vibration problem the smallest eigenvalues give the lowest frequencies, and in a stability problem the largest eigenvalue decides the time step. We want a few eigenvalues at the ends, not all 10,000.

The QR algorithm of Chapter 7 finds all of them. It stores $A$ as a dense array of 800 megabytes, and the first stage, the reduction to tridiagonal form, costs about $\frac{4}{3} n^{3} \approx 1.3 \cdot 10^{12}$ flops. It also destroys the sparsity: the reduction fills the whole array. A method for a large sparse matrix must use $A$ only through products $x \mapsto Ax$. For this matrix one product costs $2 \cdot 49{,}600$ flops.

The power method of C1 uses only products. From a start vector $x_0$ it forms $x_k = A x_{k - 1} / \lVert A x_{k - 1} \rVert$ and the Rayleigh quotient $x_k^{\mathsf T} A x_k$. Its rate depends on $\lambda_2 / \lambda_1$ (@thm:evc-power-rate). Here the two largest eigenvalues are $\lambda_1 = 7.998065$ and $\lambda_2 = 7.995164$, so $\lambda_2 / \lambda_1 = 0.99964$, and many more eigenvalues lie close below them. After 30 steps the Rayleigh quotient is still 0.142 below $\lambda_1$.

The power method keeps only the last vector $x_{30}$, but the 30 products span a whole space. The Krylov subspace
$$ \mathcal{K}_k(A, v) = \operatorname{span} \{ v, A v, \dots, A^{k - 1} v \} $$
of @def:nla-krylov-subspace contains $x_{k - 1}$ and every other combination of the vectors. The best approximation in this space is much better. @fig:arn-opening shows the result of the Lanczos process, which @sec:arn-lanczos derives. After 30 products the largest estimate is 7.9855, with the error 0.0126, eleven times smaller than the error of the power method. The smallest estimate is 0.0111 above $\lambda_{\min}$, which the power method cannot find at all without a shift.

The figure shows the pattern of the whole chapter. At step $k$ the method gives $k$ estimates, the Ritz values. The largest and smallest Ritz values move quickly to the ends of the spectrum. The Ritz values inside the spectrum move slowly, and after 30 steps none of them is close to an eigenvalue. The cost is small: 30 products and about $9n$ flops per step for the recurrence, fewer than $10^{7}$ flops in all, and three vectors of storage if we want only the eigenvalues.

The plan of the chapter follows these questions. @sec:arn-arnoldi builds the orthonormal basis of $\mathcal{K}_k$ for any square matrix, and @sec:arn-ritz takes the estimates from it. @sec:arn-lanczos specializes to symmetric matrices, where the recurrence has three terms. @sec:arn-convergence explains why the ends come first, and @sec:arn-finite what happens in floating point. @sec:arn-restart limits the storage and finds eigenvalues inside the spectrum.

::: check chk:arn-opening
1. The matrix of @fig:arn-opening has 49,600 nonzeros. How many flops do the 30 products of the figure cost, and how does this compare with the $1.3 \cdot 10^{12}$ flops of the reduction to tridiagonal form?
2. Why can the Rayleigh quotient of the power method never be above $\lambda_{\max}$ for a symmetric matrix?
3. The vector $x_{29}$ of the power method lies in $\mathcal{K}_{30}(A, x_0)$. Why does this show that the best Rayleigh quotient over $\mathcal{K}_{30}$ is at least as good as that of the power method after 29 steps?
:::
