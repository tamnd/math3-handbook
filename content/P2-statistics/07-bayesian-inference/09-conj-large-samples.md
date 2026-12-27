---
title: "Large samples and Bayes factors"
---

In @ex:conj-sensitivity, three priors gave nearly the same posterior after 100 trials. This section proves that the posterior concentrates at the true value, shows the normal shape that it takes, and then turns to the comparison of two models.

## The posterior concentrates

::: proposition prop:conj-concentration (Concentration in the beta-binomial model)
Let $X_1, X_2, \dots$ be independent Bernoulli($p_0$) trials, let $K_n = X_1 + \dots + X_n$, and let the prior be $\operatorname{Beta}(a, b)$. For every $\varepsilon > 0$, with the probability 1,
$$ P(|p - p_0| > \varepsilon \mid K_n) \to 0 \quad \text{as } n \to \infty . $$
:::

::: proof
The posterior is $\operatorname{Beta}(a + K_n, b + n - K_n)$. Let $m_n$ and $v_n$ be its mean and variance. Chebyshev's inequality (@thm:chebyshev-inequality), applied to the posterior law, gives
$$ P(|p - p_0| > \varepsilon \mid K_n) \le \frac{E((p - p_0)^2 \mid K_n)}{\varepsilon^2} = \frac{v_n + (m_n - p_0)^2}{\varepsilon^2} . $$
A beta law $\operatorname{Beta}(c, d)$ has the variance $\frac{c}{c+d}\frac{d}{c+d}\frac{1}{c+d+1} \le \frac{1}{4(c + d + 1)}$, so $v_n \le \frac{1}{4(a + b + n + 1)} \to 0$. By @prop:conj-posterior-mean-weights, $m_n = w_n \frac{K_n}{n} + (1 - w_n)\frac{a}{a+b}$ with $w_n \to 1$. By the strong law of large numbers (@thm:strong-law), $\frac{K_n}{n} \to p_0$ with the probability 1, so $m_n \to p_0$. So the bound tends to 0.
:::

::: lean prop:conj-concentration
:::

The same holds for a wide class of models and priors, as long as the prior gives positive mass to every neighbourhood of the true value. @pit:conj-zero-prior shows why that condition is needed.

## The normal shape

The posterior not only concentrates, it also becomes normal. For the uniform prior, the posterior $\operatorname{Beta}(K_n + 1, n - K_n + 1)$ has the mean $\frac{K_n + 1}{n + 2}$ and a variance close to $\frac{\hat p(1 - \hat p)}{n}$, where $\hat p = \frac{K_n}{n}$. This is $\frac{1}{n I(\hat p)}$, with the Fisher information $I(p) = \frac{1}{p(1-p)}$. So the posterior is close to $\operatorname{N}(\hat p, \frac{1}{n I(\hat p)})$ (@fig:conj-bvm). This is the law that the maximum likelihood estimator has in large samples (@thm:mle-asymptotic-normal), with the roles of $\hat p$ and $p$ exchanged.

::: figure fig:conj-bvm {fig=p2-conj-bvm width=0.8}
The posterior of $p$ from the uniform prior (solid) and the normal law $\operatorname{N}(\hat p, \frac{\hat p(1-\hat p)}{n})$ (dashed). (a) 6 successes in 20 trials: the posterior $\operatorname{Beta}(7, 15)$ is skewed to the right. (b) 60 successes in 200 trials: the two curves nearly coincide.
:::

The Bernstein-von Mises theorem makes this precise. Take a smooth model with a finite-dimensional parameter and a prior with a continuous positive density at the true value $\theta_0$. Suppose also that the data can tell $\theta_0$ from the values far from it. That is, for each $\varepsilon > 0$ there are tests of $\theta_0$ against all $\theta$ with $|\theta - \theta_0| \ge \varepsilon$ whose two error probabilities tend to 0 as $n \to \infty$. The second one must do so uniformly in $\theta$. For Bernoulli trials the test that rejects when $|\hat p - p_0| \ge \frac{\varepsilon}{2}$ does this. Under these conditions the posterior and $\operatorname{N}(\hat\theta_n, \frac{1}{n I(\theta_0)})$ are close in total variation, with the probability tending to 1. P7 proves it. One consequence is that for large samples a credible interval is close to the Wald interval of Chapter 5, and so has nearly the stated coverage.

