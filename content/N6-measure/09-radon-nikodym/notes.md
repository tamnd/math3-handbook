---
title: Notes
---

## History

Camille Jordan wrote a function of bounded variation as a difference of two increasing functions in 1881 [@jordan1881]. @prop:radn-distribution-jordan shows that this is the Jordan decomposition of a signed measure. Johann Radon built the integral with respect to a countably additive set function on the Borel sets of $\mathbb{R}^n$ in 1913 [@radon1913]. He proved that a set function which is zero on the null sets of another has a density with respect to it. Hans Hahn split the space into a positive and a negative part in his book of 1921 [@hahn1921].

Otton Nikodym extended Radon's theorem to an abstract σ-algebra in 1930 [@nikodym1930], and the theorem now carries both names. Andrey Kolmogorov used it in 1933 to define conditional probability and expectation given a random variable [@kolmogorov1933]. Joseph Doob put it in the σ-algebra form of @sec:radn-conditional [@doob1953]. The short proof with $L^2$ in @sec:radn-theorem is due to John von Neumann [@vonneumann1940].

## Where it goes

Chapter 10 proves Lebesgue's differentiation theorem, so the ratios of @fig:radn-ratios tend to the density almost everywhere. P3 builds martingales on the conditional expectation of @sec:radn-conditional.

## Other books

[@folland1999, Chapter 3] treats signed measures, the Radon-Nikodym theorem and differentiation on $\mathbb{R}^n$. [@steinshakarchi2005, Chapter 6] gives the same results in an abstract measure space. [@tao2011, Section 1.6] proves the differentiation theorems on the line, which Chapter 10 takes up. [@billingsley1995, Sections 32 and 34] proves the theorem and builds conditional expectation for probability.

In Mathlib [@mathlib2026], a signed measure is `MeasureTheory.SignedMeasure`, the Hahn decomposition is `MeasureTheory.SignedMeasure.exists_compl_positive_negative`, the Jordan decomposition is `MeasureTheory.SignedMeasure.toJordanDecomposition` and $|\nu|$ is `MeasureTheory.SignedMeasure.totalVariation`. The relations $\perp$ and $\ll$ are `MeasureTheory.Measure.MutuallySingular` and `MeasureTheory.Measure.AbsolutelyContinuous`. The derivative $\frac{d\nu}{d\mu}$ is `MeasureTheory.Measure.rnDeriv`, and `MeasureTheory.Measure.withDensity_rnDeriv_eq` is the Radon-Nikodym theorem. The Lebesgue decomposition is the class `MeasureTheory.Measure.HaveLebesgueDecomposition`, with `MeasureTheory.Measure.singularPart`, and $\mathbb{E}[f \mid \mathcal{G}]$ is `MeasureTheory.condExp`.
