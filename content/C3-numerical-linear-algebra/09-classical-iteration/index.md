---
title: Classical iterative methods
---

On the $31 \times 31$ grid, Jacobi iteration needs 2,825 steps to reduce the residual of the 5-point system by a factor of $10^{6}$. Gauss-Seidel needs 1,414 steps. SOR with the best parameter needs 94, and Chebyshev acceleration of Jacobi needs 147. @fig:cit-opening shows the four histories.

::: figure fig:cit-opening {fig=c3-cit-opening width=0.85}
The relative residual $\lVert b - A x_k \rVert / \lVert b \rVert$ of four methods for the 5-point matrix of the $31 \times 31$ grid, $n = 961$, with $b$ the vector of ones and $x_0 = 0$, on log scales. Each curve stops at $10^{-6}$: SOR with $\omega = 1.8215$ after 94 steps, Chebyshev acceleration after 147, Gauss-Seidel after 1,414 and Jacobi after 2,825.
:::

C1 introduced these methods and found their rates on the model problem by a direct computation. This chapter gives the general theory behind those numbers. M-matrices and regular splittings explain why Jacobi and Gauss-Seidel converge, and why Gauss-Seidel is faster. Young's theory finds the best SOR parameter for every consistently ordered matrix. Chebyshev polynomials accelerate any iteration with a real spectrum. The programs are in `examples/C3/classical/`.

## Goals

After this chapter you can:

- recognise an M-matrix and prove that its inverse is nonnegative;
- prove that a regular splitting converges exactly when $A^{-1} \ge 0$, and compare two splittings;
- state and prove the Stein-Rosenberg theorem;
- prove Young's relation between the eigenvalues of SOR and Jacobi, and find the best $\omega$;
- accelerate an iteration with Chebyshev polynomials and find its rate;
- use SSOR, line Jacobi and line Gauss-Seidel, and say why the classical methods leave a smooth error.

## Prerequisites

From C1: [[matrix-splitting|splittings]] (@def:itm-splitting) and their convergence (@thm:itm-splitting-converges), [[jacobi-iteration|Jacobi]], [[gauss-seidel-iteration|Gauss-Seidel]] and [[successive-over-relaxation|SOR]] (@def:itm-sor), the [[discrete-laplacian|discrete Laplacian]] and its eigenvalues (@prop:itm-laplacian-eigen), and the [[chebyshev-polynomial|Chebyshev polynomials]] (@def:bap-chebyshev-t). From A2: the [[spectral-radius|spectral radius]], Gelfand's formula (@thm:man-gelfand) and the Perron-Frobenius theorem (@thm:man-perron-frobenius).
