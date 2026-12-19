---
title: Notes
---

## History

Henri Lebesgue studied how to recover a function from its derivative in his lectures of 1904 [@lebesgue1904]. He proved there that a continuous increasing function has a derivative almost everywhere, and showed that it need not be the integral of its derivative. In 1910 he took the integral and its derivative to several variables, and proved that the averages of an integrable function tend to the function almost everywhere [@lebesgue1910]. He used averages over families of sets that shrink regularly to a point, the sets of @sec:ldiff-nicely, and the points of @def:ldiff-lebesgue-point now carry his name.

Giuseppe Vitali proved his covering theorem for intervals in 1908, and used it to differentiate integrals [@vitali1908]. @exr:ldiff-vitali1908 is his theorem on the line. The maximal function came later. G. H. Hardy and J. E. Littlewood introduced it on the line in 1930, with the averages over intervals that end at a point [@hardylittlewood1930]. They stated the problem in terms of the batting averages of a cricket player, and proved the bounds by rearranging the function in decreasing order.

Norbert Wiener proved the weak type inequality for averages over balls in several dimensions in 1939, with a covering argument of the kind in @thm:ldiff-vitali-lemma [@wiener1939]. He used it for the ergodic theorem. Elias Stein made the maximal function a central tool of harmonic analysis, with the differentiation theorem and approximate identities as first applications [@stein1970, Chapter 1].

## Where it goes

Chapter 11 proves the change of variables formula for a $C^1$ map $\varphi$ by differentiating the measure $E \mapsto m(\varphi(E))$ with the theorems of this chapter. Chapter 12 builds Radon measures, and it shows that every Borel measure on $\mathbb{R}^n$ that is finite on compact sets is regular, which is what @prop:ldiff-measure-derivative needs on $\mathbb{R}^n$. Chapter 13 measures sets of any dimension, and it uses a covering theorem of the same kind. N5 Complex Analysis solves the Dirichlet problem in the disc with the Poisson kernel. The method of @prop:ldiff-approximate-identity, with the Poisson kernel in place of $\varphi$, gives the boundary values of bounded harmonic functions almost everywhere. A later volume on Fourier analysis bounds singular integrals with the maximal function.

## Other books

[@folland1999, Chapter 3] treats the maximal function, the differentiation theorem on $\mathbb{R}^n$ and functions of bounded variation, in the same order. [@steinshakarchi2005, Chapter 3] proves the maximal theorem with the Vitali lemma, and then the theorems on the line. [@tao2011, Section 1.6] proves the differentiation theorems on the line first, with the rising sun lemma of @exr:ldiff-hardylittlewood1930, and then on $\mathbb{R}^n$.

In Mathlib [@mathlib2026], a locally integrable function is `MeasureTheory.LocallyIntegrable`. The covering lemma is `Vitali.exists_disjoint_subfamily_covering_enlargement`. Mathlib proves the differentiation theorem for a Vitali family `v` as `VitaliFamily.ae_tendsto_average`, and for balls as `IsUnifLocDoublingMeasure.ae_tendsto_average`. The density theorem is `Besicovitch.ae_tendsto_measure_inter_div`, and the derivative of a measure is `VitaliFamily.ae_tendsto_rnDeriv`. On the line, `Monotone.ae_differentiableAt` is part 1 of @thm:ldiff-monotone, `AbsolutelyContinuousOnInterval` is @def:ldiff-absolutely-continuous, and `intervalIntegral.integral_eq_sub_of_hasDerivAt` gives @cor:ldiff-bounded-derivative when the derivative is known to be integrable. Mathlib has no Hardy-Littlewood maximal function on $\mathbb{R}^n$ yet.
