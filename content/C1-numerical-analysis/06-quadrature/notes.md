---
title: Notes
---

## History

I. Newton and R. Cotes found the rules that carry their names early in the eighteenth century, by integrating the interpolating polynomial in equispaced points. C. F. Gauss saw in 1814 that free nodes double the degree, and he computed the nodes and weights for up to 7 points by hand; C. G. J. Jacobi later explained the rules with orthogonal polynomials. L. Euler and C. Maclaurin found the summation formula of @sec:qdr-euler-maclaurin independently in the 1730s and 1740s, as a tool to sum slowly convergent series, not to integrate. G. Peano gave the kernel form of the error of a rule in 1913.

C. W. Clenshaw and A. R. Curtis proposed the rule of @sec:qdr-clenshaw-curtis in 1960 [@clenshaw1960], and Trefethen [@trefethen2008] explained in 2008 why it is nearly as accurate as Gauss. G. H. Golub and J. H. Welsch computed Gauss rules from the eigenvalues of the Jacobi matrix in 1969 [@golub1969]. J. N. Lyness and C. B. Moler used complex values of the variable to differentiate in 1967 [@lynessmoler1967], and W. Squire and G. Trapp turned this into the complex step derivative of @sec:qdr-differences in 1998 [@squire1998]. The QUADPACK library [@piessens1983] of 1983, built on the Gauss-Kronrod pairs, is still inside many systems, and Gander and Gautschi [@gander2000] showed in 2000 how the simple adaptive programs fail and how to repair them.

## Where it goes

Chapter 9 computes the eigenvalues of symmetric tridiagonal matrices, which gives the Golub-Welsch algorithm of @sec:qdr-gauss its speed. Chapters 10 and 11 build methods for ordinary differential equations from the rules of this chapter. A Runge-Kutta method is a quadrature rule for $\int y'$ on one step with values computed on the way. An Adams method integrates the interpolant of past values of $y'$, like a Newton-Cotes rule. The finite differences of @sec:qdr-differences return in the volume C10, Numerical PDE. For integrals in many dimensions the volume C13, Monte Carlo Methods, takes over where product rules stop.

## Other books

Davis and Rabinowitz [@davis1984] is the standard reference on quadrature, with error theory, many rules and tables. Süli and Mayers [@suli2003] treat Newton-Cotes, Gauss and composite rules and the Euler-Maclaurin formula at the level of this chapter, with full proofs. Trefethen [@trefethen2019] compares Gauss and Clenshaw-Curtis in a short chapter with programs. Higham [@higham2002] discusses the rounding errors of finite differences and of summation in quadrature rules.
