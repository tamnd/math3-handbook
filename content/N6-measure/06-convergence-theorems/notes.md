---
title: Notes
---

## History

Lebesgue's lectures of 1904 [@lebesgue1904] already pass to the limit under the integral sign for a sequence of functions with a common bound. This was one of the first gains of the new integral over Riemann's. Beppo Levi proved in 1906 that a series of nonnegative functions may be integrated term by term [@levi1906], which is @prop:mct-series and so the monotone convergence theorem. In the same year Pierre Fatou, in his thesis on trigonometric series and power series, proved the inequality of @thm:mct-fatou [@fatou1906].

Giuseppe Vitali asked in 1907 when a series may be integrated term by term with no bound on the terms [@vitali1907]. His answer was a condition of uniform absolute continuity of the integrals. Together with a bound on $\int |f|$, @exr:mct-ui-equivalent shows that it is uniform integrability on a finite measure space, and the convergence result of @thm:mct-vitali.

Émile Borel proved the first lemma that now carries his name in 1909, for independent events [@borel1909], and Francesco Paolo Cantelli proved it in 1917 with no condition of independence [@cantelli1917]. The proof of @prop:mct-borel-cantelli shows why independence is not needed: the lemma is a statement about the integral of a sum.

## Where it goes

Chapter 7 uses the monotone convergence theorem to prove the theorem of Tonelli, which integrates a function $f \ge 0$ on a product in either order. Chapter 8 uses the three theorems to study the spaces $L^p$. Chapter 9 proves that, under mild conditions, every measure that gives no mass to the null sets of $\mu$ is a measure with density $g \cdot \mu$, as in @prop:mct-density-measure. Integrals with a parameter come back whenever a function is defined by an integral, as for the Laplace transform of @prop:mct-sinc-laplace.

## Other books

[@folland1999, Chapter 2] proves the three theorems in the same order as this chapter, with integrals with a parameter and the gamma function among its exercises. [@steinshakarchi2005, Chapter 2] proves them for Lebesgue measure on $\mathbb{R}^d$. [@tao2011, Sections 1.4 and 1.5] proves them for abstract measure spaces and treats uniform integrability among the modes of convergence. [@billingsley1995] treats the convergence theorems and uniform integrability with probability in view.

In Mathlib, the integral of a function $f \ge 0$ is `MeasureTheory.lintegral`, and the monotone convergence theorem is `MeasureTheory.lintegral_iSup`, with the form for limits `MeasureTheory.lintegral_tendsto_of_tendsto_of_monotone`. Fatou's lemma is `MeasureTheory.lintegral_liminf_le`, and the dominated convergence theorem is `MeasureTheory.tendsto_integral_of_dominated_convergence`. Term-by-term integration is `MeasureTheory.lintegral_tsum`. Integrals with a parameter are `MeasureTheory.continuous_of_dominated` and `hasDerivAt_integral_of_dominated_loc_of_deriv_le`. Uniform integrability in the sense of @def:mct-uniformly-integrable is `MeasureTheory.UniformIntegrable` with $p = 1$. Vitali's theorem is `MeasureTheory.tendsto_Lp_finite_of_tendsto_ae`, which assumes that the limit is integrable, and a measure with density is `MeasureTheory.Measure.withDensity` [@mathlib2026].
