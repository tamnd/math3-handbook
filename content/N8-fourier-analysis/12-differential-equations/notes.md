---
title: Notes
---

## History

D'Alembert found the solution of the string as two waves in 1747 [@dalembert1747]. His work began a long debate on what a function is, and Fourier's book on heat brought it back [@fourier1822]. Fourier solved the heat equation on a ring by series and on the line by integrals. @exr:fpde-fourier-line is one of his formulas. Poisson worked on the same integrals and on the summation formula [@poisson1823]. Kirchhoff proved his formula in a theory of light, where the sharp front is Huygens' principle [@kirchhoff1883].

Tychonoff found the right class for uniqueness, with the example that shows its limit, in 1935 [@tychonoff1935b]. Schrödinger wrote down the equation with the time in the fourth part of his work of 1926 [@schrodinger1926].

## Where it goes

This is the last chapter of the volume. If you want to go on with differential equations, read N9 next. It proves what we only stated here: Tychonoff's example, Kirchhoff's formula and finite speed in every dimension. It also treats domains with a boundary, where the transform is no longer at hand. N11 and N12 develop the function spaces and the weak topologies behind $\mathcal{S}'$. N13 asks which multipliers act on $L^p$ for $p \ne 2$, a question that has a short answer only for $p = 2$. N23 studies $\Delta$ and $i\Delta$ as unbounded operators, and N24 studies integral equations like @ex:fpde-integral-equation. The transform on finite groups and the theta function of Chapter 11 lead to number theory in T3, and C6 uses the same multipliers as filters of signals.

## Other books

[@evans2010, Chapter 2] treats the heat and wave equations by their kernels, and Section 4.3 by the transform. [@folland1999, Chapter 8] applies the transform to the same equations. [@steinshakarchi2003a, Chapters 5 and 6] does it for functions of moderate decrease, with waves in three dimensions.

Mathlib has the operators of @def:fpde-multiplier as `SchwartzMap.fourierMultiplierCLM` and `TemperedDistribution.fourierMultiplierCLM` [@mathlib2026]. The first part of @prop:fpde-laplacian-multiplier is `TemperedDistribution.laplacian_eq_fourierMultiplierCLM`. The predicate `TemperedDistribution.MemSobolev` and the operator `TemperedDistribution.besselPotential` give the spaces of @thm:fpde-elliptic. We found no theorem on the heat, wave or Schrödinger equation there.
