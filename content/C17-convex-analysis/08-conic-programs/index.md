---
title: Conic programs
---

A linear program asks for a point of the orthant $\mathbb{R}^n_+$ on an affine subspace, with a linear cost. Put another closed convex cone in the place of the orthant, and you get a conic program. Three cones do most of the work: the Lorentz cone $\mathbb{L}^{n+1}$ of the pairs $(x, t)$ with $\lVert x \rVert \le t$, the cone $\mathbb{S}^n_+$ of positive semidefinite matrices, and the exponential cone (@fig:cprg-cones). Sums of distances, the largest eigenvalue, log-sum-exp, the logarithm of a determinant and linear programs with uncertain data all become programs over these cones. Each conic program has a dual program, and each feasible dual point gives a lower bound that anyone can check.

::: figure fig:cprg-cones {fig=c17-cprg-cones width=0.95}
Three cones in $\mathbb{R}^3$, each cut at a finite height. (a) The Lorentz cone $\mathbb{L}^3$ of the points with $\sqrt{x^2 + y^2} \le z$. (b) The exponential cone, the closure of the set of the points with $y > 0$ and $y e^{x/y} \le z$. (c) The power cone with $\alpha = \frac13$, the points with $x, y \ge 0$ and $\lvert z \rvert \le x^{1/3} y^{2/3}$.
:::

This chapter defines the cones and their duals, and finds which sets you can write with them. It proves that a polyhedral cone of moderate size approximates $\mathbb{L}^{n+1}$, and that all faces of a spectrahedron are exposed. It also proves the S-lemma, the bound on the rank of semidefinite solutions, and that the cone of squares of a Euclidean Jordan algebra is symmetric. The duality theory of conic programs beyond weak duality, with Slater points and gaps, is the subject of Chapter 9.

The programs are in `examples/C17/cones/`.

## Goals

After this chapter you can:

- write a convex problem as a conic program over Lorentz, semidefinite, exponential or power cones, and write its dual;
- compute the dual cones of the exponential and the power cone, with their boundary rays;
- decide which functions and sets have a conic representation, and build the representation of a geometric mean, of the sum of the $k$ largest eigenvalues and of $\det^{1/n}$;
- approximate the Lorentz cone by a polyhedral cone with $O(n \log(1/\varepsilon))$ inequalities, and prove that the plane needs at least $c/\sqrt{\varepsilon}$ of them;
- prove that a convex set is no spectrahedron;
- prove Dines's theorem and the S-lemma, and solve the trust region problem and robust linear programs with them;
- find a solution of low rank of a semidefinite system;
- compute eigenvalues and Jordan frames in a Euclidean Jordan algebra, and prove that its cone of squares is self-dual and homogeneous.

## Prerequisites

From Chapter 1: polar cones and the bipolar theorem (@def:csep-polar, @thm:csep-bipolar). From Chapter 2: closures (@prop:lcvf-closure). From Chapter 4: Lagrange multipliers in an ordered space (@thm:frdl-lagrange).

From C4: separation (@prop:cvxs-disjoint-separation), the perspective of a convex function (@prop:cvxf-perspective), projections onto closed convex sets and cones (@thm:cvxs-projection, @lem:cvxs-cone-projection), dual cones (@prop:cvxs-bidual-cone, @prop:cvxs-self-dual), and semidefinite programs (@def:ipm-sdp, @sec:ipm-conic). From A1 and A2: the spectral theorem (@thm:spectral-real), the Cholesky factorization (@thm:cholesky), square roots of positive semidefinite matrices (@thm:spec-square-root), the Courant-Fischer theorem (@thm:man-courant-fischer) and the matrix exponential (@def:matrix-exponential).
