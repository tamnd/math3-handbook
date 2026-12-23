---
title: Maximum likelihood estimators
---

The likelihood ranks the values of the parameter by how well they explain the data. The best value in that ranking is the natural estimate. R. A. Fisher introduced this method in 1922 [@fisher1922; @aldrich1997], and it is now the default method of estimation in most of statistics.

## Definition

::: definition def:mle-mle (Maximum likelihood estimator)
Let $L_n$ be the likelihood of a model with the parameter space $\Theta$. A **maximum likelihood estimate** is a value $\hat\theta \in \Theta$ with
$$ L_n(\hat\theta) = \sup_{\theta \in \Theta} L_n(\theta) . $$
When such a value exists for every possible sample and is chosen by a fixed rule $\hat\theta = t(x)$, the [[estimator]] $\hat\theta_n = t(X)$ is a **maximum likelihood estimator** of $\theta$, or MLE.
:::

::: lean def:mle-mle
:::

The definition asks for a global maximum. It does not say that the maximum exists or that it is unique. Both can fail, and @pit:mle-may-not-exist shows how. When $\Theta$ is an open set, $\ell_n$ is differentiable and $\hat\theta$ is an interior maximum, the gradient of $\ell_n$ vanishes at $\hat\theta$. This gives the likelihood equations $\nabla \ell_n(\theta) = 0$. A solution of these equations is a [[critical-point|critical point]]. It is the MLE only if it is a global maximum, which we check separately.

::: example ex:mle-bernoulli
Let $x_1, \dots, x_n$ be Bernoulli observations with $s = \sum x_i$ successes and $0 < s < n$. Then $\ell_n(p) = s \ln p + (n - s)\ln(1 - p)$ on $(0, 1)$, and
$$ \ell_n'(p) = \frac{s}{p} - \frac{n - s}{1 - p} , \qquad \ell_n''(p) = -\frac{s}{p^2} - \frac{n - s}{(1-p)^2} < 0 . $$
The derivative vanishes at $\hat p = \frac sn$. The second derivative is negative everywhere, so $\ell_n$ is strictly concave and $\hat p$ is its only maximum. When $s = 0$, $L_n(p) = (1-p)^n$ is largest at $p = 0$, and when $s = n$ it is largest at $p = 1$. In all cases $\hat p = \bar x$. For the seeds, $\hat p = \frac{7}{20} = 0.35$.
:::

The same steps give the MLE in the Poisson and the exponential models. For Poisson counts, $\ell_n(\lambda) = \sum x_i \ln \lambda - n\lambda + c$, with $c$ free of $\lambda$, and $\hat\lambda = \bar x$. For the call times of @ex:mle-exponential-likelihood, $\ell_5(\lambda) = 5 \ln \lambda - 6.5 \lambda$ has the derivative $\frac{5}{\lambda} - 6.5$, so $\hat\lambda = \frac{5}{6.5} \approx 0.77$ calls a minute. In general the MLE of an exponential rate is $\frac{1}{\bar t}$.

## Two parameters

::: example ex:mle-normal
Sara weighs ten bags of rice from one shop, in kilograms: 12.1, 9.8, 11.4, 10.6, 13.0, 8.9, 11.9, 10.2, 12.6 and 10.5. Model them as a sample from $\mathcal N(\mu, \sigma^2)$ (@def:normal-law) with both parameters unknown. With $W = \sum_i (x_i - \bar x)^2$ and the identity $\sum_i (x_i - \mu)^2 = W + n(\bar x - \mu)^2$,
$$ \ell_n(\mu, \sigma) = -n \ln \sigma - \frac{W + n(\bar x - \mu)^2}{2\sigma^2} - \frac n2 \ln(2\pi) . $$
For each fixed $\sigma$, the term $n(\bar x - \mu)^2$ is smallest at $\mu = \bar x$, so $\hat\mu = \bar x$. Then $-n\ln\sigma - \frac{W}{2\sigma^2}$ has the derivative $-\frac n\sigma + \frac{W}{\sigma^3}$, which is positive for $\sigma^2 < \frac Wn$ and negative after. So
$$ \hat\mu = \bar x , \qquad \hat\sigma^2 = \frac Wn = \frac1n \sum_{i=1}^n (x_i - \bar x)^2 . $$
For Sara's data, $\bar x = 11.1$, $W = 15.54$, $\hat\sigma^2 = 1.554$ and $\hat\sigma \approx 1.247$.
:::

@fig:mle-normal-surface draws the log-likelihood as a contour map. The MLE of the variance is the biased estimator $\hat\sigma_n^2$ of Chapter 3, not the sample variance $S^2 = \frac{W}{n-1}$. The MLE has no duty to be unbiased. The [[hessian-matrix|Hessian]] at the maximum is the diagonal matrix with entries $-\frac{n}{\hat\sigma^2}$ and $-\frac{2n}{\hat\sigma^2}$ in the coordinates $(\mu, \sigma)$ (@exr:mle-normal-hessian), so the second derivative test confirms a strict local maximum (@thm:second-derivative-test-rn).

::: figure fig:mle-normal-surface {fig=p2-mle-normal-surface width=1}
Contours of the normal log-likelihood $\ell(\mu, \sigma)$ for Sara's ten weights, at $0.5$, $2$ and $4.5$ below the maximum. The maximum is at $(\bar x, \hat\sigma) = (11.1, 1.247)$. The contours are wider above than below, since a large $\sigma$ explains the data better than a small one.
:::

## A maximum at the boundary

