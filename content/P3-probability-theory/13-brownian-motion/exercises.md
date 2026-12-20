---
title: Exercises
---

::: exercise exr:brown-covariance {level=1}
Let $B$ be a Brownian motion. Find $\operatorname{Cov}(B_2, B_5)$, $\operatorname{Cov}(B_2 + B_5, B_5 - B_2)$ and $\operatorname{Var}(B_1 + B_2 + B_3)$.
:::

::: exercise exr:brown-increment-law {level=1}
Find the law of $B_2 - B_1$, the probability $\mathbb{P}(B_2 - B_1 > 1)$, and the probability $\mathbb{P}(B_2 > B_1 > 0)$.
:::

::: exercise exr:brown-bridge-variance {level=1}
Let $X_t = B_t - t B_1$ for $0 \le t \le 1$.

1. Find $\operatorname{Var} X_t$ and, for $s \le t$, $\operatorname{Cov}(X_s, X_t)$.
2. Show that $\operatorname{Cov}(X_t, B_1) = 0$.
:::

::: exercise exr:brown-sum-law {level=1}
Find the law of $B_1 + B_2$, and the probability $\mathbb{P}(B_1 + B_2 > \sqrt{5})$.
:::

::: exercise exr:brown-exit-numbers {level=1}
Let $\tau$ be the exit time of $B$ from $(-2, 3)$. Find the probability that $B$ leaves at $-2$, the probability that it leaves at $3$, and $\mathbb{E}[\tau]$.
:::

::: exercise exr:brown-scaling-covariance {level=2}
1. For which $a > 0$ is $(c^{-a} B_{ct})_{t \ge 0}$ a Brownian motion for every $c > 0$? Use the covariance.
2. Show that $\max_{s \le 4} B_s$ has the law of $2 \max_{s \le 1} B_s$, and find $\mathbb{P}(\max_{s \le 4} B_s \ge 2)$.
:::

::: exercise exr:brown-time-inversion {level=2}
Let $X_0 = 0$ and $X_t = t B_{1/t}$ for $t > 0$. Without first computing the covariance of $X$, show that for $0 \le u \le s < t$, $X_t - X_s$ has the law $N(0, t - s)$ and $\operatorname{Cov}(X_u, X_t - X_s) = 0$. Deduce part 1 of @def:brown-brownian for $X$ with @prop:brown-increments.
:::

::: exercise exr:brown-qv-moments {level=2}
Let $\pi$ be a partition of $[0, t]$ into $n$ pieces of the lengths $h_1, \ldots, h_n$.

1. Show that $\mathbb{E}\, Q(B, \pi) = t$ and $\operatorname{Var} Q(B, \pi) = 2 \sum_k h_k^2$.
2. Show that among the partitions into $n$ pieces, the uniform one has the smallest variance, $2t^2/n$.
3. Compare with the sample variance $0.03171$ of @sec:brown-paths for $t = 1$ and $n = 64$.
:::

::: exercise exr:brown-reflection-ten {level=2}
Let $S$ be a simple random walk and $M_{10} = \max_{k \le 10} S_k$.

1. Find $\mathbb{P}(M_{10} \ge 3)$ with @thm:brown-walk-reflection, and check it against the counts of paths in @sec:brown-martingales.
2. Find $\mathbb{P}(M_{10} \ge 3, S_{10} = 0)$.
:::

::: exercise exr:brown-bridge-psd {level=2}
Show that $c(s, t) = \min(s, t) - st$ is positive semidefinite on $[0, 1]$ without any process. Write $\sum_{i,j} a_i a_j c(t_i, t_j)$ with $f = \sum_i a_i \mathbf{1}_{[0, t_i]}$ as in @eq:brown-min-psd.
:::

::: exercise exr:brown-levy-route {level=3}
This exercise gives a second route through @thm:brown-levy-construction.

1. Use only $\mathbb{E} Z^4 = 3$ to show that $\mathbb{P}(M_n > 2^{n/3}) \le \frac32 \, 2^{-n/3}$, with $M_n$ as in the proof. Deduce the uniform convergence of the series without @prop:brown-gaussian-tail.
2. Let $h_0 = \mathbf{1}_{[0, 1]}$ and let $h_{n,k}$ be $2^{(n-1)/2}$ on the left half and $-2^{(n-1)/2}$ on the right half of the support of $s_{n,k}$, and $0$ elsewhere. Show that $s_{n,k}(t) = \int_0^t h_{n,k}$ and $\int h_{n,k}^2 = 1$.
3. These Haar functions form an orthonormal basis of $L^2[0, 1]$. Use Parseval's identity to show that $\sum_e e(s) \, e(t) = \min(s, t)$, the sum over all Schauder functions $e$.
:::

