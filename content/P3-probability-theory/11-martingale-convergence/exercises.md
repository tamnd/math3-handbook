---
title: Exercises
---

::: exercise exr:mconv-urn-one-two {level=1}
Pólya's urn starts with $1$ red and $2$ blue balls.

1. Write the density of $M_\infty$, and find $\mathbb{E}[M_\infty]$.
2. Find $\mathbb{P}(M_\infty > \frac12)$.
3. Find the probability that the first two draws are red in two ways: directly, and as $\mathbb{E}[M_\infty^2]$.
:::

::: exercise exr:mconv-upcrossing-list {level=1}
Count the upcrossings of $[0, 2]$ and of $[-1, 3]$ by the sequence $1, -1, 3, 0, 2, -2, 1, 4$.
:::

::: exercise exr:mconv-bounded {level=1}
1. Let $(X_n)$ be a martingale with $\lvert X_n \rvert \le K$ for each $n$. Show that $X_n \to X_\infty$ almost surely and in $L^1$, and that $X_n = \mathbb{E}[X_\infty \mid \mathcal{F}_n]$.
2. Let $(X_n)$ be a martingale with integer values and $\sup_n \mathbb{E}\lvert X_n \rvert < \infty$. Show that each path is constant from some time on, almost surely.
:::

::: exercise exr:mconv-urn-hit {level=2}
In Pólya's urn from one red and one blue ball, let $\tau = \min\{n : M_n \ge \frac34\}$, with $\tau = \infty$ if there is no such $n$.

1. Show that $\mathbb{P}(\tau < \infty) \le \frac23$.
2. Show that $\mathbb{P}(\tau < \infty) \ge \frac14$.
:::

::: exercise exr:mconv-branching-l2 {level=2}
Let $(Z_n)$ be a branching process from $Z_0 = 1$ with offspring mean $m > 1$ and offspring variance $\sigma^2 < \infty$, and let $W_n = Z_n / m^n$.

1. Show that $\mathbb{E}[W_{n+1}^2 \mid \mathcal{F}_n] = W_n^2 + \sigma^2 Z_n / m^{2n+2}$.
2. Deduce $\operatorname{Var}(W_n) = \sigma^2 (1 - m^{-n}) / (m (m - 1))$.
3. Show that $W_n \to W$ in $L^2$, that $\mathbb{E}[W] = 1$, and that $\mathbb{P}(W > 0) > 0$.
4. For $p_0 = p_1 = \frac14$ and $p_2 = \frac12$, find $\operatorname{Var}(W)$, and compare $\operatorname{Var}(W_{30})$ with the run of seed $6$.
:::

::: exercise exr:mconv-double-or-nothing {level=2}
Let $\xi_1, \xi_2, \ldots$ be i.i.d. with $\mathbb{P}(\xi_k = 0) = \mathbb{P}(\xi_k = 2) = \frac12$, and $M_n = \xi_1 \cdots \xi_n$.

1. Show that $M_n \to 0$ almost surely, and that $(M_n)$ is not uniformly integrable.
2. Find $\rho_k$ of @thm:mconv-kakutani, and check the theorem.
3. Show that a nonnegative martingale with $M_0 = 1$ and $M_\infty = 0$ is never uniformly integrable.
:::

::: exercise exr:mconv-dyadic-square {level=2}
Let $U$ be uniform on $[0, 1)$ and $\mathcal{D}_n$ the dyadic σ-algebras of @sec:mconv-levy-upward.

1. Find $\mathbb{E}[U^2 \mid \mathcal{D}_n]$ on the interval $[j 2^{-n}, (j + 1) 2^{-n})$.
2. Show that $\lvert \mathbb{E}[U^2 \mid \mathcal{D}_n] - U^2 \rvert \le 2^{1 - n}$, and check it against the table for $U = 0.7$.
:::

::: exercise exr:mconv-l2-cauchy {level=2}
Let $(X_n)$ be a martingale with $\sup_n \mathbb{E}[X_n^2] < \infty$.

1. Use @eq:mconv-orthogonal to show that $\mathbb{E}[(X_n - X_m)^2] \to 0$ as $m, n \to \infty$.
2. Let $\varepsilon_1, \varepsilon_2, \ldots$ be independent fair signs. Show that $\sum_k \varepsilon_k / k$ converges almost surely, and find the mean and the variance of its sum.
:::

