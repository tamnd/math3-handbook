---
title: Exercises
---

::: exercise exr:boot-small-laws {level=1}
1. For the data 1, 2, 6 of @ex:boot-three-points, find the bootstrap law of the largest value $X_{(3)}^*$ of a resample, and of the smallest value $X_{(1)}^*$.
2. For the data 3, 7, list the four ordered resamples and find the bootstrap law of the plug-in variance $\hat\sigma^{2*}$ of a resample.
3. Compare $E^* \hat\sigma^{2*}$ with $\hat\sigma^2$ for the data 3, 7. What is the bootstrap estimate of the bias of $\hat\sigma^2$?
:::

::: exercise exr:boot-plug-in-data {level=1}
Mai records the minutes she waits for a bus on eight mornings: 3, 5, 5, 6, 8, 9, 12, 16.

1. Find the plug-in estimates of the mean, the variance and the median, and the sample variance $s^2$.
2. Find the plug-in estimate of $P(X > 10)$.
3. Find the plug-in estimate of the third central moment $E(X - \mu)^3$, and of the skewness, the third central moment divided by $\sigma^3$.
:::

::: exercise exr:boot-percentile-given {level=1}
Twenty bootstrap means of the sleep data were drawn and sorted. The first ten are 0.97, 0.98, 1.09, 1.17, 1.20, 1.34, 1.37, 1.44, 1.50 and 1.73. The last ten are 1.75, 1.77, 1.89, 1.90, 1.90, 1.98, 2.03, 2.05, 2.22, 2.69. The data mean is 1.58.

1. Find the 90% percentile interval and the 90% basic interval, with the quantile convention of @alg:boot-percentile.
2. The standard deviation of the twenty values is 0.455. Find the 90% normal interval, with $z_{0.05} = 1.645$.
3. Find the 80% percentile interval. Why is $B = 20$ too small for a 95% interval?
:::

::: exercise exr:boot-count-resamples {level=2}
1. How many ordered resamples of $n$ points are there? Compare with the number $\binom{2n-1}{n}$ of distinct resamples of @thm:boot-distinct-resamples for $n = 5$.
2. Use @eq:boot-multinomial to show that among the distinct resamples of $n$ distinct values, the data themselves, with all counts 1, have the largest probability.
3. Use Stirling's formula to show that this largest probability $\frac{n!}{n^n}$ is close to $\sqrt{2\pi n}\, e^{-n}$ for large $n$.
:::

::: exercise exr:boot-median-three {level=2}
Take the data 1, 2, 6 again, and the median $\hat\theta = x_{(2)} = 2$.

1. Show that the median of a resample is 1 with the probability $\frac{7}{27}$, 6 with the probability $\frac{7}{27}$ and 2 with the probability $\frac{13}{27}$.
2. Find the ideal bootstrap standard error and the bootstrap estimate of the bias of the median.
3. Compare the standard error with that of the mean, $\sqrt{14}/3$, from @ex:boot-three-points.
:::

::: exercise exr:boot-jackknife-linear {level=2}
Let $g$ be a function and $\hat\theta = \frac1n \sum_{i=1}^n g(x_i)$.

1. Show that the jackknife bias estimate of $\hat\theta$ is 0.
2. Show that $v_J = \frac{S_g^2}{n}$, where $S_g^2$ is the sample variance of the values $g(x_1), \dots, g(x_n)$.
3. Use part 2 to find the jackknife standard error of the plug-in estimate of $P(X > 10)$ for the data of @exr:boot-plug-in-data.
:::

::: exercise exr:boot-jackknife-variance {level=2}
Let $\hat\theta = \hat\sigma_n^2$, the plug-in variance of @prop:boot-plug-in-variance.

1. Show that $\sum_{j \ne i} (x_j - \bar x_{(i)})^2 = n\hat\sigma_n^2 - \frac{n}{n-1}(x_i - \bar x)^2$, where $\bar x_{(i)}$ is the mean without $x_i$. Deduce that $\hat\theta_{(i)} = \frac{n}{n-1}\hat\sigma_n^2 - \frac{n}{(n-1)^2}(x_i - \bar x)^2$.
2. Deduce that $\hat\theta_{(\cdot)} = \frac{n(n-2)}{(n-1)^2} \hat\sigma_n^2$ and that the bias-corrected estimate $\hat\theta_J$ is exactly $S_n^2$.
3. Check the result on the data 1, 2, 6 of @chk:boot-jackknife.
:::

