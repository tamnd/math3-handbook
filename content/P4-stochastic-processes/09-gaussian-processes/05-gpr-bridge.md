---
title: The Brownian bridge and fractional Brownian motion
---

We now fix the end point of Brownian motion, and then give its increments a memory.

## Brownian motion given its end point

::: definition def:gpr-bridge (Brownian bridge)
A **Brownian bridge** is a centered Gaussian process $(X_t)_{0 \le t \le 1}$ with the covariance $\min(s, t) - st$ whose paths are almost surely continuous.
:::

::: lean def:gpr-bridge
:::

Its variance $t(1 - t)$ is $0$ at both ends and largest at $t = \frac12$. The bridge should be Brownian motion on $[0, 1]$ under the condition $B_1 = 0$. But this event has the probability $0$, and a conditional probability given one null event has no meaning of its own (@prop:cexp-borel-kolmogorov). The next result makes the statement precise in two ways. Paths are elements of $\mathbb{R}^{[0, 1]}$ with the product σ-algebra.

::: proposition prop:gpr-bridge (The bridge as conditioned Brownian motion) {lean="none: this library has only the covariance in part 1"}
Let $B$ be a Brownian motion, and $X_t = B_t - t B_1$ for $0 \le t \le 1$.

1. $X$ is a Brownian bridge, and it is independent of $B_1$.
2. For $y \in \mathbb{R}$ let $Q_y$ be the law of the path $(X_t + ty)_{0 \le t \le 1}$. Then $y \mapsto Q_y$ is a regular conditional law of $(B_t)_{0 \le t \le 1}$ given $B_1$. In particular $Q_0$ is the law of the bridge.
3. For $t_1, \ldots, t_n \in [0, 1]$, the conditional law of $(B_{t_1}, \ldots, B_{t_n})$ given the event $|B_1| \le \varepsilon$ converges weakly to the law of $(X_{t_1}, \ldots, X_{t_n})$ as $\varepsilon \to 0$.
:::

::: proof
1. The vectors $(X_{t_1}, \ldots, X_{t_n}, B_1)$ are linear images of Gaussian vectors, so they are Gaussian. The paths of $X$ are continuous where those of $B$ are. Further
$$ \operatorname{Cov}(X_s, X_t) = \min(s, t) - ts - st + st = \min(s, t) - st , \qquad \operatorname{Cov}(X_t, B_1) = t - t = 0 . $$
So $B_1$ is independent of each vector $(X_{t_1}, \ldots, X_{t_n})$, and by @thm:indep-pi-system of the path $X$.

2. Let $C \subseteq \mathbb{R}^{[0, 1]}$ and $D \subseteq \mathbb{R}$ be measurable, and let $\nu$ be the law of $B_1$. The map $(x, y) \mapsto (x_t + ty)_t$ is measurable, since each coordinate is. As $B_t = X_t + t B_1$, Fubini's theorem for the product of the laws of $X$ and $B_1$ gives
$$ \mathbb{P}(B \in C, B_1 \in D) = \int_D \mathbb{P}\big( (X_t + ty)_t \in C \big) \, \nu(dy) = \int_D Q_y(C) \, \nu(dy) . $$
It also shows that $y \mapsto Q_y(C)$ is measurable. This is @def:cexp-regular.

3. Let $f$ be bounded on $\mathbb{R}^n$ with the Lipschitz constant $L$. By the independence, the conditional mean of $f(X_{t_1}, \ldots, X_{t_n})$ given $|B_1| \le \varepsilon$ is its mean. On this event $|B_{t_i} - X_{t_i}| = t_i |B_1| \le \varepsilon$. So the conditional mean of $f(B_{t_1}, \ldots, B_{t_n})$ differs from $\mathbb{E}[f(X_{t_1}, \ldots, X_{t_n})]$ by at most $L \varepsilon \sqrt{n}$. Now use @thm:wconv-portmanteau.
:::

A regular conditional law can be changed at one $y$ without any effect on its definition. The family $Q_y$ is the version that depends continuously on $y$, and part 3 shows that at $y = 0$ it agrees with the limit of conditions of positive probability (@fig:gpr-bridge).

::: figure fig:gpr-bridge {fig=p4-gpr-bridge width=1.0 panels=2}
Four simulated paths from numpy seed $2$. (a) Brownian motion on $[0, 1]$. (b) The bridges $B_t - t B_1$ made from the same four paths. The bands are $\pm 1.96$ standard deviations, $\sqrt{t}$ in (a) and $\sqrt{t(1-t)}$ in (b).
:::

## Fractional Brownian motion

The increments of Brownian motion over disjoint intervals are independent. For records such as river levels or prices one also wants increments that keep a direction, or that tend to turn back. A single parameter $H$ gives both.

