---
title: Notes
---

## History

Newton's method for equations goes back to I. Newton and J. Raphson in the seventeenth century, and the notes of N1 tell its history. For minimization it is applied to $\nabla f = 0$. C. F. Gauss computed the orbits of planets and comets by least squares, and in his book of 1809 he derived least squares from the normal law of errors [@gauss1809]. The Gauss-Newton method carries his name. K. Levenberg added a multiple of the identity to its matrix in 1944, so that the step becomes shorter and turns toward the negative gradient [@levenberg1944]. D. Marquardt found the same step in 1963 and gave a rule that changes the damping from step to step [@marquardt1963].

W. Davidon, a physicist at Argonne National Laboratory, wrote the first quasi-Newton method in a report of 1959 [@davidon1959]. His method keeps an approximation of the inverse Hessian and changes it after each step from the change of the gradient. The report was published in the first issue of the SIAM Journal on Optimization in 1991. R. Fletcher and M. Powell studied the method in 1963, and its update is now called DFP. In 1970 four papers found the BFGS update, each by its own argument [@broyden1970; @fletcher1970; @goldfarb1970; @shanno1970]. Broyden studied a family of rank two updates, Fletcher a family that keeps the matrices positive definite, Goldfarb the least change in a weighted norm, and Shanno the condition of the matrices.

P. Wolfe stated the conditions of sufficient decrease and of curvature in 1969 and proved that they give convergence [@wolfe1969]. J. Dennis and J. Moré proved in 1974 that a quasi-Newton method with unit steps converges superlinearly if and only if its matrices act like the Hessian along the steps [@dennis1974]. J. Nocedal kept only the last $m$ pairs $(s_i, y_i)$ in 1980 and applied the inverse update by the recursion of two loops [@nocedal1980]. With this change the method needs only $O(mn)$ storage, and it became the usual method for large smooth problems.

The analysis of damped Newton in @sec:qnwt-damped follows S. Boyd and L. Vandenberghe [@boyd2004, Section 9.5]. Y. Nesterov and A. Nemirovski defined the self-concordant functions, for which the bounds depend on the Newton decrement only.

## Where it goes

Chapter 9 takes damped Newton steps on barrier functions. Self-concordance controls these steps, and the decrement of @def:qnwt-decrement tells when a step of centering is done. Chapter 10 replaces the Hessian in the quadratic model by $L I$ and adds a nonsmooth term. Chapter 11 replaces the gradient by a random estimate. Differences of such estimates are noisy, so the pairs $(s_k, y_k)$ of a quasi-Newton method are hard to use there. Chapter 12 treats nonconvex problems, where the Hessian need not be positive definite and the ideas of @sec:qnwt-modified return.

## Other books

J. Nocedal and S. Wright [@nocedal2006] is the standard reference for the methods of this chapter. Chapter 3 treats line searches, Chapter 4 trust regions, Chapters 6 and 7 the quasi-Newton methods and L-BFGS, and Chapter 10 least squares. S. Boyd and L. Vandenberghe [@boyd2004, Chapter 9] give Newton's method for convex problems with the decrement and self-concordance.
