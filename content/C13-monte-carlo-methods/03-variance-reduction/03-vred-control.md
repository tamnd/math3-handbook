---
title: Control variates
---

Suppose we know the mean of a second function $h$ that moves with $f$. Then the error of the sample mean of $h$ is visible, and we can subtract a multiple of it from the estimate of $\theta$. In @sec:vred-opening this removed 98% of the variance of $e^U$.

::: definition def:vred-control-variate (Control variate) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Let $X_1, \dots, X_n$ be independent with the law $\pi$, let $f, h \in L^2(\pi)$, and suppose that we know $\mu_h = \pi(h)$. Then $h$ is a **control variate** for $f$, and for each real $\beta$ the control estimator is

$$ \hat{\theta}_\beta = \frac{1}{n} \sum_{i=1}^{n} \big( f(X_i) - \beta (h(X_i) - \mu_h) \big) = \bar{f} - \beta (\bar{h} - \mu_h) . $$

With $m$ controls $h = (h_1, \dots, h_m)$ with known means $\mu_h \in \mathbb{R}^m$, and $\beta \in \mathbb{R}^m$, it is $\bar{f} - \beta^{\top} (\bar{h} - \mu_h)$.
:::

For a fixed $\beta$ the estimator is the crude estimator of the function $f - \beta(h - \mu_h)$, which has the mean $\theta$. So it is unbiased, with the variance $\operatorname{Var}(f - \beta h)/n$.

## The best coefficient

::: proposition prop:vred-control-optimal (The best coefficient) {lean="none: elementary; not stated in Mathlib"}
Let $\sigma^2 = \operatorname{Var} f(X_1)$.

1. One control with $\operatorname{Var} h > 0$. The variance of $\hat{\theta}_\beta$ is smallest at $\beta^* = \operatorname{Cov}(f, h)/\operatorname{Var} h$, and then it is $(1 - \rho^2)\sigma^2/n$, where $\rho$ is the correlation of $f(X_1)$ and $h(X_1)$.
2. Several controls with an invertible covariance matrix $\Sigma_h$ of $h(X_1)$. Let $c = \operatorname{Cov}(h(X_1), f(X_1)) \in \mathbb{R}^m$. The variance is smallest at $\beta^* = \Sigma_h^{-1} c$, and then it is $(1 - R^2)\sigma^2/n$ with $R^2 = c^{\top} \Sigma_h^{-1} c/\sigma^2$.
:::

::: proof
By @prop:jd-covariance-rules, $\operatorname{Var}(f - \beta^{\top} h) = \sigma^2 - 2\beta^{\top} c + \beta^{\top} \Sigma_h \beta$. The matrix $\Sigma_h$ is a covariance matrix, so it is symmetric and positive semidefinite, and here it is invertible, so it is positive definite. Complete the square:

$$ \sigma^2 - 2\beta^{\top} c + \beta^{\top} \Sigma_h \beta = \sigma^2 - c^{\top} \Sigma_h^{-1} c + (\beta - \Sigma_h^{-1} c)^{\top} \Sigma_h (\beta - \Sigma_h^{-1} c) . $$

The last term is $\ge 0$, with equality only at $\beta = \Sigma_h^{-1} c$. This is part 2. Part 1 is the case $m = 1$, where $\Sigma_h = \operatorname{Var} h$ and $c^2/(\sigma^2 \operatorname{Var} h) = \rho^2$.
:::

The number $R^2$ is the squared multiple correlation of $f$ with $h_1, \dots, h_m$, and @exr:vred-multiple-r2 shows that it is the largest squared correlation of $f$ with a linear combination of the controls. The coefficient $\beta^*$ is the slope of the least squares line of $f(X)$ on $h(X)$, taken over the whole law $\pi$. A good control is a cheap function with a known mean that is close to an affine function of $f$.

## A call option

Let $Z$ be standard normal and let $S_T = S_0 \exp((r - v^2/2)T + v\sqrt{T} Z)$ be the price of a stock at the time $T$, with $S_0 = 100$, the rate $r = 0.05$, the volatility $v = 0.2$ and $T = 1$. The discounted payoff of a call with the strike $K = 100$ is $f = e^{-rT} \max(S_T - K, 0)$, and its mean $\theta$ is the price of the call. The discounted stock $h = e^{-rT} S_T$ has the known mean $S_0$, because $\mathbb{E} e^{aZ} = e^{a^2/2}$ for real $a$.

