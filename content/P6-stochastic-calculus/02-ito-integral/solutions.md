---
title: Solutions
---

## Check yourself

::: answer chk:itoi-opening
1. $\mathbb{E}[B(t_{k+1}) \Delta_k] = \mathbb{E}[B(t_k) \Delta_k] + \mathbb{E} \Delta_k^2 = 0 + (t_{k+1} - t_k)$, so $\mathbb{E} R_n = \sum_k (t_{k+1} - t_k) = t$ for every partition.
2. The only interval is $[0, 1]$, with the increment $2$. So $L_1 = 0 \cdot 2 = 0$, $M_1 = 1 \cdot 2 = 2$ and $R_1 = 2 \cdot 2 = 4$.
:::

::: answer chk:itoi-elementary
1. $(H \cdot B)_3 = 2 B_1 - (B_3 - B_1)$, and the two terms are independent. So $\mathbb{E} (H \cdot B)_3^2 = 4 \cdot 1 + 1 \cdot 2 = 6$, as @eq:itoi-elementary-brownian gives.
2. By @eq:itoi-elementary-isometry with $M = B$, $\langle H \cdot B \rangle_t = \int_0^t H_s^2 \, ds = \xi^2 ((t \wedge 2) - (t \wedge 1))$. This is $0$ for $t \le 1$, $\xi^2 (t - 1)$ for $1 \le t \le 2$ and $\xi^2$ for $t \ge 2$.
:::

::: answer chk:itoi-l2
1. $H$ is deterministic and Borel, so it is progressive, and $\lVert H \rVert^2 = \int_0^1 s^{-2p} \, ds$. This is finite exactly when $2p < 1$, that is $p < 1/2$.
2. By @cor:itoi-isometry, $\mathbb{E} (\int_0^2 B_s \, dB_s)^2 = \int_0^2 \mathbb{E} B_s^2 \, ds = \int_0^2 s \, ds = 2$.
:::

::: answer chk:itoi-properties
1. By part 2 of @prop:itoi-stopping with $H = K = B$ and $\langle B^1 \rangle_t = t \wedge 1$, $\langle B \cdot B^1 \rangle_t = \int_0^t B_s^2 \, ds$.
2. The same rule gives $\int_0^1 1 \cdot s \, ds = 1/2$.
:::

::: answer chk:itoi-local
1. Yes. The process $e^{B^2}$ is continuous and adapted, so it is locally bounded, and $\int_0^t e^{2 B_s^2} \, ds < \infty$ on every path. So @eq:itoi-local-condition holds and @def:itoi-semimartingale-integral applies for all $t$, although the integral is not in $\mathbb{H}^2$ on $[0, T]$ for $T > 1/4$.
2. $X = B + A$ with $A_t = 3t$, so $\int_0^t s \, dX_s = \int_0^t s \, dB_s + \int_0^t 3s \, ds = \int_0^t s \, dB_s + 3t^2/2$.
:::

::: answer chk:itoi-wiener
1. By @prop:itoi-wiener-gaussian it is normal with mean $0$ and variance $\int_0^2 (1 + s)^2 \, ds = (27 - 1)/3 = 26/3$.
2. Yes. $B_1 = \int_0^1 1 \, dB$, so the pair is Gaussian by @prop:itoi-wiener-gaussian, with the covariance $\int_0^1 (1 - 2s) \, ds = 0$. Jointly Gaussian variables with covariance $0$ are independent.
:::

::: answer chk:itoi-stratonovich
1. The difference is $\frac12 \langle X, B \rangle_t$ with $X_s = s$. The martingale part of $X$ is $0$, so the difference is $0$.
2. $\int_0^1 B \circ dB = B_1^2/2 = 2$ and $\int_0^1 B \, dB = (B_1^2 - 1)/2 = 3/2$.
:::

