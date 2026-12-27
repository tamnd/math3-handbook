---
title: Notes
---

## History

M. R. Hestenes and E. Stiefel published CG in 1952 [@hestenes1952], with the energy norm minimum, the finite termination and the 2-norm decrease of @exr:cgm-hestenes. In the same year C. Lanczos [@lanczos1952] solved linear systems with the process of his 1950 paper [@lanczos1950], and @thm:cgm-lanczos-cg says the two methods are one. The polynomials go back to P. L. Chebyshev [@chebyshev1854]. S. Kaniel [@kaniel1966] and J. W. Daniel [@daniel1967] proved the bound of @cor:cgm-kappa-bound in the 1960s.

For twenty years CG was seen as a direct method that failed in floating point. Its use as an iterative method grew in the 1970s, with sparse matrices and preconditioners. C. C. Paige and M. A. Saunders gave SYMMLQ and MINRES in 1975 [@paige1975] and LSQR in 1982 [@paige1982]. A. van der Sluis and H. A. van der Vorst [@vandersluisvandervorst1986] explained the superlinear convergence through Ritz values in 1986. A. Greenbaum [@greenbaum1989] proved @thm:cgm-greenbaum in 1989. Z. Strakoš and P. Tichý [@strakostichy2002] showed that the estimate of @thm:cgm-error-estimate also works in floating point, and G. Meurant and Strakoš [@meurantstrakos2006] surveyed the whole subject.

## Where it goes

Chapter 13 changes $\kappa$ by preconditioning, which is how CG is used in practice. @prop:cgm-steps then counts the steps for the preconditioned matrix. In C4 Optimization, accelerated gradient methods reach the same rate $\sqrt{\kappa}$ for smooth convex functions, and nonlinear CG extends the method beyond quadratics. C10 uses CG and multigrid to solve the linear systems that come from partial differential equations. C26 solves large least squares problems with random sketches as preconditioners.

## Other books

Greenbaum [@greenbaum1997] proves the bounds and the floating point results of this chapter with care. Liesen and Strakoš [@liesen2013] develop CG through moments and Gauss quadrature. Saad [@saad2003] gives the algorithms with many variants. Björck [@bjorck1996] treats CGLS and LSQR for least squares problems. Golub and Van Loan [@golubvanloan2013] and Trefethen and Bau [@trefethenbau1997] give shorter accounts, and Higham [@higham2002] discusses the rounding errors of iterative methods.
