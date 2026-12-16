---
title: Notes
---

## History

Tests of significance are older than their theory. In 1710 John Arbuthnot compared the christenings of boys and girls in London over the 82 years from 1629 to 1710. Boys outnumbered girls in every year, and he argued that chance could not explain it [@arbuthnot1710].

Karl Pearson published the chi-squared test of fit in 1900, and with it the chance of a deviation at least as large, which he called the "value of P" [@pearson1900; @miller2026p]. R. A. Fisher brought the degrees of freedom into statistics in 1922, in a paper on the chi-squared test of contingency tables [@fisher1922b; @miller2026d]. His book of 1925 made the p-value a working tool. It notes that the value for which P = .05, or 1 in 20, is 1.96 or nearly 2, and that it is convenient to take this point as a limit [@fisher1925]. His book of 1935 opens its second chapter with the lady tasting tea of @ex:hyt-tea, and uses the term null hypothesis, a hypothesis that is never proved or established, but is possibly disproved [@fisher1935; @miller2026h].

Jerzy Neyman and Egon Pearson asked a different question: among the tests with a given chance of a false rejection, which one is best? The terms alternative hypothesis and test of hypothesis come from their paper in Biometrika of 1928 [@miller2026h]. Their paper of 1933 in the Philosophical Transactions named the errors of the first and the second kind, and found the best test of a simple hypothesis against a simple alternative [@neyman1933]. They named the power of a test in the same year, and the power function in 1936 [@miller2026p]. The result of @thm:hyt-neyman-pearson was called a lemma by Neyman from 1938 [@miller2026n]. Fisher read a test as a measure of evidence, and Neyman and Pearson read it as a rule of behaviour with known error rates. The dispute between them lasted for decades. Erich Lehmann argued in 1993 that the two views can be joined into one theory [@lehmann1993].

Samuel Karlin and Herman Rubin studied families with a monotone likelihood ratio in 1956 [@karlin1956]. S. S. Wilks found the limit law of the likelihood ratio for composite hypotheses in 1938 [@wilks1938]. Sture Holm published his sequentially rejective procedure in 1979, as a sharper form of the Bonferroni correction that keeps its guarantee [@holm1979]. In 2016 the American Statistical Association issued a statement on p-values, with six principles on their use and misuse [@wasserstein2016].

## Where it goes

Chapter 7 computes the probability of a hypothesis given the data, which a p-value is not (@pit:hyt-p-not-probability). Chapter 8 gives rank and permutation tests, and Chapter 9 the bootstrap. Chapters 10 to 12 test the coefficients of linear models with $t$ and $F$ statistics, which are likelihood ratio tests like those of @sec:hyt-likelihood-ratio. P7 proves Wilks's theorem for several parameters, shows that the two-sided t test is best among unbiased tests, and controls the false discovery rate, a weaker aim than the family-wise error rate of @sec:hyt-duality.

## Further reading

The statement of the American Statistical Association is short, and every user of p-values should read it [@wasserstein2016].

## Lean

Mathlib has no statistical tests at the pinned version. The distribution function of a law on $\mathbb R$ is `ProbabilityTheory.cdf`, which @thm:hyt-p-uniform would use beside the quantile transform of P1. The binomial law is `PMF.binomial`, the normal law `ProbabilityTheory.gaussianReal`, and the union bound of @prop:hyt-holm is `MeasureTheory.measure_biUnion_finset_le`. A module `Math3/P2/Ch06HypothesisTests.lean` would define a test as a measurable function to $[0, 1]$ and prove @thm:hyt-neyman-pearson, @thm:hyt-karlin-rubin, @thm:hyt-duality and @prop:hyt-holm, and part 1 of @thm:hyt-wilks once the chi-squared law is defined.
