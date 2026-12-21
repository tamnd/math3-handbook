---
title: Notes
---

## History

Louis Bachelier modelled prices on the Paris exchange by a limit of fair games in 1900, and found the normal increments and the law of the maximum [@bachelier1900]. Albert Einstein explained Brownian motion by molecular impacts in 1905 [@einstein1905]. Norbert Wiener built the measure on continuous paths in 1923 [@wiener1923]. Raymond Paley, Wiener and Antoni Zygmund proved in 1933 that the paths have no derivative [@paley1933b]. Paul Lévy gave the midpoint construction and the modulus of continuity in his book of 1948 [@levy1948]. Monroe Donsker proved the invariance principle in 1951 [@donsker1951]. Aryeh Dvoretzky, Paul Erdős and Shizuo Kakutani found the short proof of nowhere differentiability in 1961 [@dvoretzky1961].

## Where it goes

P4 constructs Brownian motion in general, proves the strong Markov property, the reflection principle for the motion itself, Blumenthal's law and Donsker's theorem, and gives a first look at Lévy processes. P6 builds Itô's integral on @thm:brown-quadratic-variation and studies diffusions. P7 uses the Brownian bridge for the Kolmogorov-Smirnov test, P8 studies suprema of Gaussian processes, and N16 studies the shift on the Wiener measure.

## Further reading

Peter Mörters and Yuval Peres (2010) is a full course on Brownian motion that starts from Lévy's construction, as this chapter does [@morters2010, Chapters 1 and 2]. Rick Durrett (2019) treats Brownian motion and its links with random walks in one chapter [@durrett2019]. Patrick Billingsley (1999) proves Donsker's theorem and studies the space $C[0, 1]$ [@billingsley1999]. William Feller (1968) gives the reflection principle and the arcsine laws for walks [@feller1968, Chapter III].

## Lean

Mathlib has Brownian motion in `Mathlib/Probability/BrownianMotion/Basic.lean`. `ProbabilityTheory.IsPreBrownianReal` is part 1 of @def:brown-brownian, and `IsBrownianReal` adds continuous paths. `IsPreBrownianReal.hasIndepIncrements` and `HasIndepIncrements.isPreBrownianReal_of_hasLaw` are the two directions of @prop:brown-increments. `IsPreBrownianReal.covariance_eval` gives the covariance $\min(s, t)$. For pre-Brownian motions, `neg`, `smul`, `shift` and `inv` are the four parts of @thm:brown-invariance, with the continuity at $0$ of time inversion left out. `ProbabilityTheory.IsGaussianProcess` is @def:brown-gaussian-process, and Gaussian laws are `ProbabilityTheory.gaussianReal` and `multivariateGaussian`. Lévy's construction, the quadratic variation, nowhere differentiability and the reflection principle for the walk (@thm:brown-levy-construction, @thm:brown-quadratic-variation, @thm:brown-nowhere-differentiable, @thm:brown-walk-reflection) are not yet in Mathlib.