::: example ex:mle-uniform
Tom draws five numbers from the uniform law on $(0, \theta)$ (@def:uniform-law): 2.1, 4.7, 0.8, 3.9 and 3.2. The density is $\frac1\theta$ on $(0, \theta)$, so
$$ L_5(\theta) = \prod_{i=1}^5 \frac{1}{\theta} \, 1\{x_i < \theta\} = \theta^{-5} \, 1\{\theta > \max_i x_i\} . $$
The likelihood is 0 for $\theta \le 4.7$, because then the value 4.7 is impossible, and it decreases for $\theta > 4.7$. Its supremum is the limit at $\theta = 4.7$. If we take the density on the closed interval $[0, \theta]$, the supremum is attained, and $\hat\theta = \max_i x_i = 4.7$.
:::

@fig:mle-uniform shows why calculus fails here. The derivative of $L_5$ is never 0, and the maximum sits at the point where $L_5$ jumps. The MLE $\max_i X_i$ is biased low, since it can never exceed $\theta$. Chapter 3 corrected it to $\frac{n+1}{n} \max_i X_i$ (@prop:pest-uniform-max).

::: figure fig:mle-uniform {fig=p2-mle-uniform width=1}
The likelihood of $\theta$ for five draws from the uniform law on $(0, \theta)$, times $10^3$. It is 0 to the left of the largest value 4.7, jumps there and then falls. The maximum is at the jump, where the derivative is not 0.
:::

## Functions of the parameter

We often want a function of the parameter, such as the probability $e^{-\lambda}$ of no event in a Poisson model, or the standard deviation $\sigma$ instead of the variance. The MLE handles these at no extra cost. For a map $g$ that is not one to one, define the induced likelihood of a value $\gamma$ as $L^*(\gamma) = \sup\{ L_n(\theta) : g(\theta) = \gamma \}$, and call a maximizer of $L^*$ an MLE of $\gamma = g(\theta)$.

::: proposition prop:mle-invariance (Invariance)
If $\hat\theta$ is an MLE of $\theta$, then $g(\hat\theta)$ is an MLE of $g(\theta)$, for any function $g$ on $\Theta$.
:::

::: proof
Let $\hat\gamma = g(\hat\theta)$. For any value $\gamma$, each $\theta$ with $g(\theta) = \gamma$ has $L_n(\theta) \le L_n(\hat\theta)$, so $L^*(\gamma) \le L_n(\hat\theta)$. And $\hat\theta$ is one of the $\theta$ with $g(\theta) = \hat\gamma$, so $L^*(\hat\gamma) \ge L_n(\hat\theta)$. Thus $L^*(\hat\gamma) = L_n(\hat\theta) \ge L^*(\gamma)$ for every $\gamma$.
:::

::: lean prop:mle-invariance
:::

So the MLE of $\sigma$ in @ex:mle-normal is $\sqrt{\hat\sigma^2} \approx 1.247$, and the MLE of the probability of no call in a minute, in @ex:mle-exponential-likelihood, is $e^{-\hat\lambda} = e^{-0.77} \approx 0.46$. Unbiased estimators have no such rule, as Chapter 3 showed for $S$ and $\sigma$ (@pit:pest-bias-not-invariant).

## Exponential families

In an [[exponential-family|exponential family]] the likelihood equation has a simple form.

::: proposition prop:mle-expfam (MLE in an exponential family)
Let $f(x; \eta) = h(x) \exp(\eta \, T(x) - A(\eta))$ be a one-parameter family in natural form (@def:pest-exponential-family), with the natural parameter space an open interval $N$. For a sample $x_1, \dots, x_n$, the log-likelihood $\ell_n$ is concave on $N$. A point $\hat\eta \in N$ is an MLE if and only if
$$ A'(\hat\eta) = \frac1n \sum_{i=1}^n T(x_i) , $$
that is, if the mean of $T$ under $\hat\eta$ equals the sample mean of $T$.
:::

::: proof
Up to a constant, $\ell_n(\eta) = \eta \sum_i T(x_i) - n A(\eta)$. By @prop:pest-expfam-moments, $A''(\eta) = \operatorname{Var}_\eta T \ge 0$, so $\ell_n'' = -nA'' \le 0$ and $\ell_n$ is concave. A concave differentiable function on an open interval has a maximum at $\hat\eta$ exactly when its derivative is 0 there, and $\ell_n'(\eta) = \sum_i T(x_i) - nA'(\eta)$. By @prop:pest-expfam-moments again, $A'(\eta) = E_\eta T$.
:::

::: lean prop:mle-expfam
:::

The equation $E_{\hat\eta} T = \bar T$ is the equation of the [[method-of-moments|method of moments]] for the statistic $T$. So in an exponential family, the MLE and the moment estimator based on $T$ agree. For the Poisson law, $T(x) = x$ and the equation is $\lambda = \bar x$. The equation may have no solution, as the next pitfall shows.

::: pitfall pit:mle-may-not-exist (The maximum may not exist)
Write the Bernoulli model with the natural parameter $\eta = \ln \frac{p}{1-p}$ in $\mathbb R$. If all $n$ trials fail, $L_n = (1 + e^\eta)^{-n}$ increases as $\eta \to -\infty$ and has no maximum in $\mathbb R$. The equation $A'(\eta) = 0$ has no solution, since $A'(\eta) = \frac{e^\eta}{1 + e^\eta} > 0$. With small samples and rare events this happens often. A worse case is a mixture of two normal laws with unknown variances: centre one component at $x_1$, and let its standard deviation tend to 0. The likelihood tends to $\infty$, so no MLE exists. Check that a maximum exists before you trust a program that reports one.
:::

::: check chk:mle-estimators
1. Find the MLE of $\lambda$ for Kenji's counts 2, 0, 3, 1, and the MLE of the probability $e^{-\lambda}$ of a minute with no car.
2. For a normal sample with the known mean 0, find the MLE of $\sigma^2$.
3. Tom's five numbers are said to be uniform on $(\theta, 2\theta)$. Write the likelihood and find the MLE.
:::
