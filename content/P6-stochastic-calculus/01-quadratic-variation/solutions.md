---
title: Solutions
---

## Check yourself

::: answer chk:qvs-opening
1. The four increments are independent with the law $N(0, \frac14)$, so $\mathbb{E}[Q] = 1$ and $\operatorname{Var}(Q) = 4 \cdot 2 \cdot \frac1{16} = \frac12$.
2. $Q(f, \pi_n) = \sum_{k=1}^n \big(\frac{2k - 1}{n^2}\big)^2 = \frac{4n^2 - 1}{3n^3}$, which tends to $0$.
:::

::: answer chk:qvs-finite-variation
1. $\max_{s \le t} B_s$ and $\int_0^t B_s^2 \, ds$ are continuous, adapted and increasing, so they have finite variation. $t^2 + B_t$ has not, since $B_t = (t^2 + B_t) - t^2$ would then have finite variation.
2. $\mathbb{E}[V_1] = \int_0^1 \mathbb{E} \lvert B_s \rvert \, ds = \int_0^1 \sqrt{2s/\pi} \, ds = \frac23 \sqrt{2/\pi} = 0.5319$.
:::

::: answer chk:qvs-local-martingales
1. By @prop:qvs-supermartingale $M$ is a martingale, so $\mathbb{E}[M_7] = \mathbb{E}[M_0] = 0$.
2. $2\Phi(2) - 1 = 0.9545$.
:::

::: answer chk:qvs-bracket
1. $\langle 2B + 3 \rangle_t = 4t$, by @exr:qvs-scaling.
2. $(B^2 - t)^\tau = (B^\tau)^2 - \tau \wedge t$ is a martingale by @lem:qvs-stopped, so $\langle B^\tau \rangle_t = \tau \wedge t$.
:::

::: answer chk:qvs-covariation
1. $\langle B, 3B + 2 \rangle_t = 3t$.
2. At most $\sqrt{4 \cdot 9} = 6$, by @thm:qvs-kunita-watanabe with $H = K = 1$. The value $6$ is reached by $N = \frac32 M$.
:::

::: answer chk:qvs-h2
1. Yes. It is a continuous martingale with the start $0$ and $\mathbb{E}[B_{t \wedge 1}^2] \le 1$, and its norm is $(\mathbb{E}[B_1^2])^{1/2} = 1$.
2. As in @ex:qvs-exit-h2, $\mathbb{E}[\tau_a] = \mathbb{E}[B_{\tau_a}^2] = a^2$, and $\lVert B^{\tau_a} \rVert_{\mathbb{H}^2} = a$.
:::

::: answer chk:qvs-semimartingales
1. $X_0 = 2$, $M = 3B$, $A_t = -t^2$, and $\langle X \rangle_t = 9t$.
2. $\langle M \rangle = \langle X \rangle = 0$, so $M = 0$ by @cor:qvs-bracket-zero, and $X$ is a process of finite variation.
:::

::: answer chk:qvs-poisson
1. $\operatorname{Var}(M_1) = \operatorname{Var}(N_1) = 2$, and $\mathbb{E}[N_1^2] = 2 + 2^2 = 6$.
2. The limit is $N_1 = 4$.
:::

## Solutions to the exercises

::: solution exr:qvs-smooth-sums
By the mean value theorem $f(t_k) - f(t_{k-1}) = f'(\xi_k) h_k$ with $\xi_k$ in the $k$-th piece and $h_k = t_k - t_{k-1}$. So $Q(f, \pi) = \sum_k f'(\xi_k)^2 h_k^2 \le \lvert \pi \rvert \max (f')^2 \sum_k h_k = t \lvert \pi \rvert \max (f')^2$. For $h_k = t/n$, $n \, Q(f, \pi_n) = t \sum_k f'(\xi_k)^2 \, \frac{t}{n}$, and the sum is a Riemann sum of the continuous function $(f')^2$, which tends to $\int_0^t f'(s)^2 \, ds$.
:::

::: solution exr:qvs-scaling
$(cM)^2 - c^2 \langle M \rangle = c^2 (M^2 - \langle M \rangle)$ is a continuous local martingale, and $c^2 \langle M \rangle$ is continuous, increasing, adapted and $0$ at $0$, so $\langle cM \rangle = c^2 \langle M \rangle$ by uniqueness in @thm:qvs-bracket. Also $(M + c)^2 - \langle M \rangle = (M^2 - \langle M \rangle) + 2cM + c^2$, and $2cM$ is a continuous local martingale with the localizing sequence of $M$. So $\langle M + c \rangle = \langle M \rangle$.
:::