::: exercise exr:boot-percentile-monotone {level=2}
1. The 95% percentile interval for the mean of the sleep data is $[0.96, 2.42]$, from @ex:boot-sleep-intervals. Use @prop:boot-percentile-invariance to write the percentile interval for $e^{\mu}$ from the same resamples.
2. Suppose $\hat\theta = 0$, $q_{0.025}^* = -1$ and $q_{0.975}^* = 3$. Find the basic interval for $\theta$, and the basic interval for $e^\theta$ from the replicates $e^{\hat\theta_b^*}$.
3. Compare the second interval with the image of the first under $u \mapsto e^u$. Which interval contains values that $e^\theta$ cannot take?
:::

::: exercise exr:boot-bias-correction {level=2}
1. Show that the ideal bootstrap estimate of the bias of $\hat\sigma_n^2$ is $-\frac{\hat\sigma_n^2}{n}$. Use the fact that, under $P^*$, the resample is i.i.d. with the variance $\hat\sigma_n^2$.
2. Show that the bias-corrected estimate $2\hat\theta - E^*\hat\theta^*$ is $\hat\sigma_n^2 \big(1 + \frac1n\big)$, and that it is not $S_n^2$.
3. Find the bias of the corrected estimate as an estimator of $\sigma^2$, and compare with @exr:boot-jackknife-variance.
:::

::: exercise exr:boot-compute {level=2 compute=true}
Use the package `examples/P2/bootstrap` to estimate the coverage of 95% intervals by simulation. For each of $R = 1000$ samples, call `Percentile` and `BootstrapT` with $B = 999$, and form the basic interval from the percentile interval and the estimate. Draw the samples with `rng.ExpFloat64` or `rng.Float64` from `math/rand/v2`.

1. For the mean of exponential samples with the mean 1 and $n = 10$, estimate the coverage of the percentile, basic and bootstrap-t intervals. Compare with @fig:boot-coverage.
2. Repeat for the mean of uniform samples on $(0, 1)$, with $n = 10$ and the true mean $\frac12$. Does a symmetric law help?
3. For the median of exponential samples with $n = 11$, the true median is $\log 2$. Estimate the coverage of the percentile and basic intervals, with the statistic `Median`.
:::

::: exercise exr:boot-max-general {level=3}
Let $X_1, \dots, X_n$ be i.i.d. from a law with a continuous distribution function, so that the data are distinct with probability 1.

1. Show that $P^*(X_{(n)}^* = X_{(n)}) \to 1 - e^{-1}$, as in @thm:boot-max-fails, for every such law.
2. Show that the second largest value of a resample equals $X_{(n)}$ with the probability $1 - (1 - \frac1n)^n - (1 - \frac1n)^{n-1}$, and find its limit.
3. For a uniform sample on $(0, \theta)$, show that the parametric bootstrap of @sec:boot-parametric reproduces the law of $\frac{X_{(n-1)}}{\theta}$ exactly.
:::

::: exercise exr:boot-jackknife-square {level=3}
Let $\hat\theta = \bar x^2$, an estimate of $\mu^2$.

1. Show that $E\, \bar X_n^2 = \mu^2 + \frac{\sigma^2}{n}$, and conclude from @thm:boot-jackknife-bias that $\hat\theta_J$ is unbiased.
2. Write $\hat\theta_{(i)} = \big(\bar x + \frac{\bar x - x_i}{n-1}\big)^2$ and show that $\hat\theta_{(\cdot)} = \bar x^2 + \frac{S_n^2}{n(n-1)}$.
3. Deduce that $\hat\theta_J = \bar x^2 - \frac{S_n^2}{n}$, and check its mean directly.
:::

::: exercise exr:boot-basic-coverage {level=3}
Assume the conditions of @thm:boot-mean-consistent, and let $q_p^*$ be the exact quantiles of the bootstrap law of $\bar X_n^*$, with $B = \infty$.

1. Show that the basic interval contains $\mu$ exactly when $q_{\alpha/2}^* - \bar X_n \le \bar X_n - \mu \le q_{1-\alpha/2}^* - \bar X_n$.
2. Use the theorem and the central limit theorem to show that $\sqrt n (q_p^* - \bar X_n) \to \sigma z_{1-p}$ almost surely, for $0 < p < 1$.
3. Conclude that the coverage of the basic interval tends to $1 - \alpha$. Does the same proof work for the percentile interval?
:::

