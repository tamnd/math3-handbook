---
title: Exercises
---

::: exercise exr:bmc-moments {level=1}
Let $B$ be a Brownian motion, and let $\alpha > 0$.

1. The increment $B_t - B_s$ has the characteristic function $e^{-\lvert t - s \rvert u^2/2}$. Read off the fourth and the sixth moment from its power series.
2. Show that $\mathbb{E} \lvert B_t - B_s \rvert^3 = 2 \sqrt{2/\pi} \; \lvert t - s \rvert^{3/2}$.
3. For which $\alpha$ does $\mathbb{E} \lvert B_t - B_s \rvert^\alpha$ satisfy @eq:bmc-moment with some $\beta > 0$? Which Hölder orders does it give?
:::

::: exercise exr:bmc-rational-shift {level=1}
Let $B$ be a Brownian motion with every path continuous, let $V$ be uniform on $[0, 1]$ and independent of $B$, and let $B'_t = B_t + 1$ if $t - V$ is rational, and $B'_t = B_t$ if not.

1. Show that $B'$ is a modification of $B$.
2. Show that no path of $B'$ is continuous at any time.
:::

::: exercise exr:bmc-planar-angle {level=1}
Let $B$ be a planar Brownian motion, $\theta$ an angle, and
$$ W^1_t = B^1_t \cos \theta - B^2_t \sin \theta , \qquad W^2_t = B^1_t \sin \theta + B^2_t \cos \theta . $$

1. Compute the covariances of $W^1$ and $W^2$, and conclude that $W$ is a planar Brownian motion.
2. For which $\theta$ is the process $W^1$ independent of $B^1$?
3. Find the probability that $B_1$ lies in the unit disc.
:::

::: exercise exr:bmc-small-index {level=1}
Let $X$ be fractional Brownian motion of the index $H = 0.1$.

1. Which is the smallest even moment for which @thm:bmc-kolmogorov-chentsov gives a continuous modification? Which orders does it give?
2. Which even moment do you need to get the order $0.05$?
3. A centred Gaussian field on $[0, 1]^2$ has $\mathbb{E}(X_t - X_s)^2 = \lvert t - s \rvert^{0.2}$. Answer the first question for it.
:::

::: exercise exr:bmc-left-limits {level=2}
Let $N$ be a Poisson process of rate $1$ whose paths are right-continuous step functions with infinitely many jumps, and let $N_{t-} = \lim_{s \uparrow t} N_s$ for $t > 0$ and $N_{0-} = N_0 = 0$.

1. Show that $(N_{t-})$ is a modification of $N$, and that the two processes are not indistinguishable.
2. Let $X$ and $Y$ be modifications of each other on $[0, \infty)$, and let almost all paths of both be left-continuous on $(0, \infty)$. Show that they are indistinguishable. Which step uses the time $0$?
:::

::: exercise exr:bmc-scaling {level=2}
Let $0 < \gamma < \frac12$, let every path of $B$ be continuous, and let $L_T$ be the supremum of $\lvert B_t - B_s \rvert / \lvert t - s \rvert^\gamma$ over $0 \le s < t \le T$.

1. Show that $L_T$ has the law of $T^{1/2 - \gamma} L_1$.
2. Show that almost surely $B$ is not Hölder continuous of order $\gamma$ on the whole of $[0, \infty)$.
:::

::: exercise exr:bmc-linear-image {level=2}
Let $B$ be a $d$-dimensional Brownian motion and $A$ a $k \times d$ matrix.

1. Show that $AB$ has independent increments and that $A B_t - A B_s \sim N(0, (t - s) A A^{\mathsf T})$. When is $AB$ a $k$-dimensional Brownian motion?
2. For $\rho \in [-1, 1]$ find two Brownian motions $X$ and $Y$ on one space with $\operatorname{Cov}(X_s, Y_t) = \rho \min(s, t)$.
3. Show that the law of the process $(\lvert x + B_t \rvert)_{t \ge 0}$ depends on $x \in \mathbb{R}^d$ only through $\lvert x \rvert$.
:::

::: exercise exr:bmc-path-functions {level=2}
Let $C = C[0, \infty)$ with the metric @eq:bmc-path-metric.

1. Show that $m(w) = \max_{0 \le t \le 1} w(t)$ is continuous on $C$.
2. For $a > 0$ let $T_a(w) = \inf \{t \ge 0 : w(t) = a\}$, with $\inf \emptyset = \infty$. Show that $T_a$ is $\mathcal{C}$-measurable on $\{w : w(0) = 0\}$ and that it is not continuous there.
3. Let $H_\gamma$ be the set of the $w \in C$ that are Hölder continuous of order $\gamma$ on $[0, 1]$. Show that $H_\gamma$ is a countable union of closed sets. What is $\mathbb{W}(H_\gamma)$ for the different $\gamma > 0$?
:::

