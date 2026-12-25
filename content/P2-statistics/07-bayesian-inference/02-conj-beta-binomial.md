---
title: "Beta and binomial"
---

For a probability $p$, the beta laws of @def:beta-law are a flexible family of priors on $[0, 1]$. We write $\operatorname{Beta}(a, b)$ with $a, b > 0$, to keep $\alpha$ for levels. The law has the mean $\frac{a}{a+b}$ and the variance $\frac{ab}{(a+b)^2(a+b+1)}$. With a beta prior and binomial data, the posterior is again a beta law.

::: theorem thm:conj-beta-binomial (Beta prior, binomial data)
Let $p \sim \operatorname{Beta}(a, b)$, and let $K$ given $p$ have the law $\operatorname{Bin}(n, p)$. Given $K = k$, the posterior law of $p$ is $\operatorname{Beta}(a + k, b + n - k)$. The same holds for $n$ independent Bernoulli($p$) trials with $k$ successes, in any order.
:::

::: proof
By @eq:conj-proportional, for $0 < p < 1$,
$$ \pi(p \mid k) \propto p^{a-1}(1-p)^{b-1} \cdot \binom{n}{k} p^k (1-p)^{n-k} \propto p^{a+k-1}(1-p)^{b+n-k-1} . $$
The right side is the beta density with the parameters $a + k$ and $b + n - k$, up to a constant. Two densities that are proportional are equal, since both integrate to 1. A sequence of Bernoulli trials with $k$ successes has the likelihood $p^k(1-p)^{n-k}$, which differs from the binomial one by the factor $\binom nk$.
:::

::: lean thm:conj-beta-binomial
:::

The update adds the number of successes to $a$ and the number of failures to $b$. So $a$ and $b$ act as counts of earlier successes and failures, and $a + b$ is the weight of the prior in units of observations. The prior $\operatorname{Beta}(1, 1)$ is uniform, and it counts as two observations, one of each kind.

