---
title: Notes
---

## History

L. F. Richardson computed stresses in a masonry dam in 1911 with the iteration that has his name, and he varied the step from one sweep to the next [@richardson1911]. P. Stein and R. L. Rosenberg compared Jacobi and Gauss-Seidel for nonnegative iteration matrices in 1948 [@stein1948]. A. M. Ostrowski had introduced the M-matrices in 1937 [@ostrowski1937].

S. P. Frankel [@frankel1950] and D. M. Young, in his thesis of 1950 published in 1954 [@young1954], introduced over-relaxation with a fixed factor for the first electronic computers. Young defined property A and consistent ordering, and proved the relation of @thm:cit-young. J. W. Sheldon proposed the symmetric form in 1955 [@sheldon1955]. G. H. Golub and R. S. Varga analysed the Chebyshev semi-iterative method in 1961 and compared it with SOR [@golubvarga1961]. Varga introduced regular splittings in 1960, and his book of 1962 [@varga2000] made them and the comparison theorems the main tool, with the theory of nonnegative matrices behind them.

## Where it goes

The classical methods are rarely the whole solver, but they live on as parts of other methods. Chapter 12 builds the conjugate gradient method, which finds a polynomial at least as good as that of @sec:cit-chebyshev, with no bounds on the spectrum. Chapter 13 uses Jacobi, SSOR and block methods as preconditioners. The smoothing of @fig:cit-smoothing is the basis of multigrid, which C10 Numerical PDE develops, and there Gauss-Seidel sweeps are the smoother. M-matrices return in the stability of discrete schemes for diffusion, through the maximum principle of @sec:cit-m-matrices.

## Other books

Varga [@varga2000] is the classical text on splittings, M-matrices and Young's theory. Hageman and Young [@hagemanyoung1981] treat Chebyshev acceleration and the estimation of $\omega$ in practice. Saad [@saad2003] gives the classical methods as a first step to Krylov methods. Greenbaum [@greenbaum1997] compares their rates with those of the Krylov methods.
