---
title: Solutions
---

## Check yourself

::: answer chk:brown-scaling-walks
1. For $n = 100$ it is $\min(25, 75)/100 = 0.25$. For $n = 10$ it is $\min(\lfloor 2.5 \rfloor, \lfloor 7.5 \rfloor)/10 = 0.2$.
2. By the proof of @prop:brown-walk-fdd with the times $\frac12$ and $1$, the vector of the two increments tends to a vector $D$ with independent coordinates $N(0, \frac12)$.
3. Yes: the vector is a linear image of independent normal steps, so it is Gaussian for each $n$. Its covariance is $\min(\lfloor nt_i \rfloor, \lfloor nt_j \rfloor)/n$, which equals $\min(t_i, t_j)$ when the $nt_i$ are integers.
:::

::: answer chk:brown-definition
1. $B_3 - B_1 \sim N(0, 2)$, and $\operatorname{Cov}(B_1, B_3 - B_1) = 1 - 1 = 0$.
2. No: $c(1, 1) - 2c(1, 2) + c(2, 2) = 1 - 4 + 2 = -1 < 0$.
3. Yes, each vector $(t_i Z)_i$ is a linear image of $Z$. The covariance is $st$. It is not a Brownian motion: $\operatorname{Var} X_2 = 4 \ne 2$, and the increments $X_1 = Z$ and $X_2 - X_1 = Z$ are not independent.
:::

::: answer chk:brown-levy
1. $P_1(\frac12) = \frac12 Z_0 + \frac12 Z_{1,1}$ and $P_1(\frac14) = \frac14 Z_0 + \frac14 Z_{1,1}$, since $s_{1,1}(\frac14) = \frac14$.
2. $\operatorname{Var} P_1(\frac14) = \frac1{16} + \frac1{16} = \frac18$. The missing $\frac18 = s_{2,1}(\frac14)^2$ comes from level $2$. Higher levels vanish at $\frac14$.
3. The supremum of $\lvert F_n \rvert$ is the largest of the $2^{n-1}$ terms of level $n$. All of them must be small at once. The union bound costs the factor $2^{n-1}$, and the Gaussian tail beats it.
:::

::: answer chk:brown-invariance
1. $2 B_{t/4}$ is the scaling with $c = \frac14$, so it has the law $N(0, t)$. Also $B_9 - B_5 \sim N(0, 4)$.
2. $\mathbb{P}(M_4 \ge 2) = \mathbb{P}(M_1 \ge 2/\sqrt{4}) = \mathbb{P}(M_1 \ge 1)$. They are equal.
3. The variance is $2t - 2t + t = t$. For $s < t$ the covariance is $2s - \min(2s, t) - s + s = 2s - \min(2s, t)$, which is $0$ for $t \ge 2s$ and not $\min(s, t) = s$. So it is not a Brownian motion.
:::

::: answer chk:brown-paths
1. $Q = n \cdot n^{-2} = 1/n$, with the limit $0$.
2. $\mathbb{E} Q = 1$ and $\operatorname{Var} Q = 2\big(\frac1{16} + \frac9{16}\big) = \frac54$.
3. $B_t / t \sim N(0, 1/t)$, and $\mathbb{P}(\lvert B_t / t \rvert > 1) = \mathbb{P}(\lvert Z \rvert > \sqrt{t}) \to 1$. Suppose that $B$ had a derivative at $0$ on an event of probability $p > 0$. Then for some $K$ and some $\delta > 0$, the event $\{\lvert B_t / t \rvert \le K$ for all $t \in (0, \delta]\}$ has a probability at least $p/2$. So $\mathbb{P}(\lvert B_t / t \rvert \le K) \ge p/2$ for each $t \le \delta$. But $\mathbb{P}(\lvert B_t / t \rvert \le K) = \mathbb{P}(\lvert Z \rvert \le K\sqrt{t}) \to 0$, a contradiction. So $B$ has a derivative at $0$ with probability $0$.
:::

::: answer chk:brown-martingales
1. With $a = 1$ and $b = 3$: $\mathbb{P}(B_\tau = 3) = \frac{a}{a + b} = \frac14$ and $\mathbb{E}[\tau] = 3$.
2. $\mathbb{P}(M_4 = 1) = \mathbb{P}(S_4 = 1) + \mathbb{P}(S_4 = 2) = 0 + \frac{4}{16} = \frac14$. The four paths are $+-+-$, $+--+$, $+---$ and $-++-$.
3. $2\,\mathbb{P}(B_4 \ge 2) = 2\big(1 - \Phi(1)\big) \approx 0.3173$.
:::