::: exercise exr:bmc-sheet-boxes {level=2}
Let $X$ be the Brownian sheet on $[0, 1]^2$ with continuous paths.

1. For $x \le x'$ and $y \le y'$ let $\Delta = X_{(x', y')} - X_{(x, y')} - X_{(x', y)} + X_{(x, y)}$. Show that $\Delta$ has the law $N(0, (x' - x)(y' - y))$. Show that these variables are independent for boxes without a common interior point.
2. Show that $u \mapsto X_{(u, u)}$ has the law of $u \mapsto B_{u^2}$ on $[0, 1]$, for a Brownian motion $B$.
:::

::: exercise exr:bmc-coefficients {level=2}
Let $B$ be a Brownian motion on $[0, 1]$ with every path continuous. Let $\xi_0 = B_1$ and $\xi_k = \sqrt2 \, k \pi \int_0^1 (B_t - t B_1) \sin(k \pi t) \, dt$ for $k \ge 1$.

1. Show that $\xi_0, \xi_1, \ldots$ are independent $N(0, 1)$ variables. You may use that limits in law of Gaussian vectors are Gaussian.
2. Show that the Wiener series with these coefficients has the sum $B$, almost surely.
:::

::: exercise exr:bmc-holder-moments {level=3}
Let $X$ satisfy @eq:bmc-moment on $[0, 1]$ with the constant $C$, let $0 < \gamma < \beta/\alpha$, and let $L$ be the smallest Hölder constant of order $\gamma$ of $\tilde X$ on $[0, 1]$.

1. Show that $\mathbb{E}[L^\alpha] \le A \, C$, where $A$ depends on $\alpha$, $\beta$ and $\gamma$ only.
2. Let $X = B$ and $\gamma < \frac12$. Show that $\mathbb{E}[L^p] < \infty$ for each $p > 0$, and deduce that $\max_{0 \le t \le 1} \lvert B_t \rvert$ has all moments.
:::

::: exercise exr:bmc-fbm-rough {level=3}
Let $X$ be fractional Brownian motion of the index $H \in (0, 1)$ with continuous paths.

1. Fix $a \ge 0$, $\gamma > H$ and $L > 0$. Show that the probability of $\lvert X_{a+h} - X_a \rvert \le L h^\gamma$ tends to $0$ as $h \downarrow 0$.
2. Show that almost surely the path is on no interval of positive length Hölder continuous of an order above $H$. For $H = \frac12$ compare with the proof of @prop:bmc-not-holder.
3. Let $Q_n$ be the sum of the squared steps on the grid $D_n$ in $[0, 1]$. Find $\mathbb{E}[Q_n]$. What happens to it as $n \to \infty$?
:::

::: exercise exr:bmc-series-speed {level=3}
Let $S_m(t)$ be the partial sum of the Wiener series with $m$ sines, and $\lVert \cdot \rVert$ the supremum over $[0, 1]$.

1. Let $\gamma < \frac12$. Show that almost surely $\lVert B - S_m \rVert \le m^{-\gamma}$ for all large $m$. Hint: use the level $2^{-n \delta}$ with $\gamma < \delta < \frac12$ in Steps 2 and 3 of the proof.
2. Let $\gamma > \frac12$. Show that this bound fails almost surely for infinitely many $m$. Look at $t = \frac12$.
:::

::: exercise exr:bmc-log-field {level=3}
Let $d \ge 2$, let $U$ be uniform on $[0, 1]^d$, and let $\varphi(r) = \ln(1 + \ln(\sqrt d / r))$ for $0 < r \le \sqrt d$. Put $X_t = \varphi(\lvert t - U \rvert)$ for $t \ne U$ and $X_U = 0$. This field shows that $\beta > 0$ cannot be dropped in @thm:bmc-chentsov-fields.