::: exercise exr:brown-qv-route {level=3}
Let $\pi_n$ be the uniform partition of $[0, t]$ into $n$ pieces. Then $\sum_n \lvert \pi_n \rvert = \infty$, so the proof of @thm:brown-quadratic-variation does not give an almost sure limit.

1. Show that $\mathbb{E}\big[(Z^2 - 1)^4\big] = 60$ for $Z \sim N(0, 1)$.
2. Show that $\mathbb{E}\big[(Q(B, \pi_n) - t)^4\big] \le 72 t^4 / n^2$.
3. Deduce that $Q(B, \pi_n) \to t$ almost surely.
:::

::: exercise exr:brown-nowhere-route {level=3}
Let $\alpha > \frac12$, $M > 0$, and let $K$ be an integer with $K(\alpha - \frac12) > 1$.

1. Show that almost surely there is no $t \in [0, 1)$ with $\lvert B_s - B_t \rvert \le M (s - t)^\alpha$ for all $s \in [t, t + \delta]$, for any $\delta > 0$. Use $K$ consecutive increments of length $1/n$, as in the proof of @thm:brown-nowhere-differentiable.
2. Deduce @thm:brown-nowhere-differentiable from part 1.
:::

::: exercise exr:brown-reflection-route {level=3}
This exercise proves the second formula of @thm:brown-walk-reflection by recursion. Let $p_n(a) = \mathbb{P}(M_n \ge a)$ and $r_n(a) = \mathbb{P}(S_n \ge a) + \mathbb{P}(S_n > a)$ for integers $a \ge 0$.

1. Show that $p_n(a) = \frac12 p_{n-1}(a - 1) + \frac12 p_{n-1}(a + 1)$ for $n \ge 1$ and $a \ge 1$, with $p_{n-1}(0) = 1$.
2. Show that $r_n$ satisfies the same recursion, that $r_n(0) = 1$, and that $p_0 = r_0$.
3. Conclude that $p_n = r_n$, and deduce $M_n / \sqrt{n} \Rightarrow \lvert Z \rvert$.
:::

::: exercise exr:brown-wiener1923 {level=4 source=wiener1923}
Wiener's paper of 1923 computes means of functionals of the path, such as integrals of $B$ over time [@wiener1923].

1. Show that $(t, \omega) \mapsto B_t(\omega)$ is measurable on $[0, 1] \times \Omega$, and that $\mathbb{E} \int_0^1 B_t^2 \, dt = \frac12$.
2. Show that $\mathbb{E}\big[(\int_0^1 B_t \, dt)^2\big] = \frac13$, and that $\int_0^1 B_t \, dt$ has the law $N(0, \frac13)$.
:::

::: exercise exr:brown-levy1948 {level=4 source=levy1948}
Lévy found the exact modulus of continuity of $B$ [@levy1948]. Show a weaker form from the series @eq:brown-levy-series: almost surely there is a constant $C$ with
$$ \lvert B_t - B_s \rvert \le C \sqrt{h \log(1/h)} \quad \text{for all } s, t \in [0, 1] \text{ with } \lvert t - s \rvert \le h \le \tfrac12 . $$
Bound $\lvert F_n(t) - F_n(s) \rvert$ in two ways, by the slope of the tents and by their height, and split the sum at the level $m$ with $2^{-m} \approx h$.
:::

::: exercise exr:brown-grid-max {level=2 compute=true}
Write a program that estimates $\mathbb{P}(\max_{k \le n} B_{k/n} \ge 1)$ from $100\,000$ grid paths of $n$ steps on $[0, 1]$, for $n = 10$, $100$ and $1000$.

1. Compare the estimates with $2(1 - \Phi(1)) = 0.3173$, and the errors with $0.25/\sqrt{n}$.
2. Siegmund's correction says that the grid maximum behaves like the true maximum with the level moved up by $0.5826/\sqrt{n}$. Compare the estimates with $2\big(1 - \Phi(1 + 0.5826/\sqrt{n})\big)$.
:::

::: exercise exr:brown-lean-increment {level=2 lean=true}
In Mathlib, `ProbabilityTheory.IsPreBrownianReal B P` says that $B$ is a Gaussian process with the mean $0$ and the covariance $\min(s, t)$, indexed by $t \ge 0$ in `ℝ≥0`. The lemma `variance_id_gaussianReal` says that $N(0, v)$ has the variance $v$, and `IsPreBrownianReal.hasLaw_sub` gives the law of an increment. Read the statement of the independent increments with `#check`, then prove that $\operatorname{Var}(B_t - B_s) = t - s$.

```lean
open MeasureTheory ProbabilityTheory
open scoped NNReal

#check @ProbabilityTheory.IsPreBrownianReal.hasIndepIncrements

example {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} {B : ℝ≥0 → Ω → ℝ}
    (hB : IsPreBrownianReal B P) (s t : ℝ≥0) (hst : s ≤ t) :
    Var[B t - B s; P] = (t : ℝ) - s := by
  sorry
```
:::
