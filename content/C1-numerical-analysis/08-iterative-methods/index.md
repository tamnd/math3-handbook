---
title: Iterative methods for linear systems
---

Put a heated plate on a grid of $64 \times 64$ points and ask for the temperature at each point. The equations form a linear system of order 4,096 with at most five nonzero entries in each row. @fig:itm-opening shows four ways to solve it that never factor the matrix. Each one only multiplies by the matrix or sweeps over the grid. After 300 sweeps the Jacobi and the Gauss-Seidel methods have not gained one digit. Successive over-relaxation gains 11 digits, and conjugate gradients reach 8 digits in about 120 steps. All four methods cost about the same per step. They differ in how the error falls from step to step, and this chapter explains why.

::: figure fig:itm-opening {fig=c1-itm-opening width=0.9}
The relative residual $\lVert b - A x_k \rVert_2 / \lVert b \rVert_2$ of four methods on the model problem with $64 \times 64$ unknowns and $f = 1$, against the step $k$. The Jacobi (grey) and the Gauss-Seidel (black, thin) methods have barely moved after 300 steps. SOR with the best parameter falls steadily. Conjugate gradients (accent) first rise a little above 1 and then fall fastest.
:::

Chapter 7 solved $Ax = b$ by elimination. For the large sparse matrices that come from differential equations in two and three dimensions, elimination fills in the zeros, and the factors no longer fit in memory. An iterative method builds a sequence $x_0, x_1, \dots$ that converges to $x$, and stops when the residual is small. We study the classical methods (Jacobi, Gauss-Seidel and SOR) as splittings of the matrix, and then treat $Ax = b$ for a symmetric positive definite $A$ as a minimization problem, which leads to conjugate gradients and preconditioning.

The programs are in `examples/C1/iterative/`, and the figure programs in `figs/C1/`.

## Goals

After this chapter you can:

- set up the discrete Laplacian in one and two dimensions, find its eigenvalues and eigenvectors, and estimate its condition number;
- write an iterative method as a splitting, and decide its convergence and its rate from the spectral radius of the iteration matrix;
- run the Jacobi, Gauss-Seidel and SOR methods, prove when they converge, and choose the relaxation parameter of the model problem;
- explain steepest descent and conjugate gradients as methods that minimize a quadratic, and bound their errors with the condition number;
- precondition conjugate gradients with the Jacobi or the incomplete Cholesky preconditioner, and count the work of each method on the model problem.

## Prerequisites

From Chapter 6 you need the second central difference and its error (@prop:qdr-central-error). From Chapter 7 you need band matrices (@def:dls-band), strictly diagonally dominant matrices (@def:dls-diagonally-dominant) and [[fill-in|fill-in]] (@def:dls-fill-in). From Chapter 4 you need the Chebyshev polynomials (@def:bap-chebyshev-t) and their size outside $[-1, 1]$ (@eq:bap-chebyshev-outside). From A2 you need the [[spectral-radius|spectral radius]] and Gelfand's formula (@thm:man-gelfand), and the [[conjugate-gradient|conjugate gradient method]] with its optimal property (@thm:nla-cg-optimal). From A1 you need [[positive-definite|positive definite matrices]] and the [[condition-number|condition number]]. From N2 you need [[gradient-descent|gradient descent]].
