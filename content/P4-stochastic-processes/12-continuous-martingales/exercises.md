---
title: Exercises
---

::: exercise exr:ctm-max-numbers {level=1}
Compute $\mathbb{P}(M_1 > 1)$, $\mathbb{P}(M_4 > 1)$ and $\mathbb{P}(M_1 > 1 \mid B_1 = 0)$ for $M_t = \max_{s \le t} B_s$.
:::

::: exercise exr:ctm-exit-numbers {level=1}
Let $X_t = B_t + t$. Find the mean exit time of $X$ from $(-1, 2)$ for the start $0$, and compare it with the mean without a drift.
:::

::: exercise exr:ctm-one-martingale {level=1}
Derive the probability that $B_t + \mu t$ with $\mu \ne 0$ reaches $a$ before $-b$ from one martingale. Why is $\mu \to 0$ not harmful in the result, although the martingale becomes constant? Find the limits for $b \to \infty$, for both signs of $\mu$.
:::

::: exercise exr:ctm-hitting {level=2}
Let $X$ be adapted with continuous paths in $\mathbb{R}^d$.

1. Let $G$ be open with $\emptyset \ne G \ne \mathbb{R}^d$, and let $F_n$ be the set of the points with the distance at least $\frac1n$ to the complement of $G$. Show that $T_{F_n} \downarrow T_G$. Derive part 2 of @prop:ctm-hitting-times from part 1.
2. Let $\Omega$ be the space of the continuous paths with the value $0$ at time $0$, $X_t(w) = w(t)$ and $\mathcal{F}_t = \sigma(X_u : u \le t)$. Show that $T_{(1, \infty)}$ is not a stopping time for $(\mathcal{F}_t)$.
:::

::: exercise exr:ctm-drift-passage {level=2}
Let $\mu > 0$, $X_t = B_t + \mu t$ and $T = \inf\{t : X_t = a\}$ with $a > 0$.

1. Show that $\mathbb{E}[T] = a/\mu$.
2. Show that $\mathbb{E}[e^{-\lambda T}] = e^{-a(\sqrt{\mu^2 + 2 \lambda} - \mu)}$ for $\lambda \ge 0$.
3. Find $\operatorname{Var}(T)$.
:::

::: exercise exr:ctm-maximum-process {level=2}
1. Find $\mathbb{E}[M_t]$ and $\operatorname{Var}(M_t)$.
2. Show that $M_t - B_t$ has the law of $\lvert B_t \rvert$ for each fixed $t$, by looking at the path backwards from $t$.
3. Compute $\mathbb{E}[M_t (M_t - B_t)]$. Are $M_t$ and $M_t - B_t$ independent?
:::

::: exercise exr:ctm-cauchy {level=2}
1. Let $T, T'$ be independent with the law of $T_1$. Show that $\frac14 (T + T')$ has the law of $T_1$. What does the mean of $n$ independent copies do as $n \to \infty$?
2. Let $(X, Y)$ be a planar Brownian motion with the start $0$, and let $T_a = \inf\{t : X_t = a\}$. Show that $Y_{T_a}$ has the density $\frac{a}{\pi (a^2 + y^2)}$.
:::

::: exercise exr:ctm-next-zero {level=2}
1. Show that $\mathbb{P}(B \text{ has no zero in } [s, t]) = \frac2\pi \arcsin \sqrt{s/t}$ for $0 < s < t$.
2. Let $d_1 = \inf\{t \ge 1 : B_t = 0\}$. Find the law of $1/d_1$, and $\mathbb{E}[d_1]$. Is $d_1$ a stopping time?
:::

::: exercise exr:ctm-optional-ui {level=3}
All processes have right-continuous paths.

1. Let $M$ be a uniformly integrable martingale with the limit $M_\infty$, and let $\sigma \le \tau$ be stopping times for $(\mathcal{F}_{t+})$ with values in $[0, \infty]$. Show that $\mathbb{E}[M_\tau \mid \mathcal{F}_{\sigma+}] = M_\sigma$ almost surely.
2. Let $X$ be adapted and integrable, with $\mathbb{E}[X_\tau] = \mathbb{E}[X_0]$ for each stopping time $\tau$ for $(\mathcal{F}_t)$ with at most two values. Show that $X$ is a martingale.
:::

::: exercise exr:ctm-not-strong {level=3}
Let $\xi$ be exponential with the rate $1$, and let $X_t = \max(t - \xi, 0)$ with the natural filtration.

1. Show that for $s < t$ the conditional law of $X_t$ given $\mathcal{F}_s$ depends only on $X_s$, and find it.
2. Show that $\xi$ is a stopping time for $(\mathcal{F}_{t+})$, and that $X$ does not start afresh from the state $X_\xi$ at the time $\xi$.
3. Which step of the proof of @thm:ctm-strong-markov fails for $X$?
:::

