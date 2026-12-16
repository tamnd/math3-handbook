---
title: Summary
---

- A statistical functional maps a law $F$ to a number (@def:boot-functional). The plug-in principle estimates $T(F)$ by $T(F_n)$, the same functional of the empirical distribution function (@def:boot-plug-in). The plug-in variance has the bias $-\frac{\sigma^2}{n}$ (@prop:boot-plug-in-variance).
- The bootstrap replaces $F$ with $F_n$ in the sampling law of a statistic. A bootstrap sample is $n$ draws with replacement from the data, and the bootstrap distribution is the law of $\hat\theta^*$ given the data (@def:boot-bootstrap-law). A sample of $n$ distinct values has $\binom{2n-1}{n}$ distinct resamples (@thm:boot-distinct-resamples).
- $B$ resamples approximate the bootstrap law. The answer carries a statistical error, from $F_n \ne F$, and a Monte Carlo error, which falls like $\frac{1}{\sqrt B}$ (@prop:boot-mc-error).
- The bootstrap standard error is the standard deviation of the replicates (@def:boot-standard-error). It works where formulas fail, as for the median and the correlation (@ex:boot-sleep-median, @ex:boot-correlation). About 200 resamples are enough for a standard error, and 1000 to 2000 for an interval.
- The percentile interval reads the quantiles of the replicates (@def:boot-percentile, @alg:boot-percentile). The basic interval reflects them about $\hat\theta$, and the bootstrap-t interval bootstraps a studentized error (@def:boot-bootstrap-t, @alg:boot-t). Percentile intervals respect monotone maps (@prop:boot-percentile-invariance). Bootstrap-t intervals cover best for skewed laws, and all of them can fail for small samples (@pit:boot-small-n).
- The bootstrap of the mean is consistent: its law approaches the true sampling law, uniformly (@thm:boot-mean-consistent). For the maximum of a uniform sample it fails for every $n$, since the resample keeps the largest value with a probability near 0.632 (@thm:boot-max-fails).
- The parametric bootstrap draws from a fitted model (@def:boot-parametric). It repairs the maximum and tests the model, and it inherits every assumption of the model (@pit:boot-parametric-model).
- The jackknife uses the $n$ leave-one-out estimates (@def:boot-jackknife, @alg:boot-jackknife). It removes a bias of order $\frac1n$ (@thm:boot-jackknife-bias), gives $\frac{s^2}{n}$ for the mean (@prop:boot-jackknife-mean), and fails for the median (@prop:boot-jackknife-median).
- A bootstrap test resamples from a law that satisfies the hypothesis (@pit:boot-null-resampling). With exchangeable replicates the Monte Carlo p-value $\frac{1 + \#\{b : T_b^* \ge t\}}{B + 1}$ gives a test of the exact level (@prop:boot-test-level).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $P^{*}$ | the probability under resampling from the data, given the data; $E^{*}$ and $\operatorname{Var}^{*}$ are its mean and variance | @sec:boot-idea |
| $\hat{\theta}^{*}$ | the statistic computed from a bootstrap sample; $\hat\theta_b^*$ is the replicate from resample $b$ | @sec:boot-idea |
| $\operatorname{se}_{\mathrm{boot}}$ | the ideal bootstrap standard error, the standard deviation of the bootstrap distribution | @sec:boot-standard-error |
| $\hat{\theta}_{(i)}$ | the estimate computed without the value $x_i$; $\hat\theta_{(\cdot)}$ is the mean of the $n$ leave-one-out estimates | @sec:boot-jackknife |
