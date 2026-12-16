---
title: "Confidence intervals"
---

In Student's sleep study, ten patients slept on average $\bar x = 1.58$ hours more with the second drug than with the first (@ex:desc-sleep-data). The number 1.58 is a point estimate. Another ten patients would give another mean, so a report needs a range of plausible values. Student's method gives the interval $[0.70, 2.46]$ hours. It is built so that 95 percent of the intervals that the method makes, over all possible samples, contain the true mean. @fig:cint-hundred-intervals shows the method at work on 100 simulated studies.

::: figure fig:cint-hundred-intervals {fig=p2-cint-opening width=1}
One hundred 95 percent $t$ intervals, each from a simulated normal sample of size 10 with the mean $\mu = 1.58$ and the standard deviation $\sigma = 1.23$. The vertical line is $\mu$. Six intervals, in the accent colour, miss it; the expected number is 5.
:::

P1 met the first interval, $\bar X_n \pm 1.96 \frac{S_n}{\sqrt n}$, as a use of the central limit theorem (@def:confidence-interval). Its level is only approximate, and only for large $n$. This chapter builds intervals with an exact level for small normal samples, from the laws of Chapter 2. It treats two samples, a proportion, and any model with a likelihood. It also shows that a method can miss its stated level by a wide margin, and how to compute the true level.

The chapter starts with the meaning of the level as a property of a method (@sec:cint-meaning). A pivot turns a law into an interval (@sec:cint-pivots), first for one normal sample and then for two (@sec:cint-two-samples). Proportions need care, because the data are discrete (@sec:cint-proportion). For large samples, the maximum likelihood estimator of Chapter 4 gives intervals in every regular model, either from its standard error (@sec:cint-wald) or from the likelihood itself (@sec:cint-likelihood). The last two sections predict a new observation, choose a sample size, and give several intervals at once.

## Goals

After this chapter you can:

- say what the level of a confidence interval means, and what it does not mean;
- build an interval from a pivot, and derive the $t$ interval, the interval for a variance and the interval for an exponential rate;
- compare two means with the pooled, Welch and paired intervals, and two variances with the $F$ law;
- give the Wald, Wilson and Clopper-Pearson intervals for a proportion, and compute their exact coverage in Go;
- build Wald intervals and likelihood intervals from the maximum likelihood estimator, and use a transform that stabilizes the variance;
- give a prediction interval, find the sample size for a chosen width, and make several intervals hold at once.

## Prerequisites

From P1 you need the first confidence interval (@def:confidence-interval), the binomial, Poisson, normal and beta laws (@def:binomial, @def:poisson, @def:normal-law, @def:beta-law), the union bound (@thm:union-bound), the central limit theorem (@thm:clt) and convergence in law (@def:convergence-in-distribution). From Chapter 1 you need the sleep data (@ex:desc-sleep-pairs), the law of an order statistic (@prop:desc-order-statistic-cdf) and the DKW inequality (@thm:desc-dkw). From Chapter 2 you need the laws of a normal sample (@thm:sdist-normal-sample, @cor:sdist-t-normal-sample), the $t$ and $F$ laws (@def:sdist-t, @def:sdist-f), Slutsky's theorem (@thm:sdist-slutsky) and the delta method (@prop:sdist-delta-method). From Chapter 4 you need the Fisher information and the asymptotic normality of the maximum likelihood estimator (@def:mle-fisher-information, @thm:mle-asymptotic-normal). The points $z_\alpha$, $t_{k,\alpha}$, $\chi^2_{k,\alpha}$ and $F_{m,n,\alpha}$ are in the tables at the end of the volume (@sec:p2-tables).
