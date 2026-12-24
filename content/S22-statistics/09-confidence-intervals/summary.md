---
title: Summary
---

1. A point estimate is a single number that estimates a parameter. The margin of error at 95% is $1.96\operatorname{SE}$, and an estimate is reported as "estimate $\pm$ margin".
2. A statistic is an unbiased estimate when its expected value is the parameter. $\hat{p}$, $\bar{x}$ and $s^2$ with the divisor $n - 1$ are unbiased; $s$ is not.
3. The margin of error covers only the chance error of a random sample. It does not cover bias.
4. $x$ is within $m$ of $p$ exactly when $p$ is within $m$ of $x$. So if $\hat{p}$ is within $1.96\operatorname{SE}$ of $p$ in 95% of all samples, the interval $\hat{p} \pm 1.96\operatorname{SE}$ contains $p$ in 95% of all samples.
5. A confidence interval comes from a method that gives an interval containing the parameter in a known proportion $C$ of all samples. $C$ is the confidence level.
6. The 95% interval for a proportion is $\hat{p} \pm 1.96\sqrt{\frac{\hat{p}(1 - \hat{p})}{n}}$. It needs at least 10 successes and 10 failures.
7. "95% confident" is a statement about the method. One computed interval contains $p$ or it does not. The interval says nothing sure about the next sample.
8. The critical value $z^{*}$ has the area $C$ between $-z^{*}$ and $z^{*}$: 1.645 for 90%, 1.960 for 95% and 2.576 for 99%. A higher level gives a longer interval.
9. $p(1 - p) \le \frac14$, so $n \ge \left(\frac{z^{*}}{2m}\right)^2$ gives a margin of at most $m$ for every $p$. For 95% and 3 points, $n = 1068$.
10. The interval for a mean is $\bar{x} \pm z^{*}\frac{s}{\sqrt{n}}$ for large samples. For small samples from a normal population, use $t^{*}$ with $n - 1$ degrees of freedom.
11. For independent samples the variances add, so $\operatorname{SE}(\hat{p}_1 - \hat{p}_2) = \sqrt{\frac{p_1(1 - p_1)}{n_1} + \frac{p_2(1 - p_2)}{n_2}}$. Compare two proportions with the interval for the difference, not by the overlap of two intervals.

## Symbols

| Symbol | Meaning | Section |
|---|---|---|
| $z^{*}$ | the critical value for the level $C$, with the area $C$ between its negative and itself under the standard normal curve | @sec:cfi-meaning |
| $t^{*}$ | the critical value of the $t$ distribution for the level $C$ | @sec:cfi-mean |
