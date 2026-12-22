---
title: Notes
---

## History

Bochner's book of 1932 gives generalized transforms to functions of polynomial growth, as formal derivatives of ordinary functions [@bochner1932]. @exr:tdis-bochner follows him. Sobolev proved the first embedding theorem in 1938, for functions with generalized derivatives in $L^p$ on a domain [@sobolev1938]. The spaces $H^s$ of this chapter are the case $p = 2$ on $\mathbb{R}^n$, extended to all real orders. Schwartz built the theory of distributions in the 1940s. The second volume of his book, of 1951, defines the tempered distributions and their Fourier transforms and proves the structure theorem [@schwartz1950, Chapter VII]. Dirac's $\delta$ is older than the theory, and physicists used it with success before it had a definition.

## Where it goes

Chapters 9 and 10 extend the transform to groups, where the dual group takes the place of the frequencies. Volume N13 proves the $L^p$ bounds for multipliers and singular integrals, of which $\operatorname{pv} \frac1x$ is the first example. The Sobolev spaces and the fundamental solutions are the main tools for partial differential equations, and the comb returns in number theory with the theta functions.

## Other books

[@folland1999, Chapter 9] covers distributions, tempered distributions and Sobolev spaces in one chapter. [@hormander1983, Chapter VII] proves the results of this chapter in full generality, with the Poisson summation formula and fundamental solutions, and goes on to analytic questions.

Mathlib defines the space `TemperedDistribution` with the weak-star topology, and the transform on it by `TemperedDistribution.fourier_apply`, which is @eq:tdis-fourier [@mathlib2026]. The delta is `TemperedDistribution.delta`, with `TemperedDistribution.fourier_delta_zero` for $\hat \delta = 1$. The theorem `MeasureTheory.Lp.fourier_toTemperedDistribution_eq` is part 2 of @prop:tdis-agreement. The Sobolev spaces are given by the predicate `TemperedDistribution.MemSobolev`.