::: solution exr:itoi-parts
Let $0 = t_0 < \dots < t_n = t$ be a partition. The sum of $t_{k+1} B(t_{k+1}) - t_k B(t_k)$ telescopes to $t B_t$, so the identity gives
$$ t B_t = \sum_k t_k \Delta_k + \sum_k B(t_{k+1})(t_{k+1} - t_k) . $$
As the mesh tends to $0$, the first sum is a left sum of the continuous function $s$, and it tends to $\int_0^t s \, dB_s$ in probability by @prop:itoi-riemann. The second sum is a Riemann sum of the continuous path $B$, and it tends to $\int_0^t B_s \, ds$ on every path. The left side does not change, so $t B_t = \int_0^t s \, dB_s + \int_0^t B_s \, ds$ almost surely.
:::

::: solution exr:itoi-mean-square
With the isometry, $\mathbb{E} (\int_0^1 B \, dB)^2 = \int_0^1 \mathbb{E} B_s^2 \, ds = \int_0^1 s \, ds = 1/2$. With @eq:itoi-bdb, the integral is $(B_1^2 - 1)/2$, and $\mathbb{E} B_1^4 = 3$, so $\mathbb{E} (B_1^2 - 1)^2 / 4 = (3 - 2 + 1)/4 = 1/2$.
:::

::: solution exr:itoi-elementary-martingale
Let $X = B_{t \wedge b} - B_{t \wedge a}$. Then $Y_t = \xi X$, and $\mathbb{E} |Y_t| \le (\mathbb{E} \xi^2)^{1/2} (\mathbb{E} X^2)^{1/2} < \infty$. Let $s \le t$. If $t \le a$, then $Y_s = Y_t = 0$. If $s \ge a$, then $\xi$ is $\mathcal{F}_s$-measurable, $Y_t - Y_s = \xi (B_{t \wedge b} - B_{s \wedge b})$, and both $\xi$ and the product are integrable, so $\mathbb{E}[Y_t - Y_s \mid \mathcal{F}_s] = \xi \, \mathbb{E}[B_{t \wedge b} - B_{s \wedge b} \mid \mathcal{F}_s] = 0$. If $s < a < t$, then this case with $a$ in place of $s$ gives $\mathbb{E}[Y_t \mid \mathcal{F}_a] = Y_a = 0$, and the tower rule gives $\mathbb{E}[Y_t \mid \mathcal{F}_s] = 0 = Y_s$. So $Y$ is a martingale.

For the second moment, $X$ is independent of $\mathcal{F}_a$ with $\mathbb{E} X^2 = t \wedge b - t \wedge a$, and $\xi^2$ is $\mathcal{F}_a$-measurable. So $\mathbb{E} Y_t^2 = \mathbb{E} \xi^2 \, \mathbb{E} X^2 = \mathbb{E} \xi^2 \, (t \wedge b - t \wedge a)$. The bound on $\xi$ in @def:itoi-elementary is a convenience; square integrability is enough.
:::

::: solution exr:itoi-stopped-indicator
The process $\mathbf{1}_{[0, \tau]}(s) = \mathbf{1}_{\{ s \le \tau \}}$ is adapted, since $\{ s \le \tau \}$ is the complement of $\{ \tau < s \} \in \mathcal{F}_s$, and it is the pointwise limit of the continuous adapted processes $1 - \min(1, n(s - \tau)^+)$. So it is progressive by @prop:qvs-continuous-progressive, part 1, and it is bounded, so it is in $L^2(B^T)$. The integral of $1$ against $B^T$ is $B^T$, since @eq:itoi-elementary-integral with $H = \mathbf{1}_{(0, T]}$ gives it and the value of $H$ at $s = 0$ does not count. By part 3 of @prop:itoi-stopping,
$$ \int_0^T \mathbf{1}_{[0, \tau]}(s) \, dB_s = (1 \cdot B^T)^\tau_T = B_{\tau \wedge T} = B_\tau . $$
The integral is the value at $T$ of a martingale in $\mathbb{H}^2$, so $\mathbb{E} B_\tau = 0$, and @cor:itoi-isometry gives $\mathbb{E} B_\tau^2 = \mathbb{E} \int_0^T \mathbf{1}_{[0, \tau]}(s) \, ds = \mathbb{E} \tau$.
:::

