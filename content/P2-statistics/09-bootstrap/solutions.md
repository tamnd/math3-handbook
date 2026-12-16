---
title: Solutions
---

## Check yourself

::: answer chk:boot-plug-in
1. Three of the ten values, 2.4, 1.8 and 4.6, exceed 1.5, so the plug-in estimate is $0.3$.
2. $\bar x = 3$, so $\hat\sigma^2 = \frac{4 + 1 + 9}{3} = \frac{14}{3}$ and $s^2 = \frac{14}{2} = 7$.
3. The plug-in estimate of $E X^2$ is $\frac1n \sum_i x_i^2$, whose mean is $E X^2$, so it is unbiased. The plug-in estimate of $(E X)^2$ is $\bar x^2$, and $E \bar X_n^2 = \mu^2 + \frac{\sigma^2}{n}$, so it is biased upward.
:::

::: answer chk:boot-idea
1. $\binom{7}{4} = 35$ distinct resamples. The resample equal to the data has the probability $\frac{4!}{4^4} = 0.09375$.
2. By @eq:boot-multinomial, $\frac{10!}{2!\,2!} \cdot 10^{-10} = 907200 \cdot 10^{-10} \approx 9.07 \cdot 10^{-5}$.
3. The standard deviation is at most $\frac{1}{2\sqrt B}$, so $B \ge 10000$.
:::

::: answer chk:boot-standard-error
1. The mean of the replicates is 4, and the squared deviations add to 10, so $\widehat{\operatorname{se}}_{\mathrm{boot}} = \sqrt{10/4} = 1.581$. The bias estimate is $4 - 3.5 = 0.5$.
2. The correlation depends on how the two coordinates vary together. Resampling the two columns separately breaks the pairs and gives replicates near 0, whatever the correlation of the data.
3. By @eq:boot-se-mc, $\frac{0.2}{\sqrt{2B}} \le 0.005$ gives $\sqrt{2B} \ge 40$, so $B \ge 800$.
:::

::: answer chk:boot-intervals
1. The replicates number $\lceil 0.05 \cdot 1000 \rceil = 50$ and $\lceil 0.95 \cdot 1000 \rceil = 950$.
2. Squaring is increasing on $[0, \infty)$, so by @prop:boot-percentile-invariance the interval is $[4, 25]$.
3. $[2 \cdot 10 - 15, \; 2 \cdot 10 - 8] = [5, 12]$.
:::

::: answer chk:boot-consistency
1. $1 - 0.95^{20} = 0.6415$.
2. Given the data, a resample is drawn from $F_n$, whose mean is $\bar X_n$ and not $\mu$. The third absolute moment of $F_n$ is taken about its own mean.
3. No. The first part needs only that the data are distinct. The uniform law enters only through the true law of $n(\theta - X_{(n)})$.
:::

::: answer chk:boot-parametric
1. Compute $\bar x$, draw $B$ samples of size $n$ from the Poisson law with the mean $\bar x$, and compute $(\bar x^*)^2$ for each.
2. The resample is i.i.d. $\mathcal{N}(\bar x, \hat\sigma^2)$, so $\bar X^* \sim \mathcal{N}(\bar x, \frac{\hat\sigma^2}{n})$.
3. An exponential variable with the mean $\mu$ is $\mu$ times one with the mean 1. Both $S$ and $\bar X$ are multiplied by $\mu$, so the ratio does not depend on $\mu$.
:::

::: answer chk:boot-jackknife
1. The leave-one-out means are 4, 3.5 and 1.5, with the mean 3. Then $v_J = \frac23 (1 + 0.25 + 2.25) = \frac73$, which equals $\frac{s^2}{3} = \frac73$, as @prop:boot-jackknife-mean says.
2. The leave-one-out plug-in variances are 4, 6.25 and 0.25, with the mean 3.5. So $\hat b_J = 2\big(3.5 - \frac{14}{3}\big) = -\frac73$, and $\hat\theta_J = \frac{14}{3} + \frac73 = 7 = s^2$.
3. Two: removing a value at most $X_{(m)}$ gives $X_{(m+1)}$, and removing a larger value gives $X_{(m)}$.
:::

::: answer chk:boot-tests
1. $\hat p$ takes the values $\frac{k}{100}$ for $k = 1, \dots, 100$. By @prop:boot-test-level the level is $\frac{\lfloor 0.05 \cdot 100 \rfloor}{100} = 0.05$.
2. Replace each $x_i$ by $x_i - \bar x + 2$, so that the resampling law has the mean 2, and resample the shifted values.
3. Without the shift, the replicates $T^*$ are centred near the observed $t$, so about half of them exceed it.
:::

## Exercises

