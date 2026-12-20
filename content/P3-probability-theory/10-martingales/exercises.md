---
title: Exercises
---

::: exercise exr:mart-which {level=1}
Let $S_n$ be the fair walk. Decide which of these processes are martingales, submartingales or supermartingales.

1. $S_n^2$ and $S_n - n$.
2. $S_n^4 - 6n S_n^2 + 3n^2 + 2n$.
3. $\max_{k \le n} S_k$.
4. $e^{S_n}$ and $e^{S_n} / \cosh(1)^n$.
:::

::: exercise exr:mart-hit-time {level=1}
1. Show that $\tau + \sigma$ is a stopping time when $\tau$ and $\sigma$ are.
2. For the fair walk, let $\lambda = \max\{n \le 10 : S_n = 0\}$. Show that $\lambda$ is not a stopping time for the natural filtration.
:::

::: exercise exr:mart-ruin-numbers {level=1}
A player bets on red at roulette, which wins with $p = \frac{18}{37}$.

1. With $i = 10$ and $N = 20$ and a stake of $1$, find $r_{10}$ and $k_{10}$ with @prop:mart-gambler-ruin.
2. Find $r_{50}$ and $k_{50}$ for $N = 100$.
3. She bets $10$ in each round instead, from $10$ with the goal $20$. Find her ruin probability, and explain the result.
:::

::: exercise exr:mart-likelihood {level=2}
Let $X_1, X_2, \ldots$ be i.i.d. with a density $f > 0$, let $g$ be another density, and let $L_n = \prod_{k \le n} g(X_k)/f(X_k)$.

1. Show that $(L_n)$ is a martingale with $\mathbb{E}[L_n] = 1$.
2. For $f$ the standard normal density and $g$ the normal density with mean $\theta \ne 0$ and variance $1$, write $L_n$ with $S_n = X_1 + \cdots + X_n$.
3. In part 2, show that $L_n \to 0$ almost surely.
:::

::: exercise exr:mart-transform-l2 {level=2}
Let $(X_n)$ be a martingale and $(H_n)$ predictable, with $H_n$ and $X_n$ in $L^2$ for each $n$. Show that $H \cdot X$ is a martingale.
:::

::: exercise exr:mart-polya {level=2}
In Pólya's urn of @ex:mart-polya, show that $\mathbb{P}(R_n = k) = \frac{1}{n + 1}$ for $k = 1, \ldots, n + 1$. Deduce $\mathbb{E}[M_n] = \frac12$ and $\operatorname{Var}(M_n) = \frac{n}{12(n + 2)}$, and compare with the run of seed $7$.
:::

::: exercise exr:mart-ruin-drift {level=2}
Let $S_n$ be a walk from $0$ with steps $+1$ with probability $p < \frac12$ and $-1$ with probability $q = 1 - p$.

1. Use the martingale $(q/p)^{S_n}$ to show that the walk ever reaches $b \ge 1$ with probability $(p/q)^b$.
2. Use @thm:mart-wald to show that the first time at $-1$ has the mean $\frac{1}{q - p}$. Show first that this mean is finite.
:::

::: exercise exr:mart-lundberg {level=2}
Let $Z_1, Z_2, \ldots$ be i.i.d. with $\mathbb{E}[e^{R Z_1}] = 1$ for some $R > 0$, and let $W_k = Z_1 + \cdots + Z_k$. Prove Lundberg's bound $\mathbb{P}(W_k > u \text{ for some } k) \le e^{-Ru}$ of @prop:ldev-lundberg with the martingale $e^{R W_k}$ and @thm:mart-optional-stopping at bounded times.
:::

::: exercise exr:mart-azuma-lcs {level=2}
Let $L_n$ be the length of a longest common subsequence of two words of $n$ independent letters each. Show that $\mathbb{P}(\lvert L_n - \mathbb{E}[L_n] \rvert \ge s) \le 2 e^{-s^2/(4n)}$.
:::

::: exercise exr:mart-doob-l1 {level=3}
Let $S_n$ be the fair walk from $1$, let $\tau$ be its first time at $0$, and $M_n = S_{\tau \wedge n}$.

