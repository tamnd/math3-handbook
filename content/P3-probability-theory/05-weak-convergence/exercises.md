---
title: Exercises
---

::: exercise exr:wconv-uniform-grid {level=1}
Let $X_n$ be uniform on the $n$ points $\{1/n, 2/n, \ldots, n/n\}$, and let $U$ be uniform on $[0, 1]$.

1. Compute the distribution function $F_n$ of $X_n$, and show that $|F_n(x) - x| \le 1/n$ for $0 \le x \le 1$.
2. Conclude that $X_n \Rightarrow U$ with @prop:wconv-cdf. Is $\mathbb{P}(X_n \in \mathbb{Q}) \to \mathbb{P}(U \in \mathbb{Q})$? Explain the answer with @def:wconv-continuity-set.
:::

::: exercise exr:wconv-dirac {level=1}
Let $x_n$ and $x$ be points of a metric space $S$. @ex:wconv-point-masses shows that $x_n \to x$ implies $\delta_{x_n} \Rightarrow \delta_x$. Prove the converse. Use the function $f(y) = \max(0, 1 - d(y, x)/\varepsilon)$.
:::

::: exercise exr:wconv-normal-tight {level=1}
Let $M > 0$ and $s_0 > 0$. Show that the family of the normal laws $N(m, s^2)$ with $|m| \le M$ and $0 < s \le s_0$ is tight: find an interval $[-a, a]$ with $N(m, s^2)([-a, a]) \ge 0.99$ for all of them, in terms of $M$ and $s_0$. Is the family $N(0, s^2)$, $s > 0$, tight?
:::

::: exercise exr:wconv-closed-open {level=2}
Let $\mu_n$ be the uniform law on $(0, 1/n)$.

1. Show that $\mu_n \Rightarrow \delta_0$.
2. Find a closed set $F$ with $\limsup_n \mu_n(F) < \delta_0(F)$ and an open set $G$ with $\liminf_n \mu_n(G) > \delta_0(G)$.
3. Which of the sets $(-1, 1)$, $[0, 1]$, $(0, 2)$ and $\{1/2\}$ are continuity sets of $\delta_0$? For which of them does $\mu_n(A) \to \delta_0(A)$ hold?
:::

::: exercise exr:wconv-discontinuity-set {level=2}
Let $h : S \to S'$ be a function between metric spaces, and let $D_h$ be the set of its points of discontinuity. For $k \ge 1$, let $A_k$ be the set of points $x$ such that for each $\delta > 0$ there are $y, z$ with $d(x, y) < \delta$, $d(x, z) < \delta$ and $d'(h(y), h(z)) \ge 1/k$.

1. Show that $D_h = \bigcup_k A_k$.
2. Show that each $A_k$ is closed. So $D_h$ is a Borel set, even when $h$ is not Borel.
:::

::: exercise exr:wconv-shrinking-family {level=2}
Let $\mathcal{F}$ be the family of the laws $N(0, 1/n)$, $n \ge 1$.

1. Show that $\mathcal{F}$ is tight.
2. Find all the weak limits of sequences of laws of $\mathcal{F}$. Show that $\delta_0$ is one of them, and that it is not in $\mathcal{F}$.
3. Conclude that $\mathcal{F}$ is relatively compact but not closed for weak convergence.
:::

::: exercise exr:wconv-wald {level=2}
Let $S_n$ be binomial with the parameters $n$ and $p \in (0, 1)$, and $\hat p_n = S_n / n$.

1. Show that $\sqrt{\hat p_n (1 - \hat p_n)} \to \sqrt{p(1-p)}$ in probability.
2. Show that $\sqrt{n} \, (\hat p_n - p) / \sqrt{\hat p_n (1 - \hat p_n)} \Rightarrow Z$, with any value where the denominator is $0$.
3. Let $Y_n = \sqrt{n} \, (\hat p_n - p)$ for $p = \frac12$. Show that $Y_n \Rightarrow N(0, \frac14)$, but that $Y_n / Y_n'$ need not tend to $1$ in law when $Y_n'$ is a second sequence with $Y_n' \Rightarrow N(0, \frac14)$. What fails in @thm:wconv-slutsky?
:::

::: exercise exr:wconv-delta-method {level=2}
Let $\sqrt{n} \, (\hat\theta_n - \theta) \Rightarrow N(0, \sigma^2)$, and let $g$ be differentiable at $\theta$.

