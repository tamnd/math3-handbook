---
title: "Hypothesis tests and p-values"
---

In Student's sleep study, the ten patients slept on average 1.58 hours more with the second drug than with the first (@ex:desc-sleep-data). Chapter 5 turned this mean into the interval $[0.70, 2.46]$ hours. A doctor may ask a narrower question: is there any effect at all, or could chance give a mean gain of 1.58 hours when the two drugs act the same? A hypothesis test answers that question with a rule fixed before the data are seen.

::: figure fig:hyt-opening {fig=p2-hyt-opening width=1}
The law of a test statistic $Z$ under the null hypothesis, $\mathcal N(0, 1)$, and under an alternative, $\mathcal N(2.5, 1)$. The test rejects the null when $Z > 1.645$. The dark area 0.05 is the chance of rejecting a true null; the light area 0.196 is the chance of missing the alternative.
:::

A test rejects the null hypothesis when the data fall in a region that is unlikely under it. It can go wrong in two ways, and @fig:hyt-opening shows both as areas. This chapter keeps one area small and makes the other as small as possible.

S22 met tests as a school method. This chapter proves the facts that the method uses. Why is the p-value uniform when the null holds? Why is the $t$ test the right test for a normal mean? Where does the number of degrees of freedom of a chi-squared test come from?

The chapter starts with the parts of a test and its two errors (@sec:hyt-logic) and with p-values (@sec:hyt-p-values). The Neyman-Pearson lemma finds the best test of one law against another (@sec:hyt-neyman-pearson), and the monotone likelihood ratio extends it to one-sided hypotheses (@sec:hyt-ump). The tests for normal data follow (@sec:hyt-t-tests). For other models the likelihood ratio gives a test, with a chi-squared limit law (@sec:hyt-likelihood-ratio); Pearson's tests for counts are a case of it (@sec:hyt-chi-squared). The last section links tests to the intervals of Chapter 5, and treats many tests at once (@sec:hyt-duality).

## Goals

After this chapter you can:

- state the null and the alternative of a problem, and give the size and the power function of a test;
- compute a p-value, and say what it measures and what it does not measure;
- prove the Neyman-Pearson lemma, and use a monotone likelihood ratio to find the UMP test of a one-sided hypothesis;
- carry out the one-sample, paired and two-sample $t$ tests, Welch's test and the $F$ test, and compute the power of the $t$ test in Go;
- build a likelihood ratio test, and use Wilks's theorem to get its approximate level;
- test the fit of a model and the independence of two factors with Pearson's statistic;
- turn a test into a confidence set and back, and control the chance of any false rejection among many tests with Holm's procedure.

## Prerequisites

You need the binomial, Poisson and normal laws (@def:binomial, @def:poisson, @def:normal-law) and the distribution function and the quantile transform (@def:distribution-function, @thm:quantile-transform). You also need the union bound (@thm:union-bound), the central limit theorem (@thm:clt), and the chi-squared statistic of a table of counts (@def:sim-chi-squared). These are all from P1. From Chapter 1 you need the sleep data (@ex:desc-sleep-pairs). From Chapter 2 you need the laws of a normal sample (@thm:sdist-normal-sample, @cor:sdist-t-normal-sample), the $t$ and $F$ laws (@def:sdist-t, @def:sdist-f) and Slutsky's theorem (@thm:sdist-slutsky). From Chapter 3 you need exponential families (@def:pest-exponential-family). From Chapter 4 you need the likelihood and the asymptotic law of the maximum likelihood estimator (@def:mle-likelihood, @thm:mle-asymptotic-normal). From Chapter 5 you need the pivots and the two-sample intervals (@thm:cint-pivot-interval, @thm:cint-two-sample-t, @prop:cint-welch) and the likelihood interval (@prop:cint-likelihood-asymptotic). The points $z_\alpha$, $t_{k,\alpha}$, $\chi^2_{k,\alpha}$ and $F_{m,n,\alpha}$ are in the tables at the end of the volume (@sec:p2-tables).
