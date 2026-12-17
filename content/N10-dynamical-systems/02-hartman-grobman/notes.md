---
title: Notes
---

## History

Gabriel Koenigs proved in 1884 that an analytic function with an attracting fixed point of multiplier $\lambda$, $0 < |\lambda| < 1$, is conjugate near it to $z \mapsto \lambda z$, by the limit of $f^n(z)/\lambda^n$ [@koenigs1884]. His paper studies the iteration of a function as a subject in its own right and is one of the sources of complex dynamics. The equation $\varphi \circ f = \lambda \varphi$ that his limit solves is often named after Ernst Schröder, who wrote it down earlier.

The topological theorem came three quarters of a century later, from two sides at once. D. M. Grobman announced in 1959 that a system of differential equations near an equilibrium without eigenvalues on the imaginary axis is homeomorphic to its linear part [@grobman1959]. Philip Hartman proved in 1960 the same statement for maps and for flows, by a lemma about small Lipschitz perturbations of a hyperbolic linear map [@hartman1960]. Charles Pugh then gave the short proof of @sec:hgr-theorem, with the conjugacy as the fixed point of a contraction on bounded functions [@pugh1969].

The question of smooth linearization goes back to Poincaré, who removed the nonlinear terms one degree at a time when the eigenvalues have no resonance. Shlomo Sternberg proved that for smooth contractions without resonance the process converges to a smooth conjugacy [@sternberg1957], and extended the result to all hyperbolic fixed points in a sequel. Michel Hénon introduced his map in 1976 as a model of the Poincaré map of the Lorenz equations that a computer could iterate fast [@henon1976].

## Where it goes

The conjugacy of @thm:hgr-hartman-grobman sends the set of points whose orbits tend to $p$ onto $E^s$, but it is only a homeomorphism, so it says nothing about the smoothness of that set. Chapter 3 proves that it is a smooth manifold tangent to $E^s$, the stable manifold, by a second contraction argument of the same kind. Chapter 4 turns the uniqueness and the continuous dependence of the conjugacy into structural stability: a hyperbolic fixed point keeps its type under small perturbations of the map. When an eigenvalue reaches the unit circle the theorem fails, and Chapter 5 studies the bifurcations that happen then. The resonances of @sec:hgr-not-smooth return in the normal forms of Chapter 5, and Koenigs' function returns in the complex dynamics of Chapter 13.

## Other books

[@palis1982, Chapter 2] proves the Hartman-Grobman theorem and the stable manifold theorem for maps and flows, by a cut-off and a contraction as here. [@teschl2012, Chapter 9] proves the theorem for flows at the level of a graduate course in differential equations. [@devaney2003] treats hyperbolicity for maps of the line in its first part, and the dynamics of maps of the plane, including the Hénon map, after that.

Mathlib has no Hartman-Grobman theorem and no Koenigs linearization [@mathlib2026]. It has the ingredients of the linear part: the `spectrum` of an element of a Banach algebra, the `spectralRadius`, and Gelfand's formula `spectrum.pow_nnNorm_pow_one_div_tendsto_nhds_spectralRadius`, which gives the adapted norm of @thm:hgr-adapted-norm. The contraction mapping theorem is `ContractingWith.fixedPoint`, and the space of bounded continuous functions is `BoundedContinuousFunction`, complete when the target is. @exr:hgr-lean uses `Matrix.det_fin_two_of` and `Matrix.trace_fin_two_of`.