::: solution exr:qvs-bounded-martingale
Let $(T_n)$ localize $M$, and let $s < t$. Since $\lvert M_0 \rvert \le Y$, $M_0$ is integrable and $M^{T_n}$ is a martingale: $\mathbb{E}[M_{T_n \wedge t} \mid \mathcal{F}_s] = M_{T_n \wedge s}$. As $n \to \infty$, $M_{T_n \wedge t} \to M_t$ and $M_{T_n \wedge s} \to M_s$, and $\lvert M_{T_n \wedge t} \rvert \le Y$. By conditional dominated convergence (@prop:cexp-convergence), $\mathbb{E}[M_t \mid \mathcal{F}_s] = M_s$, and $M_t$ is integrable since $\lvert M_t \rvert \le Y$.
:::

::: solution exr:qvs-independent
Let $X = (B^1 + B^2)/\sqrt2$. It is continuous and adapted with $X_0 = 0$, and $X_t - X_s$ is independent of $\mathcal{F}_s$ with the law $N(0, \frac{t - s}{2} + \frac{t - s}{2}) = N(0, t - s)$. So $X$ is a Brownian motion for the filtration, and $\mathbb{E}[X_t^2 - X_s^2 \mid \mathcal{F}_s] = \mathbb{E}[(X_t - X_s)^2] = t - s$ makes $X^2 - t$ a martingale. Hence $\langle X \rangle_t = t$, and the same holds for $(B^1 - B^2)/\sqrt2$. By @exr:qvs-scaling, $\langle B^1 + B^2 \rangle_t = \langle B^1 - B^2 \rangle_t = 2t$, and @eq:qvs-polarization gives $\langle B^1, B^2 \rangle = \frac14 (2t - 2t) = 0$.
:::

::: solution exr:qvs-bounded-below
Let $(T_n)$ localize $M$. Since $M_0$ is integrable, $M^{T_n}$ is a martingale, so $\mathbb{E}[M_{T_n \wedge t}] = \mathbb{E}[M_0]$. The variables $M_{T_n \wedge t} + c \ge 0$ tend to $M_t + c$, so by Fatou's lemma $\mathbb{E}[M_t + c] \le \mathbb{E}[M_0] + c$, and $M_t$ is integrable. For $s < t$, conditional Fatou (@prop:cexp-convergence) gives
$$ \mathbb{E}[M_t + c \mid \mathcal{F}_s] \le \liminf_n \mathbb{E}[M_{T_n \wedge t} + c \mid \mathcal{F}_s] = \liminf_n M_{T_n \wedge s} + c = M_s + c . $$
For $M = 1/\lvert B \rvert \ge 0$, a supermartingale has $\mathbb{E}[M_t] \le \mathbb{E}[M_0] = 1$.
:::

::: solution exr:qvs-stopped-bracket
The process $(M^\tau)^2 - \langle M \rangle^\tau = (M^2 - \langle M \rangle)^\tau$ is a stopped continuous local martingale, so it is a continuous local martingale. The process $\langle M \rangle^\tau$ is continuous, increasing and $0$ at $0$, and it is adapted, since $\langle M \rangle_{\tau \wedge t}$ is $\mathcal{F}_t$-measurable as in the proof of @lem:qvs-stopped. By uniqueness in @thm:qvs-bracket, $\langle M^\tau \rangle = \langle M \rangle^\tau$.
:::

::: solution exr:qvs-polarization
The process $(aM + bM') N - (a \langle M, N \rangle + b \langle M', N \rangle) = a (MN - \langle M, N \rangle) + b (M'N - \langle M', N \rangle)$ is a continuous local martingale, and $a \langle M, N \rangle + b \langle M', N \rangle$ is continuous, adapted, of finite variation and $0$ at $0$. By the uniqueness in part 1 it is $\langle aM + bM', N \rangle$. With symmetry the covariation is linear in each argument, so $\langle M + N \rangle = \langle M + N, M + N \rangle = \langle M \rangle + 2 \langle M, N \rangle + \langle N \rangle$.
:::

