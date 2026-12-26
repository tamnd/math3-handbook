---
title: "Time and the heat equation"
---

Many functions of interest depend on time as well, such as $B_t^2 - t$ or $e^{\theta B_t - \theta^2 t/2}$. For them one derivative in $t$ is enough, since $dt \, dt = 0$ and $dt \, dX = 0$. We write $C^{1,2}(\mathbb{R} \times U)$ for the functions $f(t, x)$ with continuous partial derivatives $\partial_t f$, $\partial_i f$ and $\partial_{ij} f$. A function in $C^{1,2}([0, \infty) \times U)$ extends to one on $\mathbb{R} \times U$ by $f(t, x) = 2 f(0, x) - f(-t, x)$ for $t < 0$, so nothing is lost by asking for all real $t$.

::: corollary cor:itof-time (Itô's formula with time)
Let $U \subseteq \mathbb{R}^d$ be open, $f \in C^{1,2}(\mathbb{R} \times U)$, and let $X$ be as in @thm:itof-ito. Then, almost surely, for all $t \ge 0$,
$$ f(t, X_t) = f(0, X_0) + \int_0^t \partial_t f(s, X_s) \, ds + \sum_i \int_0^t \partial_i f(s, X_s) \, dX^i_s + \frac12 \sum_{i, j} \int_0^t \partial_{ij} f(s, X_s) \, d\langle X^i, X^j \rangle_s . $$ {#eq:itof-time}
:::

::: proof
For a polynomial $f$ in $(t, x)$, apply @thm:itof-ito in $\mathbb{R}^{d+1}$ to the semimartingale $(t, X_t)$. Its first component has finite variation, so its covariations with all components vanish, and @eq:itof-ito becomes @eq:itof-time. For general $f$, choose polynomials by the second part of @lem:itof-approx, with $\partial_t p_k$, $\partial_i p_k$ and $\partial_{ij} p_k$ within $1/k$ of the derivatives of $f$ on $[-k, k] \times K_k$. Then pass to the limit as in Step 2 of the proof of @thm:itof-ito. The new integral $\int_0^t \partial_t p_k(s, X_s) \, ds$ converges for every path, by uniform convergence.
:::

For a Brownian motion in $\mathbb{R}^d$ and $U = \mathbb{R}^d$, @eq:itof-time reads
$$ f(t, B_t) = f(0, B_0) + \int_0^t \nabla f(s, B_s) \cdot dB_s + \int_0^t \Big( \partial_t f + \frac12 \Delta f \Big)(s, B_s) \, ds , $$
where $\nabla$ and $\Delta$ act on $x$. The first integral is a local martingale. So the drift of $f(t, B_t)$ is given by the operator $\partial_t + \frac12 \Delta$, and it vanishes for the solutions of the backward heat equation.

::: proposition prop:itof-heat (Martingales and the backward heat equation)
Let $f \in C^{1,2}(\mathbb{R} \times \mathbb{R}^d)$, and let $B$ be a Brownian motion in $\mathbb{R}^d$ from $x$. Then $f(t, B_t)$ is a continuous local martingale if and only if
$$ \partial_t f + \frac12 \Delta f = 0 \quad \text{on } [0, \infty) \times \mathbb{R}^d . $$ {#eq:itof-backward-heat}
:::

::: proof
Let $g = \partial_t f + \frac12 \Delta f$, a continuous function. If $g = 0$, the display above shows that $f(t, B_t)$ is $f(0, x)$ plus a stochastic integral against $B$, a continuous local martingale. Conversely, if $f(t, B_t)$ is a continuous local martingale, then so is $\int_0^t g(s, B_s) \, ds$, the difference of two of them. It is continuous and of finite variation, so it is $0$ by @thm:qvs-fv-constant: almost surely $\int_0^t g(s, B_s) \, ds = 0$ for all $t$, hence $g(s, B_s) = 0$ for all $s$ by continuity. For $s > 0$ the law of $B_s$ has a positive density on $\mathbb{R}^d$, and $g(s, \cdot)$ is continuous, so $g(s, \cdot) = 0$ everywhere. Continuity in $s$ gives $g(0, \cdot) = 0$.
:::

@fig:itof-heat shows the function $f(t, x) = x^2 - t$, which solves @eq:itof-backward-heat in dimension one, together with one Brownian path in the plane of $(t, x)$. Along the path the value of $f$ is a martingale: the path crosses the level curves up and down with no trend.

::: figure fig:itof-heat {fig=p6-itof-heat width=0.95}
(a) The level curves $x^2 - t = c$ for $c = -1, -\frac12, 0, \frac12, 1, 2$ in the plane of $(t, x)$, which are parabolas, and a Brownian path $(t, B_t)$ for $0 \le t \le 2$. (b) The value $B_t^2 - t$ along the same path. It starts at $0$, and its mean is $0$ at every time.
:::

::: example ex:itof-space-time (Space-time polynomials)
The function $e^{\theta x - \theta^2 t/2}$ solves @eq:itof-backward-heat for each real $\theta$: $\partial_t$ gives the factor $-\theta^2/2$ and $\frac12 \partial_{xx}$ gives $\theta^2/2$. Expand it in powers of $\theta$,
$$ e^{\theta x - \theta^2 t/2} = \sum_{n \ge 0} \frac{\theta^n}{n!} H_n(t, x) . $$ {#eq:itof-space-time}
The series converges with all its derivatives, locally uniformly in $(t, x, \theta)$, so each coefficient $H_n$ solves @eq:itof-backward-heat too. Multiplying the series of $e^{\theta x}$ and $e^{-\theta^2 t/2}$ gives the first four:
$$ H_1 = x , \quad H_2 = x^2 - t , \quad H_3 = x^3 - 3tx , \quad H_4 = x^4 - 6tx^2 + 3t^2 . $$
By @prop:itof-heat, $B_t$, $B_t^2 - t$, $B_t^3 - 3t B_t$ and $B_t^4 - 6t B_t^2 + 3t^2$ are continuous local martingales; they are martingales by @exr:itof-hermite-four and @sec:itof-moments. These are the space-time polynomials. At $t = 1$, $H_n(1, x)$ is the Hermite polynomial of probabilists, $x^n$ minus lower terms, which Mathlib has as `Polynomial.hermite`, and $H_n(t, x) = t^{n/2} H_n(1, x/\sqrt t)$ for $t > 0$ by scaling. @fig:itof-hermite shows two of these martingales on four paths.
:::

::: figure fig:itof-hermite {fig=p6-itof-hermite width=0.95}
The martingales $B_t^2 - t$ (a) and $B_t^3 - 3t B_t$ (b) on $[0, 2]$ along four Brownian paths, with the level $0$. Each starts at $0$ and keeps the mean $0$; $B_t^2 - t \ge -t$ is bounded below by the dashed line $-t$.
:::

Harmonic functions are the solutions that do not depend on time. If $h \in C^2(\mathbb{R}^d)$ has $\Delta h = 0$, then $h(B_t)$ is a continuous local martingale by @prop:itof-heat. Functions such as $\ln \lvert x \rvert$ in $\mathbb{R}^2$ and $\lvert x \rvert^{2-d}$ in $\mathbb{R}^d$ are harmonic only off $0$, and the next statement handles them.

::: proposition prop:itof-harmonic (Harmonic functions of Brownian motion)
Let $U \subseteq \mathbb{R}^d$ be open and $h \in C^2(U)$ with $\Delta h = 0$ on $U$. Let $D$ be a bounded open set with $\overline{D} \subset U$, let $B$ start at $x \in D$, and let $\sigma = \inf \{ t : B_t \notin D \}$. Then $\mathbb{E}_x \sigma < \infty$, the process $h(B_{t \wedge \sigma})$ is a bounded martingale, and $h(x) = \mathbb{E}_x h(B_\sigma)$. If every path of $B$ stays in $U$, then $h(B)$ is a continuous local martingale.
:::

::: proof
The last claim is @thm:itof-ito with $\Delta h = 0$. For the rest, by the cutoff in the proof of @lem:itof-approx there is $g \in C^2(\mathbb{R}^d)$ with compact support and $g = h$ on a neighbourhood of $\overline{D}$. By @eq:itof-brownian for $g$ and the stopping rule @prop:itoi-stopping (3),
$$ g(B_{t \wedge \sigma}) = h(x) + \int_0^{t \wedge \sigma} \nabla g(B_s) \cdot dB_s + \frac12 \int_0^{t \wedge \sigma} \Delta g(B_s) \, ds . $$
For $s < \sigma$ the point $B_s$ is in $D$, where $\Delta g = \Delta h = 0$, so the last integral vanishes. The integrand $\nabla g(B)$ is bounded, so the stochastic integral is a martingale, and $h(B_{t \wedge \sigma}) = g(B_{t \wedge \sigma})$ is a bounded martingale. For the mean of $\sigma$, apply the same argument to $\lvert x \rvert^2$ times a cutoff, using part 2 of @ex:itof-powers: $\lvert B_{t \wedge \sigma} \rvert^2 - d (t \wedge \sigma)$ is a martingale, so $d \, \mathbb{E}_x (t \wedge \sigma) \le \sup_{y \in \overline D} \lvert y \rvert^2$, and $\mathbb{E}_x \sigma < \infty$ by monotone convergence. Finally let $t \to \infty$ in $h(x) = \mathbb{E}_x h(B_{t \wedge \sigma})$, by bounded convergence.
:::

Dynkin's formula of P4 (@thm:ctm-dynkin) is the case of @eq:itof-brownian for $f \in C^2$ with compact support. The process @eq:ctm-dynkin-martingale is $f(x) + \int_0^t \nabla f(B) \cdot dB$, a martingale because the integrand is bounded, and @eq:ctm-dynkin follows by optional stopping and dominated convergence, as in P4. P4 proved it from the heat equation for the Gaussian density. For every $f \in C^{1,2}$, Itô's formula gives the process as a local martingale written as an integral. Dynkin's formula follows whenever that integral stopped at $\tau$ is a uniformly integrable martingale (for example, one bounded in $L^2$) and $\mathbb{E} \int_0^\tau \lvert \partial_t f + \frac12 \Delta f \rvert (s, B_s) \, ds < \infty$. This holds, for example, for bounded $\nabla f$, bounded $\partial_t f + \frac12 \Delta f$ and $\mathbb{E} \tau < \infty$. Chapter 12 does the same for diffusions.

::: check chk:itof-time
1. For which constant $c$ is $e^{B_t + ct}$ a local martingale?
2. Is $h(x) = x_1^2 - x_2^2$ harmonic on $\mathbb{R}^2$? What is the mean of $(B^1_t)^2 - (B^2_t)^2$ for $B$ from $0$?
:::
