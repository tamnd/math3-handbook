---
title: Notes
---

## History

Iterative methods for linear systems are as old as elimination. C. G. J. Jacobi [@jacobi1845] solved the normal equations of a least squares problem in 1845 by a method that first made the matrix strongly diagonal and then iterated, and P. L. von Seidel [@seidel1874] published the method that uses new values at once in 1874, also for least squares. L. F. Richardson [@richardson1911] used the iteration with a fixed step, and a sequence of steps, for the stresses in a masonry dam in 1910.

The electronic computer needed a fixed order of the unknowns, and with it came the theory. S. P. Frankel [@frankel1950] and D. M. Young, in his thesis of 1950 published in 1954 [@young1954], introduced over-relaxation with a fixed factor and found the optimal factor for consistently ordered matrices. E. Reich [@reich1949] proved in 1949 that Gauss-Seidel converges for symmetric positive definite matrices, A. M. Ostrowski [@ostrowski1954] extended this to SOR in 1954, and W. Kahan [@kahan1958] proved the bound $\rho(G_\omega) \ge \lvert \omega - 1 \rvert$ in his thesis of 1958. R. S. Varga's book of 1962 [@varga2000] collected this theory, with the Perron-Frobenius theory of nonnegative matrices as a main tool.

L. V. Kantorovich [@kantorovich1948] proved his inequality in 1948, in a long paper on functional analysis and numerical methods, and used it for the rate of steepest descent. M. R. Hestenes and E. Stiefel [@hestenes1952] published conjugate gradients in 1952 as a method that ends in $n$ steps. Rounding errors spoiled the finite end, and the method was little used for twenty years. It came back as an iterative method in the 1970s, when J. A. Meijerink and H. A. van der Vorst [@meijerink1977] combined it with the incomplete Cholesky preconditioner. Y. Saad and M. H. Schultz [@saad1986] gave GMRES for nonsymmetric systems in 1986. The behaviour of conjugate gradients in floating point was explained by A. Greenbaum and Z. Strakoš and others from the 1980s on [@greenbaum1997; @meurantstrakos2006].

## Where it goes

The model problem returns in the volume on partial differential equations, with multigrid methods, which solve it in $O(n)$ work, and with domain decomposition, which splits the grid among many processors. The volume C3, Numerical Linear Algebra, treats Krylov methods in full: GMRES and its convergence for nonnormal matrices, the biconjugate gradient family, MINRES, the Lanczos process, and the analysis of preconditioners. Chapter 9 uses the same Krylov spaces to find eigenvalues, and Chapter 12 solves the linear systems of implicit methods, for which preconditioned Krylov methods are the standard choice when the systems are large.

## Other books

Saad [@saad2003] is the standard text on Krylov methods and preconditioners. Varga [@varga2000] remains the reference for the classical theory of Jacobi, Gauss-Seidel and SOR. Greenbaum [@greenbaum1997] treats the convergence theory, including conjugate gradients in floating point, and the survey of Meurant and Strakoš [@meurantstrakos2006] goes further in this direction. Trefethen and Bau [@trefethenbau1997] give a short and clear account of Arnoldi, GMRES, Lanczos and conjugate gradients, and Golub and Van Loan [@golubvanloan2013] give the algorithms.
