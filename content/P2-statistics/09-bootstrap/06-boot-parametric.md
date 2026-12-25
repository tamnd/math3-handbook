---
title: The parametric bootstrap
---

The bootstrap of the previous sections assumes nothing about $F$. When we trust a model $\{P_\theta : \theta \in \Theta\}$, we can estimate $F$ better than by $F_n$: by the fitted law $P_{\hat\theta}$. Resampling from the fitted law gives the parametric bootstrap. It produces smooth bootstrap laws, it repairs the maximum, and it gives p-values for tests of the model.

## Resampling from a fitted model

::: definition def:boot-parametric (Parametric bootstrap)
Let $\hat\theta$ be an estimate of $\theta$ in the model $\{P_\theta\}$, for example the [[maximum-likelihood-estimator|maximum likelihood estimator]] (@def:mle-mle). The **parametric bootstrap** draws samples $X_1^*, \dots, X_n^*$ i.i.d. from $P_{\hat\theta}$ and computes the statistic on each of them. The standard error, the bias and the intervals are then computed from the replicates as in Sections 3 and 4.
:::

::: lean def:boot-parametric
:::

The only change is the law we draw from. In the Go package, `Resample` draws from $F_n$. A parametric version replaces it with a function that draws from $P_{\hat\theta}$, for example by the quantile transform of P1 (@thm:quantile-transform), and keeps the rest of the code.

::: example ex:boot-parametric-median (The median of an exponential sample)
Twenty waiting times are simulated from the exponential law with the mean 1 (seed 32). Their mean is $\bar x = 1.018$ and their median is 0.730. In the exponential model the maximum likelihood estimate of the mean is $\bar x$. The parametric bootstrap draws 2000 samples of size 20 from the exponential law with the mean 1.018 and gives the standard error 0.225 for the median. The nonparametric bootstrap, with 2000 resamples of the data, gives 0.190. @fig:boot-parametric shows the two bootstrap laws.
:::

::: figure fig:boot-parametric {fig=p2-boot-parametric width=0.82}
Bootstrap laws of the median of 20 exponential waiting times, from 2000 replicates each. (a) The parametric bootstrap, from the fitted exponential law, is smooth. (b) The nonparametric bootstrap sits on a few values near the middle of the data. The dashed lines mark the sample median 0.730.
:::

Which answer is closer to the truth? The large sample formula of @prop:sdist-quantile-asymptotic gives the standard error $\frac{1}{2 f(m)\sqrt n}$ for a median $m$. For the exponential law with the mean $\mu$, the median is $\mu \ln 2$ and the density there is $\frac{1}{2\mu}$, so the formula gives $\frac{\mu}{\sqrt n}$. Its plug-in value is $\frac{1.018}{\sqrt{20}} = 0.228$. The parametric bootstrap agrees with it, because both use the model.

## The maximum again

For a uniform sample on $(0, \theta)$, the parametric bootstrap draws from the uniform law on $(0, X_{(n)})$. The law of $X_{(n)}^*$ is then continuous, with no atom at $X_{(n)}$. More is true. A uniform variable on $(0, a)$ is $a$ times a uniform variable on $(0, 1)$, so $\frac{X_{(n)}^*}{X_{(n)}}$ has, given the data, the law of the maximum of $n$ uniform variables on $(0, 1)$. That is also the law of $\frac{X_{(n)}}{\theta}$. So
$$ \frac{n(X_{(n)} - X_{(n)}^*)}{X_{(n)}} \quad \text{and} \quad \frac{n(\theta - X_{(n)})}{\theta} $$
have exactly the same law, for every $n$. The parametric bootstrap reproduces the law of the relative error without any error, and the failure of @thm:boot-max-fails disappears.

## Testing a model

Chapter 6 treats tests and p-values in full. Here we need one idea. A [[test-statistic|test statistic]] $T$ is large when the data disagree with a [[null-hypothesis|hypothesis]] $H_0$. The [[p-value]] of the observed value $t$ is $P(T \ge t)$ (@def:hyt-p-value), computed under $H_0$. A small p-value is evidence against $H_0$. When the law of $T$ under $H_0$ has no formula, the parametric bootstrap estimates it: draw samples from the fitted law under $H_0$ and count how often $T^* \ge t$.

::: example ex:boot-exponential-test (Is the law exponential?)
For the exponential law the standard deviation equals the mean, so the coefficient of variation $T = \frac{S}{\bar X}$ should be near 1. For the 20 waiting times of @ex:boot-parametric-median it is $t = 0.921$. We draw $B = 999$ samples of size 20 from the exponential law with the mean 1.018 (seed 41) and compute $T^*$ for each. Of them, 517 have $T^* \ge 0.921$, so the bootstrap p-value is $\frac{1 + 517}{1 + 999} = 0.518$. The data give no evidence against the exponential model.
:::

The ratio $\frac{S}{\bar X}$ does not change when all values are multiplied by the same number. So its law under the exponential model is the same for every mean, and the fitted mean does not matter. In this case the bootstrap test has the exact level, as Section 8 shows.

::: pitfall pit:boot-parametric-model (The parametric bootstrap trusts the model)
The parametric bootstrap inherits every assumption of the model. If the data are not exponential, a standard error computed from exponential samples can be far from the truth, and nothing in the replicates warns us. Check the model first, with a plot or a test such as @ex:boot-exponential-test, or report the nonparametric bootstrap beside it.
:::

::: check chk:boot-parametric
1. In the Poisson model, describe the parametric bootstrap of the statistic $\bar X^2$.
2. For a normal model fitted by maximum likelihood, what is the parametric bootstrap law of $\bar X^*$ given the data?
3. Why is the law of $\frac{S}{\bar X}$ the same for every exponential law?
:::
