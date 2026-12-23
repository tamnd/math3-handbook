---
title: "Loss and Bayes estimators"
---

Which single number should summarize a posterior? The answer depends on the cost of an error. A loss function states this cost, and the best estimate is the one with the smallest expected loss.

::: definition def:conj-loss (Loss and risk)
A **loss function** is a function $L(\theta, a) \ge 0$ that gives the cost of the estimate $a$ when the parameter is $\theta$. The squared loss is $(\theta - a)^2$, and the absolute loss is $|\theta - a|$. For an estimator $\delta$, the risk is $R(\theta, \delta) = E_\theta L(\theta, \delta(X))$. Given the data, the posterior expected loss of $a$ is $\rho(a \mid x) = E(L(\theta, a) \mid x)$.
:::

::: lean def:conj-loss
:::

For the squared loss, the risk is the mean squared error of @def:pest-mse. The risk is a function of $\theta$, and two estimators usually have risks that cross. A prior turns the risk into one number.

::: definition def:conj-bayes-estimator (Bayes risk and Bayes estimator)
The **Bayes risk** of an estimator $\delta$ under the prior $\pi$ is
$$ r(\pi, \delta) = \int_\Theta R(\theta, \delta) \, \pi(\theta) \, d\theta = E\, L(\theta, \delta(X)) , $$
where the second mean is over the joint law of $(\theta, X)$. An estimator that minimizes $r(\pi, \delta)$ over all estimators is a **Bayes estimator** for $\pi$ and $L$.
:::

::: lean def:conj-bayes-estimator
:::

::: theorem thm:conj-posterior-mean-optimal (The posterior mean is the Bayes estimator for squared loss)
Let $E(\theta^2) < \infty$.

1. For each $x$, $\rho(a \mid x) = E((\theta - a)^2 \mid x)$ is smallest at $a = E(\theta \mid x)$, and its least value is the posterior variance.
2. The estimator $\delta^*(x) = E(\theta \mid x)$ is a Bayes estimator for the squared loss: $r(\pi, \delta^*) \le r(\pi, \delta)$ for every estimator $\delta$ with a finite Bayes risk.
:::

::: proof
1. Write $m = E(\theta \mid x)$. Then $\theta - a = (\theta - m) + (m - a)$, and $E(\theta - m \mid x) = 0$, so
$$ E((\theta - a)^2 \mid x) = \operatorname{Var}(\theta \mid x) + (m - a)^2 . $$
The right side is smallest at $a = m$.

2. By the tower rule (@thm:tower-rule), $r(\pi, \delta) = E\big(E((\theta - \delta(X))^2 \mid X)\big) = E \rho(\delta(X) \mid X)$. By part 1, $\rho(\delta(x) \mid x) \ge \rho(\delta^*(x) \mid x)$ for every $x$. Take the mean over $X$.
:::

::: lean thm:conj-posterior-mean-optimal
:::

The proof gives a general recipe. To minimize the Bayes risk, minimize the posterior expected loss separately for each $x$. The same recipe gives other estimators for other losses.

::: proposition prop:conj-posterior-median (The posterior median for absolute loss)
If $E|\theta| < \infty$, then $\rho(a \mid x) = E(|\theta - a| \mid x)$ is smallest when $a$ is a median of the posterior. So a posterior median is a Bayes estimator for the absolute loss.
:::

::: lean prop:conj-posterior-median
:::

The proof is @exr:conj-median. For the loss $L(\theta, a) = 1$ when $|\theta - a| > \varepsilon$, and 0 otherwise, the Bayes estimate tends to the posterior mode as $\varepsilon \to 0$. So the three summaries of @sec:conj-summaries are the answers to three losses.

::: example ex:conj-loss (Two losses for a skewed posterior)
For Kenji's posterior $\operatorname{Beta}(3, 11)$, the expected squared loss is $0.01122$ at the mean $0.214$ and $0.01142$ at the median $0.200$. The expected absolute loss is $0.08428$ at the median and $0.08497$ at the mean. Each estimate wins under its own loss (@fig:conj-loss).
:::

::: figure fig:conj-loss {fig=p2-conj-loss width=0.8}
The posterior expected losses for $\operatorname{Beta}(3, 11)$, as functions of the guess $a$. (a) The squared loss is a parabola with its minimum at the posterior mean 0.214. (b) The absolute loss is a smooth convex curve with its minimum at the posterior median 0.200. The other summary is marked by a dot on each curve.
:::

## Bayes estimators are biased

The posterior mean of @thm:conj-beta-binomial is $\delta(K) = \frac{a + K}{a + b + n}$. Its mean under $p$ is $\frac{a + np}{a + b + n}$, so its bias (@def:pest-bias) is $\frac{a - (a + b)p}{a + b + n}$. The bias is 0 only at $p = \frac{a}{a+b}$. This holds in general: a Bayes estimator for squared loss with a finite Bayes risk is unbiased only when its Bayes risk is 0 (@exr:conj-unbiased-bayes).

The bias is the price of a smaller variance. With $a = b = 2$ and $n = 20$, the mean squared error of $\delta$ is $\frac{20p(1-p) + (2 - 4p)^2}{576}$. Compare it with $\frac{p(1-p)}{20}$ for $\hat p = \frac{K}{20}$:

| $p$ | 0.5 | 0.7 | 0.9 |
| --- | --- | --- | --- |
| Bayes estimator | 0.0087 | 0.0084 | 0.0076 |
| $\hat p$ | 0.0125 | 0.0105 | 0.0045 |

The Bayes estimator is better for $p$ near the prior mean and worse near the ends. Its Bayes risk is $\frac{20 \cdot 0.2 + 16 \cdot 0.05}{576} = 0.0083$, smaller than the Bayes risk $\frac{0.2}{20} = 0.01$ of $\hat p$, as @thm:conj-posterior-mean-optimal says. Here $0.2 = E\,p(1-p)$ and $0.05 = \operatorname{Var} p$ under $\operatorname{Beta}(2, 2)$.

::: pitfall pit:conj-bayes-risk-average (The Bayes risk is an average)
A Bayes estimator has the smallest average risk under its prior, not the smallest risk at every $\theta$. If the prior is wrong, the estimator can be worse than $\hat p$ at the true value, as at $p = 0.9$ above.
:::

::: check chk:conj-decision
1. Under the squared loss, what is the posterior expected loss of the Bayes estimate?
2. For the posterior $\operatorname{Gamma}(124, 202)$, which estimate minimizes the expected squared loss?
:::
