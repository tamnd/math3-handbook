---
title: Solutions
---

## Check yourself

::: answer chk:mart-fair-games
1. W with probability $\frac12$, LW with $\frac14$ and LLW with $\frac18$ each gain $1$. LLL with probability $\frac18$ loses $1 + 2 + 4 = 7$. The mean gain is $\frac78 - \frac78 = 0$.
2. On $\{\tau > n\}$ the walk is at most $0$, and $\mathbb{E}[S_n \mathbf{1}\{\tau > n\}] = -\mathbb{P}(\tau \le n)$, which tends to $-1$. Since $\mathbb{P}(\tau > n) \to 0$, the walk on this event is far below $0$ on average.
:::

::: answer chk:mart-martingales
1. $\mathbb{E}[(S_n + \xi)^3 \mid \mathcal{F}_n] = S_n^3 + 3 S_n$, since $\mathbb{E}[\xi] = \mathbb{E}[\xi^3] = 0$ and $\mathbb{E}[\xi^2] = 1$. So $\mathbb{E}[S_{n+1}^3 - 3(n + 1) S_{n+1} \mid \mathcal{F}_n] = S_n^3 - 3n S_n$, a martingale. $S_n^2$ is a submartingale, since $\mathbb{E}[S_{n+1}^2 \mid \mathcal{F}_n] = S_n^2 + 1$, and not a martingale.
2. With $H_k$ the heads among the first $k$ tosses, $X_k = H_k + \frac{3 - k}{2}$. So $X_2 = H_2 + \frac12$, $X_1 = H_1 + 1$ and $X_0 = \frac32$.
3. $\mathbb{E}[X_n] = \mathbb{E}[X_0] = 0$ and $X_n \ge 0$, so $X_n = 0$ almost surely.
:::

::: answer chk:mart-transforms
1. $\mathbf{1}\{X_{n-1} > 0\}$ is $\mathcal{F}_{n-1}$-measurable, so it is predictable. $\mathbf{1}\{X_{n+1} > X_n\}$ depends on the future and in general is not even adapted.
2. Sum $X_k^2 - X_{k-1}^2 = 2 X_{k-1} (X_k - X_{k-1}) + (X_k - X_{k-1})^2$ over $k \le n$. For the fair walk the squares are $1$, and $(H \cdot S)_n = \frac12 (S_n^2 - n)$.
:::

::: answer chk:mart-stopping
1. $\{\tau + 1 = n\} = \{\tau = n - 1\} \in \mathcal{F}_{n-1} \subseteq \mathcal{F}_n$, so $\tau + 1$ is a stopping time. $\{\tau - 1 = n\} = \{\tau = n + 1\}$ is in $\mathcal{F}_{n+1}$ but in general not in $\mathcal{F}_n$. For the first time $\tau$ at which the fair walk is at $1$, $\tau - 1$ is not a stopping time.
2. No. The event that the last time is $n$ needs $X_{n+1}, \ldots, X_{10} \notin B$, which is not known at time $n$. @exr:mart-hit-time gives an example.
3. $\{\tau \le \sigma\} \cap \{\tau = n\} = \{\tau = n\} \cap \{\sigma \le n - 1\}^c \in \mathcal{F}_n$.
:::

::: answer chk:mart-optional-stopping
1. The stopped walk is bounded, so $0 = b \, \mathbb{P}(S_\tau = b) - a \, \mathbb{P}(S_\tau = -a)$, and $\mathbb{P}(S_\tau = b) = \frac{a}{a + b}$. As in @prop:mart-gambler-ruin, $\mathbb{E}[\tau] = \mathbb{E}[S_\tau^2] = \frac{a b^2 + b a^2}{a + b} = ab$.
2. HTTH has the overlaps $1$ and $4$, so the mean is $2 + 16 = 18$. HHTT has only the overlap $4$, so the mean is $16$.
3. Part 1 fails, since $\tau$ is not bounded. Condition (a) fails, since the increments $2^{k-1}$ are not bounded, although $\mathbb{E}[\tau] = 2$. Condition (b) fails, since $X_{\tau \wedge n} = 1 - 2^n$ on $\{\tau > n\}$.
:::

