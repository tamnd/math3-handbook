---
title: Notes
---

## History

Barvinok calls @thm:pltp-main the Weyl-Minkowski theorem, and in Section 6 he names the step of @thm:pltp-fourier-motzkin Fourier-Motzkin elimination [@barvinok2010]. Henk, Richter-Gebert and Ziegler call the same result the Main Theorem of Polytope Theory, and they list Fourier-Motzkin elimination among three types of algorithms that pass from one form to the other [@henkrichtergebertziegler2017, p. 384].

## Where it goes

Chapter 4 counts the faces of polytopes with @thm:pltp-facets and @prop:pltp-polar-faces, and Chapter 7 uses @thm:pltp-common-perturbation.

In Mathlib [@mathlib2026] the convex hull is `convexHull`, and a dual of a finite set is `PointedCone.DualFG`. Part 1 of @thm:pltp-birkhoff is `doublyStochastic_eq_convexHull_permMatrix`, with `extremePoints_doublyStochastic`. Mathlib has no facets or normal fans.

## Other books

Ziegler's book [@ziegler1995] treats the main theorem in Lecture 1 and zonotopes in Lecture 7, as the Handbook chapter says.
