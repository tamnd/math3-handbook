---
title: "Prediction"
---

Often we care less about $\theta$ than about the next observations. Minh wants to know how many of his next 10 seeds will germinate. Given $\theta$, the model answers. Since $\theta$ is uncertain, average the model over the posterior.

::: definition def:conj-predictive (Posterior predictive law)
Let $Y$ be a new observation, independent of $X$ given $\theta$, with the mass or density function $g(y \mid \theta)$. The **posterior predictive distribution** of $Y$ has the mass or density function
$$ p(y \mid x) = \int_\Theta g(y \mid \theta) \, \pi(\theta \mid x) \, d\theta . $$
:::

::: lean def:conj-predictive
:::

This is the law of $Y$ given $X = x$ under the joint law of $(\theta, X, Y)$. The rule of succession (@prop:conj-rule-of-succession) is the case of one Bernoulli trial.

::: proposition prop:conj-beta-binomial-predictive (The beta-binomial law)
Let the posterior be $\operatorname{Beta}(a, b)$, and let $Y$ given $p$ have the law $\operatorname{Bin}(m, p)$. Then for $j = 0, \dots, m$,
$$ P(Y = j \mid x) = \binom{m}{j} \frac{\mathrm{B}(a + j, b + m - j)}{\mathrm{B}(a, b)} . $$
This is the **beta-binomial distribution** $\operatorname{BetaBin}(m, a, b)$. Its mean is $\frac{ma}{a+b}$, and its variance is $m \frac{ab}{(a+b)^2} \frac{a + b + m}{a + b + 1}$.
:::

::: proof
By the definition,
$$ P(Y = j \mid x) = \int_0^1 \binom mj p^j (1-p)^{m-j} \frac{p^{a-1}(1-p)^{b-1}}{\mathrm{B}(a, b)} \, dp = \binom mj \frac{\mathrm{B}(a + j, b + m - j)}{\mathrm{B}(a, b)} , $$
since the integral of $p^{a+j-1}(1-p)^{b+m-j-1}$ is $\mathrm{B}(a + j, b + m - j)$. Given $p$, $Y$ has the mean $mp$ and the variance $mp(1-p)$. By the tower rule, $E(Y \mid x) = m E(p \mid x) = \frac{ma}{a+b}$. By the law of total variance, $\operatorname{Var}(Y \mid x) = m E(p(1-p) \mid x) + m^2 \operatorname{Var}(p \mid x)$. With $E(p(1-p)) = \frac{ab}{(a+b)(a+b+1)}$ and $\operatorname{Var} p = \frac{ab}{(a+b)^2(a+b+1)}$, this is the stated variance.
:::

::: lean prop:conj-beta-binomial-predictive
:::

The variance has the factor $\frac{a+b+m}{a+b+1} > 1$ compared with a binomial law with $p = \frac{a}{a+b}$. The extra spread comes from the uncertainty about $p$. As $a + b \to \infty$ with a fixed mean, the factor tends to 1, and the predictive law tends to the binomial law.

::: example ex:conj-next-seeds (The next ten seeds)
With the posterior $\operatorname{Beta}(16, 8)$, the number $Y$ of germinations in 10 new seeds has the law $\operatorname{BetaBin}(10, 16, 8)$. Its mean is $6.67$ and its variance is $3.02$. The binomial law $\operatorname{Bin}(10, 0.7)$ at the maximum likelihood estimate has the variance $2.10$. The probability of at least 8 germinations is $0.339$ under the predictive law and $0.383$ under the binomial law. The predictive law puts more mass in both tails (@fig:conj-predictive).
:::

::: figure fig:conj-predictive {fig=p2-conj-predictive width=0.8}
The number of germinations in 10 new seeds. Dark bars: the predictive law $\operatorname{BetaBin}(10, 16, 8)$. Light bars: the binomial law $\operatorname{Bin}(10, 0.7)$ that plugs in the estimate. The predictive law is wider, with more mass at 0 to 4 and less at 7 and 8.
:::

## Normal prediction

