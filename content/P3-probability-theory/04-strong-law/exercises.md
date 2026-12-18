---
title: Exercises
---

::: exercise exr:slaw-two-variances {level=1}
Let $\varepsilon_k$ be fair signs, $S_n = \sum_{k \le n} \varepsilon_k / k$ and $T_n = \sum_{k \le n} \varepsilon_k / \sqrt{k}$.

1. Compute $\operatorname{Var}(S_n)$ and $\operatorname{Var}(T_n)$, and their values for $n = 100$.
2. What are the limits of the two variances as $n \to \infty$? Relate the answer to the two panels of @fig:slaw-opening.
:::

::: exercise exr:slaw-maximal-five {level=1}
Take $n = 5$ fair signs and their partial sums $S_1, \ldots, S_5$.

1. Find $\mathbb{P}(\max_{k \le 5} |S_k| \ge 2)$ and $\mathbb{P}(\max_{k \le 5} |S_k| \ge 3)$ exactly, by following the paths step by step.
2. Compare them with the bound of @thm:slaw-maximal. For which of the two is the bound useful?
:::

::: exercise exr:slaw-power-06 {level=1}
Does $\sum_n \varepsilon_n / n^{0.6}$ converge almost surely? Does $\sum_n \varepsilon_n / n^{0.4}$? Give the result of this chapter that decides each case.
:::

::: exercise exr:slaw-uniform-power {level=2}
Let $X_n$ be independent and uniform on $[-n^{-a}, n^{-a}]$, for a number $a > 0$. For which $a$ does $\sum_n X_n$ converge almost surely? Prove both directions with @thm:slaw-three-series.
:::

::: exercise exr:slaw-biased-signs {level=2}
Let $a > 0$ and $b > 0$. Let $X_n$ be independent, with $X_n = n^{-a}$ with the probability $\frac12 (1 + n^{-b})$ and $X_n = -n^{-a}$ otherwise.

1. Compute $\mathbb{E}[X_n]$ and $\operatorname{Var}(X_n)$.
2. Show that $\sum_n X_n$ converges almost surely if and only if $a > \frac12$ and $a + b > 1$.
3. Take $a = 0.6$. For which $b$ does the series converge?
:::

::: exercise exr:slaw-kronecker-weights {level=2}
1. Let $x_n$ be real numbers with $\sum_n x_n / n$ convergent. Show that $\frac1n \sum_{k \le n} x_k \to 0$, using @lem:slaw-kronecker with $b_n = n$.
2. Show that the converse fails: for $x_n = 1 / \log(n + 1)$, the averages tend to $0$, but $\sum_n x_n / n$ diverges.
3. Let $b_n = 1$ for all $n$, so that $b_n$ does not tend to $\infty$. Find numbers $x_n$ with $\sum_n x_n / b_n$ convergent and $\frac{1}{b_n} \sum_{k \le n} x_k \not\to 0$. Where does the proof of @lem:slaw-kronecker use $b_n \to \infty$?
:::

::: exercise exr:slaw-renewal-exponential {level=2}
Let the lifetimes $T_k$ of @prop:slaw-renewal be exponential with the mean $1$.

1. Show that $\mathbb{P}(N_t \ge n) = \mathbb{P}(T_1 + \cdots + T_n \le t)$, and that $N_t$ has the Poisson law with the mean $t$.
2. Compute $\mathbb{E}[N_t / t]$ and $\operatorname{Var}(N_t / t)$, and compare the spread with the rates $0.8000$, $0.9460$, $0.9812$ and $0.9979$ at $t = 10^2, \ldots, 10^5$ in @ex:slaw-renewal-gamma.
3. Show that $N_t / t \to 0$ almost surely when the lifetimes are i.i.d., positive and have an infinite mean.
:::

::: exercise exr:slaw-not-necessary {level=2}
Let $X_n$ be independent, with $X_n = n^2$ and $X_n = -n^2$ with the probability $1/(2n^2)$ each, and $X_n = 0$ otherwise.

