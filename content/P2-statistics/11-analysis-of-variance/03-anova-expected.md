---
title: Expected mean squares and power
---

Under $H_0$ the two mean squares estimate the same $\sigma^2$, and $F$ is near 1. When the means differ, $\operatorname{MSB}$ grows. This section computes by how much, and turns the answer into the power of the test.

## The means of the mean squares

::: theorem thm:anova-expected-mean-squares (Expected mean squares)
Assume $Y_{ij} = \mu + \alpha_i + \varepsilon_{ij}$ with $\sum_i n_i\alpha_i = 0$ and uncorrelated errors of mean 0 and variance $\sigma^2$. Then
$$ \mathbb{E}[\operatorname{MSW}] = \sigma^2 , \qquad \mathbb{E}[\operatorname{MSB}] = \sigma^2 + \frac{1}{k - 1}\sum_{i=1}^k n_i\alpha_i^2 . $$
:::

::: proof
Let $P$ be a projection matrix of rank $r$ and $\mathbf{Y} = \boldsymbol{\mu} + \boldsymbol{\varepsilon}$ with $\mathbb{E}[\boldsymbol{\varepsilon}] = \mathbf{0}$ and covariance $\sigma^2 I$. Since $P$ is symmetric with $P^2 = P$,
$$ \mathbb{E}\lVert P\mathbf{Y} \rVert^2 = \lVert P\boldsymbol{\mu} \rVert^2 + 2\boldsymbol{\mu}^{\mathsf T}P\,\mathbb{E}[\boldsymbol{\varepsilon}] + \mathbb{E}[\boldsymbol{\varepsilon}^{\mathsf T}P\boldsymbol{\varepsilon}] = \lVert P\boldsymbol{\mu} \rVert^2 + \sigma^2 \operatorname{tr} P , $$
because $\mathbb{E}[\boldsymbol{\varepsilon}^{\mathsf T}P\boldsymbol{\varepsilon}] = \sum_{a,b} P_{ab}\mathbb{E}[\varepsilon_a\varepsilon_b] = \sigma^2\sum_a P_{aa}$, and $\operatorname{tr} P = r$. Use the projections of the proof of @thm:anova-f-null. For $P = I - P_T$, $P\boldsymbol{\mu} = \mathbf{0}$ and $r = N - k$, so $\mathbb{E}[\operatorname{SSW}] = (N - k)\sigma^2$. For $P = P_T - P_0$, $P\boldsymbol{\mu}$ repeats $\mu_i - \mu = \alpha_i$ at the $n_i$ places of group $i$, because $\mu$ is the weighted mean of the $\mu_i$. So $\lVert P\boldsymbol{\mu} \rVert^2 = \sum_i n_i\alpha_i^2$, $r = k - 1$, and the formula for $\operatorname{MSB}$ follows.
:::

::: lean thm:anova-expected-mean-squares
:::

The theorem needs no normality. It says that $\operatorname{MSB}$ estimates $\sigma^2$ plus a measure of the spread of the effects, with the weights $n_i$. This is why large values of $F$ speak against $H_0$, and it is the reason for the one-sided rejection region.

::: example ex:anova-ems (A planned experiment)
Kenji plans four groups of 10 seedlings. He expects the effects $(-1.5, -0.5, 0.5, 1.5)$ cm and $\sigma = 2.8$ cm. Then $\mathbb{E}[\operatorname{MSB}] = 7.84 + \frac{10 \cdot 5}{3} = 24.5$, against $\mathbb{E}[\operatorname{MSW}] = 7.84$. The ratio of the means is 3.1, near the 5 percent point $F_{3,36,0.05} = 2.866$, so the test will often miss the effects.
:::

## Fixed and random effects

In the model so far the effects $\alpha_i$ are fixed numbers: Lan chose her four fertilizers, and the question is about these four. Sometimes the groups are a random sample from a large population of groups, such as four seed lots out of the many lots that a supplier sells. Then the question is about the population of lots, not about the four in the data.

