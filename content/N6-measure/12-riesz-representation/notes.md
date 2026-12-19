---
title: Notes
---

## History

Frigyes Riesz showed in 1909 that every bounded linear functional on $C[a, b]$ is a Stieltjes integral $\int f \, d\alpha$ with $\alpha$ of bounded variation [@riesz1909]. This is @thm:bv-riesz of N3. Johann Radon built in 1913 the integral against a set function on the Borel sets of $\mathbb{R}^n$. He represented the functionals on the continuous functions on a compact subset of $\mathbb{R}^n$ by such integrals [@radon1913]. The measures of this chapter carry his name.

Andrei Markov extended the theorem in 1938 to normal spaces, with regular set functions that are only finitely additive [@markov1938]. Shizuo Kakutani proved it in 1941 for compact Hausdorff spaces, with countably additive regular measures, as a step in his study of abstract (M)-spaces [@kakutani1941]. The form for locally compact spaces in @thm:rmk-riesz is the one in use today.

Alfred Haar built in 1933 an invariant measure on each locally compact group with a countable base, by counting translates as in @exr:rmk-haar1933 [@haar1933]. André Weil proved existence and uniqueness for all locally compact groups in 1940 [@weil1940].

## Where it goes

@thm:rmk-dual identifies the dual space of $C_0(X)$. A later volume on functional analysis takes up dual spaces, the weak-star topology, and the theorem of Banach and Alaoglu. This theorem makes the set of the probability measures on a compact space compact for weak convergence. In probability, weak convergence of distributions is convergence in distribution, the subject of P3 Chapter 5.

## Other books

[@folland1999, Chapter 7] proves the theorem for positive functionals and the dual of $C_0(X)$, with the same definition of a Radon measure. [@folland1999, Chapter 11] proves the existence and uniqueness of Haar measure. [@billingsley1995, Section 25] treats weak convergence of probability measures on $\mathbb{R}$, with distribution functions as in @exr:rmk-weak-cdf.

In Mathlib, the measure of @thm:rmk-riesz is `RealRMK.rieszMeasure`, and `RealRMK.integral_rieszMeasure` says that it represents the functional [@mathlib2026]. The instance `RealRMK.regular_rieszMeasure` says that it is regular in the sense of `MeasureTheory.Measure.Regular`, and `MeasureTheory.IsFiniteMeasureOnCompacts` is the first condition of @def:rmk-radon. The space $C_c(X)$ is `CompactlySupportedContinuousMap` and $C_0(X)$ is `ZeroAtInftyContinuousMap`. Part 2 of @thm:rmk-urysohn-lch is close to `exists_continuous_one_zero_of_isCompact`, and @prop:rmk-partition-unity is close to `exists_continuous_sum_one_of_isOpen_isCompact`. @thm:rmk-cc-dense for $p < \infty$ is `MeasureTheory.MemLp.exists_hasCompactSupport_eLpNorm_sub_le`. The type `MeasureTheory.ProbabilityMeasure` carries the topology of weak convergence, and `MeasureTheory.ProbabilityMeasure.tendsto_iff_forall_integral_tendsto` is @def:rmk-weak-convergence for probability measures. Haar measure is `MeasureTheory.Measure.haarMeasure`, and `MeasureTheory.Measure.haarMeasure_unique` gives uniqueness up to a factor, for measures in the class `MeasureTheory.Measure.IsHaarMeasure`.