::: solution exr:qvs-correlated
$W$ is continuous with $W_0 = 0$, and $W_t - W_s = \rho (B^1_t - B^1_s) + \sqrt{1 - \rho^2} \, (B^2_t - B^2_s)$ is independent of $\mathcal{F}_s$, normal with mean $0$ and variance $\rho^2 (t - s) + (1 - \rho^2)(t - s) = t - s$. So $W$ is a Brownian motion for the filtration. By @exr:qvs-polarization and @exr:qvs-independent, $\langle W, B^1 \rangle_t = \rho t$ and $\langle W - \rho B^1 \rangle_t = (1 - \rho^2) \langle B^2 \rangle_t = (1 - \rho^2) t$. Since $\mathbb{E}[W_t B^1_t] = \rho t$ and both variances are $t$, the correlation is $\rho$.
:::

::: solution exr:qvs-stopped-h2
1. $M^\tau$ is a continuous local martingale with the start $0$, and by @exr:qvs-stopped-bracket $\langle M^\tau \rangle_\infty = \lim_t \langle M \rangle_{\tau \wedge t} = \langle M \rangle_\tau$. Apply @prop:qvs-h2-bracket to $M^\tau$.
2. By part 2 of @prop:ctm-recurrence the path almost surely enters $(1, \infty)$, so by continuity it reaches $1$, and $\tau < \infty$. Hence $B^\tau_t \to B_\tau = 1$. If $B^\tau$ were in $\mathbb{H}^2$, then $0 = B^\tau_0 = \mathbb{E}[B^\tau_\infty \mid \mathcal{F}_0] = 1$. So $B^\tau \notin \mathbb{H}^2$, and by part 1, $\mathbb{E}[\tau] = \mathbb{E}[\langle B \rangle_\tau] = \infty$.
:::

::: solution exr:qvs-poisson-rate-three
1. $\langle M \rangle_1 = 3$, and $[M]_1 = N_1$ has the Poisson law of mean $3$, with mean $3$ and variance $3$. Over $100000$ paths the Go package gives the mean $3.0011$ and the variance $2.9948$.
2. With $h = 1/n$ the formula in the proof of @prop:qvs-poisson-brackets gives $Q(M, \pi_n) = 6 - 2 \cdot 3 \cdot 6 h + 9 n h^2 = 6 - 27/n$, which is $3.3$, $5.73$ and $5.973$ for $n = 10$, $100$ and $1000$.
:::

::: solution exr:qvs-progressive
Fix $t$, and let $X^n_0 = X_0$ and $X^n_s = X_{kt/n}$ for $(k - 1)t/n < s \le kt/n$. For a Borel set $A$,
$$ \{(s, \omega) \in [0, t] \times \Omega : X^n_s(\omega) \in A\} = \big(\{0\} \times \{X_0 \in A\}\big) \cup \bigcup_{k=1}^n \big( ((k - 1)t/n, kt/n] \times \{X_{kt/n} \in A\} \big) , $$
which is in $\mathcal{B}([0, t]) \otimes \mathcal{F}_t$, since $X_{kt/n}$ is $\mathcal{F}_t$-measurable. By continuity $X^n_s(\omega) \to X_s(\omega)$ for every $(s, \omega)$, and a pointwise limit of measurable functions is measurable.
:::

::: solution exr:qvs-square-plus-t
1. $X = (B^2 - t) + 2t$, so $M = B^2 - t$ and $A_t = 2t$. If $X$ were a local martingale, then $A = X - M$ would be a continuous local martingale of finite variation, constant by @thm:qvs-fv-constant. It is not, so $X$ is not a local martingale.
2. Write $B_t = B_s + Z$ with $Z \sim N(0, t - s)$ independent of $\mathcal{F}_s$. Then $\mathbb{E}[B_t^3 \mid \mathcal{F}_s] = B_s^3 + 3(t - s) B_s$, so $\mathbb{E}[B_t^3 - 3t B_t \mid \mathcal{F}_s] = B_s^3 - 3s B_s$. Also $\mathbb{E}\big[t B_t - \int_0^t B_u \, du \bigm| \mathcal{F}_s\big] = t B_s - \int_0^s B_u \, du - (t - s) B_s = s B_s - \int_0^s B_u \, du$. Now
$$ (B_t^2 - t) B_t - 2 \int_0^t B_s \, ds = (B_t^3 - 3t B_t) + 2 \Big( t B_t - \int_0^t B_s \, ds \Big) $$
is a martingale, and $2 \int_0^t B_s \, ds$ is of finite variation, so $\langle X, B \rangle = \langle B^2 - t, B \rangle = 2 \int_0^t B_s \, ds$ by part 1 of @prop:qvs-covariation-properties.
:::

