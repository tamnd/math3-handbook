---
title: The Cramér-Rao bound
---

Chapter 3 compared unbiased estimators by their variances, and found the best one in some models with the theorem of Lehmann and Scheffé. This section gives a lower bound for the variance of every [[unbiased-estimator|unbiased estimator]]. The bound depends only on the model, through the Fisher information. When an estimator reaches it, no unbiased estimator does better.

## The bound

::: theorem thm:mle-cramer-rao (Cramér-Rao bound)
Assume the regularity conditions of @sec:mle-information, with $0 < I(\theta) < \infty$. Let $T = t(X_1, \dots, X_n)$ be an unbiased estimator of $g(\theta)$ with $\operatorname{Var}_\theta T < \infty$, and assume that $\frac{d}{d\theta} \int t(x) f_n(x; \theta) \, dx = \int t(x) \frac{\partial}{\partial\theta} f_n(x; \theta) \, dx$, where $f_n$ is the joint density of the sample. Then $g$ is differentiable, and
$$ \operatorname{Var}_\theta T \ge \frac{g'(\theta)^2}{n \, I(\theta)} \qquad \text{for every } \theta \in \Theta . $$
:::

::: proof
Let $S_n = S_n(\theta)$ be the score of the sample. As in @prop:mle-score-mean-zero, $S_n f_n = \frac{\partial}{\partial\theta} f_n$. By the assumption on $T$,
$$ g'(\theta) = \frac{d}{d\theta} E_\theta T = \int t(x) \frac{\partial}{\partial\theta} f_n(x; \theta) \, dx = E_\theta (T S_n) . $$
Since $E_\theta S_n = 0$, $E_\theta(T S_n) = \operatorname{Cov}_\theta(T, S_n) = E_\theta[(T - g(\theta)) S_n]$. The Cauchy-Schwarz inequality (@thm:cauchy-schwarz-expectation) gives
$$ g'(\theta)^2 = \big( E_\theta[(T - g(\theta)) S_n] \big)^2 \le E_\theta (T - g(\theta))^2 \; E_\theta S_n^2 = \operatorname{Var}_\theta T \cdot n I(\theta) , $$
by @prop:mle-information-additive. Divide by $n I(\theta) > 0$.
:::

::: lean thm:mle-cramer-rao
:::

The number $\frac{g'(\theta)^2}{n I(\theta)}$ is the **Cramér-Rao bound** for $g(\theta)$. For $g(\theta) = \theta$ it is $\frac{1}{n I(\theta)}$, the inverse of the information of the sample. The bound uses unbiasedness only through the derivative $g'(\theta)$ of the mean. For an estimator with the bias $b(\theta)$, the same proof gives $\operatorname{Var}_\theta T \ge \frac{(g'(\theta) + b'(\theta))^2}{n I(\theta)}$ (@exr:mle-biased-bound).

::: example ex:mle-poisson-bound
For Poisson counts, $I(\lambda) = \frac1\lambda$, so every unbiased estimator of $\lambda$ from $n$ counts has the variance at least $\frac{\lambda}{n}$. The sample mean has the variance $\frac{\operatorname{Var} X}{n} = \frac\lambda n$, so it reaches the bound. The sample variance $S^2$ is also unbiased for $\lambda$, since the mean and the variance of the law are both $\lambda$. Its variance is $\frac{\lambda}{n} + \frac{2\lambda^2}{n-1}$, from the fourth central moment of the Poisson law. @fig:mle-cramer-rao compares the two, and their average, for $n = 10$. At $\lambda = 2$ the three variances are $0.2$, $0.42$ and $1.09$.
:::

::: figure fig:mle-cramer-rao {fig=p2-mle-cramer-rao width=1}
The variances of three unbiased estimators of a Poisson mean from $n = 10$ counts: the sample mean $\bar X$, the sample variance $S^2$ and their average. The sample mean has the variance $\frac\lambda n$, which is the Cramér-Rao bound.
:::

## Efficient estimators

::: definition def:mle-efficient (Efficient estimator)
An unbiased estimator $T$ of $g(\theta)$ is an **efficient estimator** when its variance equals the Cramér-Rao bound $\frac{g'(\theta)^2}{n I(\theta)}$ for every $\theta \in \Theta$.
:::

::: lean def:mle-efficient
:::

An efficient estimator is the minimum variance unbiased estimator of Chapter 3, but the converse fails: the best unbiased estimator need not reach the bound. The proof of @thm:mle-cramer-rao tells when the bound is reached. Equality in the Cauchy-Schwarz inequality holds only when the two random variables are proportional.

::: corollary cor:mle-efficiency (When the bound is reached)
Under the assumptions of @thm:mle-cramer-rao, with $g'(\theta) \neq 0$, an unbiased estimator $T$ of $g(\theta)$ is efficient if and only if there is a function $a(\theta) \neq 0$ with
$$ S_n(\theta) = a(\theta) \, \big( T - g(\theta) \big) \qquad \text{with probability 1, for every } \theta . $$
If this holds, the model is an exponential family with the sufficient statistic $T$.
:::

::: proof
Equality in the Cauchy-Schwarz inequality holds exactly when $S_n$ and $T - g(\theta)$ are linearly dependent with probability 1. Neither is 0 with probability 1: $\operatorname{Var} S_n = nI(\theta) > 0$, and $\operatorname{Var} T > 0$ by the bound. So equality holds exactly when $S_n = a(\theta)(T - g(\theta))$ for a number $a(\theta) \neq 0$. If this holds for every $\theta$, take a point $\theta_0$ and integrate in $\theta$:
$$ \ln f_n(x; \theta) - \ln f_n(x; \theta_0) = T(x) \int_{\theta_0}^\theta a(u) \, du - \int_{\theta_0}^\theta a(u) g(u) \, du . $$
So $f_n(x; \theta) = f_n(x; \theta_0) \exp(\eta(\theta) T(x) - B(\theta))$, which is the form of @def:pest-exponential-family.
:::

::: lean cor:mle-efficiency
:::

The corollary explains @ex:mle-information-examples. In the Bernoulli, Poisson and normal models with $T = \bar X$, the score is $a(\theta)(\bar X - \theta)$, with $a = \frac{n}{p(1-p)}$, $\frac{n}{\lambda}$ and $\frac{n}{\sigma^2}$. So $\bar X$ is efficient, its variance is $\frac{1}{nI}$, and $I$ is the inverse of the variance of one observation.

Efficiency is rare outside exponential families, and even inside them it holds only for one function $g$ up to an affine change. For the Poisson model and $g(\lambda) = e^{-\lambda}$, the bound is $\frac{\lambda e^{-2\lambda}}{n}$. The score $\frac{n}{\lambda}(\bar X - \lambda)$ is not of the form $a(\lambda)(T - e^{-\lambda})$ for any statistic $T$, so no unbiased estimator of $e^{-\lambda}$ reaches the bound, although a best one exists by Chapter 3.

::: pitfall pit:mle-cr-regularity (The bound needs the regularity conditions)
In the uniform model on $(0, \theta)$, the estimator $T = \frac{n+1}{n} \max_i X_i$ is unbiased with the variance $\frac{\theta^2}{n(n+2)}$. This falls like $\frac{1}{n^2}$, faster than any bound of the form $\frac{c(\theta)}{n}$. There is no contradiction: the support $(0, \theta)$ moves with $\theta$, and the exchange of derivative and integral fails. The formal "information" $E S^2 = \frac{1}{\theta^2}$, computed from $\ln f = -\ln\theta$ on the support, gives a bound $\frac{\theta^2}{n}$ that $T$ beats for every $n$. Check the conditions before you quote the bound.
:::

::: check chk:mle-cramer-rao
1. Find the Cramér-Rao bound for $p$ from $n$ Bernoulli trials. Which estimator reaches it?
2. For a normal sample with $\sigma = 2$ known, what is the bound for $\mu$ with $n = 25$?
3. Is $X_1$ an efficient estimator of a Poisson mean when $n = 5$? Compare its variance with the bound.
:::
