---
title: "Bayes's rule for a parameter"
---

In the earlier chapters the parameter $\theta$ is a fixed unknown number, and only the data are random. Bayesian inference also gives $\theta$ a law. This law describes what we know about $\theta$, and the data change it.

::: definition def:conj-prior (Prior)
Let $\{f(x \mid \theta) : \theta \in \Theta\}$ be a model with mass or density functions. A **prior distribution** is a law on $\Theta$ with the mass or density function $\pi(\theta)$. The pair of the prior and the model defines a joint law of $(\theta, X)$ with the density $\pi(\theta) f(x \mid \theta)$.
:::

::: lean def:conj-prior
:::

We write $f(x \mid \theta)$ in place of $f(x; \theta)$, since the model is now the [[conditional-density|conditional density]] of $X$ given $\theta$. For a sample $x = (x_1, \dots, x_n)$, $f(x \mid \theta) = \prod_i f(x_i \mid \theta)$ is the likelihood $L_n(\theta)$ of @def:mle-likelihood. The marginal law of $X$ has the density
$$ m(x) = \int_\Theta \pi(\theta) f(x \mid \theta) \, d\theta , $$ {#eq:conj-marginal}
with a sum in place of the integral when $\Theta$ is countable.

::: definition def:conj-posterior (Posterior)
The **posterior distribution** is the conditional law of $\theta$ given $X = x$. When $m(x) > 0$, its density is
$$ \pi(\theta \mid x) = \frac{\pi(\theta) f(x \mid \theta)}{m(x)} . $$ {#eq:conj-posterior}
:::

::: lean def:conj-posterior
:::

For a finite $\Theta$, @eq:conj-posterior is Bayes's rule (@thm:bayes) with the events $\{\theta = \theta_j\}$ as the causes and $\{X = x\}$ as the effect. For densities it is the definition of the conditional density in @def:conditional-density. The denominator $m(x)$ does not depend on $\theta$. So we usually write
$$ \pi(\theta \mid x) \propto \pi(\theta) \, L(\theta) : $$ {#eq:conj-proportional}
the posterior is proportional to the prior times the likelihood. To find the posterior, multiply, then divide by the integral. Any factor of the likelihood that does not contain $\theta$ cancels. So two likelihoods that are proportional give the same posterior.

::: example ex:conj-grid (A posterior on a grid)
Minh's 20 seeds give 14 that germinate. Suppose that $p$ can only take the 11 values $0, 0.1, \dots, 1$, each with the prior probability $\frac{1}{11}$. The likelihood is $\binom{20}{14} p^{14}(1-p)^6$, and the binomial coefficient cancels. The posterior is $\frac{p^{14}(1-p)^6}{\sum_j p_j^{14}(1-p_j)^6}$:

| $p$ | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\pi(p \mid x)$ | 0.0005 | 0.0102 | 0.0776 | 0.2613 | 0.4026 | 0.2292 | 0.0186 |

The other four values have posterior probabilities below $10^{-4}$, and $p = 0$ and $p = 1$ have probability 0. The posterior probability of $p \ge 0.6$ is $0.912$. @fig:conj-grid shows the bars.
:::

::: figure fig:conj-grid {fig=p2-conj-grid width=0.8}
The posterior on the grid $p = 0, 0.1, \dots, 1$ after 14 germinations in 20 seeds, from a flat prior on the grid (light bars, height $\frac{1}{11}$). The posterior (dark bars) has its mode at 0.7. The curve is the posterior density $\operatorname{Beta}(15, 7)$ for a flat prior on all of $[0, 1]$, scaled by the grid step 0.1.
:::

A grid works for one or two parameters. With a fine grid it approximates any posterior, and it needs no formula. Its cost grows exponentially with the dimension, so for many parameters the later volumes use Monte Carlo methods. This chapter looks for priors that make the integral $m(x)$ explicit.

The first problem of this kind is in an essay by Thomas Bayes, which Richard Price sent to the Royal Society after Bayes's death [@bayes1763]. A ball is thrown at random on a level table, and its position along one side is uniform. A second ball is then thrown $n$ times, and we count how often it stops to the left of the first. Bayes found the probability that the position of the first ball lies between two given limits. The physical setup made his uniform prior a fact of the experiment, and not an assumption. Laplace found the same kind of result in 1774, without knowledge of Bayes's work, and he took the uniform prior as a principle [@laplace1774; @stigler1986, Chapter 3].

::: pitfall pit:conj-zero-prior (A prior of 0 is final)
If $\pi(\theta_0) = 0$, then $\pi(\theta_0 \mid x) = 0$ for all data, by @eq:conj-proportional. No evidence can move a value that the prior excludes. In @ex:conj-grid the value $p = 0.73$ has no probability at all. Give a positive prior to every value that you do not know to be impossible.
:::

::: check chk:conj-posterior
1. In @ex:conj-grid, why can we drop the factor $\binom{20}{14}$?
2. A test for a disease has the sensitivity 0.9 and the false positive rate 0.05, and the prevalence is 0.01. Treat the state $\theta \in \{0, 1\}$ as the parameter. Find the posterior probability of disease after a positive test.
:::
