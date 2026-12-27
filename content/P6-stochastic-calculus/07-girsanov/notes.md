---
title: Notes
---

## History

Cameron and Martin proved in 1944 that Wiener measure shifted by a function with a square integrable derivative has a density with respect to Wiener measure, and they computed it [@cameronmartin1944]; this is @thm:girs-cameron-martin. Girsanov allowed in 1960 a drift that depends on the path, and found the density as a stochastic exponential [@girsanov1960]. Beneš proved in 1971 that a drift of linear growth gives a martingale, and used the change of measure to build controlled diffusions [@benes1971]; this is @exr:girs-benes. Novikov found the criterion @thm:girs-novikov in 1972 [@novikov1972], and Kazamaki the weaker condition on $e^{L/2}$ in 1977 [@kazamaki1977]. Zvonkin removed a bounded Borel drift from a one-dimensional equation by a change of the space variable in 1974, which gives pathwise uniqueness [@zvonkin1974]. Veretennikov proved the same in every dimension in 1981 [@veretennikov1981].

## Where it goes

Chapter 8 shows that every martingale of the filtration of a Brownian motion is continuous. By @prop:girs-exponential-form every equivalent change of measure on that filtration is then given by a stochastic exponential, and Girsanov's theorem describes them all. Chapter 11 uses @cor:girs-brownian to find the measure under which discounted prices are martingales. Chapter 12 computes $\mathbb{E} \exp(-\int_0^1 B_s^2 \, ds)$ again from a differential equation and checks it against Section 7.5.

## Other books

[@karatzasshreve1991, Section 3.5] proves Girsanov's theorem and Novikov's criterion, and [@karatzasshreve1991, Section 5.3] builds weak solutions by a change of measure. [@revuzyor1999, Chapter VIII] treats the change of measure for continuous local martingales, Kazamaki's criterion and the Cameron-Martin space. [@legall2016, Chapter 5] gives a short proof of the theorem and of the Cameron-Martin formula. [@oksendal2003, Section 8.6] states the theorem for Itô processes and applies it to equations and to finance.

Mathlib has the Radon-Nikodym derivative `MeasureTheory.Measure.rnDeriv` with `MeasureTheory.Measure.withDensity_rnDeriv_eq`, the normal law `ProbabilityTheory.gaussianReal`, and `integral_gaussian`, used in @exr:girs-lean. It has no stochastic integral and no Girsanov theorem at the commit used for this volume [@mathlib2026]. Outside Mathlib, Degenne, Ledvinka, Marion and Pfaffelhuber build Brownian motion in Lean [@degenneledvinkamarionpfaffelhuber2025], and Coelho builds the Itô integral on top of their work [@coelho2026]. Both were preprints, not refereed, on 2026-12-24.
