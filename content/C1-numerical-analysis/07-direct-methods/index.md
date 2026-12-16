---
title: Direct methods for linear systems
---

Solve the system $10^{-20} x_1 + x_2 = 1$, $x_1 + x_2 = 2$. Its solution is $x_1 \approx x_2 \approx 1$, and the matrix is far from singular: its condition number is about 2.6. Gaussian elimination in the order of the equations subtracts $10^{20}$ times the first row from the second. In double precision the second row becomes $-10^{20} x_2 = -10^{20}$, so $x_2 = 1$, and back substitution gives $x_1 = (1 - 1)/10^{-20} = 0$. @fig:dls-opening shows the two lines and the two computed points. Exchanging the equations first gives $x_1 = x_2 = 1$. A good problem was spoiled by a bad algorithm.

::: figure fig:dls-opening {fig=c1-dls-opening width=0.8}
The two lines $10^{-20} x_1 + x_2 = 1$ (nearly horizontal) and $x_1 + x_2 = 2$ meet near $(1, 1)$. Elimination without row exchanges returns the point $(0, 1)$ (hollow), which lies on the first line but far from the second. Elimination with partial pivoting returns $(1, 1)$ (filled), correct to all digits.
:::

A1 taught elimination as a method in exact arithmetic. This chapter asks what it does in floating point. We write elimination as the factorization $PA = LU$, count its cost, and prove the theorem of Wilkinson that bounds its backward error by the growth of the entries. Then we use the structure of special matrices: positive definite, band, tridiagonal and sparse. The last section solves least squares problems and shows why one should not use the normal equations.

The programs are in `examples/C1/linsys/`, and each figure is drawn by a program in `figs/C1/` that checks its numbers.

## Goals

After this chapter you can:

- write elimination as $PA = LU$, solve with the factors, and count the cost;
- explain partial and complete pivoting, and compute the growth factor;
- prove the backward error bounds of triangular solves and of elimination, and turn them into forward error bounds with the condition number;
- improve a computed solution by iterative refinement, and say when it improves the error;
- solve positive definite, band and tridiagonal systems with the right method, and know when no pivoting is needed;
- store a sparse matrix, predict its fill-in from its graph, and reorder it;
- solve least squares problems with Householder QR, and explain why the normal equations lose accuracy.

## Prerequisites

From A1 you need [[gaussian-elimination|Gaussian elimination]], [[back-substitution|back substitution]] (@alg:back-substitution), the [[lu-factorization|LU factorization]] (@thm:lu), [[partial-pivoting|partial pivoting]], the [[cholesky-factorization|Cholesky factorization]] (@thm:cholesky), [[positive-definite|positive definite matrices]], [[householder-reflection|Householder reflections]] (@alg:householder-qr), the [[normal-equations|normal equations]] (@thm:normal-equations) and the [[condition-number|condition number]] (@def:condition-number). From A2 you need the perturbation theorem for linear systems (@thm:man-perturbation) and the growth factor (@prop:nla-growth). From Chapter 1 you need the standard model (@def:flp-standard-model), the [[unit-roundoff|unit roundoff]] $u$ and the constant $\gamma_n = nu/(1 - nu)$, and the idea of [[backward-error|backward error]].
