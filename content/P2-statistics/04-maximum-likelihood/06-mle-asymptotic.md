---
title: Asymptotic normality
---

Consistency says that the MLE gets close to $\theta_0$. For a standard error we need to know how close, and with what law. The answer is the same in every regular model: the error is approximately normal, with the variance $\frac{1}{n I(\theta_0)}$. This is the Cramér-Rao bound of @sec:mle-cramer-rao, so for large samples no regular unbiased estimator does better.

::: definition def:mle-asymptotic-normal (Asymptotically normal estimator)
A sequence of estimators $\hat\theta_n$ is an **asymptotically normal estimator** of $\theta$ with the asymptotic variance $v(\theta) > 0$ when
$$ \sqrt n \, (\hat\theta_n - \theta) \to \mathcal N(0, v(\theta)) \quad \text{in distribution under } P_\theta , \text{ for every } \theta \in \Theta . $$
:::

::: lean def:mle-asymptotic-normal
:::

The sample mean of a law with the variance $\sigma^2$ is asymptotically normal with $v = \sigma^2$, by the central limit theorem (@thm:clt). An asymptotically normal estimator is consistent, since $\hat\theta_n - \theta = \frac{1}{\sqrt n} \cdot \sqrt n(\hat\theta_n - \theta)$ tends to 0 in probability.

## The theorem

::: theorem thm:mle-asymptotic-normal (Asymptotic normality of the MLE) {lean="none: Mathlib has no asymptotic theory of the likelihood; the proof is long"}
Assume the regularity conditions of @sec:mle-information, with $0 < I(\theta_0) < \infty$. Assume also that the third derivative $\frac{\partial^3}{\partial\theta^3} \ln f(x; \theta)$ exists, and that there are $\delta > 0$ and a function $K$ with $E_{\theta_0} K(X) < \infty$ and
$$ \Big| \frac{\partial^3}{\partial\theta^3} \ln f(x; \theta) \Big| \le K(x) \qquad \text{for all } x \text{ and all } |\theta - \theta_0| < \delta . $$
Let $\hat\theta_n$ be estimators with $\hat\theta_n \to \theta_0$ in probability and $P_{\theta_0}(S_n(\hat\theta_n) = 0) \to 1$. Then
$$ \sqrt n \, (\hat\theta_n - \theta_0) \to \mathcal N\Big(0, \frac{1}{I(\theta_0)}\Big) \quad \text{in distribution under } P_{\theta_0} . $$
:::