::: solution exr:itoi-uniqueness
1. For $X, N \in \mathbb{H}^2$, @eq:qvs-h2-bracket for $X + N$ and for $X - N$, with polarization, gives $\mathbb{E}[X_\infty N_\infty] = \mathbb{E} \langle X, N \rangle_\infty$. For $X = H \cdot M$, @eq:itoi-characterization with $t \to \infty$ gives $\langle X, N \rangle_\infty = \int_0^\infty H \, d\langle M, N \rangle$, so $X$ satisfies @eq:itoi-riesz. Let $X'$ satisfy it too. Then $\mathbb{E}[(X_\infty - X'_\infty) N_\infty] = 0$ for every $N \in \mathbb{H}^2$. With $N = X - X'$ this gives $\lVert X - X' \rVert = 0$, so $X = X'$, since @eq:qvs-h2-norm is a norm on $\mathbb{H}^2$.
2. Let $D$ be dense in $\mathbb{H}^2$, and let $X$ satisfy @eq:itoi-characterization for $N \in D$. Let $N \in \mathbb{H}^2$, and take $N^j \in D$ with $N^j \to N$. By @prop:qvs-h2-bracket, $\mathbb{E} \langle N - N^j \rangle_\infty \le \lVert N - N^j \rVert^2 \to 0$. By @thm:qvs-kunita-watanabe and the Cauchy-Schwarz inequality, for each $t$,
$$ \mathbb{E} \Bigl| \int_0^t H \, d\langle M, N - N^j \rangle \Bigr| \le \lVert H \rVert_{L^2(M)} (\mathbb{E} \langle N - N^j \rangle_\infty)^{1/2} \to 0 , $$
and in the same way $\mathbb{E} |\langle X, N - N^j \rangle_t| \le (\mathbb{E} \langle X \rangle_\infty)^{1/2} (\mathbb{E} \langle N - N^j \rangle_\infty)^{1/2} \to 0$. So both sides of @eq:itoi-characterization for $N^j$ tend in $L^1$ to the sides for $N$, and they are equal at each $t$ almost surely. Both sides are continuous in $t$, so they are indistinguishable. With $t \to \infty$ and expectations, $X$ then satisfies @eq:itoi-riesz for every $N \in \mathbb{H}^2$, so $X = H \cdot M$ by part 1.
:::

::: solution exr:itoi-associativity
Let $X = H \cdot M$. By @eq:itoi-characterization with $N = X$ and then with $N = M$, $\langle X \rangle = \int H \, d\langle M, X \rangle = \int H^2 \, d\langle M \rangle$. So $\mathbb{E} \int K^2 \, d\langle X \rangle = \mathbb{E} \int K^2 H^2 \, d\langle M \rangle < \infty$, and $K \in L^2(X)$. For $N \in \mathbb{H}^2$, the characterization for $K \cdot X$ and then for $X$ gives
$$ \langle K \cdot X, N \rangle_t = \int_0^t K_s \, d\langle X, N \rangle_s = \int_0^t K_s H_s \, d\langle M, N \rangle_s , $$
since a Stieltjes integral against $\int H \, dA$ is the integral of the product against $A$. So $K \cdot X$ satisfies the characterization of $(KH) \cdot M$. Uniqueness in @thm:itoi-integral gives $K \cdot X = (KH) \cdot M$.
:::