## Bayes factors

To compare two models $M_0$ and $M_1$ for the same data, each with its own prior, compute the marginal density @eq:conj-marginal of the data under each model.

::: definition def:conj-bayes-factor (Bayes factor)
Let $m_0(x)$ and $m_1(x)$ be the marginal densities of the data under the models $M_0$ and $M_1$. The **Bayes factor** of $M_0$ against $M_1$ is $B_{01}(x) = \frac{m_0(x)}{m_1(x)}$.
:::

::: lean def:conj-bayes-factor
:::

If the models have the prior probabilities $P(M_0)$ and $P(M_1)$, Bayes's rule gives
$$ \frac{P(M_0 \mid x)}{P(M_1 \mid x)} = B_{01}(x) \cdot \frac{P(M_0)}{P(M_1)} : $$
the posterior odds are the prior odds times the Bayes factor. So $B_{01}$ measures how much the data shift the odds, whatever the prior odds were. A point hypothesis $\theta = \theta_0$ is the model $M_0$ with all the prior mass at $\theta_0$, so $m_0(x) = f(x \mid \theta_0)$. In the language of @sec:hyt-logic, $M_0$ is a [[null-hypothesis|null hypothesis]], and $B_{01}$ measures the evidence for it, where a test measures only the evidence against it.

::: example ex:conj-bayes-factor-seeds (Is the rate one half?)
For Minh's 14 germinations in 20, compare $M_0: p = \frac12$ with $M_1: p \sim \operatorname{Unif}(0, 1)$. Then $m_0 = \binom{20}{14} 2^{-20}$ and $m_1 = \int_0^1 \binom{20}{14} p^{14}(1-p)^6 \, dp = \frac{1}{21}$. So $B_{01} = 21 \binom{20}{14} 2^{-20} = 0.78$. With even prior odds, $P(M_0 \mid x) = \frac{0.78}{1.78} = 0.44$. The data favour $M_1$, but only slightly.
:::

## Lindley's paradox

A Bayes factor and a [[p-value]] can disagree sharply. Lindley described the effect in 1957 [@lindley1957].

::: example ex:conj-lindley (Many trials, a small effect)
In $n = 10\,000$ trials there are $k = 5100$ successes. The statistic $z = \frac{k - n/2}{\sqrt{n}/2} = 2.0$ gives the two-sided p-value $0.046$, so a test at the [[significance-level|level]] 5% rejects $p = \frac12$. With the uniform prior under $M_1$, the computation of @ex:conj-bayes-factor-seeds gives
$$ B_{01} = (n + 1)\binom{n}{k}2^{-n} = 10.8 . $$
The data favour $p = \frac12$ by the factor 10.8.
:::

The paradox has a simple cause. Under $M_1$, the uniform prior spreads its mass over $[0, 1]$, and most of that mass is on values such as $0.3$ or $0.8$ that the data rule out. The point $\frac12$ predicted the data better than this average. By Stirling's formula, $B_{01} \approx \sqrt{\frac{2n}{\pi}} e^{-z^2/2}$ for a fixed $z$. So for a fixed p-value, $B_{01}$ grows like $\sqrt n$, and a large enough sample makes any fixed p-value support $M_0$.

::: pitfall pit:conj-bayes-factor-prior (A Bayes factor depends on the prior)
A posterior with a flat prior is often close to the likelihood, and the prior matters little. A Bayes factor is different: $m_1(x)$ is an average of the likelihood over the prior, and a wider prior lowers it. An improper prior under $M_1$ makes $B_{01}$ depend on an arbitrary constant, and it cannot be used.
:::

::: check chk:conj-large-samples
1. In the proof of @prop:conj-concentration, which fact needs the strong law, and which needs only algebra?
2. Under $M_1$ of @ex:conj-bayes-factor-seeds, why is $m_1(x) = \frac{1}{21}$ for every $k$?
:::
