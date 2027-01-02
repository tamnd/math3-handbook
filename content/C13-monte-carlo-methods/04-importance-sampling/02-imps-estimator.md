---
title: The estimator
---

@sec:imps-opening drew from one law and corrected by a ratio of densities. This section states the method in general, proves that it is unbiased, computes its variance, and finds the proposal with the least variance.

Throughout the chapter, $\pi$ and $q$ are probability densities on a measurable space $E$ with respect to a reference measure $\lambda$, Lebesgue measure on $\mathbb{R}^d$ unless we say otherwise. The function $f$ is measurable with $\pi(\lvert f \rvert) = \int \lvert f \rvert \pi \, d\lambda < \infty$, and $\theta = \pi(f)$. We call $\pi$ the target and $q$ the proposal.

## Weights and the estimator

::: definition def:imps-importance-weight (Importance weight) {lean="none: on the set q > 0 the weight is a version of MeasureTheory.Measure.rnDeriv; Mathlib has no name for importance sampling"}
The **importance weight** of $\pi$ with respect to $q$ is the function $w(x) = \pi(x)/q(x)$ where $q(x) > 0$, and $w(x) = 0$ where $q(x) = 0$.
:::

Where $q > 0$ wherever $\pi > 0$, the target law has the density $w$ with respect to the proposal law: $w$ is the [[radon-nikodym-derivative|Radon-Nikodym derivative]] $d\pi/dq$ (@thm:radn-radon-nikodym). The value of $w$ where $q = 0$ does not matter, since the proposal never draws such points.

::: definition def:imps-estimator (Importance sampling estimator) {lean="none: Mathlib has no name for this estimator"}
Let $X_1, X_2, \dots$ be independent with the density $q$. The **importance sampling estimator** of $\theta = \pi(f)$ from $n$ samples is

$$ \hat{\theta}_n = \frac{1}{n} \sum_{i=1}^{n} w(X_i) f(X_i) . $$
:::

In the program the loop is three lines. Here `draw` returns one sample from $q$ and `acc` keeps the mean and the variance of the terms by Welford's update of @sec:mcin-sequential.

```go file=examples/C13/impsamp/impsamp.go region=plain
for range n {
    x := draw()
    acc.Add(w(x) * f(x))
}
```

P1 met this estimator in @exr:sim-importance. The next proposition gives the condition on $q$ and the variance.

::: proposition prop:imps-unbiased (The estimator is unbiased) {lean="none: the change of measure is MeasureTheory.integral_toReal_rnDeriv_mul; the estimator is not in Mathlib"}
Let $q(x) > 0$ for $\lambda$-almost every $x$ with $f(x)\pi(x) \ne 0$.

