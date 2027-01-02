---
title: Exercises
---

::: exercise exr:imps-shift-variance {level=1}
Let $p = \mathbb{P}(Z > a)$ with $Z$ standard normal, and let $q = \mathcal{N}(\mu, 1)$. Show that $w(x) = e^{-\mu x + \mu^2/2}$ and $\mathbb{E}_q[w^2 \mathbf{1}\{X > a\}] = e^{\mu^2} \bar{\Phi}(a + \mu)$, where $\bar{\Phi} = 1 - \Phi$. Check the relative variance $5.6773$ of @sec:imps-opening for $a = \mu = 5$.
:::

::: exercise exr:imps-optimal-indicator {level=1}
Let $f = \mathbf{1}_A$ with $\pi(A) > 0$. Show that the optimal importance density of @prop:imps-zero-variance is $\pi$ conditioned on $A$, and that every weight equals $\pi(A)$. Why does this not help in practice?
:::

::: exercise exr:imps-normal-weights {level=1}
Let $\pi = \mathcal{N}(0, 1)$ and $q = \mathcal{N}(0, s^2)$. Show that $\mathbb{E}_q w^2 = s^2/\sqrt{2s^2 - 1}$ when $2s^2 > 1$, and $\mathbb{E}_q w^2 = \infty$ otherwise. Compute it for $s^2 = 2$. Show that $\mathbb{E}_q (wf)^2 = \infty$ for $f(x) = x^2$ when $2s^2 \le 1$.
:::

::: exercise exr:imps-ess-values {level=1}
Compute the ESS of the weights $1, 2, 3, 4$. Then let $n - 1$ weights be 1 and one weight be $M$. Find the ESS, and compute it for $n = M = 100$.
:::

::: exercise exr:imps-best-shift {level=2}
In @exr:imps-shift-variance, show that a minimizer $\mu$ of $e^{\mu^2} \bar{\Phi}(a + \mu)$ solves $2\mu \bar{\Phi}(a + \mu) = \varphi(a + \mu)$. Use $x < \varphi(x)/\bar{\Phi}(x) < x + 1/x$ for $x > 0$ to show that this equation has a root in $(a, a + 1/(2a))$. Compare with the shift $5.097184$ of @sec:imps-estimator.
:::

::: exercise exr:imps-bias-two {level=2}
Let $q$ be uniform on $\{0, 1\}$, let $w_u(0) = 1$ and $w_u(1) = 2$, and let $f(x) = x$. Find $\pi$ and $\theta$. Compute $\mathbb{E} \tilde{\theta}_2$ for the self-normalized estimator with $n = 2$, and show that it is biased.
:::

::: exercise exr:imps-entropy-exponential {level=2}
Let $\pi$ be exponential with the rate 1 and $q$ exponential with the rate $\kappa > 0$. Show that $L = \kappa - 1 - \log \kappa$ and that $\mathbb{E}_q w^2 = 1/(\kappa(2 - \kappa))$ for $\kappa < 2$. Compare $e^L$ with $\mathbb{E}_q w^2$ for $\kappa = 0.5$ and $\kappa = 1.9$. What happens for $\kappa \ge 2$?
:::

::: exercise exr:imps-chi-gauss {level=2}
Let $\pi = \mathcal{N}(0, I_d)$ and $q = \mathcal{N}(\mu, I_d)$ on $\mathbb{R}^d$. Show that $\chi^2(\pi \| q) = e^{\lvert \mu \rvert^2} - 1$ and $L = \lvert \mu \rvert^2/2$. Find the limit of @prop:imps-ess-limit for $d = 1$ and $\mu = 1.5$.
:::

::: exercise exr:imps-shift-efficiency {level=2}
Let $p_a = \mathbb{P}(Z > a)$, and use @def:imps-logarithmic-efficiency with $a \to \infty$ in place of $n \to \infty$. Show that the shift $\mu = ca$ with $c > 0$ gives the limit $1 - (c - 1)^2/2$ for the ratio $\log \mathbb{E}_q R^2/(2 \log p_a)$. So only $c = 1$ is logarithmically efficient. Use $\log \bar{\Phi}(x) = -x^2/2 + O(\log x)$.
:::