::: solution exr:boot-small-laws
1. $X_{(3)}^* \le 2$ when all three draws are 1 or 2, with the probability $\frac{8}{27}$. So the largest value is 1, 2 and 6 with the probabilities $\frac{1}{27}$, $\frac{7}{27}$ and $\frac{19}{27}$. By symmetry the smallest value is 6, 2 and 1 with the probabilities $\frac{1}{27}$, $\frac{7}{27}$ and $\frac{19}{27}$.
2. The resamples $(3, 3)$, $(3, 7)$, $(7, 3)$ and $(7, 7)$ have the plug-in variances 0, 4, 4 and 0. So $\hat\sigma^{2*}$ is 0 or 4, each with the probability $\frac12$.
3. $E^* \hat\sigma^{2*} = 2$ and $\hat\sigma^2 = 4$, so the bootstrap bias estimate is $-2 = -\frac{\hat\sigma^2}{n}$, as @exr:boot-bias-correction shows in general.
:::

::: solution exr:boot-plug-in-data
1. The mean is 8. The deviations are $-5, -3, -3, -2, 0, 1, 4, 8$, with the squares adding to 128, so $\hat\sigma^2 = 16$ and $s^2 = \frac{128}{7} \approx 18.29$. The plug-in median is $x_{(4)} = 6$, while the usual median is 7.
2. Two of the eight values exceed 10, so the estimate is $0.25$.
3. The cubed deviations add to 390, so the third central moment is $\frac{390}{8} = 48.75$, and the skewness is $\frac{48.75}{4^3} \approx 0.76$. The positive value reflects the long right tail.
:::

::: solution exr:boot-percentile-given
1. With $B = 20$, the quantile of order $0.05$ is replicate $\lceil 1 \rceil = 1$ and that of order $0.95$ is replicate 19. The percentile interval is $[0.97, 2.22]$, and the basic interval is $[3.16 - 2.22, \; 3.16 - 0.97] = [0.94, 2.19]$.
2. $1.58 \pm 1.645 \cdot 0.455 = [0.83, 2.33]$.
3. Replicates 2 and 18 give $[0.98, 2.05]$. For a 95% interval the ends would be replicates 1 and 20, the smallest and largest values, each fixed by a single draw, so the Monte Carlo error is large.
:::

::: solution exr:boot-count-resamples
1. Each of the $n$ draws has $n$ choices, so there are $n^n$ ordered resamples. For $n = 5$ this is 3125, against $\binom{9}{5} = 126$ distinct resamples.
2. A resample with the counts $m_i$ has the probability $\frac{n!}{m_1! \cdots m_n!} \, n^{-n}$. The product $m_1! \cdots m_n!$ is at least 1, with equality only when every $m_i$ is 0 or 1. Since the counts add to $n$, this means all $m_i = 1$.
3. Stirling's formula $n! \approx \sqrt{2\pi n}\, (n/e)^n$ gives $\frac{n!}{n^n} \approx \sqrt{2\pi n}\, e^{-n}$. For $n = 10$ this gives 0.00036, as in @sec:boot-idea.
:::

::: solution exr:boot-median-three
1. The median of three draws is 1 when at least two draws are 1. This has the probability $3 \cdot \frac19 \cdot \frac23 + \frac{1}{27} = \frac{7}{27}$. By symmetry the median is 6 with the probability $\frac{7}{27}$, and otherwise it is 2.
2. $E^* \hat\theta^* = \frac{7 + 26 + 42}{27} = \frac{25}{9}$ and $E^* \hat\theta^{*2} = \frac{7 + 52 + 252}{27} = \frac{311}{27}$. So $\operatorname{Var}^* \hat\theta^* = \frac{311}{27} - \frac{625}{81} = \frac{308}{81}$, $\operatorname{se}_{\mathrm{boot}} = \frac{\sqrt{308}}{9} \approx 1.95$, and the bias estimate is $\frac{25}{9} - 2 = \frac79$.
3. The mean has $\operatorname{se}_{\mathrm{boot}} = \frac{\sqrt{14}}{3} \approx 1.25$. The median jumps between the three data values, so its bootstrap law is more spread out.
:::

::: solution exr:boot-jackknife-linear
1. Write $g_i = g(x_i)$ and $\bar g = \hat\theta$. Then $\hat\theta_{(i)} = \frac{n\bar g - g_i}{n - 1}$, and the proof of @prop:boot-jackknife-mean with $g_i$ in place of $x_i$ gives $\hat\theta_{(\cdot)} = \bar g$, so $\hat b_J = 0$.
2. The same proof gives $v_J = \frac1n \cdot \frac{1}{n-1}\sum_i (g_i - \bar g)^2 = \frac{S_g^2}{n}$.
3. With $g(x) = \mathbf{1}\{x > 10\}$, $\bar g = 0.25$ and $S_g^2 = \frac{2 \cdot 0.75^2 + 6 \cdot 0.25^2}{7} = \frac{1.5}{7}$. So $v_J = \frac{1.5}{56}$ and the jackknife standard error is $0.164$.
:::