1. Show that $\mathbb{P}(\sup_n M_n \ge m) = \frac1m$ for $m \ge 1$, and that $\mathbb{E}[\sup_n M_n] = \infty$.
2. Deduce that no constant $C$ gives $\mathbb{E}[\max_{k \le n} \lvert M_k \rvert] \le C \, \mathbb{E}\lvert M_n \rvert$ for all martingales and all $n$.
:::

::: exercise exr:mart-mcdiarmid {level=3}
1. Let $(M_n)$ be a martingale, and let $D_k = M_k - M_{k-1}$ lie in $[A_k, A_k + c_k]$, where $A_k$ is $\mathcal{F}_{k-1}$-measurable. Use the proof of Hoeffding's lemma (P1, @lem:lln-hoeffding-lemma) to show $\mathbb{P}(M_n - M_0 \ge s) \le \exp(-2s^2 / \sum_k c_k^2)$.
2. Deduce the same bound for $Z - \mathbb{E}[Z]$ in part 2 of @prop:mart-azuma. You may take each $E_k$ finite.
:::

::: exercise exr:mart-exponential-hitting {level=3}
Let $\tau$ be the first time the fair walk from $0$ reaches $1$.

1. For $\theta > 0$, apply optional stopping to $e^{\theta S_n} / \cosh(\theta)^n$, and show that $\mathbb{E}[s^\tau] = \frac{1 - \sqrt{1 - s^2}}{s}$ for $0 < s < 1$.
2. Deduce again that $\tau < \infty$ almost surely and $\mathbb{E}[\tau] = \infty$.
:::

::: exercise exr:mart-ville1939 {level=4 source=ville1939}
Jean Ville's thesis of 1939 named the martingale and used it against the collectives of von Mises.

1. Find Ville's definition of a martingale as a betting system, and write it in the language of @def:mart-martingale.
2. Ville proved that a nonnegative supermartingale $(M_n)$ satisfies $\mathbb{P}(\sup_n M_n \ge \lambda) \le \mathbb{E}[M_0] / \lambda$. Prove it with @thm:mart-optional-stopping.
3. Describe Ville's sequence that passes every countable family of selection rules but that a gambler can still beat.
:::

::: exercise exr:mart-doob1953 {level=4 source=doob1953}
Chapter VII of Doob's Stochastic Processes of 1953 treats martingales.

1. Doob writes "semi-martingale" and "lower semi-martingale". Match these words with the words of @def:mart-martingale.
2. Find Doob's theorem on optional sampling, and compare its conditions with those of @thm:mart-optional-stopping.
3. Find the maximal inequality of the chapter, and compare it with @thm:mart-doob-maximal.
:::

::: exercise exr:mart-waiting-compute {level=2 compute=true}
Use `WaitingTime` and `Overlaps` of `examples/P3/martingale`.

1. Find $\mathbb{E}[\tau]$ for the eight words of length $3$ over $\{H, T\}$.
2. Find the mean waiting time for GATTACA over the alphabet $\{A, C, G, T\}$.
3. Which word of length $5$ over $\{H, T\}$ has the longest mean waiting time, and which has the shortest?
:::

::: exercise exr:mart-lean-optional {level=2 lean=true}
Mathlib proves part 1 of @thm:mart-optional-stopping for submartingales as `MeasureTheory.Submartingale.expected_stoppedValue_mono`. There, a stopping time takes values in `WithTop ℕ`, and `stoppedValue X τ` is $X_\tau$. Prove the equality for a martingale, with `Martingale.submartingale` and `Martingale.neg`.

```lean
open MeasureTheory

example {Ω : Type*} [mΩ : MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]
    {𝒢 : Filtration ℕ mΩ} {X : ℕ → Ω → ℝ} {τ σ : Ω → WithTop ℕ}
    (hX : Martingale X 𝒢 μ) (hτ : IsStoppingTime 𝒢 τ) (hσ : IsStoppingTime 𝒢 σ)
    (hle : τ ≤ σ) {N : ℕ} (hbdd : ∀ ω, σ ω ≤ N) :
    ∫ ω, stoppedValue X τ ω ∂μ = ∫ ω, stoppedValue X σ ω ∂μ := by
  sorry
```
:::
