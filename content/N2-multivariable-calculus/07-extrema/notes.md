---
title: Notes
---

## History

Least squares is older than the calculus of several variables in its modern form. Legendre published the method in 1805, in an appendix to a memoir on the orbits of comets [@legendre1805]. He chose the unknowns to make the sum of the squared errors least, and set the derivatives by each unknown to zero, which gives the normal equations of @sec:ext-least-squares. Gauss gave the method a basis in probability in his theory of the motion of the planets of 1809, and wrote there that he had used it since 1795 [@gauss1809].

The signs of a quadratic form, which decide the second derivative test, were sorted out in the nineteenth century. Sylvester proved in 1852 that the numbers of positive and of negative squares in a form do not depend on the choice of variables [@sylvester1852]. This law of inertia makes the kinds of @sec:ext-quadratic well defined. In the calculus of Genocchi of 1884, Peano added notes with counterexamples to the textbooks of the time [@genocchi1884]. Among them is a criticism of the claim that a minimum along each line through a point gives a minimum at the point, the claim refuted by @ex:ext-peano.

Cauchy proposed gradient descent in a note of 1847, as a method to solve systems of equations: he made the sum of the squares of the equations smaller step by step [@cauchy1847]. The method came back with the computers of the twentieth century. Rosenbrock introduced his curved valley in 1960 as a hard test for such methods [@rosenbrock1960], and Armijo published the backtracking rule in 1966 [@armijo1966].

The mountain pass argument of @exr:ext-mountain-pass goes back to Courant, who used minimax over paths for unstable minimal surfaces in his book of 1950 [@courant1950]. Ambrosetti and Rabinowitz proved the version in infinite dimensions in 1973 [@ambrosetti1973]. It became a standard tool for finding solutions of nonlinear differential equations as saddle points of an energy.

## Where it goes

Chapter 8 uses the Hessian matrix again in Newton's method in $\mathbb{R}^n$, which solves $\nabla f = \mathbf{0}$ in a few steps where gradient descent needs thousands. Chapter 9 finds the extrema of a function on a curve or a surface, such as the boundary circle of @ex:ext-disc, with Lagrange multipliers. The volumes on optimization take up convex functions and gradient descent, with its many variants, at full length. The second derivative test returns in the study of the equilibria of mechanical systems, where a minimum of the energy is a stable state.

## Other books

[@hubbard2015, Chapter 3] treats quadratic forms, the classification of critical points and constrained extrema, with many worked examples. [@spivak1965] and [@rudin1976] are shorter and leave most of this material to the exercises. [@nocedal2006] is the standard text on numerical optimization: it covers line searches with the Armijo condition, the convergence rate of gradient descent and Newton's method. [@boyd2004] treats convex functions and convex problems in depth, and its text is free online.