::: example ex:conj-seeds (Minh's seeds)
Minh's prior is $\operatorname{Beta}(2, 2)$, with the mean $\frac12$. He thinks that a rate near $\frac12$ is more likely than a rate near 0 or 1. After 14 germinations in 20 seeds, the posterior is $\operatorname{Beta}(16, 8)$ (@fig:conj-opening). Its mean is $\frac{16}{24} = 0.667$, its mode is $\frac{15}{22} = 0.682$, and its standard deviation is $0.094$. The prior standard deviation was $0.224$.
:::

::: proposition prop:conj-posterior-mean-weights (The posterior mean is a weighted mean)
In @thm:conj-beta-binomial, the posterior mean is
$$ E(p \mid k) = \frac{a + k}{a + b + n} = w_n \frac{k}{n} + (1 - w_n) \frac{a}{a + b} , \qquad w_n = \frac{n}{a + b + n} . $$
:::

::: proof
Write $a + k = n \cdot \frac{k}{n} + (a + b) \cdot \frac{a}{a+b}$ and divide by $a + b + n$.
:::

::: lean prop:conj-posterior-mean-weights
:::

The posterior mean lies between the maximum likelihood estimate $\frac kn$ and the prior mean, and the data get the weight $w_n$. In @ex:conj-seeds, $w_{20} = \frac{20}{24}$ and $0.667 = \frac{5}{6} \cdot 0.7 + \frac16 \cdot 0.5$. As $n$ grows, $w_n \to 1$, and the prior matters less and less (@fig:conj-weights). The posterior variance is at most $\frac{1}{4(a + b + n + 1)}$, so it tends to 0. @sec:conj-large-samples turns these two facts into a proof that the posterior concentrates at the true $p$.

::: figure fig:conj-weights {fig=p2-conj-weights width=0.8}
Simulated tosses with the true $p = 0.3$ and the prior $\operatorname{Beta}(10, 10)$. The posterior mean (solid) starts at the prior mean 0.5 and moves towards the running proportion $\frac kn$ (dots). The weight $w_n = \frac{n}{n + 20}$ of the data is $\frac12$ at $n = 20$ and $0.91$ at $n = 200$. The band shows the posterior mean plus and minus two posterior standard deviations.
:::

## Updating one observation at a time

Suppose that the data come in two parts, $x$ and then $y$, independent given $\theta$. We can find the posterior from all the data at once. We can also find $\pi(\theta \mid x)$ first, and use it as the prior for $y$.

::: proposition prop:conj-sequential (Sequential updating)
If $X$ and $Y$ are independent given $\theta$, then
$$ \pi(\theta \mid x, y) \propto \pi(\theta \mid x) \, f(y \mid \theta) . $$
So the posterior after $y$, with the prior $\pi(\cdot \mid x)$, is the posterior after $(x, y)$ with the prior $\pi$.
:::

::: proof
By independence $f(x, y \mid \theta) = f(x \mid \theta) f(y \mid \theta)$. So $\pi(\theta \mid x, y) \propto \pi(\theta) f(x \mid \theta) f(y \mid \theta) \propto \pi(\theta \mid x) f(y \mid \theta)$, since $\pi(\theta \mid x)$ is $\pi(\theta) f(x \mid \theta)$ divided by a constant.
:::

::: lean prop:conj-sequential
:::

For the beta prior, each success adds 1 to $a$, and each failure adds 1 to $b$. After all the trials, the order does not matter. Yesterday's posterior is today's prior, and a learner who updates every day reaches the same belief as one who waits for all the data. @fig:conj-sequential shows the posterior after 0, 1, 5, 20 and 100 tosses.

::: figure fig:conj-sequential {fig=p2-conj-sequential width=0.8}
The posterior for the chance $p$ of heads of a simulated coin with the true $p = 0.6$, from the uniform prior. After 0, 1, 5, 20 and 100 tosses the posterior is $\operatorname{Beta}(1, 1)$, $\operatorname{Beta}(2, 1)$, $\operatorname{Beta}(4, 3)$, $\operatorname{Beta}(13, 9)$ and $\operatorname{Beta}(61, 41)$. Each curve is narrower than the one before, and the last has the standard deviation 0.048.
:::

## The rule of succession

What is the probability that the next trial succeeds? Given $p$, it is $p$. Given the data, average over the posterior: $P(\text{success} \mid k) = E(p \mid k)$, by the law of total probability.

::: proposition prop:conj-rule-of-succession (Laplace's rule of succession)
With the uniform prior, after $k$ successes in $n$ independent trials, the probability that trial $n + 1$ succeeds is $\frac{k + 1}{n + 2}$.
:::

::: proof
The posterior is $\operatorname{Beta}(k + 1, n - k + 1)$, with the mean $\frac{k+1}{n+2}$. Given $p$ and the data, trial $n + 1$ succeeds with the probability $p$, so the predictive probability is $\int_0^1 p \, \pi(p \mid k) \, dp = E(p \mid k)$.
:::

::: lean prop:conj-rule-of-succession
:::

After 14 germinations in 20, the rule gives $\frac{15}{22} = 0.682$. After $n$ successes in $n$ trials, it gives $\frac{n+1}{n+2}$, and not 1. Laplace's memoir of 1774 solves this problem for tickets drawn from an urn with an unknown proportion of white tickets [@laplace1774; @stigler1986, Chapter 3]. The rule assumes a uniform prior, and it is only as good as that assumption.

::: pitfall pit:conj-succession-zero (Zero successes is not zero chance)
A new drug causes no side effect in 30 patients. The estimate $\hat p = 0$ says that the risk is 0. The rule of succession gives $\frac{1}{32}$, and the posterior $\operatorname{Beta}(1, 31)$ gives $P(p > 0.05 \mid \text{data}) = 0.95^{31} = 0.20$. Thirty clean results do not show that the risk is small.
:::

::: check chk:conj-beta-binomial
1. A prior $\operatorname{Beta}(3, 7)$ meets 8 successes in 10 trials. Give the posterior, its mean and the weight $w_n$.
2. Why does the order of the successes and failures not change the posterior?
:::
