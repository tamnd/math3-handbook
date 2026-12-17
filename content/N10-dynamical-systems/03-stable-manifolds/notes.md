---
title: Notes
---

## History

Poincaré met the stable and unstable manifolds in his prize memoir on the three-body problem [@poincare1890]. He called them asymptotic surfaces, proved that they exist for a hyperbolic periodic orbit of an analytic system by power series, and named the solutions that lie on both of them doubly asymptotic. Phragmén found an error in the version that won the prize, and Poincaré rewrote the memoir. The printed version shows that in the restricted three-body problem these surfaces cross, and that the crossing makes the dynamics far more complicated than any series could describe. This is the homoclinic tangle of @sec:stm-homoclinic.

Jacques Hadamard gave the geometric proof in 1901 [@hadamard1901]. He pushed a curve forward by the map and showed that the images converge to an invariant curve, which is the graph transform of @sec:stm-graph-transform. Oskar Perron gave the analytic proof in 1929 [@perron1929]: the solutions that tend to an equilibrium solve an integral equation, and successive approximation solves it, as in @sec:stm-perron. The two methods became the two standard proofs. The treatise of Hirsch, Pugh and Shub [@hirsch1977] developed the graph transform into a general theory of invariant manifolds, with the cones and the fibre contraction of @sec:stm-smoothness.

V. K. Melnikov introduced his integral in 1963 to measure the distance between the stable and unstable manifolds of a periodically perturbed saddle [@melnikov1963]. The centre manifold was found in the 1960s by Pliss and by Kelley [@kelley1967], and Carr's book [@carr1981] made its reduction a standard tool of applied dynamics.

## Where it goes

Chapter 4 uses the stable and unstable manifolds to state structural stability: a Morse-Smale system, whose stable and unstable manifolds cross transversally, keeps its phase portrait under small perturbations. Chapter 5 reduces each local bifurcation to its centre manifold. The transverse homoclinic point of @sec:stm-homoclinic is the start of Chapter 9, where Smale's horseshoe sits near it, and of Chapter 10, which shows that the dynamics there is chaotic. The unstable manifold of the Hénon map of @fig:stm-opening returns in Chapters 9 and 10 as the frame of its strange attractor.

## Other books

[@palis1982, Chapter 2] proves the stable manifold theorem for maps and flows by the graph transform and discusses transverse intersections. [@guckenheimer1983, Chapters 3 and 4] treats centre manifolds and the Melnikov method, with many examples from mechanics. [@carr1981] is the standard short account of centre manifolds and their use for stability. [@hirsch1977] proves the general theorems on invariant manifolds and normally hyperbolic sets.

Mathlib has no stable manifold theorem, no centre manifold and no Melnikov function [@mathlib2026]. It has the tools of this chapter: the contraction mapping theorem `ContractingWith.fixedPoint`, the space `BoundedContinuousFunction`, the inverse function theorem `HasStrictFDerivAt.toOpenPartialHomeomorph`, and the iterates `Function.iterate` used in @exr:stm-lean.
