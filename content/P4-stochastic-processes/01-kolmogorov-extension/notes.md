---
title: Notes
---

## History

Percy John Daniell built integrals in infinitely many dimensions from consistent integrals in finitely many, in 1918 and 1919 [@daniell1918; @daniell1919]. Andrey Kolmogorov proved the extension theorem for real coordinates and any index set in his book of 1933, which made probability a part of measure theory [@kolmogorov1933]. Cassius Ionescu Tulcea proved in 1949 that kernels define a law on the sequences, with no topology [@ionescutulcea1949]. Joseph Doob's book of 1953 set out the theory of processes in continuous time on this ground, and it met the problem of @sec:kext-countable with separable versions [@doob1953]. Bruno de Finetti proved his theorem for sequences of events in 1937 [@definetti1937]. Ulam's lemma, that each law on a Polish space is tight, is in Billingsley's book [@billingsley1999, Chapter 1].

## Where it goes

Chapter 2 of this volume builds Markov chains on countable sets with the Ionescu-Tulcea theorem. Chapter 9 studies Gaussian processes, which exist for each positive semidefinite covariance by @cor:kext-existence. Chapter 10 builds Brownian motion, and it finds a continuous version with the Kolmogorov-Chentsov theorem. That theorem works around @prop:kext-continuous-not-measurable: it changes each $X_t$ on a null set, so the finite-dimensional distributions stay the same.

## Further reading

Patrick Billingsley (1995) proves the extension theorem and studies what the product σ-algebra cannot see, with the uncountable coins [@billingsley1995, Sections 36 to 38]. Rick Durrett (2019) proves the theorem for real sequences and treats exchangeable sequences with backward martingales [@durrett2019, Appendix A and Chapter 4]. Billingsley (1999) treats tight laws on Polish spaces [@billingsley1999, Chapter 1].

## Lean

Mathlib has projective families as `MeasureTheory.IsProjectiveMeasureFamily`, for @def:kext-projective-family. The extension theorem is `MeasureTheory.projectiveLimit`, with `isProjectiveLimit_projectiveLimit` and `isProbabilityMeasure_projectiveLimit`, built from the content `projectiveFamilyContent` on the cylinders. This is @thm:kext-extension. Uniqueness is `IsProjectiveLimit.unique`, as in @prop:kext-unique, and @exr:kext-lean-unique uses it. The product of laws is `Measure.infinitePi`, with `isProjectiveLimit_infinitePi`. The statement that the finite-dimensional distributions fix a law is `ProbabilityTheory.map_eq_iff_forall_finset_map_restrict_eq`, with `isProjectiveLimit_map`, for @prop:kext-fdd-determine. The Ionescu-Tulcea theorem is `ProbabilityTheory.Kernel.traj`, with `Kernel.isProjectiveLimit_trajFun` and `Kernel.condExp_traj` for @thm:kext-ionescu-tulcea. Mathlib does not have @thm:kext-countable-coordinates, @prop:kext-continuous-not-measurable or de Finetti's theorem.