The program computes the moments by Simpson's rule against the normal law on $[-12, 12]$:

$$ \begin{aligned} \theta &= 10.4506 , & \operatorname{Var} f &= 216.661 , & \operatorname{Var} h &= 408.108 , \\ \operatorname{Cov}(f, h) &= 274.907 , & \beta^* &= 0.6736 , & \rho^2 &= 0.8547 . \end{aligned} $$

So the best control leaves $(1 - \rho^2)\operatorname{Var} f = 31.479$ of the variance $216.661$, a gain of 6.9. The payoff is 0 for about half of the values of $Z$, and there it does not follow $h$ at all. This limits $\rho^2$. @fig:vred-control shows a sample.

::: figure fig:vred-control {fig=c13-vred-control width=0.55}
Three hundred pairs $(h, f)$ for the call, from standard normal values with NumPy's generator and the seed 3500. On the left, 149 payoffs are 0. The line is the least squares line of the sample, with the slope $0.694$; the exact slope $\beta^*$ is $0.6736$. The dashed vertical line marks the known mean $\mathbb{E} h = 100$.
:::

## The coefficient from the sample

In practice $\operatorname{Cov}(f, h)$ is not known, and we estimate $\beta^*$ from the same sample. With $f_i = f(X_i)$ and $h_i = h(X_i)$, let

$$ S_{fh} = \frac{1}{n} \sum_{i=1}^{n} (f_i - \bar{f})(h_i - \bar{h}) , \qquad S_{hh} = \frac{1}{n} \sum_{i=1}^{n} (h_i - \bar{h})^2 , $$

and $\hat{\beta} = S_{fh}/S_{hh}$ when $S_{hh} > 0$, and $\hat{\beta} = 0$ otherwise. This is the least squares slope. The estimator $\hat{\theta}_{\hat{\beta}} = \bar{f} - \hat{\beta}(\bar{h} - \mu_h)$ is no longer unbiased, since $\hat{\beta}$ depends on $\bar{h}$. But it has the same variance as the best fixed $\beta$ in the limit.

```go file=examples/C13/varred/varred.go region=control
fbar, hbar, sfh, shh := moments(f, h, d, n, r)
if shh > 0 {
    beta = sfh / shh
}
return fbar - beta*(hbar-mh), beta
```

::: theorem thm:vred-control-estimated (The estimated coefficient costs nothing in the limit) {lean="none: not in Mathlib; the strong law it uses is ProbabilityTheory.strong_law_ae"}
Let $X_1, X_2, \dots$ be independent with the law $\pi$, let $\sigma^2 = \operatorname{Var} f(X_1) < \infty$, $\pi(h^2) < \infty$ and $\operatorname{Var} h(X_1) > 0$. Then $\hat{\beta} \to \beta^*$ almost surely, and

$$ \sqrt{n} \, (\hat{\theta}_{\hat{\beta}} - \theta) \Rightarrow N(0, (1 - \rho^2)\sigma^2) . $$
:::

::: proof
Let $a_i = f_i - \theta$ and $b_i = h_i - \mu_h$, with sample means $\bar{a}$ and $\bar{b}$.

*The coefficient.* We have $S_{fh} = \frac{1}{n}\sum_i a_i b_i - \bar{a}\bar{b}$ and $S_{hh} = \frac{1}{n}\sum_i b_i^2 - \bar{b}^2$. Here $\sigma^2 < \infty$ and $\pi(h^2) < \infty$ give $\mathbb{E}\lvert a_1 b_1 \rvert \le (\mathbb{E} a_1^2 \, \mathbb{E} b_1^2)^{1/2} < \infty$ by the Cauchy-Schwarz inequality. So the strong law (@prop:slaw-iid-truncation) applies to $a_i b_i$, $b_i^2$, $a_i$ and $b_i$, and almost surely $S_{fh} \to \operatorname{Cov}(f, h)$ and $S_{hh} \to \operatorname{Var} h$. Since $\operatorname{Var} h > 0$, almost surely $S_{hh} > 0$ for all large $n$, and $\hat{\beta} \to \beta^*$.

*The split.* Write

$$ \sqrt{n} \, (\hat{\theta}_{\hat{\beta}} - \theta) = \sqrt{n} \, (\bar{a} - \beta^* \bar{b}) - (\hat{\beta} - \beta^*) \sqrt{n} \, \bar{b} = A_n - C_n B_n . $$

