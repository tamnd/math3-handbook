---
title: Notes
---

## History

For a long time a random variable was a quantity whose value depends on chance, and it was described by its distribution: a table of values and probabilities, or a curve of density. Nobody asked on which set the quantity was a function. Andrey Kolmogorov in 1933 made it a function on the sample space for which each set $\{X < x\}$ is an event [@kolmogorov1933]. With this one condition the whole earlier practice, with tables and densities, became a part of measure theory. Kolmogorov wrote the distribution function with a strict inequality, $F(x) = \mathbb{P}(X < x)$, so that his $F$ is continuous from the left; @pit:rv-less-or-equal comes from this.

The function of @fig:rv-cantor comes from the study of sets of points. Georg Cantor described the middle thirds set in 1884, as an example of a perfect set that is dense in no interval, together with a continuous function that is constant on each removed interval [@cantor1884]. Henri Lebesgue used such functions in his lectures on integration of 1904 [@lebesgue1904] to show that a continuous increasing function need not be the integral of its derivative. In the language of this chapter, a continuous distribution function need not have a density.

William Feller's first volume, in its third edition of 1968, keeps to discrete sample spaces on purpose [@feller1968]. It shows how far pmfs and sums can go before any integral appears, and much of @sec:rv-discrete follows its style. Patrick Billingsley in 1995 gives the full measure theoretic account, with the uniqueness theorem and the general change of variables [@billingsley1995].

## Where it goes

Chapter 4 defines the expectation, first as a sum over a pmf and then as an integral against a density. Chapters 5 and 6 study the named distributions of @ex:rv-pmf-examples and @ex:rv-density-examples one by one. Chapter 7 puts several random variables on one probability space and studies their joint distributions and independence. Chapter 13 uses the quantile transform of @thm:quantile-transform as its first method of simulation, and the distance $D_n$ of @sec:rv-quantiles to test a sampler. In N6 @thm:rv-uniqueness gets its proof, and a density becomes a derivative of one measure with respect to another.

## Further reading

Charles Grinstead and Laurie Snell (1997) treat discrete and continuous distributions in separate chapters, with many programs [@grinstead1997, Chapters 1 and 2]. Joseph Blitzstein and Jessica Hwang (2019) cover random variables and their distributions with many stories and pictures [@blitzstein2019, Chapters 3 and 5]. Geoffrey Grimmett and David Stirzaker (2020) give the measure theoretic definitions at the level of this chapter [@grimmett2020, Chapter 2].

## Lean

In Mathlib a random variable is a function `X : Ω → ℝ` with the property `Measurable X`, as in @def:random-variable. Its distribution is the image measure `MeasureTheory.Measure.map X P`, and `MeasureTheory.Measure.map_apply` computes it on a measurable set, as in @def:distribution. The statement `ProbabilityTheory.HasLaw X μ P` says that $X$ has the distribution $\mu$, the $X \sim \mu$ of this chapter.

The distribution function of a probability `μ : Measure ℝ` is `ProbabilityTheory.cdf μ`. Mathlib builds it as a `StieltjesFunction`, a nondecreasing function that is continuous from the right, and the other parts of @thm:cdf-properties are `ProbabilityTheory.cdf_nonneg`, `ProbabilityTheory.cdf_le_one`, `ProbabilityTheory.tendsto_cdf_atBot` and `ProbabilityTheory.tendsto_cdf_atTop`. The theorem `MeasureTheory.Measure.cdf_eq_iff` is @thm:cdf-determines-distribution, and its proof rests on `MeasureTheory.Measure.ext_of_Iic`, a form of @thm:rv-uniqueness. @exr:rv-lean-cdf-limits uses the limits. Densities are `MeasureTheory.HasPDF` and `MeasureTheory.pdf`, defined for a general measure on the values and therefore more general than @def:density.
