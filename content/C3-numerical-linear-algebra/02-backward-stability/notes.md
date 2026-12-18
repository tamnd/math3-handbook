---
title: Notes
---

## History

J. Wilkinson made backward error analysis the standard tool of numerical linear algebra. His paper on the inversion of matrices [@wilkinson1961] showed that elimination with pivoting solves a nearby system. His book of 1963 [@wilkinson1963] did the same for the basic operations, with the model @eq:bks-model and the bounds that @lem:bks-gamma-rules collects. W. Givens had used the idea of an inverse error for eigenvalue problems a few years before, but Wilkinson turned it into a method.

W. Oettli and W. Prager asked when an approximate solution is compatible with data that are known only up to given tolerances, and found @thm:bks-oettli-prager [@oettli1964]. J. Rigal and J. Gaches answered the normwise question three years later [@rigal1967]. Both papers were written for data with errors of measurement. Their use as a test of computed solutions came later.

B. Welford gave his update for the variance in a short note [@welford1962]. T. Chan, G. Golub and R. LeVeque compared the algorithms for the variance, defined the condition number @eq:bks-variance-kappa and recommended the corrected two-pass algorithm [@chan1983]. V. Strassen published his method in 1969 [@strassen1969]. Its error analysis came later, from R. Brent and W. Miller among others, and @prop:bks-strassen is the form in Higham's book.

The IEEE standard of 1985, with W. Kahan as its main architect, fixed the binary formats and the rounding to nearest with ties to even. Its revision of 2008 added the FMA and the half precision format, and the version of 2019 is the current one [@ieee2019]. Bfloat16 came from machine learning hardware. N. Higham and T. Mary proved the probabilistic bounds of @prop:bks-probabilistic [@highammary2019]. Stochastic rounding goes back to the 1950s. Training of neural networks in low precision renewed the interest in it, and M. Connolly, N. Higham and T. Mary gave its probabilistic error analysis [@connollyhighammary2021].

## Where it goes

Chapter 3 applies the tools of this chapter to Gaussian elimination: the backward error of LU depends on the growth factor, and iterative refinement in mixed precision reduces the componentwise backward error, as @fig:bks-oettli-prager shows. Chapter 4 proves that Householder QR is backward stable in the normwise sense, and that the method of normal equations is not. Chapters 6 and 7 measure the backward errors of eigenvalues with the residual, as in @exr:bks-eigen-backward.

The iterative methods of Chapters 9 to 13 stop when a backward error is small. The test $\lVert r \rVert \le \mathrm{tol} \, (\lVert A \rVert \, \lVert x \rVert + \lVert b \rVert)$ is @thm:bks-rigal-gaches in disguise. Running error bounds return in the error estimates of iterative solvers.

## Other books

N. Higham [@higham2002, Chapters 1 to 4, 7 and 8] is the standard source for this chapter: the model, the constants $\gamma_n$, sums and inner products, the backward errors of linear systems and triangular systems. Chapter 23 of his book treats Strassen's method. G. Golub and C. Van Loan [@golubvanloan2013, Chapter 2] give the floating point model and the error of the matrix product in short form. L. Trefethen and D. Bau [@trefethenbau1997, Lectures 13 to 15 and 17] define stability and backward stability with the notation $O(\epsilon_{\text{machine}})$, and Lecture 17 proves the backward stability of back substitution.