::: answer chk:mart-wald
1. The rolls are i.i.d. with the mean $\frac72$, and the first $6$ comes at a geometric time with the mean $6$. So the mean sum is $21$.
2. The ratio of the bounds tends to $1$, so $\mathbb{E}[\tau] \sim a^2/\sigma^2$.
3. For the first time $\tau$ at which the fair walk is at $1$, $\tau < \infty$ and $\mathbb{E}[S_\tau] = 1$, but $\mathbb{E}[\xi_1] \, \mathbb{E}[\tau] = 0 \cdot \infty = 0$. So the identity fails. The proof needs $\mathbb{E}[\tau] < \infty$ for the integrable bound $W$.
:::

::: answer chk:mart-doob
1. $\mathbb{E}[S_k^2 - S_{k-1}^2 \mid \mathcal{F}_{k-1}] = 2\mu S_{k-1} + \sigma^2 + \mu^2$. With $S_0 = 0$, $A_n = n(\sigma^2 + \mu^2) + 2\mu \sum_{k < n} S_k$ and $M_n = S_n^2 - A_n$.
2. By @eq:mart-maximal-p with $p = 2$, the probability is at most $\frac{1}{100}$. By @thm:mart-doob-lp, $\mathbb{E}[\max_{k \le n} M_k^2] \le 4$.
3. $\mathbb{E}\lvert S_1 \rvert = 1$, $\mathbb{E}\lvert S_2 \rvert = \frac{2 + 0 + 0 + 2}{4} = 1$ and $\mathbb{E}\lvert S_3 \rvert = \frac{2 \cdot 3 + 6 \cdot 1}{8} = \frac32$. The formula gives $1$, $1 + 0$ and $1 + 0 + \frac12$.
:::

