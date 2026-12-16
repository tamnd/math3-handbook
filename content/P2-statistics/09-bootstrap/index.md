---
title: "The bootstrap"
---

Student's sleep data are ten differences of hours of sleep: 1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6 and 1.4 (@ex:desc-sleep-data). Their mean is 1.58 and their median is 1.3. For the mean, Chapter 2 gives the standard error $s/\sqrt{n} = 0.389$. For the median there is no such formula. The large sample formula of @prop:sdist-quantile-asymptotic needs the density of the law at its median, and ten numbers do not tell us that density.

The bootstrap answers with a computation. Draw ten values from the data with replacement, so that some values appear twice and others not at all, and compute the statistic. Do it again and again. The spread of the results estimates the spread of the statistic. @fig:boot-opening shows three such resamples and the means of 2000 of them. Their standard deviation is 0.371, close to the formula. The same computation, with the median in place of the mean, gives a standard error of about 0.23 for the median.

::: figure fig:boot-opening {fig=p2-boot-opening width=1}
(a) The sleep data (top row) and three bootstrap samples, each ten draws with replacement from the data. A value drawn twice or more is a stack of dots. (b) The histogram of the means of 2000 bootstrap samples, with the data mean 1.58. The histogram has a longer right tail, which comes from the value 4.6.
:::

The idea is to treat the data as the population. The data define the empirical law $F_n$, which puts the mass $\frac1n$ on each value. We cannot draw new samples from the unknown law $F$, but we can draw as many samples as we like from $F_n$. If $F_n$ is close to $F$, the behaviour of a statistic under $F_n$ should be close to its behaviour under $F$. The Glivenko-Cantelli theorem of Chapter 1 says that $F_n$ is close to $F$ for large $n$.

The chapter starts with the plug-in principle: many parameters are functions $T(F)$ of the law, and $T(F_n)$ estimates them. The bootstrap applies the same principle to the sampling distribution of a statistic. We compute standard errors, biases and four kinds of intervals from resamples, and prove that the bootstrap gives the right answer for the mean and a wrong one for the maximum. Then come the parametric bootstrap, the older jackknife, and tests by resampling.

## Goals

After this chapter you can:

- write a parameter as a functional $T(F)$ and find its plug-in estimate;
- describe the bootstrap distribution of a statistic, compute it exactly for small samples and by Monte Carlo for large ones, and separate the statistical error from the Monte Carlo error;
- compute the bootstrap standard error and the bootstrap estimate of bias, and choose the number of resamples;
- compute the normal, percentile, basic and bootstrap-t intervals, and know which keep their level under a change of parameter;
- prove that the bootstrap of the mean is consistent, and that the bootstrap of the maximum is not;
- use the parametric bootstrap and the jackknife, and know where the jackknife fails;
- test a hypothesis by resampling from a law that satisfies it;
- write these methods in Go with a seeded generator.

## Prerequisites

From P1 you need the law of total variance (@thm:total-variance), the strong law of large numbers (@thm:strong-law) and the central limit theorem with the Berry-Esseen bound (@thm:clt, @prop:berry-esseen, @prop:clt-polya). You also need the limit $(1 + c_n/n)^n \to e^c$ (@lem:clt-exp-limit), confidence intervals (@def:confidence-interval) and the Monte Carlo method (@def:monte-carlo-estimator, @thm:monte-carlo-error). From Chapter 1 you need the empirical distribution function, the order statistics, the sample quantiles and the Glivenko-Cantelli theorem (@def:desc-ecdf, @def:desc-order-statistics, @def:desc-sample-quantile, @thm:desc-glivenko-cantelli). From Chapter 2 you need sampling distributions, the delta method and Slutsky's theorem (@def:sdist-sampling-distribution, @prop:sdist-delta-method, @thm:sdist-slutsky). From Chapters 3 and 4 you need the bias, the mean squared error and the maximum likelihood estimator (@def:pest-bias, @def:pest-mse, @def:mle-mle).