::: solution exr:qvs-converges
1. By @prop:qvs-supermartingale $M$ is a supermartingale, so $-M$ is a submartingale with $(-M_t)^+ \le c$. By @prop:ctm-convergence, $-M_t$ converges almost surely to an integrable limit.
2. By part 2 of @prop:ctm-recurrence the path enters $(-\infty, -1)$ almost surely, so by continuity it reaches $-1$, and $\tau < \infty$. $B^\tau$ is a martingale by @lem:qvs-stopped, $B^\tau \ge -1$, so $M \ge 0$, $M_0 = 1$, and $M_t \to 1 + B_\tau = 0$. Since $\mathbb{E}[M_t] = 1$ for all $t$ and $\mathbb{E}[M_\infty] = 0$, $M_t$ does not converge in $L^1$.
:::

::: solution exr:qvs-kw-holder
Since $H$ and $K$ are measurable, the three integrals are random variables. This is the monotone class argument in the proof of part 2 of @prop:qvs-continuous-progressive, with $\mathcal{F}$ in place of $\mathcal{F}_t$ and the variation process of $\langle M, N \rangle$, $\langle M \rangle$ or $\langle N \rangle$ in place of $A^+$. Take the mean in @eq:qvs-kunita-watanabe with $t = \infty$, and apply Hölder's inequality (@thm:lsp-holder) to the product of the two random variables on the right. For $M, N \in \mathbb{H}^2$, $H = K = 1$ and $p = q = 2$, the right side is $(\mathbb{E}[\langle M \rangle_\infty])^{1/2} (\mathbb{E}[\langle N \rangle_\infty])^{1/2} = \lVert M \rVert_{\mathbb{H}^2} \lVert N \rVert_{\mathbb{H}^2}$ by @prop:qvs-h2-bracket.
:::

::: solution exr:qvs-stopping-contraction
1. By @thm:ctm-optional-stopping and the tower rule, $M_{\tau \wedge t} = \mathbb{E}[M_t \mid \mathcal{F}_{\tau \wedge t}] = \mathbb{E}[M_\infty \mid \mathcal{F}_{\tau \wedge t}]$. By continuity and $M_t \to M_\infty$, $M_{\tau \wedge t} \to M_\tau$ almost surely, and $\lvert M_{\tau \wedge t} \rvert \le \sup_s \lvert M_s \rvert$, which is in $L^2$ by @eq:qvs-doob-infinity. Dominated convergence gives convergence in $L^2$.
2. $M^\tau$ is a continuous martingale (@lem:qvs-stopped) with the start $0$, bounded in $L^2$ by $\sup_s \lvert M_s \rvert$, with the end value $M_\tau$. So $M^\tau$ and $M - M^\tau$ are in $\mathbb{H}^2$, with the end values $M_\tau$ and $M_\infty - M_\tau$. By part 1, $M_{\tau \wedge t}$ is $\mathcal{F}_{\tau \wedge t}$-measurable and $\mathbb{E}[M_{\tau \wedge t} (M_\infty - M_{\tau \wedge t})] = 0$. Letting $t \to \infty$ in $L^2$ gives $\mathbb{E}[M_\tau (M_\infty - M_\tau)] = 0$. This is the orthogonality, and Pythagoras gives the identity and $\lVert M^\tau \rVert_{\mathbb{H}^2} \le \lVert M \rVert_{\mathbb{H}^2}$.
:::