::: definition def:gpr-fbm (Fractional Brownian motion)
Let $0 < H < 1$. A **fractional Brownian motion** with the Hurst index $H$ is a centered Gaussian process $(X_t)_{t \ge 0}$ with the covariance
$$ K_H(s, t) = \tfrac12 \big( s^{2H} + t^{2H} - |s - t|^{2H} \big) . $$ {#eq:gpr-fbm}
:::

::: lean def:gpr-fbm
:::

::: proposition prop:gpr-fbm (Fractional Brownian motion) {lean="none: this library has only part 3"}
Let $0 < H < 1$.

1. $K_H$ is a covariance function on $[0, \infty)$, so a fractional Brownian motion $X$ exists.
2. $X_0 = 0$ almost surely, and $X_t - X_s \sim \mathcal{N}(0, |t - s|^{2H})$. For each $s \ge 0$ the process $(X_{s+t} - X_s)_{t \ge 0}$ has the same finite-dimensional distributions as $X$. So has $(c^{-H} X_{ct})_{t \ge 0}$ for each $c > 0$.
3. For $H = \frac12$, $K_H(s, t) = \min(s, t)$. For $n \ge 1$ the covariance of the increments $X_1 - X_0$ and $X_{n+1} - X_n$ is
$$ \tfrac12 \big( (n+1)^{2H} - 2 n^{2H} + (n-1)^{2H} \big) , $$ {#eq:gpr-fbm-increments}
which is positive for $H > \frac12$, zero for $H = \frac12$ and negative for $H < \frac12$.
:::

::: proof
1. For real $u$ a change of variables gives
$$ \int_{\mathbb{R}} (1 - \cos(ux)) \, |x|^{-1-2H} \, dx = C_H |u|^{2H} , \qquad C_H = \int_{\mathbb{R}} (1 - \cos x) \, |x|^{-1-2H} \, dx . $$
The constant $C_H$ is positive. It is finite because $1 - \cos x \le \min(x^2/2, 2)$, and $|x|^{1-2H}$ is integrable near $0$ for $H < 1$, and $|x|^{-1-2H}$ away from $0$ for $H > 0$. The real part of $(e^{isx} - 1)(e^{-itx} - 1)$ is
$$ \cos((s - t)x) - \cos(sx) - \cos(tx) + 1 = (1 - \cos(sx)) + (1 - \cos(tx)) - (1 - \cos((s - t)x)) . $$
Its integral against $|x|^{-1-2H}$ is $2 C_H K_H(s, t)$. The product has at most the absolute value $\min(st \, x^2, 4)$, so it is integrable against $|x|^{-1-2H}$. Its imaginary part is odd in $x$ and has the integral $0$. So for real $a_j$
$$ \sum_{j, k} a_j a_k K_H(t_j, t_k) = \frac{1}{2 C_H} \int_{\mathbb{R}} \Big| \sum_j a_j (e^{i t_j x} - 1) \Big|^2 |x|^{-1-2H} \, dx \ge 0 . $$
Now use @thm:gpr-existence.

2. We have $K_H(0, 0) = 0$, and $\mathbb{E}[(X_t - X_s)^2] = s^{2H} + t^{2H} - 2 K_H(s, t) = |t - s|^{2H}$. The two new processes are centered and Gaussian, so it is enough to compare covariances. For the second, $c^{-2H} K_H(cs, ct) = K_H(s, t)$. For the first, let $D_t = X_{s+t} - X_s$. Then $D_t - D_u = X_{s+t} - X_{s+u}$, and
$$ \mathbb{E}[D_t D_u] = \tfrac12 \big( \mathbb{E}[D_t^2] + \mathbb{E}[D_u^2] - \mathbb{E}[(D_t - D_u)^2] \big) = \tfrac12 \big( t^{2H} + u^{2H} - |t - u|^{2H} \big) . $$

3. The first claim is $\frac12(s + t - |s - t|) = \min(s, t)$. For the second, the covariance is $K_H(1, n+1) - K_H(1, n)$, which is @eq:gpr-fbm-increments. The function $x \mapsto x^{2H}$ on $[0, \infty)$ is strictly convex for $2H > 1$, linear for $2H = 1$ and strictly concave for $2H < 1$.
:::

For $H = 0.8$ the covariance of the first two unit increments is $\frac12(2^{1.6} - 2) \approx 0.516$, and for $H = 0.3$ it is $-0.242$. For $H = \frac12$ the finite-dimensional distributions are those of Brownian motion (@fig:gpr-fbm).

::: figure fig:gpr-fbm {fig=p4-gpr-fbm width=1.0 panels=3}
A simulated path of fractional Brownian motion on $[0, 1]$ for (a) $H = 0.3$, (b) $H = 0.5$, (c) $H = 0.8$, at $512$ steps and with the same normal numbers, from numpy seed $11$. A small $H$ gives a rough path that turns back often, and a large $H$ a smoother path that keeps its direction for longer.
:::

The definition says nothing about the paths. For each $H$ there is a version with continuous paths, which we do not prove. It follows from $\mathbb{E}[(X_t - X_s)^2] = |t - s|^{2H}$ and the criterion of Chapter 10.

::: check chk:gpr-bridge
1. Find the law of $B_{1/2}$ given $B_1 = 3$.
2. Is the reversed bridge $(X_{1-t})_{0 \le t \le 1}$ a bridge?
3. For $H \ne \frac12$, is fractional Brownian motion a stationary process?
:::