::: exercise exr:imps-crude-growth {level=2}
In the setting of @thm:imps-log-efficiency, show that the crude record $\mathbf{1}\{S_n \ge na\}$ has $\frac{1}{n} \log \big( (1 - p_n)/p_n \big) \to I(a)$. Is it logarithmically efficient?
:::

::: exercise exr:imps-cramer-root {level=2}
Let $X$ be normal with the mean $-m < 0$ and the variance $s^2$. Show that the Cramér root of @eq:imps-cramer-root is $\gamma = 2m/s^2$, and find the tilted law. Which assumption of @thm:imps-siegmund fails?
:::

::: exercise exr:imps-joint-limit {level=2 compute=true}
In the posterior example of @sec:imps-self-normalized, let $A_i = w_u(X_i)(X_i - \theta)$ and $B_i = w_u(X_i) - c$. Run $4000$ seeded runs of $n = 1000$ and estimate the covariance matrix of $(\sqrt{n} \bar{A}_n, \sqrt{n} \bar{B}_n)$. Compare it with the matrix of $(A_1, B_1)$ by quadrature. Why does the proof of @thm:imps-self-normalized need only the law of $\bar{A}_n$?
:::

::: exercise exr:imps-lundberg {level=3}
In the setting of @thm:imps-siegmund, show that $M_n = e^{\gamma S_n}$ is a martingale. Apply part 1 of @thm:mart-optional-stopping to $\tau \wedge n$ and show that $\mathbb{P}(\tau \le n) \le e^{-\gamma u}$. Conclude $\psi(u) \le e^{-\gamma u}$.
:::

::: exercise exr:imps-two-sided {level=3}
Let the $X_i$ be standard normal, $a > 0$ and $p_n = \mathbb{P}(\lvert S_n \rvert \ge na)$. Show that the tilt by any $\theta \in \mathbb{R}$ gives $\liminf_n \frac{1}{n} \log \mathbb{E}_\theta R_n^2 \ge -a^2/2$, while $2 \lim_n \frac{1}{n} \log p_n = -a^2$. Then show that the mixture $\frac{1}{2}(\mathbb{P}_a + \mathbb{P}_{-a})$ is logarithmically efficient.
:::

::: exercise exr:imps-cd-sharp {level=2}
Let $\pi = \mathcal{N}(a, 1)$ and $q = \mathcal{N}(0, 1)$, so $L = a^2/2$. Fix $\varepsilon \in (0, 1)$. Use @thm:imps-chatterjee-diaconis to show, as $a \to \infty$, that $n = \lceil e^{(1 + \varepsilon)L} \rceil$ gives $\mathbb{E} \lvert I_n(1) - 1 \rvert \to 0$, and that $n = \lfloor e^{(1 - \varepsilon)L} \rfloor$ gives $\mathbb{P}(I_n(1) \ge \frac{1}{2}) \to 0$.
:::

::: exercise exr:imps-lean-change {level=2 lean=true}
State the change of measure behind @prop:imps-unbiased in Lean, and prove it with `MeasureTheory.integral_toReal_rnDeriv_mul`:

```lean
open MeasureTheory in
example {α : Type*} [MeasurableSpace α] (μ ν : Measure α) [IsProbabilityMeasure μ]
    [IsProbabilityMeasure ν] (h : μ ≪ ν) (f : α → ℝ) :
    ∫ x, f x ∂μ = ∫ x, (μ.rnDeriv ν x).toReal * f x ∂ν := by
  sorry
```

Here $\mu$ is the target, $\nu$ is the proposal, and `μ.rnDeriv ν` is the weight $w$.
:::

## Talk about it

- A colleague reports an importance sampling estimate with a small error bar and an ESS of 9900 out of $10^4$. List three ways in which it can still be wrong. Use @sec:imps-ess.
- Why must the tail of $q$ be heavier than the tail of $\pi f$? Explain with @fig:imps-weights.
- *Teach it.* Draw @fig:imps-tilting at a blackboard. Explain why the tilted mean must sit at $na$, and not to the right of it.
- Project: For the walk of @sec:imps-siegmund, replace the tilt $\gamma$ by $\gamma' = 0.8\gamma$ and $1.2\gamma$ with the weight $e^{-\gamma' S_\tau + \tau \Lambda(\gamma')}$, which is again unbiased when the tilted mean $\Lambda'(\gamma')$ is positive. Plot the relative standard deviation against $u$, and explain the growth that you see.
