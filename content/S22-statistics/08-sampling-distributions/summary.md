---
title: Summary
---

1. A parameter is a number that describes a population, such as $p$, $\mu$ or $\sigma$. A statistic is a number computed from a sample, such as $\hat{p}$, $\bar{x}$ or $s$. We use statistics to estimate parameters.
2. The sample proportion is $\hat{p} = \frac{X}{n}$, where $X$ is the number of members of the sample with the property. For a random sample with replacement, $X$ is binomial with $n$ and $p$.
3. The sampling distribution of a statistic is its probability distribution over all possible random samples of size $n$. A simulation with many samples shows it as a histogram.
4. Random variables are independent when the chance of any list of their values is the product of the single chances. For independent $X$ and $Y$, $E(XY) = E(X)E(Y)$.
5. The variance of a sum of independent random variables is the sum of their variances. The SDs do not add.
6. A binomial variable has $E(X) = np$ and $\operatorname{Var}(X) = np(1 - p)$.
7. $E(\hat{p}) = p$ and $\operatorname{SE}(\hat{p}) = \sqrt{\frac{p(1 - p)}{n}}$. The standard error of a statistic is the SD of its sampling distribution.
8. $E(\bar{x}) = \mu$ and $\operatorname{SE}(\bar{x}) = \frac{\sigma}{\sqrt{n}}$. When $\sigma$ is not known, we use $\frac{s}{\sqrt{n}}$.
9. The square root law: four times the sample gives half the standard error. The size of the population does not appear in the formulas.
10. The central limit theorem: for large $n$, the sampling distribution of $\bar{x}$ is close to normal, whatever the shape of the population. For $\hat{p}$, the rule of thumb is $np \ge 10$ and $n(1 - p) \ge 10$.
11. When the sampling distribution is normal, the statistic is within $1.96\operatorname{SE}$ of its centre in 95% of all samples.

## Symbols

| Symbol | Meaning | Section |
|---|---|---|
| $\hat{p}$ | the sample proportion, the proportion of a sample with a property | @sec:sdi-parameter |
| $\operatorname{SE}(T)$ | the standard error of a statistic $T$, the SD of its sampling distribution | @sec:sdi-proportion |
