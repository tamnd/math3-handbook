---
title: Arnoldi and Lanczos
---

The 5-point matrix of the $100 \times 100$ grid has order 10,000. After 30 products with this matrix, the Lanczos process gives its largest eigenvalue with an error of 0.0126 and its smallest with an error of 0.0111. The power method, with the same 30 products, is 0.142 away from the largest eigenvalue. @fig:arn-opening shows how the Lanczos estimates move toward the two ends of the spectrum.

::: figure fig:arn-opening {fig=c3-arn-opening width=0.85}
The Ritz values of $k$ Lanczos steps for the 5-point matrix of the $100 \times 100$ grid, $n = 10{,}000$, for $k = 1, \dots, 30$, from a start vector with pseudo-random entries. The spectrum fills $[0.0019, 7.9981]$, marked at the right. After 30 steps the largest Ritz value is 7.9855, 0.0126 below $\lambda_{\max}$, and the smallest is 0.0111 above $\lambda_{\min}$. The hollow dot at step 30 marks the Rayleigh quotient of 30 steps of the power method, 0.142 below $\lambda_{\max}$.
:::

A2 introduced the Krylov subspace and the Arnoldi relation. This chapter uses them to find a few eigenvalues of a large sparse matrix. The Arnoldi process builds an orthonormal basis of the Krylov subspace, and the Rayleigh-Ritz procedure takes the eigenvalues of a small matrix as estimates. For a symmetric matrix the small matrix is tridiagonal, the recurrence has three terms, and it is a Gauss quadrature rule. Chebyshev polynomials explain why the ends of the spectrum come first. In floating point the Lanczos vectors lose their orthogonality, and Paige's theory tells how. Restarts keep the storage small, and shift and invert finds interior eigenvalues. The programs are in `examples/C3/krylov/`.

## Goals

After this chapter you can:

- run the Arnoldi process, prove the Arnoldi relation, and count the cost of $k$ steps;
- compute Ritz values and their residuals, and prove that the characteristic polynomial of $H_k$ is the best monic polynomial;
- derive the Lanczos recurrence and read it as a recurrence of orthogonal polynomials and as a Gauss rule;
- bound the error of the largest Ritz value with a Chebyshev polynomial, and explain why the ends of the spectrum converge first;
- explain the loss of orthogonality in floating point and choose a reorthogonalization;
- restart the Arnoldi process implicitly, find interior eigenvalues by shift and invert, and find singular values by Golub-Kahan-Lanczos bidiagonalization.

## Prerequisites

From A2: the [[krylov-subspace|Krylov subspace]] (@def:nla-krylov-subspace), the Arnoldi relation (@prop:nla-arnoldi), [[hessenberg-matrix|Hessenberg matrices]] and the QR step (@thm:nla-qr-step). Also from A2: the Cayley-Hamilton theorem (@thm:minp-cayley-hamilton), and the Courant-Fischer theorem with Cauchy interlacing (@thm:man-courant-fischer, @cor:man-interlacing). From A1: the [[rayleigh-quotient|Rayleigh quotient]], Gram-Schmidt and the [[singular-value|singular values]]. From C1: the [[power-method|power method]] and its rate (@thm:evc-power-rate), [[inverse-iteration|inverse iteration]]. Also from C1: [[orthogonal-polynomial|orthogonal polynomials]] and their recurrence (@thm:bap-three-term), [[gaussian-quadrature|Gaussian quadrature]] (@def:qdr-gauss), the Chebyshev polynomials (@def:bap-chebyshev-t, @eq:bap-chebyshev-outside), [[tridiagonal-matrix|tridiagonal matrices]] and the [[discrete-laplacian|discrete Laplacian]] (@prop:itm-laplacian-eigen).