::: solution exr:qvs-morters2010
Fix $K$ and $\delta > 0$. For each fixed $s$, @cor:bpth-local-lil gives almost surely $\limsup_{h \downarrow 0} (B_{s+h} - B_s)^2 / h = \infty$, since $2 \log \log (1/h) \to \infty$. The set of pairs $(s, \omega)$ where this holds is measurable, so by Fubini's theorem, almost surely it holds for almost every $s \in (0, 1)$. Fix such a path, and let $E$ be this set of times, of measure $1$. For $s \in E$ choose $h_s < \delta$ with $s + h_s < 1$ and $(B_{s + h_s} - B_s)^2 \ge K h_s$. The open intervals $(s - h_s, s + h_s)$ cover $E$, so finitely many of them cover a set of measure at least $\frac12$. By @thm:ldiff-vitali-lemma some of these, with centers $s_1, \ldots, s_j$, are disjoint, with $\sum_l 2 h_{s_l} \ge \frac16$. The intervals $[s_l, s_l + h_{s_l}]$ are disjoint. Take as partition their end points, $0$, $1$ and the points $k\delta$ that lie outside them. Its mesh is at most $2\delta$, and $Q(B, \pi) \ge \sum_l (B_{s_l + h_{s_l}} - B_{s_l})^2 \ge K \sum_l h_{s_l} \ge K/12$. With $K = n$ and $\delta = 1/n$ this gives $\pi_n$.
:::

::: solution exr:qvs-compute-sums
The test `TestSquareStats` of the package, with the seeds $5000$ to $5999$, gives

| $n$ | mean of $Q(B, \pi_n)$ | standard deviation | $\sqrt{2/n}$ |
| --- | --- | --- | --- |
| $10$ | $1.0225$ | $0.4440$ | $0.4472$ |
| $100$ | $0.9984$ | $0.1361$ | $0.1414$ |
| $1000$ | $1.0006$ | $0.0466$ | $0.0447$ |

The means are within two standard errors $\sqrt{2/n}/\sqrt{1000}$ of $1$, and the standard deviations are within $5$ percent of $\sqrt{2/n}$.
:::

::: solution exr:qvs-lipschitz-lean
Each term is at most $L^2 (x_{k+1} - x_k)^2 \le L^2 \delta (x_{k+1} - x_k)$, and the sum of the steps telescopes to $x_n - x_0 = t$ by `Finset.sum_range_sub`.

```lean
import Mathlib

open Finset

theorem sum_sq_le (f : ℝ → ℝ) (L t δ : ℝ) (n : ℕ) (x : ℕ → ℝ)
    (hf : ∀ y ∈ Set.Icc 0 t, ∀ z ∈ Set.Icc 0 t, |f y - f z| ≤ L * |y - z|)
    (hx : Monotone x) (h0 : x 0 = 0) (hn : x n = t)
    (hδ : ∀ k < n, x (k + 1) - x k ≤ δ) :
    ∑ k ∈ range n, (f (x (k + 1)) - f (x k)) ^ 2 ≤ L ^ 2 * t * δ := by
  have hmem : ∀ k ≤ n, x k ∈ Set.Icc 0 t := fun k hk =>
    ⟨by rw [← h0]; exact hx (Nat.zero_le k), by rw [← hn]; exact hx hk⟩
  have hterm : ∀ k ∈ range n,
      (f (x (k + 1)) - f (x k)) ^ 2 ≤ L ^ 2 * δ * (x (k + 1) - x k) := by
    intro k hk
    have hk' := mem_range.mp hk
    have hd : 0 ≤ x (k + 1) - x k := sub_nonneg.mpr (hx (Nat.le_succ k))
    have h1 := hf _ (hmem _ hk') _ (hmem _ hk'.le)
    rw [abs_of_nonneg hd] at h1
    calc (f (x (k + 1)) - f (x k)) ^ 2 = |f (x (k + 1)) - f (x k)| ^ 2 := (sq_abs _).symm
      _ ≤ (L * (x (k + 1) - x k)) ^ 2 := pow_le_pow_left₀ (abs_nonneg _) h1 2
      _ = L ^ 2 * (x (k + 1) - x k) * (x (k + 1) - x k) := by ring
      _ ≤ L ^ 2 * δ * (x (k + 1) - x k) :=
          mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (hδ k hk') (sq_nonneg L)) hd
  calc ∑ k ∈ range n, (f (x (k + 1)) - f (x k)) ^ 2
      ≤ ∑ k ∈ range n, L ^ 2 * δ * (x (k + 1) - x k) := sum_le_sum hterm
    _ = L ^ 2 * δ * (x n - x 0) := by rw [← mul_sum, sum_range_sub]
    _ = L ^ 2 * t * δ := by rw [hn, h0]; ring
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
