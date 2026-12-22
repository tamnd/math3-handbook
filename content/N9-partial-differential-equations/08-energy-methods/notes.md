---
title: Notes
---

## History

Hilbert's paper names Gauss (1839), Thomson (1847) and Dirichlet (1856) as mathematicians who concluded from the least value of an integral that a function with this value exists. George Green had taken the existence of his function from physics in his essay of 1828 [@green1828]. Bernhard Riemann made the conclusion a foundation of his dissertation on functions of a complex variable [@riemann1851]. Karl Weierstrass read his objection to the Berlin academy in 1870 [@weierstrass1870]. Jacques Hadamard showed in four pages that the integral itself can be infinite for continuous boundary values [@hadamard1906b].

David Hilbert repaired the principle at the turn of the century. His paper, first printed in 1901 in a Festschrift of the Göttingen society, treats Riemann surfaces and constructs the limit of a minimizing sequence [@hilbert1904b]. In @thm:pne-weak the order is reversed: first a complete space, and then the properties of the solution. The book [@courant1950] is about the principle and its applications.

Kurt Friedrichs and Hans Lewy proved in 1928 that energy gives uniqueness and the domain of dependence, for initial values on a curve [@friedrichslewy1928]. In a footnote they say that A. Rubinowicz had used the same idea for Maxwell's equations. Their paper with Richard Courant on difference equations is of the same year [@courant1928]. John Crank and Phyllis Nicolson published their scheme in 1947, for equations of the type of heat conduction [@cranknicolson1947].

## Where it goes

Chapter 9 leaves linear equations, and there the difference of two solutions solves no simple equation. Chapter 10 finds a substitute for the energy, the entropy condition. Chapter 11 returns to linear equations with the Fourier transform. N11 builds the theory of the spaces behind @thm:pne-weak. In C15 the cone of @thm:pne-cone bounds the region from which a signal can be received.

## Other books

[@evans2010, Sections 2.2.5, 2.3.4 and 2.4.3] has the energy proofs for the three equations, the backward uniqueness and the cone. [@john1982, Chapter 5] treats energy for hyperbolic equations of higher order. [@strauss2008, Sections 2.2 and 7.1] has the energy of a string and Dirichlet's principle, with many exercises.

Mathlib has the Riesz-Fréchet theorem as `InnerProductSpace.toDual` and the theorem of Lax and Milgram as `IsCoercive.continuousLinearEquivOfBilin` [@mathlib2026]. The energy method for the heat and the wave equation is not in Mathlib.
