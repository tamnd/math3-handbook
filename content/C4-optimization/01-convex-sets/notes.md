---
title: Notes
---

## History

Convex sets became a subject of their own with H. Minkowski. His geometry of numbers [@minkowski1896] studies the points of a lattice in a convex body with a centre, and it finds that each such body is the unit ball of a norm (@exr:cvxs-minkowski-bodies). Minkowski's later work on convex bodies contains the supporting planes and the extreme points of @sec:cvxs-separation and @sec:cvxs-polyhedra. H. Weyl proved in 1935 that a finitely generated cone is polyhedral, the second half of @prop:cvxs-minkowski-weyl-bounded [@weyl1935].

C. Carathéodory proved his theorem in a paper on power series, to describe the set of their possible coefficients [@caratheodory1907]. E. Helly found his theorem in 1913, but J. Radon published first, with the short proof through the partition of @prop:cvxs-radon [@radon1921], and Helly's own note followed [@helly1923].

Theorems of the alternative are older than the word convex. P. Gordan proved his theorem in 1873, in a paper on linear equations with real coefficients [@gordan1873]. J. Farkas came to his lemma from mechanics, from Fourier's principle of equilibrium under constraints that are inequalities. He published versions in 1894 and 1898 and a complete proof in 1902 [@farkas1902]. J. Fourier had described the elimination of variables from inequalities in 1826 [@fourier1826], and T. Motzkin took it up again in his thesis of 1936, which proves the transposition theorem @cor:cvxs-motzkin [@motzkin1936]. After 1947 linear programming made these results the core of a new subject. R. Rockafellar's book [@rockafellar1970] gave convex analysis in finite dimensions the form that this chapter follows.

The algorithms are newer. The projection onto the simplex by sorting appears in the work of M. Held, P. Wolfe and H. Crowder on subgradient methods [@held1974], and A. Andrew's monotone chain [@andrew1979] is one of many algorithms for the convex hull in the plane. The method for nonnegative least squares of @alg:cvxs-nnls-cone is that of C. Lawson and R. Hanson, from 1974 [@lawson1974].

## Where it goes

Chapter 2 studies convex functions through their epigraphs, which are convex sets, and it builds the conjugate function and the subgradient from the supporting hyperplanes of @thm:cvxs-supporting. Chapter 3 turns @cor:cvxs-gordan into the conditions of Fritz John and @thm:cvxs-farkas into the conditions of Karush, Kuhn and Tucker. Chapter 4 proves strong duality by separating two convex sets, as in @prop:cvxs-disjoint-separation. Chapter 5 is built on @sec:cvxs-polyhedra: a linear program with an optimum has an optimal vertex, and the simplex method moves from vertex to vertex.

The projection of @sec:cvxs-projection is the step of projected gradient in Chapter 6, and its nonexpansiveness gives the rate. Chapter 9 uses the second-order cone and the cone of positive semidefinite matrices of @sec:cvxs-cones in the problems that interior point methods solve, and their self-duality makes the dual problems of the same kind. Chapter 10 finds the projection again as the proximal map of the indicator function of a convex set.

## Other books

R. Rockafellar [@rockafellar1970, Parts I to IV] treats convex sets, relative interiors, separation and polyhedral sets in full, with the theorems of Carathéodory, Helly and Minkowski. S. Boyd and L. Vandenberghe [@boyd2004, Chapter 2] give convex sets and cones with many examples, generalized inequalities and dual cones, and the separating and supporting hyperplane theorems, in the language that later chapters of this volume use.
