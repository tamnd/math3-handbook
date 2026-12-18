---
title: Notes
---

## History

C. Lanczos published his method in 1950 [@lanczos1950], for symmetric and for nonsymmetric matrices, as a way to find the characteristic polynomial and the eigenvalues of operators. W. E. Arnoldi [@arnoldi1951] gave the orthogonal form for nonsymmetric matrices the next year, and he saw that a few steps can give good approximations to some eigenvalues. For two decades both methods were used as reductions to a small matrix of order $n$, and the loss of orthogonality made Lanczos look unstable. Householder reflections took their place for dense matrices.

C. C. Paige changed this in his thesis of 1971 [@paige1971]. He proved the relations of @thm:arn-paige and showed that the method is useful as an iterative method that stops well before step $n$. He returned to it in 1980 [@paige1980] with the proof that a converged Ritz value lies close to an eigenvalue even after the loss of orthogonality. S. Kaniel [@kaniel1966] gave the first convergence bounds in 1966, and Paige corrected them. Y. Saad [@saad1980] extended them to the other Ritz values and to block methods. B. N. Parlett and D. S. Scott [@parlettscott1979] introduced selective reorthogonalization, and H. D. Simon [@simon1984] partial reorthogonalization.

G. H. Golub and W. Kahan [@golub1965] gave the bidiagonalization for the singular value decomposition. D. C. Sorensen [@sorensen1992] introduced implicit restarts in 1992, and with R. B. Lehoucq and C. Yang he wrote ARPACK [@lehoucq1998]. G. W. Stewart [@stewart2002] proposed the Krylov-Schur method ten years later.

## Where it goes

The Arnoldi relation is the base of GMRES in Chapter 11, which picks the vector of $\mathcal{K}_k$ with the smallest residual for $A x = b$. The Lanczos process for symmetric positive definite $A$ is the conjugate gradient method of Chapter 12, and Golub-Kahan-Lanczos bidiagonalization is LSQR there. The Gauss rule of @thm:arn-gauss-quadrature gives the error estimates for CG, and the floating point analysis of @sec:arn-finite explains its delayed convergence. Chapter 13 uses Lanczos estimates of the extreme eigenvalues to choose and judge preconditioners. Shift-invert Lanczos computes the vibration modes of large structures and the energy levels of quantum systems, with the sparse factorizations of Chapter 8.

## Other books

Parlett [@parlett1998] is the classical text on the symmetric problem, with the full theory of the Lanczos process in floating point. Meurant and Strakoš [@meurantstrakos2006] survey the finite precision behaviour of Lanczos and CG. Golub and Meurant [@golubmeurant2010] develop the link with moments and Gauss quadrature. Golub and Van Loan [@golubvanloan2013] and Trefethen and Bau [@trefethenbau1997] give shorter accounts with the algorithms. The ARPACK guide [@lehoucq1998] describes the implicitly restarted Arnoldi method as it is used in practice, and Saad [@saad2003] places the Arnoldi process among the Krylov methods for linear systems.