1. Let $h = \lvert t - s \rvert > 0$. Show that on $\{\lvert s - U \rvert \ge 2h\}$ we have $\lvert X_t - X_s \rvert \le 2h / \big(R \, (1 + \ln(\sqrt d / R))\big)$ with $R = \lvert s - U \rvert$.
2. Let $r = \min(3h, \sqrt d)$. Show that almost surely on $\{\lvert s - U \rvert < 2h\}$ both $X_s$ and $X_t$ lie between $\varphi(r)$ and $\varphi(r) + \ln(r / r')$, where $r'$ is the smaller of $\lvert s - U \rvert$ and $\lvert t - U \rvert$.
3. Conclude that $\mathbb{E} \lvert X_t - X_s \rvert^d \le C \lvert t - s \rvert^d$ for all $s, t$, and that no modification of $X$ has continuous paths.
:::

::: exercise exr:bmc-chentsov1956 {level=4 source=chentsov1956}
This is a moment criterion for the convergence of whole paths in law. Let $X, X^1, X^2, \ldots$ be processes on $[0, 1]$ with continuous paths. Suppose that the finite-dimensional laws of $X^n$ converge weakly to those of $X$, and that there are $\alpha, \beta, C > 0$ with $\mathbb{E} \lvert X^n_t - X^n_s \rvert^\alpha \le C \lvert t - s \rvert^{1 + \beta}$ for all $s, t$ and $n$.

1. Use @exr:bmc-holder-moments to find for each $\varepsilon > 0$ a compact set $F \subseteq C[0, 1]$ with $\mathbb{P}(X^n \in F) \ge 1 - \varepsilon$ for all $n$.
2. Show that the laws of $X^n$ on $C[0, 1]$ converge weakly to the law of $X$.
3. Let $\zeta_1, \zeta_2, \ldots$ be i.i.d. with the mean $0$, the variance $1$ and $\kappa = \mathbb{E}[\zeta_1^4] < \infty$. Let $X^n_{k/n} = n^{-1/2} (\zeta_1 + \cdots + \zeta_k)$, and join these points by straight lines. Show that $X^n$ converges weakly to Brownian motion in $C[0, 1]$.
:::

::: exercise exr:bmc-paley1933 {level=4 source=paley1933b}
Paley, Wiener and Zygmund proved that almost no Brownian path has a derivative at any time. This exercise treats every order above $\frac12$. Let $\gamma > \frac12$, and choose a whole number $m$ with $m (\gamma - \frac12) > 1$.

1. Let $L, \delta > 0$. Suppose that at some $t \in [0, 1]$ a path satisfies $\lvert B_s - B_t \rvert \le L \lvert s - t \rvert^\gamma$ for all $s \in [t, t + \delta]$. Show that for each large $n$ the grid of mesh $\frac1n$ has $m$ steps in a row that are all at most $2L ((m+1)/n)^\gamma$ in absolute value, where the first one starts in $[0, 1]$.
2. Bound the probability of the event in part 1 for a fixed $n$. Show that it tends to $0$.
3. Conclude that almost surely there are no time $t \ge 0$ and no $\gamma > \frac12$, $L$, $\delta > 0$ with $\lvert B_s - B_t \rvert \le L \lvert s - t \rvert^\gamma$ for all $s \in [t, t + \delta]$. Why does this contain the theorem on derivatives?
:::

::: exercise exr:bmc-compute {level=2 compute=true}
Simulate three Brownian paths with $2^{20}$ steps on $[0, 1]$.

1. Compute $K_n(\gamma)$ of @eq:bmc-dyadic-quotient for $\gamma = 0.3, 0.4, 0.5, 0.6, 0.7$ and $n = 4, 8, 12, 16, 20$.
2. For which $\gamma$ does it stop growing? Compare the values at $n = 20$ for $\gamma \ge \frac12$ with $2^{n(\gamma - 1/2)} \sqrt{2 n \ln 2}$.
:::

::: exercise exr:bmc-lean {level=2 lean=true}
Mathlib calls a process with the finite-dimensional laws of Brownian motion a pre-Brownian motion. Its times are the numbers $t \ge 0$ of the type `ℝ≥0`. Prove that a Gaussian process with the mean $0$ and the covariance $\min(s, t)$ is one, and that its increments have the variance $\lvert s - t \rvert$, which is `nndist s t` in Lean.

```lean
import Mathlib.Probability.BrownianMotion.Basic
open MeasureTheory ProbabilityTheory
open scoped NNReal

variable {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω}

example (X : ℝ≥0 → Ω → ℝ) (hX : IsGaussianProcess X P)
    (hmean : ∀ t, ∫ ω, X t ω ∂P = 0) (hcov : ∀ s t, cov[X s, X t; P] = min s t) :
    IsPreBrownianReal X P := by
  sorry

example (X : ℝ≥0 → Ω → ℝ) (hX : IsPreBrownianReal X P) (s t : ℝ≥0) :
    HasLaw (X s - X t) (gaussianReal 0 (nndist s t)) P := by
  sorry
```
:::