1. Show that $\mathbb{E}[X_n] = 0$ and $\sum_n \operatorname{Var}(X_n) / n^2 = \infty$.
2. Show that $S_n / n \to 0$ almost surely. So the condition of @thm:slaw-kolmogorov is not necessary.
:::

::: exercise exr:slaw-cauchy-median {level=2}
Let $X_1, X_2, \ldots$ be i.i.d. standard Cauchy variables, and let $M_n$ be a median of $X_1, \ldots, X_n$. So at least half of the values are at most $M_n$, and at least half are at least $M_n$.

1. Let $\varepsilon > 0$. Use the strong law for the indicators $\mathbf{1}\{X_k \le \varepsilon\}$ to show that $M_n \le \varepsilon$ for all large $n$, almost surely.
2. Conclude that $M_n \to 0$ almost surely. Which property of the Cauchy law near $0$ did you use?
:::

::: exercise exr:slaw-st-petersburg {level=2}
In the St. Petersburg game, $X$ takes the value $2^k$ with the probability $2^{-k}$, for $k = 1, 2, \ldots$.

1. Show that $\mathbb{E}[\min(X, 2^m)] = m + 1$.
2. Conclude from the proof of @prop:slaw-infinite-mean that $\liminf_n S_n / n \ge m + 1$ almost surely, for each $m$.
3. A player pays a fixed fee $f$ for each game. Show that the player's net gain tends to $\infty$ almost surely, whatever the fee is.
:::

::: exercise exr:slaw-hajek-renyi {level=3}
Let $X_1, X_2, \ldots$ be independent with the mean $0$ and finite variances, and let $c_1 \ge c_2 \ge \cdots > 0$.

1. Prove the inequality of Hájek and Rényi: for $\lambda > 0$ and $m \le n$,
$$ \mathbb{P}\Big( \max_{m \le k \le n} c_k |S_k| \ge \lambda \Big) \le \frac{1}{\lambda^2} \Big( c_m^2 \sum_{k \le m} \operatorname{Var}(X_k) + \sum_{m < k \le n} c_k^2 \operatorname{Var}(X_k) \Big) . $$
Use the first time $\tau$ with $c_\tau |S_\tau| \ge \lambda$, as in the proof of @thm:slaw-maximal, and the sum $\sum_k (c_k^2 - c_{k+1}^2) S_k^2$.
2. For $c_k = 1$, show that it gives @thm:slaw-maximal.
3. For $c_k = 1/k$, deduce @thm:slaw-kolmogorov without @lem:slaw-kronecker.
:::

::: exercise exr:slaw-levy-equivalence {level=3}
Let $X_1, X_2, \ldots$ be independent and symmetric. Suppose that $S_n$ converges in probability.

1. Show that for each $\varepsilon > 0$ there is an $m$ with $\mathbb{P}(|S_n - S_m| \ge \varepsilon) \le \varepsilon$ for all $n > m$.
2. Use @prop:slaw-levy-inequality for the terms $X_{m+1}, \ldots, X_n$ to show that $\mathbb{P}(\max_{m < k \le n} |S_k - S_m| \ge \varepsilon) \le 2 \varepsilon$.
3. Conclude that $S_n$ converges almost surely. This is Lévy's theorem, which holds without the symmetry as well.
:::

::: exercise exr:slaw-marcinkiewicz {level=3}
Let $X_1, X_2, \ldots$ be i.i.d. with the mean $0$ and $\mathbb{E}[|X_1|^p] < \infty$, for a number $1 < p < 2$. Prove the strong law of Marcinkiewicz and Zygmund, $S_n / n^{1/p} \to 0$ almost surely. Follow the proof of @prop:slaw-iid-truncation with the truncation $Y_n = X_n \mathbf{1}\{|X_n| \le n^{1/p}\}$ and @lem:slaw-kronecker with $b_n = n^{1/p}$. Where do you use $p > 1$ and $p < 2$?
:::

::: exercise exr:slaw-glivenko-free {level=3}
Let $F$ be a continuous distribution function and $U_1, U_2, \ldots$ i.i.d. uniform on $(0, 1)$.