::: answer chk:brown-simulation
1. By @eq:brown-bridge, $B_{1/4} \sim N\big(\frac14, \frac{(1/4)(3/4)}{1}\big) = N(\frac14, \frac3{16})$.
2. We need $0.25/\sqrt{n} < 0.001$, so $n > 62\,500$: the level $16$, with $65\,536$ steps.
3. If some grid value reaches $1$, then the maximum over $[0, 1]$ reaches $1$. The value $B_1$ is itself a grid value with the exact law $N(0, 1)$, so its indicator has the exact mean.
:::

::: answer chk:brown-next
1. Yes, $\lvert w(1) - v(1) \rvert \le \sup_t \lvert w(t) - v(t) \rvert$. Donsker's theorem gives $\widetilde{W}_n(1) = S_n / \sqrt{n} \Rightarrow N(0, 1)$, the central limit theorem.
2. $X_t \ge 1$ if and only if $B_t \ge t/2$, so $\mathbb{P}(X_t \ge 1) = 1 - \Phi(\sqrt{t}/2) \to 0$.
3. Yes, $\lvert \int_0^1 w - \int_0^1 v \rvert \le \sup_t \lvert w(t) - v(t) \rvert$. The limit law is that of $\int_0^1 B_t \, dt$, which is $N(0, \frac13)$ by @exr:brown-wiener1923.
:::

## Exercises

::: solution exr:brown-covariance
$\operatorname{Cov}(B_2, B_5) = 2$. Next, $\operatorname{Cov}(B_2 + B_5, B_5 - B_2) = \operatorname{Var} B_5 - \operatorname{Var} B_2 = 3$. Last, $\operatorname{Var}(B_1 + B_2 + B_3) = 1 + 2 + 3 + 2(1 + 1 + 2) = 14$.
:::

::: solution exr:brown-increment-law
$B_2 - B_1 \sim N(0, 1)$, and $\mathbb{P}(B_2 - B_1 > 1) = 1 - \Phi(1) \approx 0.1587$. The event $\{B_2 > B_1 > 0\}$ is $\{B_1 > 0\} \cap \{B_2 - B_1 > 0\}$, two independent events of probability $\frac12$, so its probability is $\frac14$.
:::

::: solution exr:brown-bridge-variance
1. $\operatorname{Var} X_t = t - 2t \cdot t + t^2 = t(1 - t)$. For $s \le t$, $\operatorname{Cov}(X_s, X_t) = s - st - ts + st = s(1 - t)$.
2. $\operatorname{Cov}(X_t, B_1) = t - t \cdot 1 = 0$.
:::

::: solution exr:brown-sum-law
$B_1 + B_2 = 2 B_1 + (B_2 - B_1)$ is a sum of independent normal variables with the variances $4$ and $1$, so it has the law $N(0, 5)$. Then $\mathbb{P}(B_1 + B_2 > \sqrt{5}) = 1 - \Phi(1) \approx 0.1587$.
:::

::: solution exr:brown-exit-numbers
By @prop:brown-exit with $a = 2$ and $b = 3$: the path leaves at $-2$ with the probability $\frac35$ and at $3$ with the probability $\frac25$, and $\mathbb{E}[\tau] = 6$.
:::

::: solution exr:brown-scaling-covariance
1. The process is Gaussian with the mean $0$ and continuous paths for each $a$. Its covariance is $c^{-2a} \min(cs, ct) = c^{1 - 2a} \min(s, t)$. This equals $\min(s, t)$ for all $c$ only for $a = \frac12$.
2. $\widetilde{B}_u = \frac12 B_{4u}$ is a Brownian motion by part 2 of @thm:brown-invariance, and $\max_{s \le 4} B_s = \max_{u \le 1} B_{4u} = 2 \max_{u \le 1} \widetilde{B}_u$. So $\mathbb{P}(\max_{s \le 4} B_s \ge 2) = \mathbb{P}(\max_{u \le 1} \widetilde{B}_u \ge 1) = 2(1 - \Phi(1)) \approx 0.3173$, by @prop:brown-maximum.
:::