::: solution exr:itoi-cube
Over a partition of $[0, t]$, the identity with $a = B(t_k)$ and $b = B(t_{k+1})$ gives
$$ B_t^3 = 3 \sum_k B(t_k)^2 \Delta_k + 3 \sum_k B(t_k) \Delta_k^2 + \sum_k \Delta_k^3 . $$
As the mesh tends to $0$, the first sum tends to $3 \int_0^t B^2 \, dB$ in probability by @prop:itoi-riemann. The last sum is at most $\max_k |\Delta_k| \sum_k \Delta_k^2$ in absolute value, and this tends to $0 \cdot t = 0$ in probability. In the middle sum, let $h_k = t_{k+1} - t_k$. The terms $B(t_k)(\Delta_k^2 - h_k)$ have mean $0$ given $\mathcal{F}_{t_k}$, so they are orthogonal, and
$$ \mathbb{E} \Bigl( \sum_k B(t_k)(\Delta_k^2 - h_k) \Bigr)^2 = \sum_k t_k \cdot 2 h_k^2 \le 2 t^2 \max_k h_k \to 0 . $$
Also $\sum_k B(t_k) h_k \to \int_0^t B_s \, ds$ on every path. So
$$ \int_0^t B_s^2 \, dB_s = \frac{B_t^3}{3} - \int_0^t B_s \, ds . $$
The difference $\int_0^t B_s \, ds$ is normal with mean $0$ and variance $t^3/3$, as in @ex:itoi-wiener-pair for $t = 1$, so it is not $0$.
:::

::: solution exr:itoi-exp-variance
The function $e^s$ is in $L^2([0, 1])$, so by @prop:itoi-wiener-gaussian the integral is normal with mean $0$ and variance $\int_0^1 e^{2s} \, ds = (e^2 - 1)/2 = 3.1945$.
:::

::: solution exr:itoi-sign
The map $(s, \omega) \mapsto B_s(\omega)$ on $[0, t] \times \Omega$ is measurable for $\mathcal{B}([0, t]) \otimes \mathcal{F}_t$, since $B$ is continuous and adapted (@prop:qvs-continuous-progressive). The function $\operatorname{sgn}$ is Borel, so $\operatorname{sgn}(B)$ is progressive. Its square is $1$, so its norm in $L^2(B^t)$ is $(\mathbb{E} \int_0^t 1 \, ds)^{1/2} = t^{1/2}$. The space $L^2(M)$ asks only for a progressive process with a finite norm, not for continuity. The isometry gives $\mathbb{E} (\int_0^t \operatorname{sgn}(B_s) \, dB_s)^2 = t$.
:::

::: solution exr:itoi-strat-bb
By @def:itoi-stratonovich and @eq:itoi-bdb, $\int_0^t B \circ dB = (B_t^2 - t)/2 + \frac12 \langle B \rangle_t = B_t^2/2$. For the second integral, $B^2 = 2 \int B \, dB + t$ by @eq:itoi-bdb, and $t$ has finite variation, so part 2 of @prop:itoi-stopping gives $\langle B^2, B \rangle_t = 2 \int_0^t B_s \, ds$. With @exr:itoi-cube,
$$ \int_0^t B^2 \circ dB = \frac{B_t^3}{3} - \int_0^t B_s \, ds + \int_0^t B_s \, ds = \frac{B_t^3}{3} . $$
This is the rule of ordinary calculus.
:::

::: solution exr:itoi-ou-covariance
For $s \le t$, $X_s - e^{-s} x = \int_0^\infty f \, dB$ and $X_t - e^{-t} x = \int_0^\infty g \, dB$ with $f(r) = e^{-(s - r)} \mathbf{1}_{[0, s]}(r)$ and $g(r) = e^{-(t - r)} \mathbf{1}_{[0, t]}(r)$. By @eq:itoi-wiener-covariance,
$$ \operatorname{Cov}(X_s, X_t) = \int_0^s e^{-s - t + 2r} \, dr = e^{-s - t} \frac{e^{2s} - 1}{2} = \frac{e^{-(t - s)} (1 - e^{-2s})}{2} . $$
With $t - s = h$ fixed, $e^{-2s} \to 0$ as $s \to \infty$, so the covariance tends to $e^{-h}/2$. This is the covariance of the stationary process of @def:gpr-ou with $\lambda = 1$ and $\sigma^2 = 1/2$.
:::

