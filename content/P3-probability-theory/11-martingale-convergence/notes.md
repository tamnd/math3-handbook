---
title: Notes
---

## History

Florian Eggenberger and George Pólya proposed the urn in 1923 as a model of contagion, in which each case makes the next one more likely [@eggenbergerpolya1923]. They found the beta-binomial law of @eq:mconv-beta-binomial. Paul Lévy proved the upward theorem and the 0-1 law in his book of 1937 on sums of dependent variables [@levy1937]. Bruno de Finetti had proved in 1931 that exchangeable coins are mixtures of independent ones, and his lectures of 1937 gave the theorem its classical form [@definetti1937].

Joseph Doob proved the convergence theorems in 1940 [@doob1940], and his book of 1953 gave the upcrossing inequality and the theorems for all integer times in the form of this chapter [@doob1953]. Shizuo Kakutani proved the dichotomy for infinite product measures in 1948 [@kakutani1948], with no martingales. Edwin Hewitt and Leonard Savage proved their 0-1 law in 1955 [@hewittsavage1955], and the backward martingale proof of the strong law is in the same spirit.

## Where it goes

Chapter 12 uses the convergence theorem for Markov chains: a bounded harmonic function of an irreducible recurrent chain is constant, since $f(X_n)$ is a bounded martingale. Chapter 13 shows that $B_t$ and $B_t^2 - t$ are martingales, and the theorems of this chapter hold for them in continuous time. P4 builds martingales in continuous time, and P6 builds the stochastic integral on them. N16 proves the ergodic theorem, which says that the averages $S_n / n$ converge for stationary sequences that need not be independent. It is a cousin of @prop:mconv-slln.

## Further reading

David Williams (1991) builds the chapter around Pólya's urn, branching processes and Kakutani's theorem, with many exercises [@williams1991, Chapters 11 to 14]. Rick Durrett (2019) gives the convergence theorems with more applications, among them Lévy's Borel-Cantelli lemma and the exchangeable sequences [@durrett2019, Chapter 4].

## Lean

Mathlib counts upcrossings with `MeasureTheory.upcrossings` and `MeasureTheory.upcrossingsBefore`. The upcrossing inequality of @thm:mconv-upcrossing is `MeasureTheory.Submartingale.mul_integral_upcrossingsBefore_le_integral_pos_part`, in a weaker form without the term $Y_0$. @thm:mconv-doob is `MeasureTheory.Submartingale.ae_tendsto_limitProcess`, with the finiteness of the upcrossings in `Submartingale.upcrossings_ae_lt_top`, and @exr:mconv-lean-convergence uses it. For @thm:mconv-ui, Mathlib has `Submartingale.ae_tendsto_limitProcess_of_uniformIntegrable`, `Submartingale.tendsto_eLpNorm_one_limitProcess` and `Martingale.ae_eq_condExp_limitProcess`. Lévy's upward theorem is `MeasureTheory.tendsto_ae_condExp`, and `MeasureTheory.Integrable.tendsto_ae_condExp` and `MeasureTheory.Integrable.tendsto_eLpNorm_condExp` give the case of an $X$ that is measurable for $\mathcal{F}_\infty$. Mathlib proves Kolmogorov's 0-1 law without martingales, as `ProbabilityTheory.measure_zero_or_one_of_measurableSet_limsup_atTop` (see the notes of Chapter 3). Backward martingales, Kakutani's dichotomy and de Finetti's theorem are not in Mathlib.