1. Use the quantile transform (@prop:pspace-quantile-sample) to show that $X_k = F^{-1}(U_k)$ has the distribution function $F$, and that $X_k \le x$ if and only if $U_k \le F(x)$.
2. Show that $D_n$ for the $X_k$ and $F$ equals $D_n$ for the $U_k$ and the uniform law, so that the law of $D_n$ does not depend on $F$.
3. Prove @prop:slaw-glivenko-cantelli for continuous $F$ from the uniform case, and prove the uniform case with the grid $x_j = j/m$.
:::

::: exercise exr:slaw-kolmogorov-1928 {level=4 source=kolmogorov1928}
Kolmogorov's paper "Über die Summen durch den Zufall bestimmter unabhängiger Größen" of 1928 proves the maximal inequality and the three series theorem. Read it and state its two inequalities and the three series theorem in the language of this chapter. Which statements of this chapter do they become? Then show that the condition $\sum_n \operatorname{Var}(X_n) / n^2 < \infty$ of his note of 1930 (@thm:slaw-kolmogorov) gives the strong law through @thm:slaw-variance-series and @lem:slaw-kronecker.
:::

::: exercise exr:slaw-khinchin-1924 {level=4 source=khinchin1924}
Khinchin's paper "Über einen Satz der Wahrscheinlichkeitsrechnung" of 1924 proves the law of the iterated logarithm for Bernoulli trials. Read it and state its result for fair signs as in @prop:slaw-lil. Follow its use of the binomial tails along the times $n_k = \lfloor \theta^k \rfloor$ for $\theta > 1$, and prove the upper half for fair signs: for each $\varepsilon > 0$, $S_n \le (1 + \varepsilon) \sqrt{2 n \log \log n}$ for all large $n$, almost surely. Use @thm:slaw-maximal or @prop:slaw-levy-inequality for the times between $n_k$ and $n_{k+1}$, and the bound $\mathbb{P}(S_n \ge x) \le e^{-x^2 / (2n)}$.
:::

::: exercise exr:slaw-table-compute {level=2 compute=true}
Let $X_n$ be independent, with $X_n = n$ with the probability $q_n = 1/(2n^2)$, and otherwise $X_n = n^{-0.6}$ or $X_n = -n^{-0.6}$ with the conditional probabilities $\frac12 + \frac14 n^{-b}$ and $\frac12 - \frac14 n^{-b}$. This is `TableLaw(b)` of `examples/P3/series`.

1. Use `ThreeSeries` with the level $c = 1$ to compute the three series up to $N = 10^3$ and $N = 10^6$, for $b = 0.5$ and $b = 0.3$.
2. Find the exact limit of the first series, and decide for each $b$ which series converge. Estimate the tail of the second series beyond $N$ by an integral.
3. Use `SeriesPath` with the seeds $14$, $15$ and $16$ to compute the partial sums at $n = 10, 10^2, \ldots, 10^6$. Do the paths agree with the verdict of @thm:slaw-three-series? Explain the growth for $b = 0.3$ by the second series.
:::

::: exercise exr:slaw-lean {level=2 lean=true}
In Mathlib, `strong_law_ae` is the strong law for pairwise independent, identically distributed, integrable variables. Prove the strong law for the squares $X_n^2$ of an i.i.d. sequence with a finite second moment. Use `iIndepFun.comp` and `iIndepFun.indepFun` to get the pairwise independence of the squares, and `IdentDistrib.comp` to get their common law.

```lean
open MeasureTheory ProbabilityTheory Filter Topology Finset

example {Ω : Type*} {m : MeasurableSpace Ω} (μ : Measure Ω) [IsProbabilityMeasure μ]
    (X : ℕ → Ω → ℝ) (hint : Integrable (fun ω ↦ X 0 ω ^ 2) μ)
    (hindep : iIndepFun X μ) (hident : ∀ i, IdentDistrib (X i) (X 0) μ μ) :
    ∀ᵐ ω ∂μ, Tendsto (fun n : ℕ ↦ (n : ℝ)⁻¹ • ∑ i ∈ range n, X i ω ^ 2) atTop
      (𝓝 μ[fun ω ↦ X 0 ω ^ 2]) := by
  sorry
```
:::
