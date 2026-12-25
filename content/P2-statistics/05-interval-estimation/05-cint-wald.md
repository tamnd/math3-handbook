---
title: Large-sample intervals from the likelihood
---

Pivots with an exact law are rare. Chapter 4 gives an approximate one in every regular model: the [[maximum-likelihood-estimator|maximum likelihood estimator]] $\hat\theta_n$ is approximately normal with the variance $\frac{1}{n I(\theta)}$ (@thm:mle-asymptotic-normal). This section turns that fact into intervals, and shows how a change of the parameter can improve them.

::: theorem thm:cint-wald-asymptotic (The Wald interval) {lean="none: rests on thm:mle-asymptotic-normal"}
Assume the conditions of @thm:mle-asymptotic-normal, and let the [[fisher-information|Fisher information]] $I$ be continuous and positive on $\Theta$. Then for every $\theta \in \Theta$,
$$ P_\theta\Bigl( \hat\theta_n - \frac{z_{\alpha/2}}{\sqrt{n I(\hat\theta_n)}} \le \theta \le \hat\theta_n + \frac{z_{\alpha/2}}{\sqrt{n I(\hat\theta_n)}} \Bigr) \to 1 - \alpha \quad (n \to \infty) . $$
The same holds with the observed information $J_n(\hat\theta_n)$ in place of $n I(\hat\theta_n)$ when $\frac{J_n(\hat\theta_n)}{n} \to I(\theta)$ in probability.
:::

::: proof
By @thm:mle-asymptotic-normal, $\sqrt{n I(\theta)}(\hat\theta_n - \theta)$ tends in law to $\mathcal N(0, 1)$. The estimator is consistent and $I$ is continuous and positive, so $\sqrt{I(\hat\theta_n) / I(\theta)} \to 1$ in probability. By Slutsky's theorem (@thm:sdist-slutsky), the product $Z_n = \sqrt{n I(\hat\theta_n)} (\hat\theta_n - \theta)$ tends in law to $\mathcal N(0, 1)$. The event in the statement is $\{|Z_n| \le z_{\alpha/2}\}$. The normal distribution function is continuous, so its probability tends to $\Phi(z_{\alpha/2}) - \Phi(-z_{\alpha/2}) = 1 - \alpha$ by @def:convergence-in-distribution. The proof with $J_n$ is the same.
:::

The interval $\hat\theta_n \pm z_{\alpha/2} \operatorname{se}$, with a standard error from the information, is the Wald interval of a general model. For the binomial model, $I(p) = \frac{1}{p(1-p)}$, and it is the interval of @sec:cint-proportion. The theorem promises the level only in the limit, and that section showed how slow the limit can be.

::: example ex:cint-horse-kicks (The horse kicks)
The 200 corps-years of Bortkiewicz have the mean $\bar x = 0.61$ deaths (@ex:desc-horse-kicks). In the Poisson model, $\hat\lambda = \bar x$ and $I(\lambda) = \frac1\lambda$, so the standard error is $\sqrt{\frac{0.61}{200}} = 0.0552$. The 95 percent Wald interval is $0.61 \pm 0.108 = [0.502, 0.718]$ deaths per corps-year.
:::

## Functions of the parameter

To estimate $g(\theta)$ for a differentiable $g$ with $g'(\theta) \ne 0$, use the [[delta-method|delta method]] (@prop:sdist-delta-method). The maximum likelihood estimator of $g(\theta)$ is $g(\hat\theta_n)$, by invariance, and its standard error is $\lvert g'(\hat\theta_n) \rvert \operatorname{se}$. The interval
$$ g(\hat\theta_n) \pm z_{\alpha/2} \lvert g'(\hat\theta_n) \rvert \operatorname{se} $$
has the asymptotic level $1 - \alpha$, by the argument of @thm:cint-wald-asymptotic.