::: solution exr:itoi-stopping-elementary
Let $H$ be as in @eq:itoi-elementary. By @eq:itoi-elementary-integral at the time $t \wedge \tau$,
$$ (H \cdot M)^\tau_t = \sum_k \xi_k (M_{t \wedge \tau \wedge t_{k+1}} - M_{t \wedge \tau \wedge t_k}) = \sum_k \xi_k (M^\tau_{t \wedge t_{k+1}} - M^\tau_{t \wedge t_k}) = (H \cdot M^\tau)_t , $$
since $M^\tau_u = M_{u \wedge \tau}$ for every $u$.
:::

::: solution exr:itoi-dyadic-as
Let $Q_n = \sum_k \Delta_k^2$ over the dyadic partition with $2^n$ intervals. By @eq:itoi-left-identity, $L_n = B_1^2/2 - Q_n/2$, so it is enough to show $Q_n \to 1$ almost surely. The $\Delta_k^2$ are independent with mean $2^{-n}$ and variance $2 \cdot 4^{-n}$, so $\mathbb{E} Q_n = 1$ and $\operatorname{Var} Q_n = 2^{1 - n}$. By Chebyshev's inequality, $\mathbb{P}(|Q_n - 1| > \varepsilon) \le 2^{1 - n}/\varepsilon^2$, and the sum over $n$ is finite. By the Borel-Cantelli lemma, almost surely $|Q_n - 1| \le \varepsilon$ for all large $n$. Take $\varepsilon = 1/m$ for $m = 1, 2, \dots$; the countable intersection of these events has probability $1$, and on it $Q_n \to 1$.
:::

::: solution exr:itoi-lambda-point
Let $h_k = t_{k+1} - t_k$, $s_k = t_k + \lambda h_k$, $a_k = B(s_k) - B(t_k)$ and $b_k = B(t_{k+1}) - B(s_k)$. Then $\Delta_k = a_k + b_k$, and
$$ S_n = L_n + \sum_k a_k \Delta_k = L_n + \sum_k a_k^2 + \sum_k a_k b_k , $$
where $L_n$ is the left sum. By @eq:itoi-left-identity, $\mathbb{E}(L_n - (B_t^2 - t)/2)^2 = \frac14 \operatorname{Var} \sum_k \Delta_k^2 = \frac12 \sum_k h_k^2$, which tends to $0$. The $a_k^2$ are independent with mean $\lambda h_k$ and variance $2 \lambda^2 h_k^2$, so $\mathbb{E}(\sum_k a_k^2 - \lambda t)^2 = 2 \lambda^2 \sum_k h_k^2 \to 0$. The products $a_k b_k$ have mean $0$, they are orthogonal, and $\mathbb{E}(\sum_k a_k b_k)^2 = \lambda (1 - \lambda) \sum_k h_k^2 \to 0$. Since $\sum_k h_k^2 \le t \max_k h_k$, the three parts converge in $L^2$, and $S_n \to (B_t^2 - t)/2 + \lambda t$. The value $\lambda = 0$ gives the Itô integral, and $\lambda = 1/2$ gives $B_t^2/2$, the Stratonovich integral of @exr:itoi-strat-bb.
:::

::: solution exr:itoi-random-interval
$\mathbf{1}_{(\sigma, \tau]} = \mathbf{1}_{[0, \tau]} - \mathbf{1}_{[0, \sigma]}$, since $\sigma \le \tau$. The integral is linear, so @exr:itoi-stopped-indicator gives $B_\tau - B_\sigma$. By @cor:itoi-isometry, $\mathbb{E}(B_\tau - B_\sigma)^2 = \mathbb{E} \int_0^T \mathbf{1}_{(\sigma, \tau]}(s) \, ds = \mathbb{E}(\tau - \sigma)$.
:::

::: solution exr:itoi-finite-variation-needed
Each $T_n$ is a linear form on the Banach space $C[0, 1]$ with the supremum norm. Let $V_n = \sum_k |g(t_{k+1}) - g(t_k)|$. Then $|T_n f| \le V_n \lVert f \rVert_\infty$, and the piecewise linear $f$ with $f(t_k) = \operatorname{sgn}(g(t_{k+1}) - g(t_k))$ and $f(1) = 1$ has $\lVert f \rVert_\infty = 1$ and $T_n f = V_n$, since a difference $0$ contributes $0$ to both. So $\lVert T_n \rVert = V_n$.

