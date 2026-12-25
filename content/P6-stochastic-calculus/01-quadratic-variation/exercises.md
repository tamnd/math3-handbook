---
title: Exercises
---

::: exercise exr:qvs-smooth-sums {level=1}
Let $f$ have a continuous derivative on $[0, t]$. Use the mean value theorem to show that $Q(f, \pi) \le t \lvert \pi \rvert \max_{[0, t]} (f')^2$, so that $Q(f, \pi) \to 0$ as $\lvert \pi \rvert \to 0$. For the partitions $\pi_n$ into $n$ equal pieces, show that $n \, Q(f, \pi_n) \to t \int_0^t f'(s)^2 \, ds$.
:::

::: exercise exr:qvs-scaling {level=1}
Let $M$ be a continuous local martingale and $c$ a constant. Show that $\langle cM \rangle = c^2 \langle M \rangle$ and $\langle M + c \rangle = \langle M \rangle$.
:::

::: exercise exr:qvs-bounded-martingale {level=1}
Prove part 1 of @prop:qvs-supermartingale: a continuous local martingale $M$ with $\lvert M_t \rvert \le Y$ for all $t$, for an integrable $Y$, is a martingale.
:::

::: exercise exr:qvs-independent {level=1}
Let $B^1$ and $B^2$ be independent Brownian motions for the filtration, as in @ex:qvs-correlated. Show that $(B^1 + B^2)/\sqrt2$ and $(B^1 - B^2)/\sqrt2$ are Brownian motions for the filtration, and deduce that $\langle B^1, B^2 \rangle = 0$.
:::

::: exercise exr:qvs-bounded-below {level=2}
Prove part 2 of @prop:qvs-supermartingale: if $M$ is a continuous local martingale with $M_0$ integrable and $M_t \ge -c$ for all $t$, then $M$ is a supermartingale. Deduce that $\mathbb{E}[1/\lvert B_t \rvert] \le 1$ in @ex:qvs-inverse-norm without the formula.
:::

::: exercise exr:qvs-stopped-bracket {level=2}
Let $M$ be a continuous local martingale and $\tau$ a stopping time. Show that $\langle M^\tau \rangle = \langle M \rangle^\tau$, that is, $\langle M^\tau \rangle_t = \langle M \rangle_{\tau \wedge t}$.
:::

::: exercise exr:qvs-polarization {level=2}
Let $M$, $M'$ and $N$ be continuous local martingales and $a, b$ constants. Use part 1 of @prop:qvs-covariation-properties to show that $\langle aM + bM', N \rangle = a \langle M, N \rangle + b \langle M', N \rangle$. Deduce that $\langle M + N \rangle = \langle M \rangle + 2 \langle M, N \rangle + \langle N \rangle$.
:::

::: exercise exr:qvs-correlated {level=2}
In @ex:qvs-correlated, show that $W = \rho B^1 + \sqrt{1 - \rho^2} \, B^2$ is a Brownian motion for the filtration. Find $\langle W, B^1 \rangle$, $\langle W - \rho B^1 \rangle$ and the correlation of $W_t$ and $B^1_t$.
:::

::: exercise exr:qvs-stopped-h2 {level=2}
Let $M$ be a continuous local martingale with $M_0 = 0$, and let $\tau$ be a stopping time.

1. Show that $M^\tau \in \mathbb{H}^2$ if and only if $\mathbb{E}[\langle M \rangle_\tau] < \infty$, where $\langle M \rangle_\tau = \langle M \rangle_\infty$ on $\{\tau = \infty\}$.
2. Let $\tau = \inf\{t : B_t = 1\}$. Show that $B^\tau \notin \mathbb{H}^2$, and deduce $\mathbb{E}[\tau] = \infty$.
:::

::: exercise exr:qvs-poisson-rate-three {level=2}
Let $N$ be a Poisson process of rate $3$ and $M_t = N_t - 3t$, as in @sec:qvs-poisson.

1. Find $\langle M \rangle_1$, and the mean and the variance of $[M]_1$.
2. On a path with $N_1 = 6$, every jump falls in its own piece of the partition $\pi_n$ of $[0, 1]$ into $n$ equal pieces for large $n$. Find $Q(M, \pi_n)$ for such $n$. The Go package gives $3.3000$, $5.7300$ and $5.9730$ for $n = 10$, $100$ and $1000$ on such a path; check them.
:::

::: exercise exr:qvs-progressive {level=2}
Prove part 1 of @prop:qvs-continuous-progressive: a continuous adapted process is progressive. Approximate $X$ on $[0, t]$ by the processes that are constant on the pieces of the partition into $n$ equal pieces, with the value of $X$ at the right end of each piece.
:::

::: exercise exr:qvs-square-plus-t {level=2}
Let $X_t = B_t^2 + t$.

1. Find the local martingale part and the finite variation part of $X$. Is $X$ a local martingale?
2. Show that $B_t^3 - 3t B_t$ and $t B_t - \int_0^t B_s \, ds$ are martingales, and deduce that $\langle X, B \rangle_t = 2 \int_0^t B_s \, ds$.
:::

::: exercise exr:qvs-converges {level=3}
1. Let $M$ be a continuous local martingale with $M_0$ integrable and $M_t \ge -c$ for all $t$. Show that $M_t$ converges almost surely as $t \to \infty$ to an integrable limit.
2. Let $\tau = \inf\{t : B_t = -1\}$ and $M = 1 + B^\tau$. Show that $M$ is a nonnegative martingale with $M_0 = 1$ and $M_\infty = 0$. So the convergence in part 1 need not hold in $L^1$.
:::

::: exercise exr:qvs-kw-holder {level=3}
Let $p, q > 1$ with $\frac1p + \frac1q = 1$, and let $H$ and $K$ be measurable processes (jointly measurable in $(s, \omega)$, for example progressive). Under the other assumptions of @thm:qvs-kunita-watanabe show that
$$ \mathbb{E} \int_0^\infty \lvert H_s K_s \rvert \, \lvert d\langle M, N \rangle_s \rvert \le \Big\lVert \Big( \int_0^\infty H_s^2 \, d\langle M \rangle_s \Big)^{1/2} \Big\rVert_p \, \Big\lVert \Big( \int_0^\infty K_s^2 \, d\langle N \rangle_s \Big)^{1/2} \Big\rVert_q . $$
Deduce that the variation of $\langle M, N \rangle$ on $[0, \infty)$ has a mean at most $\lVert M \rVert_{\mathbb{H}^2} \lVert N \rVert_{\mathbb{H}^2}$ for $M, N \in \mathbb{H}^2$.
:::

::: exercise exr:qvs-stopping-contraction {level=3}
Let $M \in \mathbb{H}^2$ and let $\tau$ be a stopping time.

1. Show that $M_{\tau \wedge t} = \mathbb{E}[M_\infty \mid \mathcal{F}_{\tau \wedge t}]$, and that $M_{\tau \wedge t} \to M_\tau$ in $L^2$ as $t \to \infty$, where $M_\tau = M_\infty$ on $\{\tau = \infty\}$.
2. Show that $M^\tau$ and $M - M^\tau$ are in $\mathbb{H}^2$ and are orthogonal, so $\lVert M \rVert_{\mathbb{H}^2}^2 = \lVert M^\tau \rVert_{\mathbb{H}^2}^2 + \lVert M - M^\tau \rVert_{\mathbb{H}^2}^2$, and stopping is a contraction on $\mathbb{H}^2$.
:::

::: exercise exr:qvs-morters2010 {level=4 source=morters2010}
Show that almost surely there are partitions $\pi_n$ of $[0, 1]$, chosen from the path, with $\lvert \pi_n \rvert \to 0$ and $Q(B, \pi_n) \to \infty$. So the limit in @thm:qvs-bracket needs partitions that are fixed in advance. Use @cor:bpth-local-lil at each fixed time and Fubini's theorem to find, almost surely, a set of times of full measure at which $(B_{s+h} - B_s)^2 \ge K h$ for arbitrarily small $h$. Then choose disjoint intervals by the Vitali covering lemma (@thm:ldiff-vitali-lemma). The remark is in the book of Mörters and Peres [@morters2010].
:::

::: exercise exr:qvs-compute-sums {level=2 compute=true}
With the Go package, draw $1000$ Brownian paths on $[0, 1]$ on a grid of $1000$ steps, and compute $Q(B, \pi_n)$ for the partitions into $n = 10$, $100$ and $1000$ equal pieces. Compare the sample mean and the sample standard deviation of each sum with $1$ and $\sqrt{2/n}$.
:::

::: exercise exr:qvs-lipschitz-lean {level=2 lean=true}
Prove in Lean that for a function $f$ that is $L$-Lipschitz on $[0, t]$ and a partition $0 = x_0 \le x_1 \le \cdots \le x_n = t$ with steps at most $\delta$, the sum of the squared increments of $f$ is at most $L^2 t \delta$.

```lean
import Mathlib

open Finset

theorem sum_sq_le (f : ℝ → ℝ) (L t δ : ℝ) (n : ℕ) (x : ℕ → ℝ)
    (hf : ∀ y ∈ Set.Icc 0 t, ∀ z ∈ Set.Icc 0 t, |f y - f z| ≤ L * |y - z|)
    (hx : Monotone x) (h0 : x 0 = 0) (hn : x n = t)
    (hδ : ∀ k < n, x (k + 1) - x k ≤ δ) :
    ∑ k ∈ range n, (f (x (k + 1)) - f (x k)) ^ 2 ≤ L ^ 2 * t * δ := by
  sorry
```
:::

## Talk about it

- The bracket of a Brownian motion is $t$, a number for each time, while the bracket of a general continuous local martingale is random. What does a random bracket say about the path?
- Why does @thm:qvs-fv-constant need continuity, and which step of its proof fails for the compensated Poisson process?
- A local martingale and a martingale differ only in integrability. Where in this chapter did a bound on the process, or on its bracket, turn one into the other?
- The sums of squares of a path give $\sigma^2$ in @ex:qvs-semimartingale-examples but not the drift $\mu$. What would one need to estimate $\mu$ from a path?
