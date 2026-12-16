---
title: "Rank and permutation tests"
---

Sara has 8 bean plants. She picks 4 of them at random to get a new fertilizer. After three weeks the heights in centimetres are 31, 32, 30, 28 for the treated plants and 24, 22, 25, 29 for the others. The treated plants are 5.25 cm taller on average. Is the fertilizer the reason, or did the treated group happen to get the larger plants?

A $t$ test would answer with a model: two normal samples with equal variances. Eight values cannot confirm such a model. Sara's own random choice gives a different answer. If the fertilizer does nothing, each plant would have grown to the same height in either group, and her draw made each of the $\binom{8}{4} = 70$ splits of the 8 heights equally likely. @fig:perm-opening computes the difference of the means for every split. Only 2 of the 70 splits give a difference of 5.25 or more, so the chance of a split as extreme as hers is $\frac{2}{70} = 0.029$. No normal law entered the computation.

::: figure fig:perm-opening {fig=p2-perm-opening width=0.82}
(a) Sara's 8 heights, treated plants filled and the others hollow. (b) The differences of the means for all 70 splits of the 8 heights into two groups of 4, as a histogram. The two splits at 5.25 or more, the observed one and one other, are dark.
:::

This chapter builds tests of this kind. Their level holds for every continuous law, and they need one assumption: a symmetry of the data under the hypothesis. The chapter starts with exchangeable variables and the uniform law of their ranks. It then gives the classical rank tests, the sign test, the signed-rank test and the rank-sum test, with their exact null laws and estimators. The permutation test keeps the data values, and we prove that its exact and Monte Carlo versions have their level. Then come tests for several groups and for independence, the Kolmogorov-Smirnov test of a whole law, and a measure of what these tests cost when the data are normal.

## Goals

After this chapter you can:

- explain exchangeability and prove that the ranks of an i.i.d. continuous sample are uniform;
- carry out the sign test, the signed-rank test and the rank-sum test, with exact null laws and normal approximations, and compute the matching intervals and the Hodges-Lehmann estimate;
- carry out exact and Monte Carlo permutation tests and prove that they have their level;
- use the Kruskal-Wallis test, the rank correlations of Spearman and Kendall, and the Kolmogorov-Smirnov test;
- compare tests by their asymptotic relative efficiency and by simulated power;
- compute exact null laws by dynamic programming in Go.

## Prerequisites

From P1 you need the binomial and hypergeometric laws (@def:binomial, @def:hypergeometric, @prop:normal-approximation-binomial), generating functions (@def:pgf, @thm:pgf-sum-independent), the quantile function (@def:quantile-function), Monte Carlo estimates (@def:monte-carlo-estimator, @thm:monte-carlo-error) and the Kolmogorov-Smirnov distance (@prop:sim-ks-free). From Chapter 1 you need the order statistics, the empirical distribution function and the Glivenko-Cantelli theorem (@def:desc-order-statistics, @def:desc-ecdf, @thm:desc-glivenko-cantelli). From Chapter 2 you need Slutsky's theorem (@thm:sdist-slutsky), from Chapter 5 coverage and Welch's interval (@def:cint-coverage, @prop:cint-welch), and from Chapter 9 the parametric bootstrap and the level of a Monte Carlo test (@def:boot-parametric, @prop:boot-test-level). From Chapter 6 you need the language of tests: hypotheses, test statistics, p-values, level and power (@def:hyt-hypotheses, @def:hyt-test, @def:hyt-p-value, @def:hyt-size, @def:hyt-power-function), randomized tests (@def:hyt-randomized) and the $t$ tests (@prop:hyt-t-test, @prop:hyt-two-sample).