::: solution exr:brown-time-inversion
For $0 < s < t$, $1/t < 1/s$, so
$$ \operatorname{Var}(X_t - X_s) = t^2 \cdot \frac1t + s^2 \cdot \frac1s - 2ts \cdot \frac1t = t - s . $$
For $0 < u \le s < t$, $\operatorname{Cov}(X_u, X_t - X_s) = ut \cdot \frac1t - us \cdot \frac1s = 0$, and for $u = 0$ the covariance is $0$ since $X_0 = 0$. For $0 = t_0 < t_1 < \cdots < t_m$ the increments of $X$ are linear in $B$ at the times $1/t_i$, so they form a Gaussian vector. An increment over $[t_{j-1}, t_j]$ is uncorrelated with $X_{t_i}$ and $X_{t_{i-1}}$ for $i < j$, so with the earlier increments. By @prop:lind-uncorrelated-independent the increments are independent with the laws $N(0, t_i - t_{i-1})$. @prop:brown-increments gives part 1 of @def:brown-brownian.
:::

::: solution exr:brown-qv-moments
1. As in the proof of @thm:brown-quadratic-variation: $\mathbb{E}\, \Delta_k^2 = h_k$ and $\operatorname{Var} \Delta_k^2 = 2h_k^2$, and the terms are independent.
2. By the Cauchy-Schwarz inequality, $t^2 = (\sum_k h_k)^2 \le n \sum_k h_k^2$, with equality only for $h_k = t/n$. So $\operatorname{Var} Q \ge 2t^2/n$.
3. $2/64 = 0.03125$. A sample variance of $20\,000$ nearly normal values has a relative standard error of about $\sqrt{2/20\,000} = 1\%$. The difference $0.03171 - 0.03125$ is $1.5\%$, within two standard errors.
:::

::: solution exr:brown-reflection-ten
1. $S_{10}$ is even, so $\mathbb{P}(S_{10} \ge 3) = \mathbb{P}(S_{10} > 3) = \mathbb{P}(S_{10} \ge 4) = (120 + 45 + 10 + 1)/1024 = 176/1024$. So $\mathbb{P}(M_{10} \ge 3) = 352/1024 = 0.34375$. The counts give $120 + 120 + 45 + 45 + 10 + 10 + 1 + 1 = 352$ paths with a maximum of at least $3$.
2. With $a = 3$ and $b = 0$: $\mathbb{P}(S_{10} = 6) = \binom{10}{8}/1024 = 45/1024$.
:::

::: solution exr:brown-bridge-psd
Since $t_i \le 1$, $\sum_{i,j} a_i a_j \min(t_i, t_j) = \int_0^1 f^2$ and $\sum_i a_i t_i = \int_0^1 f$. So
$$ \sum_{i,j} a_i a_j \big(\min(t_i, t_j) - t_i t_j\big) = \int_0^1 f^2 - \Big(\int_0^1 f\Big)^2 \ge 0 , $$
by the Cauchy-Schwarz inequality $\big(\int_0^1 f \cdot 1\big)^2 \le \int_0^1 f^2 \cdot \int_0^1 1$.
:::

::: solution exr:brown-levy-route
1. By Markov's inequality, $\mathbb{P}(\lvert Z \rvert > x) \le 3/x^4$. A union over the $2^{n-1}$ variables of level $n$ gives $\mathbb{P}(M_n > 2^{n/3}) \le 2^{n-1} \cdot 3 \cdot 2^{-4n/3} = \frac32 2^{-n/3}$. These bounds have a finite sum, so almost surely $M_n \le 2^{n/3}$ for large $n$, by Borel and Cantelli. Then $\sup \lvert F_n \rvert \le 2^{-(n+1)/2} 2^{n/3} = 2^{-1/2} 2^{-n/6}$, a summable bound, and the M-test applies.
2. On the left half of the support, $\int_0^t h_{n,k}$ grows linearly with the slope $2^{(n-1)/2}$, from $0$ to $2^{(n-1)/2} 2^{-n} = 2^{-(n+1)/2}$ at the centre. On the right half it falls back to $0$, and it stays $0$ after the support. This is $s_{n,k}$. Also $\int h_{n,k}^2 = 2^{n-1} \cdot 2 \cdot 2^{-n} = 1$, and $s_0(t) = \int_0^t h_0$.
3. Each Schauder function is $e(t) = \langle \mathbf{1}_{[0, t]}, h \rangle$ for its Haar function $h$. Parseval's identity gives $\min(s, t) = \langle \mathbf{1}_{[0, s]}, \mathbf{1}_{[0, t]} \rangle = \sum_h \langle \mathbf{1}_{[0, s]}, h \rangle \langle \mathbf{1}_{[0, t]}, h \rangle = \sum_e e(s) \, e(t)$.
:::