1. Show that $\hat\theta_n \to \theta$ in probability.
2. Write $g(t) - g(\theta) = (g'(\theta) + r(t))(t - \theta)$ with $r(t) \to 0$ as $t \to \theta$ and $r(\theta) = 0$. Show that $r(\hat\theta_n) \to 0$ in probability.
3. Conclude that $\sqrt{n} \, (g(\hat\theta_n) - g(\theta)) \Rightarrow N(0, g'(\theta)^2 \sigma^2)$ with @thm:wconv-slutsky.
4. For the sample mean of i.i.d. exponential variables with the mean $\theta$, find the limit law of $\sqrt{n} \, (1/\bar X_n - 1/\theta)$.
:::

::: exercise exr:wconv-quantile-gap {level=2}
Let $\mu_n$ be the uniform law on $\{1/n, \ldots, n/n\}$ and $\mu$ the uniform law on $[0, 1]$, as in @exr:wconv-uniform-grid. Compute $\mathbb{E}|X_n - X|$ for the quantile coupling of @prop:wconv-skorokhod-real, and check that it equals $\int |F_n(x) - F(x)| \, dx$.
:::

::: exercise exr:wconv-wasserstein {level=3}
Let $F$ and $G$ be distribution functions of laws with a finite mean. Show that
$$ \int_0^1 |F^{-1}(u) - G^{-1}(u)| \, du = \int_{-\infty}^\infty |F(x) - G(x)| \, dx . $$
Both sides are the area of the set of points $(x, u)$ in $\mathbb{R} \times (0, 1)$ that lie between the two graphs. Use the switching rule of @prop:rv-quantile-switch to describe this set in two ways, and use Tonelli's theorem.
:::

::: exercise exr:wconv-semicontinuous {level=3}
A function $f : S \to \mathbb{R}$ is lower semicontinuous if $\{f > t\}$ is open for each $t$. Let $\mu_n \Rightarrow \mu$ on a metric space $S$.

1. Let $f$ be lower semicontinuous and bounded from below. Show that $\liminf_n \int f \, d\mu_n \ge \int f \, d\mu$. Use form (4) of @thm:wconv-portmanteau and @prop:fub-tail-formula.
2. Deduce form (3) of @thm:wconv-portmanteau, and the Fatou inequality @eq:wconv-fatou without @prop:wconv-skorokhod-real.
:::

::: exercise exr:wconv-helly-compact {level=3}
Let $\bar{\mathbb{R}} = [-\infty, \infty]$ with the metric $d(x, y) = |\arctan x - \arctan y|$. It is a compact metric space.

1. Show that every sequence of laws on $\bar{\mathbb{R}}$ has a weakly convergent subsequence, by @thm:wconv-prokhorov.
2. Use this to prove @thm:wconv-helly again: the limit law on $\bar{\mathbb{R}}$ gives the defective distribution function, and the mass lost is the mass of $\{-\infty, \infty\}$.
:::

::: exercise exr:wconv-prokhorov-real {level=3}
Prove the second half of @thm:wconv-prokhorov on $\mathbb{R}$ directly. Let $\mathcal{F}$ be a family of laws on $\mathbb{R}$ such that every sequence in $\mathcal{F}$ has a weakly convergent subsequence. Assume that $\mathcal{F}$ is not tight, and choose $\varepsilon > 0$ and $\mu_n \in \mathcal{F}$ with $\mu_n([-n, n]) \le 1 - \varepsilon$. Take a weakly convergent subsequence with the limit $\mu$, and use the open sets $(-m, m)$ in form (4) of @thm:wconv-portmanteau to reach a contradiction.
:::

::: exercise exr:wconv-levy-metric {level=3}
1. Show that the Lévy distance @eq:wconv-levy is a metric on the distribution functions on $\mathbb{R}$. For the triangle inequality, show that the conditions with $\varepsilon_1$ for $(F, G)$ and $\varepsilon_2$ for $(G, H)$ give the condition with $\varepsilon_1 + \varepsilon_2$ for $(F, H)$.
2. Let $\mu_n \Rightarrow \mu$ and $\varepsilon > 0$. Choose continuity points $x_0 < x_1 < \cdots < x_k$ of $F$ with $x_i - x_{i-1} < \varepsilon$, $F(x_0) < \varepsilon$ and $F(x_k) > 1 - \varepsilon$. Show that $L(F_n, F) \le 2\varepsilon$ for all large $n$. This completes part 1 of @prop:wconv-metric.
:::

::: exercise exr:wconv-prokhorov-1956 {level=4 source=prokhorov1956}
Read the first chapter of Prokhorov's paper of 1956. He works with laws on a complete separable metric space and the metric of @def:wconv-levy-prokhorov. Find his condition for the relative compactness of a family of laws, and compare it with @def:wconv-tight and @thm:wconv-prokhorov. Which of his results did this chapter not prove?
:::

::: exercise exr:wconv-skorokhod-1956 {level=4 source=skorokhod1956}
Read the first sections of Skorokhod's paper of 1956. Find the statement of his representation theorem and compare it with @thm:wconv-skorokhod. He works with processes whose paths may jump. Explain in your own words why the uniform distance between such paths is not a good metric, and what kind of distance he puts in its place.
:::

::: exercise exr:wconv-distance-compute {level=2 compute=true}
Use @alg:wconv-kolmogorov-distance and @alg:wconv-levy-distance on the standardized binomial count with $p = 0.1$ against the normal law.

1. Compute $K_n$ and $L_n$ for $n = 10$, $100$, $1000$ and $10^4$, and the products $\sqrt{n} \, K_n$ and $\sqrt{n} \, L_n$.
2. Compare $K_n$ with the Berry-Esseen bound of @prop:berry-esseen for $p = 0.1$.
3. Compare the products with those of @ex:wconv-distances for $p = 0.5$ and $p = 0.3$. How do they depend on $p$?
:::

::: exercise exr:wconv-lean {level=2 lean=true}
In Mathlib, the laws on a topological space $\Omega$ form the type `ProbabilityMeasure Ω`, with the topology of weak convergence. Prove the closed set form (3) of @thm:wconv-portmanteau with `ProbabilityMeasure.limsup_measure_closed_le_of_tendsto`. The measures are coerced to functions on sets with values in `ℝ≥0∞`.

```lean
open MeasureTheory Filter Topology

example {Ω : Type*} [MeasurableSpace Ω] [TopologicalSpace Ω] [OpensMeasurableSpace Ω]
    [HasOuterApproxClosed Ω] {μ : ProbabilityMeasure Ω} {μs : ℕ → ProbabilityMeasure Ω}
    (hμ : Tendsto μs atTop (𝓝 μ)) {F : Set Ω} (hF : IsClosed F) :
    limsup (fun n ↦ (μs n : Measure Ω) F) atTop ≤ (μ : Measure Ω) F := by
  sorry
```
:::
