---
title: Notes
---

## History

A.-L. Cholesky, a French officer and geodesist, found his method for the normal equations of survey adjustment, and E. Benoit published it in 1924, after Cholesky's death in the First World War [@benoit1924]. A. Turing described elimination as a factorization into triangular matrices and studied its rounding errors in 1948 [@turing1948]. J. Wilkinson proved the backward error bound of elimination with the growth factor, gave the bound @eq:luc-complete-bound for complete pivoting, and used the matrix $W_n$ to show that $2^{n - 1}$ is sharp for partial pivoting [@wilkinson1961].

It was conjectured that complete pivoting has $\rho_n \le n$ for real matrices. N. Gould found a counterexample of order 13 by numerical optimization [@gould1991], and A. Edelman confirmed it in exact arithmetic after a small change of the data [@edelman1992]. The bound for rook pivoting was proved in 1997 [@foster1997]. L. Trefethen and R. Schreiber measured the growth of random matrices and found the rates $n^{2/3}$ and $n^{1/2}$ [@trefethenschreiber1990].

J. Bunch and B. Parlett used pivots of order 2 with a search of the whole active block in 1971 [@bunchparlett1971]. J. Bunch and L. Kaufman reduced the search to two columns with the constant $\alpha$ of @eq:luc-alpha [@bunch1977]. C. Ashcraft, R. Grimes and J. Lewis showed that the factor $L$ of Bunch-Kaufman pivoting can be unbounded, and proposed bounded variants. LAPACK now offers a rook variant next to the original [@ashcraft1998].

The BLAS of level 1 appeared in 1979 [@lawson1979], those of level 2 in 1988 [@dongarra1988], and those of level 3 in 1990 [@dongarra1990]. LAPACK was built on the level 3 operations, and its blocked LU is the algorithm of @sec:luc-lu. W. Hager proposed the estimate of @sec:luc-estimate in 1984 [@hager1984], and N. Higham turned it into the code used by LAPACK [@higham1988]. C. Moler analysed iterative refinement with a residual in extended precision [@moler1967]. E. Carson and N. Higham gave the analysis in three precisions that made refinement with factors in half precision practical [@carsonhigham2018].

## Where it goes

Chapter 4 replaces elimination by orthogonal transformations, which have no growth factor, at twice the cost. The Schur complement returns in Chapter 8, where the multifrontal method of @sec:spm-nested-dissection eliminates blocks of a sparse matrix and passes their Schur complements up a tree. Chapter 11 completes the story of @sec:luc-refinement: GMRES preconditioned by low precision factors solves the correction equation for matrices with $u_f \kappa(A) > 1$. Chapter 13 uses incomplete LU and incomplete Cholesky factors as preconditioners, and the Schur complements of @sec:luc-schur tell when such factors exist.

## Other books

N. Higham [@higham2002, Chapters 9 to 12 and 15] treats this chapter in full: LU and its growth factors, Cholesky and the symmetric indefinite case, iterative refinement and condition estimation. G. Golub and C. Van Loan [@golubvanloan2013, Chapters 3 and 4] give the loop orders, the blocked algorithms and the symmetric factorizations with their costs. L. Trefethen and D. Bau [@trefethenbau1997, Lectures 20 to 23] give a short account of LU, pivoting, the stability of elimination and Cholesky, with the random growth of @fig:luc-growth-random.