::: solution exr:brown-qv-route
1. With $\mathbb{E} Z^2 = 1$, $\mathbb{E} Z^4 = 3$, $\mathbb{E} Z^6 = 15$ and $\mathbb{E} Z^8 = 105$: $\mathbb{E}(Z^2 - 1)^4 = 105 - 60 + 18 - 4 + 1 = 60$.
2. Let $h = t/n$. Then $Q(B, \pi_n) - t = \sum_k Y_k$ with $Y_k = h(Z_k^2 - 1)$ independent with the mean $0$. In the expansion of $(\sum_k Y_k)^4$, every term with an index that appears once has the mean $0$. So
$$ \mathbb{E}\Big(\sum_k Y_k\Big)^4 = n \, \mathbb{E} Y_1^4 + 3n(n - 1) (\mathbb{E} Y_1^2)^2 = 60 n h^4 + 12 n(n - 1) h^4 \le 72 n^2 h^4 = \frac{72 t^4}{n^2} . $$
3. Markov's inequality gives $\mathbb{P}(\lvert Q(B, \pi_n) - t \rvert > \varepsilon) \le 72 t^4 / (n^2 \varepsilon^4)$, a summable bound. Borel and Cantelli give the almost sure limit.
:::

::: solution exr:brown-nowhere-route
1. Fix $M$ and $m$, and let $A$ be the set of paths with such a point $t$ for some $\delta \ge (K + 1)/m$. Let $n \ge m$ and $(k - 1)/n \le t < k/n$. For $j = k + 1, \ldots, k + K$, both ends of $[(j - 1)/n, j/n]$ lie in $[t, t + (K + 1)/n]$. So each of these $K$ increments is at most $c_n = 2M (K + 1)^\alpha n^{-\alpha}$ in absolute value. The increments are independent $N(0, 1/n)$, so
$$ \mathbb{P}(A) \le n \Big( \frac{2 c_n \sqrt{n}}{\sqrt{2\pi}} \Big)^K = C n^{1 - K(\alpha - 1/2)} \to 0 . $$
A countable union over $M$ and $m$ gives the claim.
2. A derivative at $t$ gives $\lvert B_s - B_t \rvert \le M(s - t)$ for $s \in [t, t + \delta]$. This is part 1 with $\alpha = 1$ and $K = 3$. Shifts extend the result from $[0, 1)$ to $[0, \infty)$.
:::

::: solution exr:brown-reflection-route
1. Condition on $\xi_1$. The walk $S_{k+1} - S_1$, $k \le n - 1$, has $n - 1$ steps and is independent of $\xi_1$. For $a \ge 1$, $M_n \ge a$ needs a time $k \ge 1$ with $S_k \ge a$. If $\xi_1 = 1$, the new walk must reach $a - 1$, and if $\xi_1 = -1$, it must reach $a + 1$. Since $M_{n-1} \ge 0$ always, $p_{n-1}(0) = 1$.
2. For each integer $a$, conditioning on $\xi_1$ gives $\mathbb{P}(S_n \ge a) = \frac12 \mathbb{P}(S_{n-1} \ge a - 1) + \frac12 \mathbb{P}(S_{n-1} \ge a + 1)$, and the same with $>$. Add the two. By symmetry $\mathbb{P}(S_n > 0) = \mathbb{P}(S_n < 0)$, so $r_n(0) = \mathbb{P}(S_n \ge 0) + \mathbb{P}(S_n < 0) = 1$. For $n = 0$, $p_0(a) = r_0(a) = 0$ for $a \ge 1$, and both are $1$ at $a = 0$.
3. By induction on $n$, $p_n$ and $r_n$ come from the same values by the same recursion, so they are equal. The limit law follows as in @eq:brown-walk-max-limit.
:::

::: solution exr:brown-wiener1923
1. For each $n$, $(t, \omega) \mapsto B_{\lceil nt \rceil / n}(\omega)$ is measurable, since it is constant in $t$ on each piece. By continuity of the paths it tends to $B_t(\omega)$, so the limit is measurable. By Tonelli's theorem (N6, @thm:fub-tonelli), $\mathbb{E} \int_0^1 B_t^2 \, dt = \int_0^1 t \, dt = \frac12$.
2. Since $\mathbb{E} \int\!\!\int \lvert B_s B_t \rvert \le \int\!\!\int \sqrt{st} < \infty$, Fubini's theorem gives $\mathbb{E}(\int_0^1 B_t \, dt)^2 = \int_0^1\!\int_0^1 \min(s, t) \, ds \, dt = \int_0^1 (t - t^2/2) \, dt = \frac13$. The Riemann sums $R_n = \frac1n \sum_{k=1}^{n} B_{k/n}$ have the laws $N(0, v_n)$, with $v_n = n^{-2} \sum_{j,k} \min(j, k)/n \to \frac13$. By continuity $R_n \to \int_0^1 B_t \, dt$ for each path. Dominated convergence of the characteristic functions gives $e^{-v_n u^2/2} \to \mathbb{E} e^{iu \int B}$, so the law is $N(0, \frac13)$.
:::

