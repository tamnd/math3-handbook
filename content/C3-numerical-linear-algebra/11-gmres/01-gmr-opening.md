---
title: Two matrices with the same eigenvalues
---

Let $D = \operatorname{diag}(d_1, \dots, d_{100})$ with $d_i$ equally spaced in $[1, 2]$, and let $N$ be the shift up, $(N x)_i = x_{i + 1}$. The matrices $A_\beta = D + \beta N$ are upper bidiagonal, so for every $\beta$ their eigenvalues are $d_1, \dots, d_{100}$. Solve $A_\beta x = b$ by GMRES, with every entry of $b$ equal to $0.1$.

@fig:gmr-opening shows three different results. For the diagonal matrix, $\beta = 0$, the residual falls below $10^{-10}$ at step 14. For $\beta = 1$ it needs 33 steps. For $\beta = 2$ it drops to $1.7 \cdot 10^{-2}$ at step 10 and then stays above $1.38 \cdot 10^{-2}$ up to step 60.

For a symmetric matrix the eigenvalues decide the speed of conjugate gradients (@thm:itm-cg-chebyshev). For a nonnormal matrix they do not decide the speed of GMRES. In @sec:gmr-any-curve we prove that every nonincreasing curve of residuals occurs with every set of nonzero real eigenvalues. The matrix $A_2$ is far from normal. Its eigenvalues lie in $[1, 2]$, yet $\lVert A_2^{-1} \rVert$ is about $4.7 \cdot 10^{13}$; for a normal matrix it would be at most 1.

::: check chk:gmr-opening
1. Why do the matrices $A_\beta$ have the same eigenvalues for every $\beta$?
2. What does GMRES minimize at step $k$?
3. Which property of $A$ makes its eigenvalues a good guide to the speed of conjugate gradients?
:::
