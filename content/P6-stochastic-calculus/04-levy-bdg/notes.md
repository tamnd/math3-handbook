---
title: Notes
---

## History

Lévy stated the characterization of Brownian motion by its martingale properties in his book of 1948, and he also observed there that planar Brownian motion keeps its paths under conformal maps [@levy1948]. The time change theorem was found independently in 1965 by Dambis [@dambis1965] and by Dubins and Schwarz [@dubinsschwarz1965]. Knight extended it in 1971 to several martingales with vanishing covariations, which become independent Brownian motions after their time changes [@knight1971]; this is @exr:bdg-knight. For martingales in discrete time, Davis proved in 1970 that the maximum and the square function have comparable means, the case $p = 1$ that the earlier methods could not reach [@davis1970b]. Burkholder, Davis and Gundy proved the inequalities for all $p > 0$ for continuous martingales in 1972, together with their forms for convex functions of moderate growth [@burkholderdavisgundy1972]. Burkholder's survey of 1973 developed the good-λ method of @lem:bdg-good-lambda as a general tool [@burkholder1973].

## Where it goes

Chapter 5 uses @thm:bdg-bdg with $p > 2$ to bound the moments of the difference of two solutions of a stochastic differential equation, and from there to prove that the solutions depend continuously on the initial point. Chapter 7 uses @thm:bdg-levy to show that a Brownian motion with a drift becomes a Brownian motion under a new measure. Chapter 9 uses the inequalities to bound the moments of the differences of local times, and so proves that local time has a continuous version in the space variable. The good-λ method of Section 4.5 is also a basic tool of N13 Harmonic Analysis, where it compares the maximal function with singular integrals.

## Other books

[@karatzasshreve1991, Sections 3.3 and 3.4] proves Lévy's characterization and the inequalities (Section 3.3), and the time change and Knight's theorem (Section 3.4). [@revuzyor1999, Chapter IV] proves the inequalities, and [@revuzyor1999, Chapter V] treats the time change, Knight's theorem and conformal invariance, with many exercises on the exit laws of planar domains. [@legall2016, Chapter 5] proves the characterization, the time change and the inequalities in a short form.

Mathlib has the characteristic function of a measure as `MeasureTheory.charFun`, and `MeasureTheory.Measure.ext_of_charFun` says that it determines the measure, the fact behind @thm:bdg-levy. It also has `integral_gaussian`, used in @exr:bdg-gaussian-lean, and `ProbabilityTheory.HasIndepIncrements.isPreBrownianReal_of_hasLaw`, which identifies a process with independent normal increments. It has no stochastic integral and no time change at the commit used for this volume [@mathlib2026]. Outside Mathlib, Degenne, Ledvinka, Marion and Pfaffelhuber build Brownian motion in Lean [@degenneledvinkamarionpfaffelhuber2025], and Coelho builds the Itô integral on top of their work [@coelho2026]. Both were preprints, not refereed, on 2026-12-24.