::: answer chk:mart-azuma
1. $\exp(-900/200) = e^{-4.5} = 0.0111$. The exact value is $\mathbb{P}(\text{at least } 65 \text{ heads}) = 0.00176$.
2. The ball leaves one bin, which may become empty, and enters another, which may stop being empty. The other bins do not change, so $Z$ changes by $-1$, $0$ or $1$.
3. If $I$ is a largest independent set of $G$, then $I \setminus \{v\}$ is independent in the new graph $G'$. So $\alpha(G') \ge \alpha(G) - 1$, and by symmetry $\alpha(G) \ge \alpha(G') - 1$.
:::

## Exercises

::: solution exr:mart-which
1. $\mathbb{E}[S_{n+1}^2 \mid \mathcal{F}_n] = S_n^2 + 1$, so $S_n^2$ is a submartingale. $\mathbb{E}[S_{n+1} - (n + 1) \mid \mathcal{F}_n] = S_n - n - 1$, so $S_n - n$ is a supermartingale. Neither is a martingale.
2. $\mathbb{E}[S_{n+1}^4 \mid \mathcal{F}_n] = S_n^4 + 6 S_n^2 + 1$ and $\mathbb{E}[S_{n+1}^2 \mid \mathcal{F}_n] = S_n^2 + 1$. So the conditional mean of the process at time $n + 1$ is $S_n^4 + 6 S_n^2 + 1 - 6(n + 1)(S_n^2 + 1) + 3(n + 1)^2 + 2(n + 1)$, which is $S_n^4 - 6n S_n^2 + 3n^2 + 2n$. It is a martingale.
3. $\max_{k \le n + 1} S_k \ge \max_{k \le n} S_k$, and both are bounded by $n + 1$. So it is a submartingale.
4. $\mathbb{E}[e^{S_{n+1}} \mid \mathcal{F}_n] = e^{S_n} \cosh 1 \ge e^{S_n}$, so $e^{S_n}$ is a submartingale. Part 3 of @prop:mart-examples with the factors $e^{\xi_k} / \cosh 1$ makes $e^{S_n} / \cosh(1)^n$ a martingale.
:::

::: solution exr:mart-hit-time
1. $\{\tau + \sigma = n\} = \bigcup_{k \le n} \{\tau = k\} \cap \{\sigma = n - k\}$, and each set is in $\mathcal{F}_n$.
2. $\{\lambda = 0\}$ is the event that the walk does not return to $0$ by time $10$. It contains the path of ten up-steps, with the probability $2^{-10}$, and it misses $\{S_2 = 0\}$, with the probability $\frac12$. So its probability is neither $0$ nor $1$, and it is not in $\mathcal{F}_0 = \{\emptyset, \Omega\}$.
:::

::: solution exr:mart-ruin-numbers
Here $\rho = \frac{19}{18}$.

1. $r_{10} = 0.6320$ and $k_{10} = 97.66$.
2. $r_{50} = 0.9372$ and $k_{50} = 1617.7$.
3. This is the game with $i = 1$ and $N = 2$: $r_1 = \frac{\rho - \rho^2}{1 - \rho^2} = \frac{\rho}{1 + \rho} = \frac{19}{37} = 0.5135$. Each round costs her on average $\frac{1}{37}$ of the stake. Bold play gives the house edge fewer rounds to act, and it lowers the ruin probability.
:::

::: solution exr:mart-likelihood
1. The factors $g(X_k)/f(X_k) \ge 0$ are i.i.d. with the mean $\int (g/f) f \, dx = \int g \, dx = 1$. Part 3 of @prop:mart-examples applies.
2. $g(x)/f(x) = e^{\theta x - \theta^2/2}$, so $L_n = \exp(\theta S_n - n\theta^2/2)$.
3. By the strong law (@thm:slaw-kolmogorov), $\frac1n \log L_n = \theta \frac{S_n}{n} - \frac{\theta^2}{2} \to -\frac{\theta^2}{2} < 0$ almost surely. So $L_n \to 0$ almost surely, while $\mathbb{E}[L_n] = 1$ for each $n$.
:::

::: solution exr:mart-transform-l2
The product $H_k (X_k - X_{k-1})$ is integrable by the Cauchy-Schwarz inequality, so $H \cdot X$ is adapted and integrable. Taking out what is known (@thm:cexp-properties) is valid for an integrable product, and gives $\mathbb{E}[H_{n+1} (X_{n+1} - X_n) \mid \mathcal{F}_n] = H_{n+1} \, \mathbb{E}[X_{n+1} - X_n \mid \mathcal{F}_n] = 0$.
:::

::: solution exr:mart-polya
A sequence of $n$ draws with $k - 1$ red and $n - k + 1$ blue has the probability $\frac{(k - 1)! \, (n - k + 1)!}{(n + 1)!}$ in each order, since the numerators run through $1, \ldots, k - 1$ and $1, \ldots, n - k + 1$, and the denominators through $2, \ldots, n + 1$. There are $\binom{n}{k - 1}$ orders, so $\mathbb{P}(R_n = k) = \frac{n!}{(n + 1)!} = \frac{1}{n + 1}$. Then $\mathbb{E}[R_n] = \frac{n + 2}{2}$ and $\operatorname{Var}(R_n) = \frac{(n + 1)^2 - 1}{12} = \frac{n(n + 2)}{12}$. Divide by $n + 2$ and $(n + 2)^2$. For $n = 1000$ the exact values $0.5$ and $0.08317$ agree with the run, $0.50021$ and $0.08296$.
:::

::: solution exr:mart-ruin-drift
1. Let $\rho = q/p > 1$, and let $\tau$ be the first time at $b$. The martingale $\rho^{S_{\tau \wedge n}}$ lies in $(0, \rho^b]$. On $\{\tau < \infty\}$ it tends to $\rho^b$. On $\{\tau = \infty\}$, $S_n / n \to p - q < 0$ by the strong law, so $S_n \to -\infty$ and $\rho^{S_n} \to 0$. Bounded convergence gives $1 = \rho^b \, \mathbb{P}(\tau < \infty)$.
2. Let $\sigma$ be the first time at $-1$. Since $S_n - (p - q)n$ is a martingale and $S_{\sigma \wedge n} \ge -1$, part 1 of @thm:mart-optional-stopping gives $(q - p) \, \mathbb{E}[\sigma \wedge n] = -\mathbb{E}[S_{\sigma \wedge n}] \le 1$. Monotone convergence gives $\mathbb{E}[\sigma] < \infty$. Then @thm:mart-wald gives $-1 = (p - q) \, \mathbb{E}[\sigma]$.
:::

::: solution exr:mart-lundberg
$M_k = e^{R W_k}$ is a product of the i.i.d. factors $e^{R Z_j} \ge 0$ with the mean $1$, so it is a martingale with $M_0 = 1$ by part 3 of @prop:mart-examples. Let $\tau = \min\{k : W_k > u\}$. Part 1 of @thm:mart-optional-stopping at the bounded time $\tau \wedge n$ gives
$$ 1 = \mathbb{E}[M_{\tau \wedge n}] \ge \mathbb{E}\big[M_\tau \mathbf{1}\{\tau \le n\}\big] \ge e^{Ru} \, \mathbb{P}(\tau \le n) , $$
since $M \ge 0$ and $M_\tau > e^{Ru}$. Let $n \to \infty$.
:::

::: solution exr:mart-azuma-lcs
$L_n$ is a function of $2n$ independent letters. If one letter changes, a common subsequence of length $L$ loses at most one matched pair, so the new $L_n$ is at least $L - 1$. By symmetry $L_n$ changes by at most $1$. Part 2 of @prop:mart-azuma with $2n$ coordinates and $c_k = 1$ gives $e^{-s^2/(4n)}$ for each tail.
:::

::: solution exr:mart-doob-l1
1. $\sup_n M_n \ge m$ exactly when the walk from $1$ reaches $m$ before $0$, which has the probability $\frac1m$ by @prop:mart-gambler-ruin. Since $\sup_n M_n$ takes integer values, $\mathbb{E}[\sup_n M_n] = \sum_{m \ge 1} \frac1m = \infty$.
2. $M_n \ge 0$ and $\mathbb{E}[M_n] = 1$ for each $n$. By monotone convergence $\mathbb{E}[\max_{k \le n} M_k] \to \infty$, so no constant $C$ works for all $n$.
:::

::: solution exr:mart-mcdiarmid
1. Since $\mathbb{E}[D_k \mid \mathcal{F}_{k-1}] = 0$, we have $A_k \le 0 \le A_k + c_k$ almost surely. For $x \in [A_k, A_k + c_k]$, convexity gives $e^{\theta x} \le \frac{A_k + c_k - x}{c_k} e^{\theta A_k} + \frac{x - A_k}{c_k} e^{\theta (A_k + c_k)}$. Put $x = D_k$ and take $\mathbb{E}[\,\cdot \mid \mathcal{F}_{k-1}]$. The right side becomes the function that the proof of Hoeffding's lemma bounds by $e^{\theta^2 c_k^2/8}$, for each value of $A_k$. The induction of @prop:mart-azuma gives $\mathbb{E}[e^{\theta(M_n - M_0)}] \le e^{\theta^2 v/8}$ with $v = \sum_k c_k^2$, and $\theta = 4s/v$ in Markov's inequality gives $e^{-2s^2/v}$.
2. Let $A_k = \min_y g_k(\xi_1, \ldots, \xi_{k-1}, y) - M_{k-1}$, a minimum of finitely many measurable functions. Then $D_k = g_k(\xi_1, \ldots, \xi_k) - M_{k-1}$ lies in $[A_k, A_k + c_k]$, since the values of $g_k$ at points that differ only in the coordinate $k$ differ by at most $c_k$. Apply part 1.
:::

::: solution exr:mart-exponential-hitting
1. $M_n = e^{\theta S_n} / \cosh(\theta)^n$ is a martingale by part 3 of @prop:mart-examples. Since $S_{\tau \wedge n} \le 1$, $0 < M_{\tau \wedge n} \le e^\theta$. On $\{\tau < \infty\}$, $M_{\tau \wedge n} \to e^\theta \cosh(\theta)^{-\tau}$. On $\{\tau = \infty\}$, $M_n \le e^\theta \cosh(\theta)^{-n} \to 0$. Bounded convergence gives $\mathbb{E}[\cosh(\theta)^{-\tau}] = e^{-\theta}$, with $s^\infty = 0$. Put $s = 1/\cosh \theta$. Then $e^\theta = \frac{1 + \sqrt{1 - s^2}}{s}$ and $e^{-\theta} = \frac{1 - \sqrt{1 - s^2}}{s}$.
2. Let $s \uparrow 1$: monotone convergence gives $\mathbb{P}(\tau < \infty) = 1$. Also $\frac{1 - s^\tau}{1 - s} = 1 + s + \cdots + s^{\tau - 1}$ increases to $\tau$. Its mean is $\frac{1}{s}\Big(\sqrt{\frac{1 + s}{1 - s}} - 1\Big)$, which tends to $\infty$.
:::

::: solution exr:mart-ville1939
1. Ville's martingale is the capital of a gambler who bets at fair odds on the next toss, with a stake that depends on the past tosses, and who never goes into debt. The capital after $n$ tosses is the average of its two values after the next toss. This is a nonnegative martingale for the natural filtration of fair tosses.
2. Let $\tau = \min\{n : M_n \ge \lambda\}$. Part 1 of @thm:mart-optional-stopping for supermartingales and $M \ge 0$ give $\mathbb{E}[M_0] \ge \mathbb{E}[M_{\tau \wedge n}] \ge \lambda \, \mathbb{P}(\tau \le n)$. Let $n \to \infty$.
3. Ville took any countable family of selection rules. He built a sequence of $0$ and $1$ in which the frequency of $1$ tends to $\frac12$ along each selected subsequence, but stays at least $\frac12$ in each initial segment. Such sequences form an event of probability $0$, and a martingale that bets on $1$ grows without bound on it. So betting systems with varying stakes test randomness better than selection rules.
:::

::: solution exr:mart-doob1953
1. Doob's semi-martingale satisfies $\mathbb{E}[X_{n+1} \mid \mathcal{F}_n] \ge X_n$, so it is our submartingale. His lower semi-martingale is our supermartingale.
2. For bounded stopping times Doob's theorem is part 1. For unbounded times he asks that $X_\tau$ be integrable and that $\liminf_n \mathbb{E}\big[\lvert X_n \rvert \mathbf{1}\{\tau > n\}\big] = 0$. Both conditions of part 2 give this. Under (b), $\lvert X_n \rvert \le K$ on $\{\tau > n\}$. Under (a), $\lvert X_n \rvert \le \lvert X_0 \rvert + c\tau$ on $\{\tau > n\}$, and dominated convergence applies.
3. Doob's inequality is $\lambda \, \mathbb{P}(\max_{k \le n} X_k \ge \lambda) \le \mathbb{E}[X_n \mathbf{1}\{\max_{k \le n} X_k \ge \lambda\}]$, the same as @thm:mart-doob-maximal, and he derives the $L^p$ inequality from it as in @thm:mart-doob-lp.
:::

::: solution exr:mart-waiting-compute
1. HHH and TTT: $14$. HTH and THT: $10$. HHT, HTT, THH and TTH: $8$.
2. GATTACA has only the overlap $7$, so the mean is $4^7 = 16\,384$.
3. HHHHH and TTTTT have the overlaps $1, \ldots, 5$ and the mean $62$. Twelve words, among them HHHHT and HHTHT, have only the overlap $5$ and the least mean $32$.
:::

::: solution exr:mart-lean-optional
The submartingale inequality for $X$ gives one direction. For the other, apply it to $-X$, and move the minus sign out of the integrals.

```lean
open MeasureTheory

example {Ω : Type*} [mΩ : MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]
    {𝒢 : Filtration ℕ mΩ} {X : ℕ → Ω → ℝ} {τ σ : Ω → WithTop ℕ}
    (hX : Martingale X 𝒢 μ) (hτ : IsStoppingTime 𝒢 τ) (hσ : IsStoppingTime 𝒢 σ)
    (hle : τ ≤ σ) {N : ℕ} (hbdd : ∀ ω, σ ω ≤ N) :
    ∫ ω, stoppedValue X τ ω ∂μ = ∫ ω, stoppedValue X σ ω ∂μ := by
  apply le_antisymm (hX.submartingale.expected_stoppedValue_mono hτ hσ hle hbdd)
  have h := hX.neg.submartingale.expected_stoppedValue_mono hτ hσ hle hbdd
  have e : ∀ ρ : Ω → WithTop ℕ, stoppedValue (-X) ρ = -stoppedValue X ρ := fun ρ => rfl
  simp only [e, Pi.neg_apply, integral_neg] at h
  linarith
```
:::
