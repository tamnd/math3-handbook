---
title: LU factorization, pivoting and Cholesky
---

Gaussian elimination with partial pivoting is the method of every library for a dense linear system. Its backward error is bounded by the growth factor, and the growth factor can be as large as $2^{n - 1}$. On a matrix of order 60 that C1 already met, the bound is attained, and in double precision six entries of the computed solution are 0 where the answer is 1. Yet on the matrices of practice the growth stays small, and LAPACK pivots by rows unless the user asks for more.

::: figure fig:luc-growth-wilkinson {fig=c3-luc-growth-wilkinson width=0.9}
The growth factor of Wilkinson's matrix $W_n$ against $n$, on a scale of powers of ten. Partial pivoting (accent dots) follows the line $2^{n - 1}$ and reaches $1/u = 2^{53}$ at $n = 54$. Rook pivoting and complete pivoting (grey) have the growth 2 for every $n$.
:::

@fig:luc-growth-wilkinson shows the gap between the bound and the other strategies. This chapter looks at elimination as an engineer and as an analyst. First we organize the loops: the outer product form, blocks, and the BLAS that make blocked LU run near the peak speed of a computer. Then we compare partial, rook and complete pivoting and prove the facts about the Schur complement that hold elimination together. We treat symmetric matrices: Cholesky for positive definite ones, and the pivoting of Bunch and Kaufman for indefinite ones. The last two sections use the factors once they are known. Hager's method estimates the condition number in $O(n^{2})$ operations, and iterative refinement with the factors in single precision gives a solution to double precision.

The programs are in `examples/C3/lu/`, and each figure is drawn by a program in `figs/C3/` that checks its numbers.

## Goals

After this chapter you can:

- explain why Wilkinson's matrix defeats partial pivoting, and prove that its growth factor is $2^{n - 1}$ while its condition number is $n$;
- write LU in the outer product form and as a blocked algorithm, and explain with the ratio of operations to data why the level-3 BLAS are fast;
- compare partial, rook and complete pivoting by cost and by growth;
- use the Schur complement to compute a determinant, and prove that it keeps positive definiteness and diagonal dominance;
- compute an LDLᵀ factorization, and say why a symmetric indefinite matrix needs pivots of order 2;
- estimate $\lVert A^{-1} \rVert_1$ by Hager's method and prove that it never overestimates;
- prove that iterative refinement with the factors in a low precision converges when $u_f \kappa(A)$ is small, and measure it.

## Prerequisites

From A1 you need the [[lu-factorization|LU factorization]] (@def:lu-factorization, @thm:lu, @alg:lu), the cost of elimination (@prop:elimination-count), the [[determinant|determinant]] of a triangular matrix, [[positive-definite|positive definite]] matrices and the [[cholesky-factorization|Cholesky factorization]] (@thm:cholesky, @alg:cholesky). From C1 you need [[partial-pivoting|partial pivoting]], the [[pivot-growth-factor|growth factor]] (@def:dls-growth-factor, @prop:dls-growth-bound), [[complete-pivoting|complete pivoting]], the backward error of elimination (@thm:dls-wilkinson) and of Cholesky (@thm:dls-cholesky-stable), [[strictly-diagonally-dominant|diagonal dominance]] (@thm:dls-diagonal-dominance) and [[iterative-refinement|iterative refinement]] (@thm:dls-refinement). From Chapter 1 you need the [[condition-number|condition number]] and the 1-norm of a matrix as the largest column sum (@sec:cond-matrix-norms). From Chapter 2 you need $\gamma_n$, single and half precision, and [[mixed-precision|mixed precision]] (@sec:bks-precision).
