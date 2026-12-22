---
title: Notes
---

## History

D'Alembert found the solution of the string as two waves in 1747 [@dalembert1747]. Fourier's book solved the heat equation on a ring by series and on the line by integrals [@fourier1822]. @exr:fpde-fourier-line is one of his formulas. Poisson worked on the same integrals and on the summation formula [@poisson1823]. Kirchhoff proved his formula in a theory of light, where the sharp front is Huygens' principle [@kirchhoff1883]. Poisson had solved the problem in space for given initial values long before.

Tychonoff proved uniqueness under the bound $C e^{a x^2}$, and gave an example without uniqueness, in 1935 [@tychonoff1935b]. Schrödinger wrote down the equation with the time in the fourth part of his work of 1926 [@schrodinger1926].

## Where it goes

This is the last chapter of the volume. N9 comes next for differential equations. It proves what we only stated here: Tychonoff's example, Kirchhoff's formula and finite speed in every dimension. It also treats domains with a boundary, where the transform on $\mathbb{R}^n$ does not apply directly. N11 studies elliptic equations with variable coefficients. N12 treats $\Delta$ and $i\Delta$ as unbounded operators. N13 asks which multipliers act on $L^p$ for $p \ne 2$. N23 treats special functions such as Bessel functions, and N24 studies integral equations like @ex:fpde-integral-equation. The theta function of Chapter 7 and the transform on finite groups lead to number theory in T3, and C6 uses the same multipliers as filters of signals.

## Other books

[@evans2010, Chapter 2] treats the heat and wave equations by their kernels, and Section 4.3 by the transform. [@folland1999, Chapter 8] applies the transform to the same equations. [@steinshakarchi2003a, Chapters 5 and 6] does it for functions of moderate decrease, with waves in three dimensions. [@hormander1983] treats the transform of tempered distributions and its use for differential equations.

Mathlib has the operators of @def:fpde-multiplier as `SchwartzMap.fourierMultiplierCLM` and `TemperedDistribution.fourierMultiplierCLM` [@mathlib2026]. The first part of @prop:fpde-laplacian-multiplier is `TemperedDistribution.laplacian_eq_fourierMultiplierCLM`. The predicate `TemperedDistribution.MemSobolev` and the operator `TemperedDistribution.besselPotential` give the spaces of @thm:fpde-elliptic. We found no theorem on the heat, wave or Schrödinger equation there.
