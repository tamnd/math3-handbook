---
title: The likelihood
---

A [[statistical-model|statistical model]] gives a law $P_\theta$ for the data, one for each value of the parameter $\theta \in \Theta$ (@def:pest-model). Before we see the data, we fix $\theta$ and ask how probable each outcome is. After we see the data, the roles change: the outcome $x$ is fixed, and $\theta$ is the unknown. The likelihood is the same formula read the other way.

## Definition

::: definition def:mle-likelihood (Likelihood)
Let $\{f(\cdot\,; \theta) : \theta \in \Theta\}$ be a model given by mass functions or by densities, and let $x$ be the observed data. The **likelihood** of $\theta$ is the function
$$ L(\theta) = L(\theta; x) = f(x; \theta) , \qquad \theta \in \Theta . $$
For a sample $x = (x_1, \dots, x_n)$ of [[iid-sample|independent observations]] with the common mass or density function $f(\cdot\,; \theta)$, the likelihood is the product
$$ L_n(\theta) = \prod_{i=1}^n f(x_i; \theta) . $$
Where $L_n(\theta) > 0$, the **log-likelihood** is $\ell_n(\theta) = \ln L_n(\theta) = \sum_{i=1}^n \ln f(x_i; \theta)$, and we put $\ell_n(\theta) = -\infty$ where $L_n(\theta) = 0$.
:::

::: lean def:mle-likelihood
:::

The product comes from independence: the joint mass or density function of an i.i.d. sample is the product of the marginal ones (@def:desc-iid-sample). The logarithm turns the product into a sum, which is easier to differentiate and easier to study with the laws of large numbers. The logarithm is increasing, so $L_n$ and $\ell_n$ have their maxima at the same points.

::: example ex:mle-seeds
In the opening problem, $X$ has the law $\operatorname{Bin}(20, p)$ and $x = 7$. The likelihood is $L(p) = \binom{20}{7} p^7 (1-p)^{13}$ on $[0, 1]$, and the log-likelihood on $(0, 1)$ is
$$ \ell(p) = \ln \binom{20}{7} + 7 \ln p + 13 \ln(1 - p) . $$
Suppose Minh had recorded each seed instead of the count, as 20 Bernoulli observations $x_i \in \{0, 1\}$ with $\sum x_i = 7$. Then $L_{20}(p) = \prod_i p^{x_i} (1-p)^{1-x_i} = p^7 (1-p)^{13}$. The two likelihoods differ by the factor $\binom{20}{7}$, which does not depend on $p$.
:::

The last example shows a general rule. A factor that does not depend on $\theta$ carries no information about $\theta$. Two likelihoods that differ by such a factor lead to the same conclusions, so we often drop the constant and write $L(p) \propto p^7 (1-p)^{13}$. What has a meaning is the ratio $\frac{L(\theta_1)}{L(\theta_2)}$. It says how many times more probable the observed data are under $\theta_1$ than under $\theta_2$. In the seed example, $\frac{L(0.35)}{L(0.5)} = 0.7^7 \cdot 1.3^{13} \approx 2.5$.

## Continuous data

For a density, $f(x; \theta)$ is not a probability. A measuring device records a value only to some precision $\delta$, so the event observed is that $X$ lies in a small interval around $x$. Its probability is about $f(x; \theta) \, \delta$ when $f$ is continuous at $x$. The factor $\delta$ does not depend on $\theta$, so the ratios of these probabilities are the ratios of the densities. This is why the density plays the role of the mass function in the definition.

::: example ex:mle-exponential-likelihood
Lan measures the times between five calls to a help desk, in minutes: 1.2, 0.4, 2.3, 0.9 and 1.7. In the exponential model with the rate $\lambda > 0$ (@def:exponential-law), the density is $\lambda e^{-\lambda t}$ for $t \ge 0$. The sum of the times is $6.5$, so
$$ L_5(\lambda) = \prod_{i=1}^5 \lambda e^{-\lambda t_i} = \lambda^5 e^{-6.5 \lambda} , \qquad \ell_5(\lambda) = 5 \ln \lambda - 6.5 \lambda . $$
The likelihood depends on the data only through the number 5 and the sum 6.5.
:::

That the likelihood depends on the data only through a few numbers is no accident. By the factorization theorem (@thm:pest-factorization), a statistic $T$ is [[sufficient-statistic|sufficient]] exactly when $f(x; \theta) = g(T(x); \theta) \, h(x)$. So the likelihood, up to the constant factor $h(x)$, is a function of the sufficient statistic. Any method that uses only the likelihood uses only the sufficient statistic.

## More data, sharper likelihood

@fig:mle-likelihood-n shows binomial likelihoods with the same fraction $0.3$ of successes and three sample sizes. Each curve is divided by its maximum, so each peaks at 1 at $p = 0.3$. With 3 successes in 10 trials, the value $p = 0.5$ has the relative likelihood $\big(\frac{0.5}{0.3}\big)^3 \big(\frac{0.5}{0.7}\big)^7 \approx 0.44$, and it is a plausible value. With 12 in 40 the ratio is the fourth power, $0.44^4 \approx 0.037$. With 48 in 160 it is about $2 \cdot 10^{-6}$. The log-likelihood is a sum of $n$ terms, so its curvature at the maximum grows like $n$, and the width of the curve shrinks like $\frac{1}{\sqrt n}$. @sec:mle-information measures this curvature, and @sec:mle-asymptotic turns it into a standard error.

::: figure fig:mle-likelihood-n {fig=p2-mle-likelihood-n width=1}
Binomial likelihoods for 30% successes in $n = 10$, 40 and 160 trials, each divided by its maximum. The curve narrows by about a half each time $n$ grows four times.
:::

::: pitfall pit:mle-not-probability (The likelihood is not a density of $\theta$)
The likelihood is a function of $\theta$, but it is not a probability law on $\Theta$. Its integral need not be 1. For 7 successes in 20 trials, $\int_0^1 \binom{20}{7} p^7 (1-p)^{13} \, dp = \frac{1}{21}$, by the beta integral. A change of the parameter makes the difference clear. If we write the model in terms of $q = p^2$, then the likelihood at each point $q$ is the likelihood at $p = \sqrt q$. A density of $p$ would gain the factor $\frac{dp}{dq} = \frac{1}{2\sqrt q}$, and the likelihood does not. Statements such as "$\theta$ is in this interval with probability 0.95" need either the repeated sampling of Chapter 5 or a prior law, as in Chapter 7.
:::

::: check chk:mle-likelihood
1. Kenji counts 2, 0, 3 and 1 cars in four minutes, in a Poisson model with the mean $\lambda$. Write $L_4(\lambda)$ and drop the factors that do not depend on $\lambda$.
2. For the uniform law on $(0, \theta)$ and the data 2 and 5, find $L_2(3)$ and $L_2(6)$.
3. In the seed example, which is more likely, $p = 0.2$ or $p = 0.5$? Compute the ratio of the likelihoods.
:::
