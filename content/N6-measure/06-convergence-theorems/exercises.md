---
title: Exercises
---

::: exercise exr:mct-hypotheses {level=1}
For each sequence, find the limit $f$, find $\lim_n \int f_n$, and say which of the monotone and dominated convergence theorems apply.

1. $f_n = \mathbf{1}_{[0, n]}$ on $[0, \infty)$.
2. $f_n(x) = x^n$ on $[0, 1]$.
3. $f_n(x) = e^{-nx}$ on $[0, \infty)$.
:::

::: exercise exr:mct-nxn {level=1}
Let $f_n(x) = n x^n$ on $[0, 1]$. Find $\int_0^1 f_n \, dx$ and the limit of $f_n$ almost everywhere. Which way does the mass go? Show that $\sup_n f_n$ is not integrable.
:::

::: exercise exr:mct-decreasing {level=2}
Let $f_1 \ge f_2 \ge \cdots \ge 0$ be measurable with $f_n \to f$, and let $\int f_1 < \infty$. Prove that $\int f_n \to \int f$. Apply @thm:mct-monotone to $f_1 - f_n$. Then show that the condition $\int f_1 < \infty$ is needed, with $f_n = \mathbf{1}_{[n, \infty)}$.
:::

::: exercise exr:mct-dct-example {level=2}
Find $\lim_n \int_0^\infty \big(1 + \frac{x}{n}\big)^{-n} \sin \frac{x}{n} \, dx$. Use that $(1 + \frac{x}{n})^n$ increases with $n$ for $x \ge 0$.
:::

::: exercise exr:mct-gaussian-derivative {level=2}
Let $F(t) = \int_0^\infty e^{-t x^2} \, dx = \frac12 \sqrt{\pi / t}$ for $t > 0$. Differentiate under the integral sign, with an envelope on each interval $(\delta, \infty)$, and find $\int_0^\infty x^2 e^{-x^2} \, dx$. Then find $\int_0^\infty x^4 e^{-x^2} \, dx$.
:::

::: exercise exr:mct-fatou-strict {level=2}
Let $f_n = 1 + \mathbf{1}_{[0, 1/2]}$ for even $n$ and $f_n = 1 + \mathbf{1}_{(1/2, 1]}$ for odd $n$, on $[0, 1]$. Find $\liminf_n f_n$, and show that Fatou's inequality is strict. Is there a sequence $f_n \ge 0$ with $\int \liminf_n f_n = 1$ and $\liminf_n \int f_n = \infty$?
:::

::: exercise exr:mct-density-chain {level=2}
Let $g, h \ge 0$ be measurable, let $\nu = g \cdot \mu$ and let $\rho = h \cdot \nu$. Use @eq:mct-density to prove that $\rho = (hg) \cdot \mu$. For $\mu = m$, $g = 2 \cdot \mathbf{1}_{[0, 1]}$ and $h(x) = x$, find $\rho([0, \frac12])$.
:::

::: exercise exr:mct-series-limit {level=2}
Let $a_{n, k}$ be numbers with $a_{n, k} \to a_k$ as $n \to \infty$ for each $k$, and $|a_{n, k}| \le b_k$ with $\sum_k b_k < \infty$. Use @thm:mct-dominated with counting measure on $\mathbb{N}$ to prove that $\sum_k a_{n, k} \to \sum_k a_k$. Then show $\sum_{k=0}^{n} \binom{n}{k} n^{-k} \to e$.
:::

::: exercise exr:mct-second-dream {level=2 compute=true}
Prove that $\int_0^1 x^x \, dx = \sum_{n=1}^{\infty} (-1)^{n + 1} n^{-n}$ with @cor:mct-series-signed. Then find the sum to eight digits with the partial sums and the error bound of an alternating series.
:::

::: exercise exr:mct-lean {level=2 lean=true}
In Lean with Mathlib, prove the first lemma of Borel and Cantelli (@prop:mct-borel-cantelli). For sets `s : ℕ → Set α` with `∑' i, μ (s i) ≠ ∞`, show `μ (Filter.limsup s Filter.atTop) = 0`. Use `MeasureTheory.measure_limsup_atTop_eq_zero`.
:::

::: exercise exr:mct-sinc-limit {level=3}
Let $F$ be as in @prop:mct-sinc-laplace, and let $I = \lim_{R \to \infty} \int_0^R \frac{\sin x}{x} \, dx$.

1. Let $h > 0$ be decreasing with a continuous derivative on $[R, S]$. Integrate by parts to show that $\big| \int_R^S h(x) \sin x \, dx \big| \le 2 h(R)$.
2. Deduce that $I$ exists, and that $\big| F(t) - \int_0^R e^{-tx} \frac{\sin x}{x} \, dx \big| \le \frac2R$ for all $t > 0$ and $R > 0$.
3. Show that $\int_0^R e^{-tx} \frac{\sin x}{x} \, dx \to \int_0^R \frac{\sin x}{x} \, dx$ as $t \to 0$, and conclude that $I = \frac{\pi}{2}$.
:::

::: exercise exr:mct-vitali-converse {level=3}
Let $\mu(X) < \infty$, let $f_n$ and $f$ be integrable, and let $\int |f_n - f| \to 0$. Prove that $(f_n)$ is uniformly integrable. Use the absolute continuity of the integral (@thm:lint-absolute-continuity) and Markov's inequality (@prop:lint-markov).
:::

::: exercise exr:mct-ui-equivalent {level=3}
Let $\mu(X) < \infty$. Prove that a family $\mathcal{F}$ of integrable functions is uniformly integrable if and only if both of these hold:

1. $\sup_{f \in \mathcal{F}} \int |f| < \infty$;
2. for every $\varepsilon > 0$ there is $\delta > 0$ with $\int_A |f| < \varepsilon$ for all $f \in \mathcal{F}$ and all $A$ with $\mu(A) < \delta$.
:::

::: exercise exr:mct-densities-converge {level=3}
Let $f_n \ge 0$ and $f \ge 0$ be integrable, with $f_n \to f$ almost everywhere and $\int f_n \to \int f$. Prove that $\int |f_n - f| \to 0$. Apply @thm:mct-dominated to $(f - f_n)^+ \le f$, and use $|f_n - f| = 2 (f - f_n)^+ + (f_n - f)$. Why does this not contradict the spikes of @sec:mct-escape?
:::

::: exercise exr:mct-levi {level=2}
Beppo Levi stated the monotone convergence theorem in 1906 for series of nonnegative integrable functions [@levi1906]. Prove his form: if $g_k \ge 0$ are integrable and $\sum_k \int g_k < \infty$, then $\sum_k g_k$ is finite almost everywhere and integrable. Then show that the condition on the integrals cannot be dropped: find $g_k \ge 0$ on $[0, 1]$ with $\int g_k \to 0$ but $\sum_k g_k = \infty$ on a set of positive measure.
:::
