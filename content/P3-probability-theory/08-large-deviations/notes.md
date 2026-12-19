---
title: Notes
---

## History

Filip Lundberg introduced the model of an insurance company with Poisson claims in his thesis of 1903 [@lundberg1903], and later found the exponential bound of @prop:ldev-lundberg. Harald Cramér worked on the same problem for many years. In 1938 he proved the theorem on the sample mean that now has his name, with the tilted law that he called the conjugate distribution [@cramer1938]. His aim was to correct the normal approximation far in the tail, where actuaries need it.

Herman Chernoff gave the bound $e^{-nI(x)}$ in 1952, for tests between two hypotheses, and found the exponent @eq:ldev-chernoff-information of the best test [@chernoff1952]. Wassily Hoeffding proved his inequality for bounded terms in 1963 [@hoeffding1963]. Ivan Sanov proved the theorem on the empirical law in 1957 [@sanov1957]. S. R. S. Varadhan gave the general definition of a large deviation principle in 1966, together with the asymptotics of integrals $\int e^{nF} \, d\nu_n$ that bears his name [@varadhan1966].

## Where it goes

Chapter 10 proves Lundberg's inequality again with a martingale, and gives exponential bounds for martingales with bounded increments, which extend Hoeffding's inequality. Chapter 13 introduces Brownian motion. A large deviation principle for its paths, due to Schilder, describes the cheapest path from one point to another, and the same idea governs the small noise limits of random dynamical systems. In statistical physics, @thm:ldev-contraction and @exr:ldev-gibbs-die explain why a large system in equilibrium has a Gibbs law. Volume P5 on information theory uses the method of types for coding and for tests.

## Further reading

Rick Durrett (2019) gives Cramér's theorem with a short proof [@durrett2019, Section 2.7]. Amir Dembo and Ofer Zeitouni (1998) is the standard book on large deviations. It proves Cramér's theorem with no condition on $\Lambda$, Sanov's theorem on Polish spaces, the contraction principle and Varadhan's lemma, with many applications [@dembozeitouni1998]. William Feller's second volume treats the ruin problem and the renewal equation behind the exact formula for $\psi(u)$ [@feller1971].

## Lean

Mathlib defines the moment generating function `ProbabilityTheory.mgf` and the cumulant generating function `ProbabilityTheory.cgf` in the file `Moments/Basic.lean`. The Chernoff bound is `measure_ge_le_exp_mul_mgf`, with the variant `measure_ge_le_exp_cgf`, and the rule for independent sums is `iIndepFun.mgf_sum`; @exr:ldev-lean combines them. The tilted measure is `MeasureTheory.Measure.tilted`. The file `Moments/Tilted.lean` proves that the mean of the tilted law is the derivative of the cumulant generating function (`integral_tilted_mul_self`), and that its variance is the second derivative (`variance_tilted_mul`), as in part 1 of @prop:ldev-tilted-mean. The relative entropy is `InformationTheory.klDiv`. The Legendre transform of $\Lambda$, Cramér's theorem and Sanov's theorem were not found in Mathlib.