1. $\mathbb{E}[w(X_1) f(X_1)] = \theta$. So $\hat{\theta}_n$ is unbiased, and $\hat{\theta}_n \to \theta$ almost surely.
2. If $\int_{\{q > 0\}} f^2 \pi^2/q \, d\lambda < \infty$, then

   $$ \operatorname{Var} \hat{\theta}_n = \frac{\sigma_q^2}{n} , \qquad \sigma_q^2 = \int_{\{q > 0\}} \frac{f^2 \pi^2}{q} \, d\lambda - \theta^2 . $$ {#eq:imps-variance}
:::

::: proof
Let $Y_i = w(X_i) f(X_i)$. The $Y_i$ are independent and have one law, since each is the same function of one $X_i$.

1. Let $N = \{q > 0\}$. The density of $X_1$ is $q$, so

   $$ \mathbb{E} \lvert Y_1 \rvert = \int_N \frac{\pi}{q} \lvert f \rvert q \, d\lambda = \int_N \lvert f \rvert \pi \, d\lambda \le \pi(\lvert f \rvert) < \infty . $$

   The same computation without the absolute values gives $\mathbb{E} Y_1 = \int_N f \pi \, d\lambda$. By the hypothesis, $f\pi = 0$ almost everywhere on the complement of $N$, so this integral is $\int f \pi \, d\lambda = \theta$. By linearity $\mathbb{E} \hat{\theta}_n = \theta$. The strong law (@prop:mcin-consistency, part 1, for the law $q$ and the function $wf$) gives $\hat{\theta}_n \to \theta$ almost surely.
2. Now $\mathbb{E} Y_1^2 = \int_N (\pi/q)^2 f^2 q \, d\lambda = \int_N f^2 \pi^2/q \, d\lambda < \infty$. So $\operatorname{Var} Y_1 = \mathbb{E} Y_1^2 - \theta^2 = \sigma_q^2$, and part 2 of @prop:mcin-consistency gives $\operatorname{Var} \hat{\theta}_n = \sigma_q^2/n$.
:::

The crude estimator is the case $q = \pi$, with $w = 1$ and $\sigma_q^2 = \sigma^2$. The variance @eq:imps-variance can be smaller than $\sigma^2$, as in @sec:imps-opening, or larger, or infinite. The integral $\int f^2 \pi^2/q \, d\lambda$ is finite only when $q$ does not fall much faster than $\lvert f \rvert \pi$. So a proposal needs tails at least as heavy as the target, where $f$ is not small. @fig:imps-weights shows the two cases for the target $\mathcal{N}(0, 1)$.

::: figure fig:imps-weights {fig=c13-imps-weights width=0.85}
The weight $w = \pi/q$ for the target $\pi = \mathcal{N}(0, 1)$, on a log scale. For the proposal $q = \mathcal{N}(0, 2)$ the weight is $\sqrt{2}\, e^{-x^2/4} \le \sqrt{2}$. For the proposal $q = \mathcal{N}(0, 0.4)$ the weight is $\sqrt{0.4}\, e^{3x^2/4}$, and it grows without bound in the tails. The dashed line is $w = 1$.
:::

::: pitfall pit:imps-support (A proposal that misses part of the support)
If $q = 0$ on a set where $f\pi \ne 0$, the estimator still converges, but to $\int_{\{q > 0\}} f\pi \, d\lambda$. No sample shows the error, since no sample falls in the missed set. Check the support of $q$ by analysis, not by a run.
:::

## The best proposal

Which $q$ makes $\sigma_q^2$ least? The answer follows from the inequality of Cauchy and Schwarz.

::: proposition prop:imps-zero-variance (The optimal importance density) {lean="none: not in Mathlib; the Cauchy-Schwarz step is the case p = q = 2 of ENNReal.lintegral_mul_le_Lp_mul_Lq"}
Let $\pi(\lvert f \rvert) > 0$, and let $q$ satisfy the hypothesis of @prop:imps-unbiased. Then

$$ \int_{\{q > 0\}} \frac{f^2 \pi^2}{q} \, d\lambda \ge \big( \pi(\lvert f \rvert) \big)^2 , $$

with equality for the density $q^*(x) = \lvert f(x) \rvert \pi(x)/\pi(\lvert f \rvert)$. So the least variance of one term is $\sigma_{q^*}^2 = (\pi(\lvert f \rvert))^2 - \theta^2$. It is $0$ when $f \ge 0$.
:::

::: proof
Let $N = \{q > 0\}$. By the hypothesis, $\lvert f \rvert \pi = 0$ almost everywhere off $N$. By the inequality of Cauchy and Schwarz,

$$ \pi(\lvert f \rvert) = \int_N \frac{\lvert f \rvert \pi}{\sqrt{q}} \sqrt{q} \, d\lambda \le \Big( \int_N \frac{f^2 \pi^2}{q} \, d\lambda \Big)^{1/2} \Big( \int_N q \, d\lambda \Big)^{1/2} . $$

The last factor is at most 1, and squaring gives the inequality. The density $q^*$ is positive exactly where $f\pi \ne 0$, so it satisfies the hypothesis. On $\{q^* > 0\}$, $f^2\pi^2/q^* = \lvert f \rvert \pi \cdot \pi(\lvert f \rvert)$, and its integral is $(\pi(\lvert f \rvert))^2$. Subtract $\theta^2$ to get $\sigma_{q^*}^2$. If $f \ge 0$, then $\pi(\lvert f \rvert) = \theta$ and $\sigma_{q^*}^2 = 0$.
:::

We call $q^*$ the **optimal importance density**. For $f \ge 0$ every term $w(X_i) f(X_i) = \pi(f)$ is the same number, so one sample gives the exact answer. But $q^*$ contains the unknown $\pi(\lvert f \rvert)$ in its constant, so we cannot use it. The proposition is a guide: a good proposal is roughly proportional to $\lvert f \rvert \pi$.

## The tail at 5 again

For $p = \mathbb{P}(Z > 5)$, $f = \mathbf{1}_{(5, \infty)}$, and $q^*$ is the normal density conditioned on the tail, $\varphi(x)\mathbf{1}\{x > 5\}/p$. Its mean is $\varphi(5)/p = 5.186504$. So $q^*$ sits a little above 5, and its density falls by the factor $e^{-5t - t^2/2}$ at the distance $t$ above 5. The normal proposal $\mathcal{N}(\mu, 1)$ wastes the draws below 5. The best shift is $\mu = 5.097184$ (@exr:imps-best-shift), and its variance of one term over $p^2$ is $5.6455$, little better than $5.6773$ at $\mu = 5$.

An exponential proposal on $(5, \infty)$ is closer to $q^*$. Let $q_\kappa(x) = \kappa e^{-\kappa(x - 5)}$ for $x > 5$, with a rate $\kappa > 0$. Every draw lands in the tail, and the second moment of one term is

$$ \int_5^\infty \frac{\varphi(x)^2}{q_\kappa(x)} \, dx = \frac{e^{\kappa^2/4 - 5\kappa}}{2\pi\kappa} \int_5^\infty e^{-(x - \kappa/2)^2} \, dx = \frac{e^{\kappa^2/4 - 5\kappa} \operatorname{erfc}(5 - \kappa/2)}{4 \kappa \sqrt{\pi}} , $$

where the first step completes the square. The program evaluates this formula.

| $\kappa$ | $4$ | $5$ | $5.2$ | $5.3535$ | $6$ |
| --- | --- | --- | --- | --- | --- |
| variance of one term over $p^2$ | $0.066818$ | $0.005097$ | $0.001705$ | $0.000923$ | $0.014744$ |

The best rate is $\kappa = 5.3535$. Even $\kappa = 5$ needs about $1100$ times fewer draws than the shifted normal. With $\kappa = 5$, $n = 10^4$ and the seed $(2026, 5)$ the program found $2.868198 \cdot 10^{-7}$ with the standard error $1.997 \cdot 10^{-10}$. The error is $0.84$ standard errors, and the relative standard error is $0.0007$.

::: check chk:imps-estimator

1. Let $\pi$ be uniform on $[0, 1]$ and $q(x) = 2x$. For which $f$ does @prop:imps-unbiased apply? Is $\sigma_q^2$ finite for $f = 1$?
2. What is $q^*$ for $f(x) = x$ and $\pi = \mathcal{N}(0, 1)$? What is $\sigma_{q^*}^2$?
3. Why does the exponential proposal with $\kappa = 5$ beat the normal proposal $\mathcal{N}(5, 1)$?
:::