The random effects model takes $Y_{ij} = \mu + A_i + \varepsilon_{ij}$, with $A_1, \dots, A_k$ independent $\mathcal{N}(0, \sigma_A^2)$ and independent of the errors. For groups of equal size $n$, the group mean $\overline{Y}_{i\cdot} = \mu + A_i + \overline{\varepsilon}_{i\cdot}$ has the variance $\sigma_A^2 + \frac{\sigma^2}{n}$, and the $k$ group means are independent. The sample variance of the group means has this expectation, and $\operatorname{MSB}$ is $n$ times that sample variance. Thus
$$ \mathbb{E}[\operatorname{MSB}] = \sigma^2 + n\sigma_A^2 , \qquad \mathbb{E}[\operatorname{MSW}] = \sigma^2 . $$
The null hypothesis is now $\sigma_A^2 = 0$, and under it the ratio $F$ has the same $F_{k-1,N-k}$ law as before. The test does not change; its meaning does. The difference $\operatorname{MSB} - \operatorname{MSW}$, divided by $n$, is an unbiased estimator of $\sigma_A^2$. It can be negative, which is evidence that $\sigma_A^2$ is small.

::: example ex:anova-seed-lots (Variance between lots)
Suppose Lan's four groups came from four seed lots drawn at random, with $\operatorname{MSB} = 28.33$ and $\operatorname{MSW} = 3$ as in @ex:anova-lan-table. The estimate of the variance between lots is $\frac{28.33 - 3}{5} = 5.07$. The share of the variance of one plot due to the lot is $\frac{5.07}{5.07 + 3} = 0.63$. Fisher called this share the intraclass correlation, since it is the correlation of two plots of the same lot.
:::

## Power

Under the alternative, $\frac{\operatorname{SSB}}{\sigma^2}$ is no longer chi-squared. It has a noncentral chi-squared law, and $F$ has a noncentral $F$ law, with the noncentrality $\lambda = \frac{1}{\sigma^2}\sum_i n_i\alpha_i^2$. Chapter 12 develops these laws. The [[power-function|power]] of the test depends on the effects only through $\lambda$. For equal groups of size $n$ it is convenient to write $\lambda = nkf^2$, with the effect size
$$ f = \frac{1}{\sigma}\sqrt{\frac1k\sum_i \alpha_i^2} . $$
Power is easy to estimate by simulation: draw many data sets from the alternative, and count how often $F > F_{k-1,N-k,\alpha}$. The function `PowerSim` of `examples/P2/anova` does this, and @fig:anova-power shows the result.

::: figure fig:anova-power {fig=p2-anova-power width=0.8}
The power of the $F$ test at the level 0.05 for $k = 4$ groups of $n = 5$, 10 and 20, against the effect size $f$. Each point comes from 4000 simulated data sets with the effects proportional to $(-3, -1, 1, 3)$. At $f = 0$ the power is the level. At $f = 0.4$ it is about 0.22, 0.50 and 0.84.
:::

Kenji's effects have $f = \frac{\sqrt{1.25}}{2.8} = 0.40$. With 10 seedlings a group his power is only about one half. With 20 it rises to about 0.84. A power study of this kind belongs before the experiment, when the size of the groups can still change.

::: pitfall pit:anova-no-difference (A large p-value does not show equal means)
An $F$ test that does not reject says that the data are compatible with equal means. It does not say that the means are equal. With 5 plots a group and $f = 0.4$, the test misses three times in four. Report an interval for the differences (@sec:anova-contrasts), which shows how large they may be.
:::

::: check chk:anova-expected
1. Three groups of 6 have the effects $(-2, 0, 2)$ and $\sigma = 3$. Find $\mathbb{E}[\operatorname{MSB}]$ and $\mathbb{E}[\operatorname{MSW}]$.
2. Find the effect size $f$ of question 1.
3. Does @thm:anova-expected-mean-squares need normal errors? Does @thm:anova-f-null?
:::
