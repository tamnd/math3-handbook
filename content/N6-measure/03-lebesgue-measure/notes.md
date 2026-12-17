---
title: Notes
---

## History

Camille Jordan measured a bounded set in the plane in 1892 by inner and outer sums of finitely many squares [@jordan1892]. This is the content of N2, and @prop:omeas-jordan shows that Lebesgue measure agrees with it. Finite covers cannot measure the rationals, and Henry Smith had already found closed sets with no interval in them that small finite covers miss [@smith1875]. Georg Cantor's set of 1883 [@cantor1883] became the standard example of a set of measure $0$ that is not countable.

Émile Borel took the step to countable covers in his lectures of 1898 [@borel1898]. He gave a measure to the sets that one gets from intervals by countable unions and complements, the Borel sets, and asked that it be countably additive. He did not prove that such a measure exists. Henri Lebesgue did that in his thesis of 1902 [@lebesgue1902]. He defined the outer measure of @def:omeas-lebesgue-outer and an inner measure, and called a bounded set measurable when the two agree, which is @eq:omeas-lebesgue-original. Giuseppe Vitali showed in 1905 that some sets fail this [@vitali1905].

Thomas Joannes Stieltjes introduced the integral against an increasing function in 1894, in a memoir on continued fractions, and read the function as a distribution of mass on a line [@stieltjes1894]. Johann Radon built in 1913 the measures on the Borel sets of $\mathbb{R}^n$ that such mass distributions give, and the integral against them [@radon1913]. The measures $\mu_F$ of @sec:omeas-stieltjes are examples of what are now called Radon measures.

Constantin Carathéodory gave the axioms of an outer measure and the test of @def:omeas-caratheodory in 1914 [@caratheodory1914]. He wanted the length of curves in space, where there is no inner measure, and built the linear measure of @exr:omeas-caratheodory-linear. His book of 1918 [@caratheodory1918] develops measure and the integral from this test, and it fixed the order of this chapter: outer measure first, then the measurable sets.

## Where it goes

Chapter 4 studies measurable functions, and Chapter 5 integrates them against any measure, so the integral against $m$ and against $\mu_F$ comes at once. The density of a measure, as for the $F$ of @fig:omeas-stieltjes, becomes the Radon-Nikodym derivative of Chapters 9 and 10, which also split a measure $\mu_F$ into its atoms, its part with a density and its part like the Cantor measure. Chapter 11 builds product measures and shows that $m_n$ is the product of $n$ copies of $m$, and it proves that a linear map $T$ multiplies Lebesgue measure by $|\det T|$. Chapter 13 applies the test of Carathéodory to the covers of @exr:omeas-caratheodory-linear with powers of the diameter, which gives the Hausdorff measures. In probability, @sec:omeas-link-p1 gives P1 and the later probability volumes their uniform law and their distributions on the line.

## Other books

[@folland1999, Chapter 1] follows the order of this chapter: outer measures, the test of Carathéodory, premeasures and their extension, and then the Lebesgue-Stieltjes measures with their regularity. [@steinshakarchi2005, Chapter 1] builds Lebesgue measure on $\mathbb{R}^n$ directly from the outer measure of cubes, and [@steinshakarchi2005, Chapter 6] treats the abstract test of Carathéodory, metric outer measures and the extension theorem. [@tao2011, Chapter 1] starts from elementary and Jordan measure, as in @sec:omeas-rn, and goes to Lebesgue measure through outer measure.

In Mathlib, an outer measure is `MeasureTheory.OuterMeasure`, its measurable sets are `MeasureTheory.OuterMeasure.caratheodory`, and `MeasureTheory.OuterMeasure.toMeasure` is @thm:omeas-caratheodory. The outer measure induced by a set function is `MeasureTheory.OuterMeasure.ofFunction`. Lebesgue measure on $\mathbb{R}$ is `volume`, with `Real.volume_Icc` for intervals. The measure of an increasing right continuous function is `StieltjesFunction.measure`, and `StieltjesFunction.measure_Ioc` is @eq:omeas-stieltjes. Regularity is the class `MeasureTheory.Measure.Regular`, and @thm:omeas-translation-unique is a case of the uniqueness of Haar measure, `MeasureTheory.Measure.isAddLeftInvariant_eq_smul` [@mathlib2026].