::: solution exr:brown-levy1948
By step 2 of the proof of @thm:brown-levy-construction there is a random $N$ with $\lvert Z_{n,k} \rvert \le 2\sqrt{n}$ for all $n \ge N$. For $n \ge 1$, $F_n$ is piecewise linear with slopes at most $2^{(n-1)/2} \max_k \lvert Z_{n,k} \rvert$, and $\lvert F_n \rvert \le 2^{-(n+1)/2} \max_k \lvert Z_{n,k} \rvert$. So for $n \ge N$ and $\lvert t - s \rvert \le h$,
$$ \lvert F_n(t) - F_n(s) \rvert \le \min\big(2\sqrt{n} \, 2^{(n-1)/2} h, \; 4\sqrt{n} \, 2^{-(n+1)/2}\big) . $$
Let $2^{-m-1} < h \le 2^{-m}$, so $m \le \log_2(1/h)$. The slope bound for $N \le n \le m$ sums to at most $C_1 h \sqrt{m} \, 2^{m/2} \le C_1 \sqrt{m h}$, since the terms grow geometrically. The height bound for $n > m$ sums to at most $C_2 \sqrt{m} \, 2^{-m/2} \le C_2 \sqrt{2 m h}$. The finitely many $F_n$ with $n < N$ are Lipschitz with a random constant $L$, and $L h \le L \sqrt{h \log(1/h)}$ for $h \le \frac12$. Since $m \le \log(1/h) / \log 2$, the claim follows. Lévy's exact result is $\limsup_{h \downarrow 0} \sup_{\lvert t - s \rvert \le h} \lvert B_t - B_s \rvert / \sqrt{2h \log(1/h)} = 1$ almost surely.
:::

::: solution exr:brown-grid-max
The Go function `GridHit` with seed $7$ and $100\,000$ paths gives the following.

| $n$ | estimate | error | error $\times \sqrt{n}$ | $2(1 - \Phi(1 + 0.5826/\sqrt{n}))$ |
| --- | --- | --- | --- | --- |
| $10$ | $0.2407$ | $0.0766$ | $0.242$ | $0.2363$ |
| $100$ | $0.2885$ | $0.0288$ | $0.288$ | $0.2899$ |
| $1000$ | $0.3098$ | $0.0075$ | $0.238$ | $0.3085$ |

1. The errors times $\sqrt{n}$ lie between $0.24$ and $0.29$, close to the value $0.25$ for Lévy paths in @sec:brown-simulation. The random error has the standard deviation $0.0015$, which is $0.015$ after the factor $\sqrt{100}$ and $0.047$ after the factor $\sqrt{1000}$. The shifted level predicts $2\varphi(1) \cdot 0.5826 \approx 0.28$ for large $n$.
2. The shifted level agrees with the estimates within $0.005$ for $n = 10$ and within $0.0015$ for $n = 100$ and $1000$, about one standard deviation. The constant is $0.5826 = -\zeta(\frac12)/\sqrt{2\pi}$, with $\zeta$ the zeta function of Riemann.
:::

::: solution exr:brown-lean-increment
`hasLaw_sub` says that $B_t - B_s$ has the law $N(0, \operatorname{nndist}(t, s))$. Rewrite its variance with `variance_id_gaussianReal`, and turn the distance into $t - s$ with $s \le t$.

```lean
open MeasureTheory ProbabilityTheory
open scoped NNReal

#check @ProbabilityTheory.IsPreBrownianReal.hasIndepIncrements

example {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} {B : ℝ≥0 → Ω → ℝ}
    (hB : IsPreBrownianReal B P) (s t : ℝ≥0) (hst : s ≤ t) :
    Var[B t - B s; P] = (t : ℝ) - s := by
  rw [(hB.hasLaw_sub t s).variance_eq, variance_id_gaussianReal, coe_nndist, Real.dist_eq,
    abs_of_nonneg (sub_nonneg.mpr (by exact_mod_cast hst))]
  rfl
```

The `#check` shows that `IsPreBrownianReal` gives `HasIndepIncrements`, the independence of the increments in @prop:brown-increments.
:::