In @thm:conj-normal-normal, let the new value be $Y = \mu + \varepsilon$, with $\varepsilon \sim \operatorname{N}(0, \sigma^2)$ independent of $\mu$ and of the data. Given the data, $\mu \sim \operatorname{N}(\mu_n, \tau_n^2)$, and the sum of two independent normal variables is normal. So
$$ Y \mid x \sim \operatorname{N}(\mu_n, \, \sigma^2 + \tau_n^2) . $$
The two variances add: $\sigma^2$ for the noise of the new value, and $\tau_n^2$ for the uncertainty about $\mu$. For Ana's next bag of rice (@ex:conj-rice), the predictive standard deviation is $\sqrt{16 + 1.485} = 4.18$ g, and $1003.51 \pm 8.20$ g contains the next bag with the probability 0.95. This is a Bayesian [[prediction-interval|prediction interval]]. As $n \to \infty$, $\tau_n^2 \to 0$, and the interval tends to $\mu \pm 1.96\sigma$.

## Exponential prediction

For Lan's buses (@ex:conj-bus), let $Y$ be the next gap. Given $\lambda$, $P(Y > t \mid \lambda) = e^{-\lambda t}$. Average this over the posterior $\operatorname{Gamma}(a, b)$:
$$ P(Y > t \mid x) = \int_0^\infty e^{-\lambda t} \frac{b^a}{\Gamma(a)} \lambda^{a-1} e^{-b\lambda} \, d\lambda = \Big(\frac{b}{b + t}\Big)^a . $$
With $a = 12$ and $b = 105$, the chance of a wait longer than 15 minutes is $\big(\frac{105}{120}\big)^{12} = 0.201$. The plug-in law $\operatorname{Exp}(0.118)$ gives $e^{-15 \cdot 10/85} = 0.171$. The predictive tail is heavier, as for the seeds: the uncertainty about $\lambda$ makes long waits more likely (@fig:conj-bus). The tail falls like a power of $t$ and not like an exponential, so the plug-in law understates long waits most.

::: figure fig:conj-bus {fig=p2-conj-bus width=0.8}
The chance $P(Y > t)$ of a wait longer than $t$ minutes for Lan's next bus, on a logarithmic scale. The predictive law $\big(\frac{105}{105 + t}\big)^{12}$ (solid) bends away from the plug-in law $e^{-10t/85}$ (dashed), a straight line. At $t = 15$ the two chances are $0.201$ and $0.171$; at $t = 60$ they are $0.0044$ and $0.0009$.
:::

## Checking a model by its predictions

The predictive law also tests the model. If the data look unlike typical data from the predictive law, the model or the prior is suspect. For the horse kicks, the same computation as in @prop:conj-beta-binomial-predictive, with the gamma integral, gives the predictive law of the deaths in one corps-year: $P(Y = j \mid x) = \frac{\Gamma(a + j)}{\Gamma(a) \, j!} \big(\frac{b}{b+1}\big)^a \big(\frac{1}{b+1}\big)^j$ with $a = 124$ and $b = 202$, a negative binomial law. Under the posterior $\operatorname{Gamma}(124, 202)$, 200 corps-years would give on average these numbers of corps-years with $j$ deaths:

| $j$ | 0 | 1 | 2 | 3 | 4 | 5 or more |
| --- | --- | --- | --- | --- | --- | --- |
| observed | 109 | 65 | 22 | 3 | 1 | 0 |
| predicted | 108.4 | 66.2 | 20.4 | 4.2 | 0.7 | 0.1 |

The agreement is close, and the Poisson model passes this check. A [[goodness-of-fit-test|goodness-of-fit test]] of the gap is the subject of @sec:hyt-chi-squared. Note that the same data were used to fit and to check, so the check is mild: it finds gross misfit, and not small departures.

::: check chk:conj-predictive
1. What is the predictive probability that all of Minh's next 10 seeds germinate? Compare it with $0.7^{10}$.
2. Why is the predictive variance in the normal model larger than $\sigma^2$?
:::
