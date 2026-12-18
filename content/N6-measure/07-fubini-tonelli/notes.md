---
title: Notes
---

## History

To find a volume by adding the areas of its slices is an old idea, used by Cavalieri in the 17th century. Lebesgue's thesis of 1902 [@lebesgue1902] proved, for a bounded measurable function on a rectangle, that the double integral is equal to the two iterated integrals.

Guido Fubini extended this in 1907 to every integrable function, in a short note of seven pages [@fubini1907]. Leonida Tonelli showed in 1909 that for a function $f \ge 0$ no test of integrability is needed [@tonelli1909]. His paper is on integration by parts, which is @exr:fub-parts in the form for two measures. The usual way of this chapter, Tonelli for $|f|$ and then Fubini for $f$, joins the two results.

Wacław Sierpiński built his set of @sec:fub-counterexamples in 1920 [@sierpinski1920], in the first volume of Fundamenta Mathematicae. It shows that measurable sections and finite iterated integrals do not make a set measurable in the plane. Without the continuum hypothesis, the usual axioms of set theory do not decide if such a set exists.

Émile Borel proved in 1909 that almost every number is normal [@borel1909], and so started the study of infinite sequences of independent trials. He did not yet have the product measure of this chapter. The digits of @thm:fub-binary-digits give a model of such trials on $[0, 1)$ with Lebesgue measure. Kolmogorov's book of 1933 [@kolmogorov1933] built infinite products of probability measures in general. Nasrollah Etemadi gave the short proof of @thm:fub-strong-law in 1981 [@etemadi1981]. It needs only pairwise independence, and Mathlib follows it.

## Where it goes

Chapter 8 extends @prop:fub-convolution-l1 to Young's inequality $\|f * g\|_p \le \|f\|_1 \|g\|_p$, and smooths functions by convolution. Chapter 11 changes variables in $\mathbb{R}^n$, gives the polar proof of $\int e^{-x^2} \, dx = \sqrt\pi$, and finds the density of a sum of independent variables as a convolution. In probability, P3 treats independence and the strong law in general.

## Other books

[@folland1999, Chapter 2] proves the theorems of Fubini and Tonelli through monotone classes, and also states the form for complete measures. [@steinshakarchi2005, Chapter 2] works on $\mathbb{R}^n$ with Lebesgue measure only, and proves Fubini's theorem before Tonelli's. [@tao2011, Section 1.7] builds product measures from premeasures on the algebra of @exr:fub-rectangle-algebra. [@billingsley1995, Sections 18 and 20] proves the theorems for probability use, and builds independent sequences as in @prop:fub-independent-sequences.

In Mathlib, the product measure is `MeasureTheory.Measure.prod`, and `MeasureTheory.Measure.prod_apply` is @eq:fub-cavalieri [@mathlib2026]. Tonelli's theorem is `MeasureTheory.lintegral_prod` and `MeasureTheory.lintegral_lintegral_swap`, and Fubini's theorem is `MeasureTheory.integral_prod` and `MeasureTheory.integral_integral_swap`. Mathlib asks for s-finite measures, a class that contains the σ-finite ones. The layer-cake formula is `MeasureTheory.lintegral_eq_lintegral_meas_lt`, the convolution is `MeasureTheory.convolution`, the strong law is `ProbabilityTheory.strong_law_ae`, and infinite products of probability measures are `MeasureTheory.Measure.infinitePi`.
