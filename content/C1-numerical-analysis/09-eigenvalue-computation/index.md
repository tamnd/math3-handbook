---
title: A first look at eigenvalue computation
---

Take the diagonal matrix $\operatorname{diag}(1, 2, \dots, 6)$ and an upper triangular matrix with the same diagonal and the entry 50 everywhere above it. The two matrices have the same eigenvalues. Change each of them by 200 random matrices of norm $2 \cdot 10^{-8}$ and compute the eigenvalues again. @fig:evc-opening shows the result. The eigenvalues of the diagonal matrix move by at most $2 \cdot 10^{-8}$. Those of the triangular matrix move by up to $0.3$, seven orders of magnitude more. The algorithm did nothing wrong: the second problem is ill conditioned, and this chapter measures by how much.

::: figure fig:evc-opening {fig=c1-evc-opening width=0.95}
The eigenvalues of $A + E$ for 200 random complex $E$ with $\lVert E \rVert_2 = 2 \cdot 10^{-8}$. (a) $A = \operatorname{diag}(1, \dots, 6)$: all 1,200 points lie under the small circles at $1, \dots, 6$. (b) $A$ upper triangular with the same diagonal and 50 above it: the points spread into clouds, each inside the dashed circle of radius $\kappa(\lambda) \cdot 2 \cdot 10^{-8}$ that @prop:evc-condition-first-order predicts.
:::

A1 found the largest eigenvalue by the power method, and A2 found all eigenvalues by the QR algorithm. Here we look at these methods as a numerical analyst does. We ask how sensitive the eigenvalues are, how fast each method converges, and why. The power method leads to inverse iteration and the Rayleigh quotient iteration, which converges cubically for symmetric matrices. Running the power method on several vectors at once leads to the QR algorithm. For symmetric tridiagonal matrices, Sturm sequences find any single eigenvalue by bisection. The chapter ends with three uses in this volume: the roots of a polynomial in the power basis and in the Chebyshev basis, and the nodes of Gauss quadrature.

The programs are in `examples/C1/eigen/`, and the figure programs in `figs/C1/`.

## Goals

After this chapter you can:

- compute the condition number of a simple eigenvalue, and explain why normal matrices have well conditioned eigenvalues and Jordan blocks do not;
- prove the rate of the power method, and the squared rate of its Rayleigh quotient for symmetric matrices;
- choose a shift for inverse iteration, and prove that the Rayleigh quotient iteration converges cubically for symmetric matrices;
- explain the unshifted QR algorithm as simultaneous iteration, and the effect of deflation and of the Wilkinson shift;
- count the eigenvalues of a symmetric tridiagonal matrix below a number with a Sturm sequence, find one eigenvalue by bisection, and run the Jacobi eigenvalue method;
- find the roots of a polynomial and the nodes and weights of Gauss quadrature as eigenvalues.

## Prerequisites

From A1 you need the [[eigenvalue|eigenvalues]] and eigenvectors of a matrix, the power method (@alg:power-method) and inverse iteration (@alg:inverse-iteration), the [[rayleigh-quotient|Rayleigh quotient]] (@def:eig-rayleigh), the [[qr-factorization|QR factorization]] and [[householder-reflection|Householder reflections]], and the Jacobi rotation (@eq:jacobi-angle). From A2 you need [[normal-operator|normal matrices]], the theorem of Bauer and Fike (@prop:man-bauer-fike), the perturbed [[jordan-block|Jordan block]] (@prop:jor-perturbation), the corollaries of Weyl (@cor:man-weyl) and of Cauchy (@cor:man-interlacing), and the QR algorithm on a [[hessenberg-matrix|Hessenberg matrix]] (@alg:nla-qr). From this volume you need the [[tridiagonal-matrix|tridiagonal matrices]] of Chapter 7, the [[companion-matrix|companion matrix]] of Chapter 2, and Gauss quadrature from Chapter 6 (@prop:qdr-golub-welsch).
