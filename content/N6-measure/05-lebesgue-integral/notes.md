---
title: Notes
---

## History

Henri Lebesgue defined his integral in his thesis of 1902 [@lebesgue1902]. For a bounded measurable function he cut the range into small intervals, multiplied each by the measure of its preimage, and let the cuts shrink, as in @exr:lint-lebesgue-1904. His lectures of 1904 [@lebesgue1904] set out the theory for a wider public and compared it with the integrals of Cauchy and Riemann. Later books made the supremum over simple functions of @def:lint-nonnegative the usual definition.

Other routes lead to the same integral. Percy Daniell in 1918 started from a linear map on a space of simple functions with one condition of continuity, and extended it [@daniell1918], as in @exr:lint-daniell-1918. Frigyes Riesz in 1920 built the integral from step functions without measure theory [@riesz1920]. N3 followed his route, and @thm:lint-riemann shows that the two integrals agree. [@hawkins1970] tells the story of these ideas and of the problems on Fourier series and on primitives that led to them.

When Kolmogorov put probability on measure theory in 1933 [@kolmogorov1933], the expectation became the integral of this chapter, as in the Link section above.

## Where it goes

Chapter 6 turns @thm:lint-simple-increasing into the monotone convergence theorem, and proves Fatou's lemma and the dominated convergence theorem. It also shows that $A \mapsto \int_A f \, d\mu$ is a measure. Chapter 7 proves the layer-cake formula, which computes $\int |f| \, d\mu$ from the distribution function. Chapter 8 makes the integrable functions into the normed space $L^1$, where functions equal almost everywhere are one element, as @prop:lint-zero-ae suggests. The Riemann integral of N1 Chapter 10 and the improper integrals of N1 Chapter 12 are special cases by @thm:lint-riemann and @thm:lint-improper, and N3 Chapter 13 reaches the same integral from step functions.

## Other books

[@folland1999, Chapter 2] defines the integral as a supremum over simple functions, as here, but proves monotone convergence before additivity. [@steinshakarchi2005, Chapter 2] builds the integral in four stages: simple, bounded on a set of finite measure, nonnegative, and integrable. [@tao2011, Section 1.3] compares the simple, the lower and the upper integrals. [@billingsley1995] treats the expectation as an integral against a probability measure.

In Mathlib, the integral of a simple function is `MeasureTheory.SimpleFunc.lintegral`, and the integral of a function to $[0, \infty]$ is `MeasureTheory.lintegral`, written `∫⁻ x, f x ∂μ`. An integrable function satisfies `MeasureTheory.Integrable`, and its integral is `MeasureTheory.integral`. Additivity and linearity are `MeasureTheory.lintegral_add_left`, `MeasureTheory.integral_add` and `MeasureTheory.integral_smul`. Markov's inequality is `MeasureTheory.mul_meas_ge_le_lintegral`, and `MeasureTheory.ae_lt_top` gives @prop:lint-finite-ae. Mathlib has no direct form of @thm:lint-riemann. The result `MeasureTheory.IntegrableOn.hasBoxIntegral` goes the other way: a Lebesgue integrable function on a box has a box integral of McShane type with the same value [@mathlib2026].
