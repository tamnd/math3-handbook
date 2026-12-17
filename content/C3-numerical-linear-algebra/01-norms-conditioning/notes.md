---
title: Notes
---

## History

J. von Neumann and H. Goldstine studied the rounding errors of the inversion of matrices for the first electronic computers [@vonneumanngoldstine1947]. Their bounds contain the ratio of the largest to the smallest singular value, $\kappa_2(A)$, but they gave it no name. A. Turing gave the name "condition number" one year later, in a paper on the rounding errors of elimination [@turing1948]. He defined two such numbers, with the Frobenius norm and with the largest entry (@exr:cond-turing).

The theory of norms for numerical work grew in Germany around F. Bauer. F. Bauer, J. Stoer and C. Witzgall studied absolute and monotone norms and proved @prop:cond-absolute-monotone [@bauerstoerwitzgall1961]. Bauer's paper on optimally scaled matrices [@bauer1963] contains @thm:cond-bauer-scaling. N. Gastinel found the distance to singularity in his thesis, and W. Kahan gave the theorem for every operator norm with a short proof [@kahan1966]. R. Skeel introduced the componentwise condition numbers to explain why scaling and iterative refinement work [@skeel1979].

The norms that depend only on the singular values go back to von Neumann, who described them by symmetric gauge functions in 1937. Ky Fan proved the maximum principles behind his norms [@fan1951], and R. Schatten studied the norms named after him from 1950 on. The growth of the condition numbers of Vandermonde matrices was found by W. Gautschi [@gautschi1974], and B. Beckermann proved the exponential lower bound for real nodes [@beckermann2000]. N. Higham's book [@higham2002] collects this theory with its history.

## Where it goes

Chapter 2 joins the condition numbers of this chapter to backward errors: the normwise backward error of Rigal and Gaches and the componentwise one of Oettli and Prager are the partners of $\kappa(A)$ and $\operatorname{cond}(A, x)$. Chapter 3 estimates $\kappa_1(A)$ in $O(n^2)$ operations from an LU factorization. Chapter 4 shows that least squares can have the condition number $\kappa_2(A)^2$, and Chapter 5 turns @thm:cond-gastinel-kahan into the numerical rank.

Chapter 6 measures the condition of eigenvalues with $\kappa(V)$ for a matrix $V$ of eigenvectors. Chapter 12 bounds the error of conjugate gradients by $\sqrt{\kappa_2(A)}$, and Chapter 13 reduces $\kappa$ by preconditioning, where diagonal scaling continues @sec:cond-componentwise. In N6, Hölder's inequality for integrals gives the $L^p$ spaces and their duals.

## Other books

N. Higham [@higham2002, Chapters 6 and 7] treats norms and the perturbation of linear systems, with the componentwise theory in full. G. Golub and C. Van Loan [@golubvanloan2013, Chapter 2] give the matrix norms and the sensitivity of square systems in short form. R. Horn and C. Johnson [@hornjohnson2013, Chapter 5] prove the facts on vector and matrix norms, with dual norms and unitarily invariant norms. L. Trefethen and D. Bau [@trefethenbau1997, Lectures 3 and 12] give norms and condition numbers in the language of this volume.
