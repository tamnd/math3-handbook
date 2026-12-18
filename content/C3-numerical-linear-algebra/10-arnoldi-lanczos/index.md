---
title: Arnoldi and Lanczos
---

@fig:arn-opening shows how 30 steps of the Lanczos process find both ends of the spectrum of a sparse matrix of order 10,000.

::: figure fig:arn-opening {fig=c3-arn-opening width=0.85}
The Ritz values of $k$ Lanczos steps for the 5-point matrix of the $100 \times 100$ grid, $n = 10{,}000$, for $k = 1, \dots, 30$, from a start vector with pseudo-random entries. The spectrum fills $[0.0019, 7.9981]$, marked at the right. The hollow dot right after step 30 marks the Rayleigh quotient of the power method after 30 products.
:::

A2 introduced the Krylov subspace and the Arnoldi relation. This chapter uses them to find a few eigenvalues of a large sparse matrix. The Arnoldi process builds an orthonormal basis of the Krylov subspace, and the Rayleigh-Ritz procedure takes the eigenvalues of a small matrix as estimates. For a symmetric matrix the small matrix is tridiagonal, the recurrence has three terms, and the small matrix gives a Gauss quadrature rule. Chebyshev polynomials explain why the ends of the spectrum come first. In floating point the Lanczos vectors lose their orthogonality, and Paige's theory tells how. Restarts keep the storage small. The programs are in `examples/C3/krylov/`.

## Goals

After this chapter you can:

- run the Arnoldi process, prove the Arnoldi relation, and count the cost of $k$ steps;
- compute Ritz values and their residuals, and prove that the characteristic polynomial of $H_k$ is the best monic polynomial;
- derive the Lanczos recurrence and read it as a recurrence of orthogonal polynomials and as a Gauss rule;
- bound the error of the largest Ritz value with a Chebyshev polynomial, and explain why the ends of the spectrum converge first;
- explain the loss of orthogonality in floating point and choose a reorthogonalization;
- restart the Arnoldi process implicitly, and find interior eigenvalues by shift and invert.

## Prerequisites

From A2: the [[krylov-subspace|Krylov subspace]] (@def:nla-krylov-subspace), the Arnoldi relation (@prop:nla-arnoldi), [[hessenberg-matrix|Hessenberg matrices]] and the QR step (@thm:nla-qr-step). Also from A2: the Cayley-Hamilton theorem (@thm:minp-cayley-hamilton), and the Courant-Fischer theorem with Cauchy interlacing (@thm:man-courant-fischer, @cor:man-interlacing). From A1: the [[rayleigh-quotient|Rayleigh quotient]] and Gram-Schmidt. From C1: the [[power-method|power method]] and its rate (@thm:evc-power-rate), [[inverse-iteration|inverse iteration]]. Also from C1: [[orthogonal-polynomial|orthogonal polynomials]] and their recurrence (@thm:bap-three-term), [[gaussian-quadrature|Gaussian quadrature]] (@def:qdr-gauss), the Chebyshev polynomials (@def:bap-chebyshev-t, @eq:bap-chebyshev-outside), [[tridiagonal-matrix|tridiagonal matrices]] and the [[discrete-laplacian|discrete Laplacian]] (@prop:itm-laplacian-eigen).
