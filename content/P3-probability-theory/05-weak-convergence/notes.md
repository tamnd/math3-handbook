---
title: Notes
---

## History

Eduard Helly proved his selection theorem in 1912, for functions of bounded variation on an interval, in a paper on linear functionals [@helly1912]. Paul Lévy used distribution functions and characteristic functions to study limits of laws in his book of 1925, and the distance of @def:wconv-levy-distance carries his name [@levy1925]. Evgeny Slutsky studied the convergence in probability of functions of random variables in 1925 [@slutsky1925]. The lemma that carries his name is a later form of his results.

Alexandr Aleksandrov developed the weak convergence of measures on general spaces in a series of papers from 1940 to 1943, with the forms on closed and open sets of @thm:wconv-portmanteau [@aleksandrov1943]. In 1956 Yuri Prokhorov proved @thm:wconv-prokhorov on a complete separable metric space, and introduced the metric of @def:wconv-levy-prokhorov [@prokhorov1956]. In the same volume of the same journal, Anatoliy Skorokhod proved @thm:wconv-skorokhod and introduced the space of paths with jumps [@skorokhod1956]. Patrick Billingsley's book of 1968 collected the theory and made it the standard tool for limit theorems of processes [@billingsley1968].

## Where it goes

Chapter 6 proves Lévy's continuity theorem: laws converge weakly if and only if their characteristic functions converge. Its proof uses @thm:wconv-helly and @prop:wconv-tight-real, and it gives the general proof of @thm:clt promised in P1. Chapter 7 proves the theorem of Lindeberg and Feller, and the Berry-Esseen bound of @prop:berry-esseen, which bounds the Kolmogorov distance of @ex:wconv-distances. Chapter 13 builds Brownian motion. P4 proves Donsker's theorem, the convergence in law of random walks to Brownian motion in the space $C[0, 1]$. There, tightness is checked with the theorem of Arzelà and Ascoli of N3, and Prokhorov's theorem gives the convergent subsequences.

## Further reading

Patrick Billingsley (1999), the second edition of [@billingsley1968], proves all the results of this chapter on metric spaces, with Skorokhod's representation and the Lévy-Prokhorov metric in Section 6. Rick Durrett (2019) treats weak convergence on the line, Helly's theorem, tightness and the Lévy distance [@durrett2019, Section 3.2]. Billingsley (1995) gives the same results on the line, with Skorokhod's representation by quantiles [@billingsley1995, Section 25].

## Lean

In Mathlib, the laws on a topological space $\Omega$ form the type `MeasureTheory.ProbabilityMeasure Ω`, and its topology is the topology of weak convergence (@def:wconv-weak). `ProbabilityMeasure.tendsto_iff_forall_integral_tendsto` says that a sequence converges if and only if the integrals of bounded continuous functions converge. Convergence in law of random variables is `MeasureTheory.TendstoInDistribution`.

The portmanteau theorem is in `Mathlib.MeasureTheory.Measure.Portmanteau`: `ProbabilityMeasure.limsup_measure_closed_le_of_tendsto` (closed sets), `ProbabilityMeasure.le_liminf_measure_open_of_tendsto` (open sets), `ProbabilityMeasure.tendsto_measure_of_null_frontier_of_tendsto` (continuity sets) and `tendsto_iff_forall_lipschitz_integral_tendsto` (Lipschitz functions). @exr:wconv-lean uses the first of these.

Tight families are `MeasureTheory.IsTightMeasureSet`. Prokhorov's theorem is `isCompact_closure_of_isTightMeasureSet` and `isTightMeasureSet_of_isCompact_closure`, and the metric of @def:wconv-levy-prokhorov is `MeasureTheory.LevyProkhorov`, in the file `LevyProkhorovMetric.lean`. Slutsky's lemma appears as `MeasureTheory.TendstoInDistribution.prodMk_of_tendstoInMeasure_const`. Helly's selection theorem and Skorokhod's representation were not found in Mathlib.