::: solution exr:boot-jackknife-variance
1. Without $x_i$ the mean moves by $\bar x_{(i)} - \bar x = \frac{\bar x - x_i}{n - 1}$. The sum of squares about $\bar x$ of the other values is $n\hat\sigma_n^2 - (x_i - \bar x)^2$. Moving to their own mean subtracts $(n - 1)(\bar x_{(i)} - \bar x)^2 = \frac{(x_i - \bar x)^2}{n - 1}$, which gives the formula. Divide by $n - 1$ for $\hat\theta_{(i)}$.
2. The mean of $(x_i - \bar x)^2$ is $\hat\sigma_n^2$, so $\hat\theta_{(\cdot)} = \hat\sigma_n^2 \big( \frac{n}{n-1} - \frac{n}{(n-1)^2} \big) = \frac{n(n-2)}{(n-1)^2}\hat\sigma_n^2$. Then $\hat\theta_J = n\hat\sigma_n^2 - \frac{n(n-2)}{n-1}\hat\sigma_n^2 = \frac{n}{n-1}\hat\sigma_n^2 = S_n^2$.
3. For 1, 2, 6, $\hat\theta_{(\cdot)} = \frac{3}{4} \cdot \frac{14}{3} = 3.5$ and $\hat\theta_J = 7$, as in @chk:boot-jackknife.
:::

::: solution exr:boot-percentile-monotone
1. The map $u \mapsto e^u$ is increasing, so the interval is $[e^{0.96}, e^{2.42}] = [2.61, 11.25]$.
2. For $\theta$ the basic interval is $[0 - 3, \; 0 + 1] = [-3, 1]$. For $e^\theta$ the estimate is 1 and the quantiles are $e^{-1} = 0.37$ and $e^3 = 20.09$, so the basic interval is $[2 - 20.09, \; 2 - 0.37] = [-18.09, 1.63]$.
3. The image of $[-3, 1]$ is $[0.05, 2.72]$. The second interval is not this image, and it contains negative values, which $e^\theta$ cannot take.
:::

::: solution exr:boot-bias-correction
1. Under $P^*$ the resample is i.i.d. with the variance $\hat\sigma_n^2$. By @prop:boot-plug-in-variance applied to $F_n$, $E^* \hat\sigma^{2*} = \frac{n-1}{n}\hat\sigma_n^2$, so the bias estimate is $-\frac{\hat\sigma_n^2}{n}$.
2. $2\hat\sigma_n^2 - \frac{n-1}{n}\hat\sigma_n^2 = \big(1 + \frac1n\big)\hat\sigma_n^2$. Since $S_n^2 = \frac{n}{n-1}\hat\sigma_n^2$ and $\frac{n+1}{n} < \frac{n}{n-1}$, the two differ.
3. $E\big(1 + \frac1n\big)\hat\sigma_n^2 = \frac{n+1}{n} \cdot \frac{n-1}{n}\sigma^2 = \big(1 - \frac{1}{n^2}\big)\sigma^2$, so the bias is $-\frac{\sigma^2}{n^2}$. The bootstrap correction cuts the bias from order $\frac1n$ to order $\frac{1}{n^2}$, while the jackknife removes it.
:::

::: solution exr:boot-compute
For each sample call `Percentile(rng, x, bootstrap.Mean, 999, 0.05)` and `BootstrapT(rng, x, bootstrap.Mean, bootstrap.MeanSE, 999, 0.05)`. The basic interval is $[2\hat\theta - \mathrm{hi}, \; 2\hat\theta - \mathrm{lo}]$. Count the intervals that contain the true value. The Monte Carlo standard deviation of a coverage near 0.9 is $\sqrt{0.9 \cdot 0.1 / 1000} \approx 0.01$. One run of the same simulation with another generator gave the following values; yours should agree within about 0.03.

1. Percentile 0.86, basic 0.83 and bootstrap-t 0.95, close to the points at $n = 10$ in @fig:boot-coverage.
2. Percentile 0.92, basic 0.90 and bootstrap-t 0.97. The symmetric law helps the first two, and all three are still off for $n = 10$.
3. Percentile 0.94 and basic 0.76. The bootstrap law of the median is lumpy and skewed, and reflecting it about $\hat\theta$ puts the basic interval on the wrong side.
:::