::: exercise exr:boot-mc-se {level=3}
Given the data, the replicates $\hat\theta_1^*, \dots, \hat\theta_B^*$ are i.i.d. with the variance $\sigma^2$ and the fourth central moment $\mu_4$.

1. Show that the sample variance $V_B$ of the replicates satisfies $\sqrt B (V_B - \sigma^2) \to \mathcal{N}(0, \mu_4 - \sigma^4)$ in law as $B \to \infty$. Use the expansion of the sample variance about the mean of the law.
2. Apply the [[delta-method|delta method]] with $h(v) = \sqrt v$ to derive @eq:boot-se-mc, and show that it gives $\frac{\sigma}{\sqrt{2B}}$ for a normal law.
3. The bootstrap law of the sleep median has $\sigma = 0.229$ and the kurtosis $\frac{\mu_4}{\sigma^4} = 20.9$. Compute the Monte Carlo standard deviation for $B = 200$, and compare with the normal value.
:::

::: exercise exr:boot-efron-median {level=4 source=efron1979}
Efron's first example of the bootstrap was the median [@efron1979, Section 3]. Let $n = 2m - 1$ be odd, the data $x_{(1)} < \dots < x_{(n)}$ distinct, and $X_{(m)}^*$ the median of a resample.

1. Show that $P^*(X_{(m)}^* > x_{(l)}) = P\big( \operatorname{Bin}(n, \frac ln) \le m - 1 \big)$ for $l = 1, \dots, n$.
2. Deduce a formula for $P^*(X_{(m)}^* = x_{(l)})$ and for the ideal bootstrap standard error of the median, with no resampling.
3. For Efron's case $n = 13$, compute $P^*(X_{(7)}^* = x_{(7)})$.
4. Explain why the jackknife fails here: how many distinct values do the leave-one-out medians take?
:::

::: exercise exr:boot-bickel-freedman {level=4 source=bickel1981}
Bickel and Freedman proved that the bootstrap is asymptotically valid for many statistics, including the studentized mean, and gave counterexamples [@bickel1981]. Assume $E X_1^4 < \infty$ and $\sigma^2 > 0$, to keep the proof short.

1. Let $S_n^{*2}$ be the sample variance of a resample. Show that, for almost every data sequence, $S_n^{*2} - \hat\sigma_n^2 \to 0$ in $P^*$-probability. Use Chebyshev's inequality given the data.
2. Combine part 1 with @thm:boot-mean-consistent and Slutsky's lemma, applied under $P^*$, to show that the bootstrap law of $\frac{\sqrt n (\bar X_n^* - \bar X_n)}{S_n^*}$ tends to $\mathcal{N}(0, 1)$, uniformly in $x$.
3. Deduce that the bootstrap-t interval for the mean has the asymptotic coverage $1 - \alpha$.
:::

::: exercise exr:boot-quenouille {level=4 source=quenouille1956}
Quenouille's bias correction combines estimates from the sample and from smaller samples [@quenouille1956]. @thm:boot-jackknife-bias removes the term $\frac ak$. Suppose now $E\, \hat\theta = \theta + \frac ak + \frac{b}{k^2} + \frac{c}{k^3}$ for every sample size $k$.

1. Let $\hat\theta_{(\cdot\cdot)}$ be the mean of the statistic over the $\binom n2$ samples without two of the values. Find weights $w_0, w_1, w_2$ with $w_0 \hat\theta + w_1 \hat\theta_{(\cdot)} + w_2 \hat\theta_{(\cdot\cdot)}$ free of the terms in $a$ and $b$.
2. Show that the weights are $\frac{n^2}{2}$, $-(n-1)^2$ and $\frac{(n-2)^2}{2}$, and find the remaining bias.
3. Apply the second-order correction to $\hat\sigma_n^2$, which has $b = c = 0$. Does it change the answer of @exr:boot-jackknife-variance? Discuss the price in variance.
:::

## Talk about it

- The bootstrap uses the computer in place of a formula. Some people distrust an answer that depends on a random seed. Discuss what a reader needs to know to trust a bootstrap standard error, and what a report should state.
- Resampling the data treats the sample as if it were the population. Discuss a case where a sample of 1000 is a poor picture of its population, and what the bootstrap then tells us.
- The jackknife and the bootstrap agree for smooth statistics and disagree for the median. Discuss in a group how you would choose between two methods that give different answers, before you see the answers.
