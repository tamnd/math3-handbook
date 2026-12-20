---
title: Notes
---

## History

A. van der Sluis proved in 1969 that the diagonal scaling is nearly optimal [@vandersluis1969]. J. A. Meijerink and H. A. van der Vorst proved in 1977 that incomplete factorizations of M-matrices exist, and their tests of CG with IC(0) brought CG back as an iterative method [@meijerink1977]. I. Gustafsson introduced the modified incomplete Cholesky factorization and proved the order $h^{-1}$ in 1978, building on the diagonal compensation of Dupont, Kendall and Rachford (1968) [@gustafsson1978; @dupont1968]. O. Axelsson's book collected the theory of splittings and incomplete factorizations [@axelsson1994].

Y. Saad introduced flexible GMRES in 1993 [@saad1993], and his book gave ILUT and the levels of fill their standard form [@saad2003]. M. J. Grote and T. Huckle made sparse approximate inverses practical with adaptive patterns in 1997 [@grote1997]. M. F. Murphy, G. H. Golub and A. J. Wathen found the three eigenvalues of @thm:pcd-saddle-three in 2000 [@murphy2000]. M. Benzi surveyed the field in 2002 [@benzi2002], and Benzi, Golub and J. Liesen surveyed saddle point problems in 2005 [@benzigolubliesen2005].

## Where it goes

C10 Numerical PDE builds the preconditioners that this chapter names: multigrid, with a $\kappa$ independent of $h$, and domain decomposition with a coarse space. There the spectral equivalence of @thm:pcd-equivalence is proved for finite element matrices by comparing their quadratic forms. In C4 Optimization, preconditioned CG solves the Newton systems of large problems, and the saddle point systems of @sec:pcd-saddle are the optimality conditions of equality constrained quadratic programs.

## Other books

Saad [@saad2003] gives the incomplete factorizations and the Krylov methods with their preconditioned forms in full. Axelsson [@axelsson1994] proves the bounds for MIC and SSOR. Greenbaum [@greenbaum1997] treats preconditioners within the theory of Krylov methods, and Varga [@varga2000] gives the theory of M-matrices and regular splittings. Golub and Van Loan [@golubvanloan2013] give a short account with many references.