The variables $a_i - \beta^* b_i$ are independent, with the mean 0 and the variance $(1 - \rho^2)\sigma^2$ by @prop:vred-control-optimal. If this variance is positive, the central limit theorem (@thm:chf-clt) gives $A_n \Rightarrow N(0, (1 - \rho^2)\sigma^2)$. If it is 0, then $A_n = 0$ almost surely, and the limit is the point mass at 0, which is $N(0, 0)$.

*The remainder.* Here $0 < \operatorname{Var} h < \infty$, so $B_n = \sqrt{n}\,\bar{b} \Rightarrow N(0, \operatorname{Var} h)$ by @thm:chf-clt. Also $C_n \to 0$ almost surely, so in probability. By Slutsky's lemma (@thm:wconv-slutsky), $C_n B_n \Rightarrow 0$. Convergence in law to a constant gives convergence in probability. Indeed, for $\varepsilon > 0$ let $\varphi(w) = \max(0, 1 - \lvert w \rvert/\varepsilon)$. It is bounded and Lipschitz, with $1 - \varphi(w) = 1$ for $\lvert w \rvert \ge \varepsilon$. So by @thm:wconv-portmanteau,

$$ \mathbb{P}(\lvert C_n B_n \rvert \ge \varepsilon) \le \mathbb{E}[1 - \varphi(C_n B_n)] \to 1 - \varphi(0) = 0 . $$

*The end.* Slutsky's lemma once more, for $A_n$ and $-C_n B_n \to 0$ in probability, gives the claim.
:::

The proof uses $\sigma^2 < \infty$ twice: for the central limit theorem of $A_n$, and for the integrability of $a_1 b_1$ in the strong law. It uses $\operatorname{Var} h > 0$ for the limit of $\hat{\beta}$; if $\operatorname{Var} h = 0$, then $h$ is constant almost surely and gives no information.

For $m$ controls with an invertible $\Sigma_h$, let $\hat{\beta} = S_{hh}^{-1} S_{hf}$ with the sample covariance matrix $S_{hh}$ and the vector $S_{hf}$, and $\hat{\beta} = 0$ when $S_{hh}$ is singular. The same steps give $\hat{\beta} \to \Sigma_h^{-1} c$ almost surely and $\sqrt{n}(\hat{\theta}_{\hat{\beta}} - \theta) \Rightarrow N(0, (1 - R^2)\sigma^2)$. The only new points are these: the strong law for each entry of $S_{hh}$ and $S_{hf}$, the continuity of the matrix inverse at the invertible $\Sigma_h$, and the multivariate central limit theorem (@thm:lind-multivariate) for $\sqrt{n}\,\bar{b} \in \mathbb{R}^m$. We do not write out this case.

## The bias for small n

The theorem is a limit. For a small $n$ the estimated $\hat{\beta}$ adds a bias of order $1/n$. For the call, the program ran $20\,000$ estimates for each $n$, with the seeds $(5, n)$.

| $n$ | mean of $\hat{\theta}_{\hat{\beta}}$ | bias | $n \operatorname{Var} \hat{\theta}_{\hat{\beta}}$ |
| --- | --- | --- | --- |
| 10 | $9.6088 \pm 0.0151$ | $-0.842 \pm 0.015$ | $45.53 \pm 0.52$ |
| 100 | $10.3758 \pm 0.0040$ | $-0.075 \pm 0.004$ | $32.20 \pm 0.32$ |
| 1000 | $10.4460 \pm 0.0013$ | $-0.0046 \pm 0.0013$ | $31.84 \pm 0.31$ |

At $n = 10$ the bias is about 40% of the standard deviation $\sqrt{4.553} = 2.13$ of one estimate. The cause is that $\hat{\beta}$ from ten points is poor, and it is correlated with $\bar{h}$. At $n = 1000$ the bias is small and $n\operatorname{Var}$ is close to the limit 31.479. @sec:vred-compare proves a bias bound of order $1/n$ for a version of $\hat{\beta}$ with a floor.

::: check chk:vred-control

1. For $f(x) = e^x$ and $h(x) = x$ on $[0, 1]$, what share of the variance does the best control remove?
2. Why is $\hat{\theta}_\beta$ unbiased for a fixed $\beta$, but $\hat{\theta}_{\hat{\beta}}$ in general not?
3. What does the estimator give for the control $h = f$? Why is this control of no use?
:::