::: hint exr:boot-max-general
1. The proof of @thm:boot-max-fails uses only that the largest value appears once in the data. 2. The second largest value of a resample is $X_{(n)}$ when $X_{(n)}$ is drawn at least twice. The complement is "never" or "exactly once", with the probabilities $(1 - \frac1n)^n$ and $(1 - \frac1n)^{n-1}$. The limit is $1 - 2e^{-1} \approx 0.264$. 3. Given the data, $\frac{X_{(n-1)}^*}{X_{(n)}}$ is the second largest of $n$ uniform variables on $(0, 1)$, and so is $\frac{X_{(n-1)}}{\theta}$.
:::

::: hint exr:boot-jackknife-square
For 1, $E \bar X_n^2 = \operatorname{Var} \bar X_n + \mu^2$, so $a = \sigma^2$ and $b = 0$. For 2, put $d_i = \bar x - x_i$, expand the square, and use $\sum_i d_i = 0$ and $\sum_i d_i^2 = (n - 1)S_n^2$. For 3, $\hat b_J = (n - 1) \cdot \frac{S_n^2}{n(n-1)}$, and $E S_n^2 = \sigma^2$.
:::

::: hint exr:boot-basic-coverage
For 1, solve the inequalities for $\mu$. For 2, $H_n(x) \to \Phi(\frac x\sigma)$ uniformly by the central limit theorem, so $\hat H_n(x) \to \Phi(\frac x\sigma)$ uniformly, almost surely. A continuous and strictly increasing limit makes the quantiles converge, and $\Phi^{-1}(p) = z_{1-p}$. For 3, $\sqrt n (\bar X_n - \mu)$ tends to $\mathcal{N}(0, \sigma^2)$, and the limits of the two ends are constants. The percentile interval works too, because the normal limit is symmetric.
:::

::: hint exr:boot-mc-se
For 1, write $m$ for the mean of the law and $V_B = \frac{1}{B-1}\sum_b (\hat\theta_b^* - m)^2 - \frac{B}{B-1}(\bar\theta^* - m)^2$. The first term obeys the central limit theorem with the variance $\operatorname{Var}(\hat\theta^* - m)^2 = \mu_4 - \sigma^4$, and the second is of order $\frac1B$. For 2, $h'(\sigma^2) = \frac{1}{2\sigma}$, and $\mu_4 = 3\sigma^4$ for a normal law. For 3, $\frac{0.229\sqrt{19.9}}{2\sqrt{200}} \approx 0.036$, so two standard deviations give the half-width 0.072 of the band in @fig:boot-b. Compare $\frac{0.229}{\sqrt{400}} \approx 0.011$ for a normal law.
:::

::: hint exr:boot-efron-median
For 1, $X_{(m)}^* > x_{(l)}$ exactly when at most $m - 1$ draws are at most $x_{(l)}$, and each draw is at most $x_{(l)}$ with the probability $\frac ln$. For 2, subtract the values for $l - 1$ and $l$. For 3, $P(\operatorname{Bin}(13, \frac{6}{13}) \le 6) - P(\operatorname{Bin}(13, \frac{7}{13}) \le 6) \approx 0.611 - 0.389 = 0.223$. For 4, the leave-one-out medians take at most three values, all near the middle, so they carry little information about the spread; compare @prop:boot-jackknife-median.
:::

::: hint exr:boot-bickel-freedman
For 1, given the data, $E^* S_n^{*2} = \hat\sigma_n^2$, and $\operatorname{Var}^* S_n^{*2}$ is at most a constant times $\frac{\hat\mu_{4,n}}{n}$, where $\hat\mu_{4,n} = \frac1n\sum_i (X_i - \bar X_n)^4 \to \mu_4$ almost surely by the strong law. For 2, $\hat\sigma_n \to \sigma > 0$ almost surely, so $\frac{S_n^*}{\sigma} \to 1$ in $P^*$-probability, and the limit $\Phi$ is continuous, which makes the convergence uniform. For 3, follow @exr:boot-basic-coverage with the quantiles of the studentized replicates.
:::

::: hint exr:boot-quenouille
For 1, $E\, \hat\theta_{(\cdot\cdot)} = \theta + \frac{a}{n-2} + \frac{b}{(n-2)^2} + \frac{c}{(n-2)^3}$. The weights must satisfy $\sum w_j = 1$, $\sum \frac{w_j}{n-j} = 0$ and $\sum \frac{w_j}{(n-j)^2} = 0$. For 2, check the three equations, and find the remaining bias $\frac{c}{n(n-1)(n-2)}$. For 3, the combination is again $S_n^2$, so nothing changes. In general the weights grow like $n^2$, which can raise the variance by a large factor.
:::