::: proof
Let $B_n$ be the event that $S_n(\hat\theta_n) = 0$ and $|\hat\theta_n - \theta_0| < \delta$. By the assumptions, $P(B_n) \to 1$. On $B_n$, Taylor's theorem (@thm:taylor-lagrange) for $S_n$ at $\theta_0$ gives a point $\theta_n^*$ between $\theta_0$ and $\hat\theta_n$ with
$$ 0 = S_n(\hat\theta_n) = S_n(\theta_0) + (\hat\theta_n - \theta_0) \, S_n'(\theta_0) + \tfrac12 (\hat\theta_n - \theta_0)^2 \, S_n''(\theta_n^*) . $$
Solve for the error, and multiply by $\sqrt n$:
$$ \sqrt n \, (\hat\theta_n - \theta_0) = \frac{ \frac{1}{\sqrt n} S_n(\theta_0) }{ -\frac1n S_n'(\theta_0) - \frac12 (\hat\theta_n - \theta_0) \frac1n S_n''(\theta_n^*) } . $$
We find the limit of each part.

1. The numerator is $\frac{1}{\sqrt n} \sum_i S(\theta_0; X_i)$, a scaled sum of i.i.d. terms with the mean 0 (@prop:mle-score-mean-zero) and the variance $I(\theta_0)$. By the central limit theorem it tends to $\mathcal N(0, I(\theta_0))$ in distribution.
2. The first term of the denominator is the mean of the i.i.d. terms $-\frac{\partial^2}{\partial\theta^2} \ln f(X_i; \theta_0)$. By the weak law and @thm:mle-information-identity, it tends to $I(\theta_0)$ in probability.
3. On $B_n$, $|\frac1n S_n''(\theta_n^*)| \le \frac1n \sum_i K(X_i)$, which tends to $E K(X)$ in probability. It is multiplied by $\hat\theta_n - \theta_0 \to 0$, so the second term of the denominator tends to 0 in probability.

So the denominator tends to $I(\theta_0) > 0$ in probability. By [[slutsky-theorem|Slutsky's theorem]] (@thm:sdist-slutsky), the ratio tends to $\frac{1}{I(\theta_0)} \mathcal N(0, I(\theta_0)) = \mathcal N(0, \frac{1}{I(\theta_0)})$. Outside $B_n$ the formula may fail, but $P(B_n^c) \to 0$, and a change on events of probability tending to 0 does not change a limit in distribution.
:::

The proof shows the mechanism. The score at the true value is a sum of independent terms, so it is approximately normal with the variance $nI$. The slope of the score is approximately the constant $-nI$, so the root $\hat\theta_n$ of the score is approximately $\theta_0 + \frac{S_n(\theta_0)}{nI(\theta_0)}$. The error is a normal variable divided by $nI$, with the variance $\frac{nI}{(nI)^2} = \frac{1}{nI}$.

::: example ex:mle-exponential-asymptotic
For the exponential rate, $\ln f = \ln\lambda - \lambda x$ and $\frac{\partial^2}{\partial\lambda^2} \ln f = -\frac{1}{\lambda^2}$, so $I(\lambda) = \frac{1}{\lambda^2}$. The third derivative is $\frac{2}{\lambda^3}$, bounded near any $\lambda_0 > 0$. So the MLE $\hat\lambda_n = \frac{1}{\bar X_n}$ has $\sqrt n(\hat\lambda_n - \lambda) \to \mathcal N(0, \lambda^2)$. With $n = 50$ and $\lambda = 1$, the standard deviation of $\hat\lambda$ is about $\frac{1}{\sqrt{50}} \approx 0.141$.
:::

Here the exact law is known, which lets us check the approximation. The sum $G = \sum_i X_i$ has the law $\operatorname{Gamma}(n, \lambda)$, and $\hat\lambda = \frac nG$. For $n = 50$ and $\lambda = 1$, the exact mean of $\hat\lambda$ is $\frac{n}{n-1} \approx 1.020$ and the exact standard deviation is $0.147$. @fig:mle-asymptotic compares the exact law of $Z = \sqrt{50}(\hat\lambda - 1)$ with the normal limit.

::: figure fig:mle-asymptotic {fig=p2-mle-asymptotic width=1}
The exact law of $Z = \sqrt{50}\,(\hat\lambda - 1)$ for the MLE of an exponential rate with $\lambda = 1$ and $n = 50$, in bins of width 0.5, computed from the gamma law. The curve is the normal limit $\mathcal N(0, 1)$. The exact law leans to the right.
:::

::: pitfall pit:mle-asymptotic-tails (The normal limit is worst in the tails)
In @fig:mle-asymptotic the centre fits well, but the tails do not. The exact probabilities are $P(Z > 2) = 0.050$ and $P(Z < -2) = 0.006$, against $0.023$ for each in the limit. The total $0.056$ is near the $0.046$ of the limit, but the split between the two sides is wrong. The fit is better on another scale: $\ln \hat\lambda$ is closer to normal than $\hat\lambda$, and the profile likelihood of @sec:mle-standard-errors adapts to the skew.
:::

## Functions of the parameter

By invariance, the MLE of $g(\theta)$ is $g(\hat\theta_n)$. If $g$ has a continuous derivative with $g'(\theta_0) \neq 0$, the [[delta-method|delta method]] (@prop:sdist-delta-method) gives
$$ \sqrt n \, \big( g(\hat\theta_n) - g(\theta_0) \big) \to \mathcal N\Big( 0, \frac{g'(\theta_0)^2}{I(\theta_0)} \Big) . $$
The asymptotic variance is $n$ times the Cramér-Rao bound for $g(\theta)$. For the exponential model and the mean $g(\lambda) = \frac1\lambda$, the formula gives $\frac{\lambda^{-4}}{\lambda^{-2}} = \frac{1}{\lambda^2}$, the exact variance of $\sqrt n \, \bar X_n$.

An asymptotically normal estimator whose asymptotic variance equals $\frac{1}{I(\theta)}$ for every $\theta$ is called asymptotically efficient. The theorem says that the MLE is asymptotically efficient in regular models. The method of moments is not, in general. For the gamma shape the moment estimator has a larger asymptotic variance than the MLE; @exr:mle-gamma-compute measures the gap by simulation.

## Several parameters

For a parameter in $\mathbb R^k$, the same proof with the gradient and the Hessian gives
$$ \sqrt n \, (\hat\theta_n - \theta_0) \to \mathcal N_k\big( 0, I(\theta_0)^{-1} \big) , $$
a normal law in $\mathbb R^k$ with the covariance matrix $I(\theta_0)^{-1}$. For one coordinate $\theta_j$, the asymptotic variance is the diagonal entry $(I^{-1})_{jj}$. This is at least $\frac{1}{I_{jj}}$, the variance we would have if the other coordinates were known. Unknown nuisance parameters cost precision, unless the information matrix is diagonal, as in the normal model of @sec:mle-information.

::: check chk:mle-asymptotic
1. Find the asymptotic variance of the MLE of $p$ from Bernoulli trials, and of the MLE of $\ln\frac{p}{1-p}$.
2. For the Poisson model, find the asymptotic law of $\sqrt n(e^{-\bar X_n} - e^{-\lambda})$.
3. Why does the uniform model on $(0, \theta)$ not satisfy @thm:mle-asymptotic-normal?
:::