::: exercise exr:mconv-polya-general {level=3}
In a Pólya urn from $r$ red and $b$ blue balls, each draw returns the ball together with $c \ge 1$ new balls of its colour. Show that the fraction of red balls converges almost surely, and find the law of the limit.
:::

::: exercise exr:mconv-levy-borel-cantelli {level=3}
Let $A_n \in \mathcal{F}_n$ for $n \ge 1$, and $p_n = \mathbb{P}(A_n \mid \mathcal{F}_{n-1})$. Let $M_n = \sum_{k \le n} (1_{A_k} - p_k)$.

1. Show that $(M_n)$ is a martingale.
2. Fix $K > 0$, and let $\tau = \min\{n : p_1 + \cdots + p_{n+1} > K\}$. Show that $\tau$ is a stopping time and that $M_{\tau \wedge n} \ge -K$.
3. Deduce that, almost surely, only finitely many $A_n$ occur on the event $\{\sum_n p_n < \infty\}$.
:::

::: exercise exr:mconv-tail-zero-one {level=3}
Let $X_1, X_2, \ldots$ be i.i.d. with $\mathbb{P}(X_1 = 1) = \mathbb{P}(X_1 = -1) = \frac12$, and $S_n = X_1 + \cdots + X_n$.

1. Show that $A = \{S_n = 0 \text{ for infinitely many } n\}$ is not a tail event.
2. Show that $A$ is exchangeable, so that $\mathbb{P}(A)$ is $0$ or $1$.
3. Use @thm:mconv-doob and @prop:mart-stopped to show that $\mathbb{P}(A) = 1$.
:::

::: exercise exr:mconv-doob1953 {level=4 source=doob1953}
Doob's book of 1953 states its convergence theorems for martingales indexed by all the integers.

1. Find his condition for convergence as $n \to \infty$, and compare it with @thm:mconv-doob.
2. Find what he proves as $n \to -\infty$, and match it with @thm:mconv-backward.
3. Find his use of these theorems for conditional expectations given increasing and decreasing σ-algebras, and compare with @thm:mconv-levy-upward.
:::

::: exercise exr:mconv-kakutani1948 {level=4 source=kakutani1948}
Kakutani's paper of 1948 works with the integral $\rho(\mu, \nu) = \int \sqrt{d\mu \, d\nu}$ of two laws.

1. For $\nu = g \mu$, show that $\int (\sqrt{g} - 1)^2 \, d\mu = 2 (1 - \rho)$.
2. Show that $\prod_k \rho_k > 0$ exactly when $\sum_k (1 - \rho_k) < \infty$, for $\rho_k \in (0, 1]$.
3. Find the form of the dichotomy in the paper, and compare it with @prop:mconv-kakutani-measures.
:::

::: exercise exr:mconv-ks-compute {level=2 compute=true}
Use `PolyaLimits` and `KSBeta` of `examples/P3/mconv`.

1. Find the Kolmogorov distance between the law of $M_{1000}$ in $10^5$ urns from $(1, 1)$ and the uniform law, for the seeds $1$ to $5$.
2. For the urn from $(1, 2)$, compare the distance to $\beta_{1,2}$ with the distance to the uniform law. Find the second one exactly.
3. How does the distance to $\beta_{1,1}$ change when the urn stops after $10$ draws in place of $1000$?
:::

::: exercise exr:mconv-lean-convergence {level=2 lean=true}
Mathlib proves @thm:mconv-doob as `MeasureTheory.Submartingale.ae_tendsto_limitProcess`. Its condition is `⨆ n, eLpNorm (f n) 1 μ < ∞`, a bound on the $L^1$ norms in `ℝ≥0∞`, and its limit is `limitProcess`. Prove that a martingale with $L^1$ norms at most $R$ converges almost surely.

```lean
open MeasureTheory Filter Topology
open scoped ENNReal NNReal

example {Ω : Type*} [mΩ : MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]
    {𝒢 : Filtration ℕ mΩ} {X : ℕ → Ω → ℝ} (hX : Martingale X 𝒢 μ) (R : ℝ≥0)
    (hbdd : ∀ n, eLpNorm (X n) 1 μ ≤ R) :
    ∀ᵐ ω ∂μ, ∃ c, Tendsto (fun n => X n ω) atTop (𝓝 c) := by
  sorry
```
:::