The sequence $T_n f$ converges, so it is bounded for every $f$. By the uniform boundedness principle (@thm:omap-banach-steinhaus), $V = \sup_n V_n < \infty$. Now let $0 = s_0 < s_1 < \dots < s_m = 1$ be any partition, and let $d_j^n = \lfloor 2^n s_j \rfloor 2^{-n}$. For each $n$, the $d_j^n$ are increasing points of the $n$-th dyadic partition, so the triangle inequality gives $\sum_j |g(d_{j+1}^n) - g(d_j^n)| \le V_n \le V$. As $n \to \infty$, $d_j^n \to s_j$, and $g$ is continuous, so $\sum_j |g(s_{j+1}) - g(s_j)| \le V$. So $g$ has finite variation, at most $V$.

Almost every Brownian path has infinite variation on $[0, 1]$ (@prop:bpth-infinite-variation). So for almost every path there is a continuous $f$, which depends on the path, whose dyadic Stieltjes sums against that path diverge.
:::

::: solution exr:itoi-three-sums-mc
The test `TestThreeSumsSpread` of `examples/P6/itointegral` does this. It draws $1000$ paths with $2000$ steps on $[0, 1]$ from the seed $19$, computes $L_n$, $M_n$ and $R_n$ with `Sums`, and records the sample mean and standard deviation of each sum. The results are below; the exact standard deviations are the square roots $((n - 1)/(2n))^{1/2}$, $((2n + 1)/(4n))^{1/2}$ and $((n + 3)/(2n))^{1/2}$, and the exact means are $0$, $1/2$ and $1$.

| $n$ | sum | mean | standard deviation | exact |
| --- | --- | --- | --- | --- |
| $10$ | $L_n$ | $0.0118$ | $0.6308$ | $0.6708$ |
| $10$ | $M_n$ | $0.5154$ | $0.6927$ | $0.7246$ |
| $10$ | $R_n$ | $1.0101$ | $0.7759$ | $0.8062$ |
| $100$ | $L_n$ | $0.0101$ | $0.6630$ | $0.7036$ |
| $100$ | $M_n$ | $0.5133$ | $0.6705$ | $0.7089$ |
| $100$ | $R_n$ | $1.0118$ | $0.6822$ | $0.7176$ |
| $1000$ | $L_n$ | $0.0117$ | $0.6678$ | $0.7068$ |
| $1000$ | $M_n$ | $0.5122$ | $0.6694$ | $0.7073$ |
| $1000$ | $R_n$ | $1.0102$ | $0.6708$ | $0.7082$ |

All the means are within one standard error $s/\sqrt{1000} \approx 0.02$ of the exact values. The sample standard deviations are about $4$ to $6$ percent low in all nine rows. They err in the same direction because the same $1000$ paths serve every $n$. The size of the error is within the sampling error. Indeed $(B_1^2 - 1)/2$ has a long right tail, and a standard deviation from $1000$ such samples has a relative error of about $6$ percent. The three spreads all tend to $(1/2)^{1/2} = 0.7071$, the standard deviation of $(B_1^2 - 1)/2$. The sums differ in their means, by $\frac12$ and by $1$, and not in their spreads.
:::

::: solution exr:itoi-discrete-ito
The proof is by induction on $n$. For $n = 0$ both sides are $0$. For the step, both sums gain one term, and the identity $B_n (B_{n+1} - B_n) = (B_{n+1}^2 - B_n^2)/2 - (B_{n+1} - B_n)^2/2$ is algebra.

```lean
import Mathlib

open Finset

example (B : ℕ → ℝ) (n : ℕ) :
    ∑ k ∈ range n, B k * (B (k + 1) - B k) =
      (B n ^ 2 - B 0 ^ 2) / 2 - ∑ k ∈ range n, (B (k + 1) - B k) ^ 2 / 2 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, sum_range_succ, ih]
    ring
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