::: example ex:cint-no-death (A year without a death)
For the horse kicks, the probability of a corps-year with no death is $g(\lambda) = e^{-\lambda}$. Its estimate is $e^{-0.61} = 0.543$, with the standard error $e^{-0.61} \cdot 0.0552 = 0.0300$. The 95 percent interval is $[0.485, 0.602]$. The observed fraction, 109 of 200, is 0.545, close to the model's value.
:::

## Variance-stabilizing transformations

In the Wald interval the standard error is estimated, and the estimate is poor where the variance changes fast with $\theta$. A change of the parameter can make the variance constant, so that nothing is estimated.

::: proposition prop:cint-variance-stabilizing (Stabilizing the variance)
Let $\sqrt n(\hat\theta_n - \theta) \to \mathcal N(0, v(\theta))$ in law for every $\theta$, with $v$ continuous and positive. Let $g$ satisfy $g'(\theta) = \frac{1}{\sqrt{v(\theta)}}$. Then $\sqrt n\bigl(g(\hat\theta_n) - g(\theta)\bigr) \to \mathcal N(0, 1)$, and
$$ \Bigl\{ \theta : \lvert g(\hat\theta_n) - g(\theta) \rvert \le \frac{z_{\alpha/2}}{\sqrt n} \Bigr\} $$
is a confidence set with the asymptotic level $1 - \alpha$.
:::

::: proof
By the delta method, the limit law is $\mathcal N(0, g'(\theta)^2 v(\theta)) = \mathcal N(0, 1)$. The variable $\sqrt n\bigl(g(\hat\theta_n) - g(\theta)\bigr)$ is then an approximate pivot, and the probability of the event tends to $1 - \alpha$ as in @thm:cint-wald-asymptotic. Since $g$ is strictly increasing, the set is the interval with the ends $g^{-1}\bigl(g(\hat\theta_n) \pm \frac{z_{\alpha/2}}{\sqrt n}\bigr)$, cut to the range of $g$.
:::

::: lean prop:cint-variance-stabilizing
:::

A map $g$ with this property is a **variance-stabilizing transformation**. Two cases are classical.

- For a Poisson mean, $v(\lambda) = \lambda$ and $g(\lambda) = 2\sqrt\lambda$. The interval is $\bigl(\sqrt{\bar X} \pm \frac{z_{\alpha/2}}{2\sqrt n}\bigr)^2$. For the horse kicks it is $(0.781 \pm 0.069)^2 = [0.507, 0.723]$, shifted a little to the right of the Wald interval.
- For a proportion, $v(p) = p(1 - p)$ and $g(p) = \arcsin\sqrt p$, since $\frac{d}{dp} \arcsin\sqrt p = \frac{1}{2\sqrt{p(1-p)}}$; the constant factor $\frac12$ only rescales. The interval for $\arcsin\sqrt p$ is $\arcsin\sqrt{\hat p} \pm \frac{z_{\alpha/2}}{2\sqrt n}$. For Minh's seeds it gives $p \in [0.162, 0.567]$, and it never leaves $[0, 1]$.

@fig:cint-stabilize shows the effect on the binomial law for $n = 30$. The standard deviation of $\hat p$ varies from 0 to 0.091, while that of $\arcsin\sqrt{\hat p}$ stays near $\frac{1}{2\sqrt{30}} = 0.091$ for most $p$.

::: figure fig:cint-stabilize {fig=p2-cint-stabilize width=1}
The exact standard deviations of $\hat p$ (muted) and of $\arcsin\sqrt{\hat p}$ (accent) for $n = 30$, against $p$. The first is $\sqrt{p(1-p)/30}$, largest at $p = \frac12$. The second stays close to the dashed line $\frac{1}{2\sqrt{30}} = 0.091$ except near the ends.
:::

::: check chk:cint-wald
1. A sample of 50 exponential waiting times has the mean 2.4 minutes. Give the 95 percent Wald interval for the rate $\lambda$, with $I(\lambda) = \frac{1}{\lambda^2}$.
2. Find the variance-stabilizing transformation for the exponential rate.
3. Use it to give a 95 percent interval for $\lambda$ from the same data.
:::
