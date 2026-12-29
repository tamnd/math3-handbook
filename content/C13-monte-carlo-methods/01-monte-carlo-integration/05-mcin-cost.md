---
title: Cost and efficiency
---

Two unbiased estimators of the same $\theta$ may differ in two ways. One may have a smaller variance per sample, and the other may be cheaper per sample. The right comparison combines the two numbers.

::: definition def:mcin-work-normalized-variance (Work-normalized variance) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Let an estimator be the mean of independent replicates $V_1, V_2, \dots$ with one law, the mean $\theta$ and the variance $\sigma_V^2 < \infty$. Let each replicate cost the fixed amount $c > 0$ of work, counted in calls to $f$, in uniform numbers or in seconds. The **work-normalized variance** of the estimator is $c \, \sigma_V^2$.
:::

For the crude estimator, $V_i = f(X_i)$ and $\sigma_V^2 = \sigma^2$. The later chapters build other replicates $V$ with the same mean, and this number decides whether they help.

::: proposition prop:mcin-efficiency (The smaller work-normalized variance wins) {lean="none: elementary limit of a floor function; not stated in Mathlib"}
Let an estimator be as in @def:mcin-work-normalized-variance. For a budget $T \ge c$ of work, let $n(T) = \lfloor T/c \rfloor$, and let $\hat{\theta}_T$ be the mean of $V_1, \dots, V_{n(T)}$. Then

$$ T \cdot \mathbb{E}(\hat{\theta}_T - \theta)^2 \to c \, \sigma_V^2 \qquad (T \to \infty) . $$

So if two such estimators of $\theta$ have $c_1 \sigma_1^2 < c_2 \sigma_2^2$, the first has the smaller mean square error for every large enough budget $T$.
:::

::: proof
By @prop:mcin-consistency applied to the $V_i$, $\mathbb{E}(\hat{\theta}_T - \theta)^2 = \sigma_V^2/n(T)$. From $T/c - 1 < n(T) \le T/c$ we get $c \le T/n(T) < cT/(T - c)$, and the right side tends to $c$. So $T/n(T) \to c$, and $T \sigma_V^2/n(T) \to c \sigma_V^2$.

For two estimators, the ratio of the mean square errors at the budget $T$ is $\frac{T \cdot \text{error}_1}{T \cdot \text{error}_2} \to \frac{c_1 \sigma_1^2}{c_2 \sigma_2^2} < 1$. So the ratio is less than 1 for all large $T$.
:::

The same number fixes the length of the interval. By @thm:mcin-clt-interval, the budget $T$ gives a 95% interval of half width about $1.96 \sqrt{c \sigma_V^2/T}$. To halve it, you need four times the budget, or a replicate with a quarter of the work-normalized variance.

## Rare events

Let $A$ be an event with the small probability $p = \pi(A)$, and let $f = 1_A$. Then $\sigma^2 = p(1 - p)$. An absolute error of $10^{-3}$ is useless when $p = 10^{-7}$, so we measure the relative error:

$$ \frac{\sqrt{\mathbb{E}(\hat{\theta}_n - p)^2}}{p} = \sqrt{\frac{1 - p}{n p}} . $$ {#eq:mcin-relative-error}

For the relative error $\varepsilon$ we need $n = (1 - p)/(p \varepsilon^2)$, about $1/(p \varepsilon^2)$ samples. The number of samples grows like $1/p$.

Take the tail $p = \mathbb{P}(Z > a) = 1 - \Phi(a)$ of a standard normal $Z$, with the crude estimator from $n = 10^6$ draws of $Z$. The program computes $p$ from the complementary error function, and @eq:mcin-relative-error gives these relative errors.

| $a$ | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| $p$ | $0.159$ | $0.0228$ | $1.35 \cdot 10^{-3}$ | $3.17 \cdot 10^{-5}$ | $2.87 \cdot 10^{-7}$ | $9.87 \cdot 10^{-10}$ |
| relative error | $0.0023$ | $0.0066$ | $0.027$ | $0.18$ | $1.87$ | $31.8$ |

For $a = 5$, $p = 2.86651572 \cdot 10^{-7}$, and a relative error of $0.1$ needs $n = 3.49 \cdot 10^8$ draws. With $n = 10^6$ draws, the most likely outcome is no hit at all: the chance of no hit is $(1 - p)^{10^6} \approx e^{-0.287} = 0.75$. The estimate is then 0, and its sample variance is 0 too, so the interval of @sec:mcin-clt has the length 0. @fig:mcin-rare-event draws the relative error against $a$.

::: figure fig:mcin-rare-event {fig=c13-mcin-rare-event width=0.85}
The relative root mean square error $\sqrt{(1 - p)/(np)}$ of the crude estimator of $p = \mathbb{P}(Z > a)$, on a log scale, against $a$ from 0 to 6, for $n = 10^4$, $10^6$ and $10^8$. The dashed line is the relative error $0.1$. Each tenfold increase of $n$ moves the curve down by the factor $\sqrt{10}$, while the curve rises faster than any power of $a$.
:::

::: pitfall pit:mcin-zero-hits (No hits is not a small error)
A run with no hits gives the estimate 0 with the standard error 0. Report at least the number of hits. With zero hits in $n$ trials, all that you know is that $p$ is probably below a few times $1/n$.
:::

Rare events need a different estimator, not more samples. Chapter 4 changes the law of the samples so that the event becomes common, and then it corrects by a weight.

::: check chk:mcin-cost

1. Method 1 has $\sigma_1^2 = 4$ and costs 1 second per sample. Method 2 has $\sigma_2^2 = 1$ and costs 3 seconds per sample. Which do you choose for a long run?
2. How many samples give a relative error of $0.1$ for $p = 10^{-3}$?
3. Why is the interval of @thm:mcin-clt-interval useless after a run with no hits?
:::