::: exercise exr:ctm-two-levels {level=3}
Let $a, b > 0$, and let $T$ be the first time after $T_a$ at which $B$ is $-b$.

1. Show that $T$ has the law of $T_{2a+b}$, by the strong Markov property and by a reflection.
2. Show that $2 \, \mathbb{P}(M_t \ge a) - 2 \, \mathbb{P}(M_t \ge 3a) \le \mathbb{P}(\max_{s \le t} \lvert B_s \rvert \ge a) \le 2 \, \mathbb{P}(M_t \ge a)$.
3. Give both bounds for $a = t = 1$.
:::

::: exercise exr:ctm-closest {level=3}
Let $B$ be a Brownian motion in $\mathbb{R}^d$ with the start $x \ne 0$.

1. Let $d = 3$. Show that $\inf_t \lvert B_t \rvert / \lvert x \rvert$ is uniform on $(0, 1)$.
2. Let $d = 2$ and $0 < r < \lvert x \rvert$. Then $S_r < \infty$ almost surely. Show that $\mathbb{E}_x[S_r] = \infty$.
3. Let $d = 2$. Show that almost surely $\liminf_t \lvert B_t \rvert = 0$ and $\limsup_t \lvert B_t \rvert = \infty$.
:::

::: exercise exr:ctm-hunt {level=4 source=hunt1956}
1. Look up how Hunt states the Markov property at a random time in his paper [@hunt1956]. Which times does he allow, and which σ-algebra is the past?
2. Let $X$ be a Lévy process with all paths càdlàg, and let $\tau < \infty$ be a stopping time for the filtration $(\mathcal{F}_{t+})$ of $X$. Show that $(X_{\tau + t} - X_\tau)_{t \ge 0}$ has the law of $X$ and is independent of $\mathcal{F}_{\tau+}$.
3. A Poisson process $(N_t)$ of rate $1$ has the first jump at $J$. What does part 2 say at $\tau = J$? Why does it say nothing at the last jump before the time $1$?
:::

::: exercise exr:ctm-kakutani {level=4 source=kakutani1944}
Let $U$ be a bounded region in the plane, $\tau$ the exit time, and $A \subseteq \partial U$ a Borel set. Put $\omega(z) = \mathbb{P}_z(B_\tau \in A)$ for $z \in U$.

1. Show that $\omega$ satisfies $\omega(z) = \mathbb{E}_z[\omega(B_\sigma)]$ for the exit time $\sigma$ from each closed disc in $U$ with the centre $z$, and that $\omega$ is continuous.
2. Show that $\omega$ is $0$ on all of $U$ or positive on all of $U$.
3. Find $\omega$ for the annulus $r < \lvert z \rvert < R$ and the inner circle $A$. What happens for $r \to 0$?
4. Look up Kakutani's paper [@kakutani1944]. What does he assume about the region?
:::

::: exercise exr:ctm-compute {level=2 compute=true}
Simulate $10^5$ paths with @alg:ctm-last-zero and $100$ steps. Compare the histogram of the last zero in ten classes with the arcsine law. Then remove the call of `Crosses`, and count only sign changes between grid times. In which direction do the classes move, and why?
:::

::: exercise exr:ctm-lean {level=2 lean=true}
Prove in Lean that $-B$ is a Brownian motion if $B$ is one. Mathlib has the predicate `IsBrownianReal` and a lemma for it.

```lean
import Mathlib.Probability.BrownianMotion.Basic
open MeasureTheory ProbabilityTheory
open scoped NNReal

variable {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω}

example (B : ℝ≥0 → Ω → ℝ) (hB : IsBrownianReal B P) :
    IsBrownianReal (-B) P := by
  sorry
```
:::

::: exercise exr:ctm-enlarge {level=2}
Let $M$ be a martingale for $(\mathcal{F}_t)$, and let all its paths be right-continuous. Show that $M$ is also a martingale for $(\mathcal{F}_{t+})$, and for the enlarged filtration $(\bar{\mathcal{F}}_t)$ of @sec:ctm-filtrations. So the usual conditions cost nothing for such a martingale.
:::

::: exercise exr:ctm-second-moment {level=2}
Let $d = 1$, $a, b > 0$ and $\tau = \inf\{t : B_t \notin (-b, a)\}$.

1. Show that $B_t^4 - 6 t B_t^2 + 3 t^2$ is a martingale, with the exponential martingale or by moments.
2. For $a = b$ derive $\mathbb{E}[\tau^2] = \frac53 a^4$, and find $\operatorname{Var}(\tau)$.
:::
