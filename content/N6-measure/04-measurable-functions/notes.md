---
title: Notes
---

## History

Henri Lebesgue defined measurable functions in his thesis of 1902 [@lebesgue1902], by the condition that the sets $\{a < f < b\}$ be measurable. His lectures of 1904 [@lebesgue1904] cut the range of a function into small intervals and add up the measures of their preimages, which is the idea behind the staircases of @sec:mfn-simple. Lebesgue saw that limits of measurable functions stay measurable, so his integral can pass to the limit where the Riemann integral cannot.

Dmitri Egoroff proved in 1911 that convergence almost everywhere is nearly uniform [@egoroff1911]. Carlo Severini had found the same result in 1910, in a paper on series of orthogonal functions, so some books call it the theorem of Severini and Egorov. Nikolai Lusin, a student of Egoroff in Moscow, proved in 1912 that a measurable function is nearly continuous [@lusin1912]. J. E. Littlewood later put these facts together as his three principles of real analysis, quoted at the end of @sec:mfn-lusin.

Image measures came with probability. When Kolmogorov based probability on measure in 1933 [@kolmogorov1933], a random variable became a measurable function and its law the image of the probability under it, as in @sec:mfn-link-p1.

## Where it goes

Chapter 5 defines the integral of a simple function by its standard form, and the integral of a measurable $f \ge 0$ as the supremum of the integrals of the simple functions below it. Its main lemma says that the staircases $\varphi_n$ of @thm:mfn-simple-approx reach this supremum, and Chapter 6 turns the lemma into the monotone convergence theorem. Chapter 7 proves the layer-cake formula, which computes $\int |f| \, d\mu$ from the distribution function $\lambda_f$. Chapter 8 shows that continuous functions with compact support are dense in $L^p$, a form of Lusin's theorem, and Chapter 12 proves Lusin's theorem for Radon measures.

## Other books

[@folland1999, Chapter 2] treats measurable functions, simple functions and Egorov's theorem in the same order as this chapter, and proves Lusin's theorem for Radon measures in its Chapter 7. [@steinshakarchi2005, Chapter 1] proves both theorems for Lebesgue measure on $\mathbb{R}^n$ and states Littlewood's three principles. [@tao2011, Section 1.3] builds the integral from simple functions and proves the theorems of Egorov and Lusin as forms of Littlewood's principles. [@billingsley1995] treats random variables as measurable maps and their laws as image measures.

In Mathlib, a measurable map is `Measurable`, and `Continuous.measurable`, `Measurable.add`, `Measurable.mul` and `measurable_of_tendsto_metrizable` give @prop:mfn-continuous-borel, @thm:mfn-operations and @thm:mfn-limits. Simple functions are `MeasureTheory.SimpleFunc`, and `MeasureTheory.SimpleFunc.eapprox` is a staircase sequence as in @thm:mfn-simple-approx. Egorov's theorem is `MeasureTheory.tendstoUniformlyOn_of_ae_tendsto`, and the image measure is `MeasureTheory.Measure.map` [@mathlib2026].
