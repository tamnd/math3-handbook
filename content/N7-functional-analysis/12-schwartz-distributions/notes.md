---
title: Notes
---

## History

Fréchet's thesis of 1906 defined a distance on an abstract set by its properties, with spaces of functions among the first examples [@frechet1906]. Banach's book of 1932 studied the complete metric vector spaces as his spaces of type (F), beside the normed ones [@banach1932].

Schwartz built the theory of distributions in his two volumes of 1950 and 1951 [@schwartz1950]. He gave the space of test functions its topology, defined the derivative by @eq:lcvx-derivative, and proved the local structure theorem of @exr:lcvx-schwartz1950. Malgrange and Ehrenpreis proved independently that each operator with constant coefficients has a fundamental solution [@malgrange1956; @ehrenpreis1954].

## Where it goes

N8, Chapter 7, proves the Poisson summation formula behind @eq:lcvx-comb. N8, Chapter 8, replaces the test functions by the Schwartz space of rapidly decreasing functions, whose dual is the space of tempered distributions, and extends the Fourier transform to it. N9 Partial Differential Equations and N11 Elliptic Equations build on fundamental solutions and on the Sobolev spaces of N8.

## Other books

Mathlib has seminorms as `Seminorm`, with `map_add_le_add`, families of them as `SeminormFamily`, and the topology of a family as `WithSeminorms` [@mathlib2026]. Locally convex spaces are `LocallyConvexSpace`. Mathlib has no class for Fréchet spaces. The bump functions of Section 12.4 are `ContDiffBump`. The test functions are `TestFunction`, with the derivative `TestFunction.fderivCLM`. The distributions are `Distribution`, with `Distribution.ofFun` for a function, `Distribution.delta` and the derivative `Distribution.lineDerivCLM`. The Schwartz space and the tempered distributions of N8 are `SchwartzMap` and `TemperedDistribution`. Montel spaces are `MontelSpace`. The barrelled spaces, the locally convex spaces in which a form of the Banach-Steinhaus theorem holds, are `BarrelledSpace`, and each Fréchet space is one.
