---
title: Continuous paths
---

A process with sub-Gaussian increments has close values at close points, for each pair of points with a high probability. Are the paths continuous? The finite entropy integral is enough. Its tail near $0$ even bounds the [[modulus-of-continuity|modulus of continuity]].

::: theorem thm:chn-continuity (Continuous version and its modulus) {lean="none: Mathlib has no entropy condition for a continuous version"}
Let $(X_t)_{t \in T}$ be a centred process with sub-Gaussian increments for $d$ with the constant $K$, and let $\int_0^\infty \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon$ be finite.

1. There is a version all of whose paths are uniformly continuous on $T$.
2. For this version and every $\delta > 0$
$$ \mathbb{E} \sup_{d(s, t) < \delta} \lvert X_s - X_t \rvert \le 37 K \int_0^\delta \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon . $$ {#eq:chn-modulus}
If @eq:chn-exponential holds, then $37K$ can be replaced by $26$.
:::

For part 2 the chains start at a net of radius $\delta$. Two points with a distance below $\delta$ then have chains that end in two points of this net, and these are also close to each other.

::: proof
*A bound for finite sets.* Let $\Delta = \Delta(T)$. If $\delta \ge \Delta$, then @eq:chn-two-point is stronger than @eq:chn-modulus. So let $0 < \delta < \Delta$, and let $F \subseteq T$ be finite. Put $r_k = 2^{-k} \delta$ for $k \ge 0$. Let $U_k$ be a net with $M_k = N(T, d, r_k)$ points and balls of radius $r_k$, and give each $s \in U_k$, $k \ge 1$, a parent in $U_{k-1}$ with a distance less than $r_{k-1}$. For $t \in F$ let $t_m \in U_m$ satisfy $d(t, t_m) < r_m$, and follow the parents down to $t_0 \in U_0$. Then
$$ d(t, t_0) < r_m + \sum_{k=1}^m r_{k-1} = r_m + 2\delta - 2 r_m < 2 \delta . $$

*Chains.* The largest of $M$ numbers $\lvert X_s - X_{s'} \rvert$ is the largest of $2M$ increments. So by @eq:chn-links
$$ \mathbb{E} \max_{t \in F} \lvert X_t - X_{t_0} \rvert \le 2 K r_m \sqrt{\log(2 \lvert F \rvert)} + \sum_{k=1}^m 2 K r_{k-1} \sqrt{\log(2 M_k)} . $$
For $k \ge 1$ we have $r_k < \Delta/2$, so $M_k \ge 2$ and $\log(2 M_k) \le 2 \log M_k$. As in the proof of @thm:chn-dudley, $\sum_{k \ge 1} r_k \sqrt{\log M_k} \le 2 \int_0^{\delta/2} \sqrt{\log N} \, d\varepsilon$. For large $m$ the right side is at most $8 \sqrt2 \, K \int_0^{\delta/2} \sqrt{\log N} \, d\varepsilon$ plus a number as small as we like.

*Ends.* Let $s, t \in F$ with $d(s, t) < \delta$. Then $d(s_0, t_0) < 5\delta$. There are at most $M_0^2$ pairs $(s_0, t_0)$, in both orders, so the mean of the largest $\lvert X_{s_0} - X_{t_0} \rvert$ is at most $2K \cdot 5 \delta \sqrt{\log M_0^2} = 10 \sqrt2 \, K \delta \sqrt{\log N(T, d, \delta)} \le 10 \sqrt2 \, K \int_0^\delta \sqrt{\log N} \, d\varepsilon$. We add this to two times the bound for the chains, and get
$$ \mathbb{E} \max_{s, t \in F, \; d(s, t) < \delta} \lvert X_s - X_t \rvert \le 26 \sqrt2 \, K \int_0^\delta \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon , $$ {#eq:chn-modulus-finite}
where $26 \sqrt 2 = 36.8$. Under @eq:chn-exponential $2K$ becomes $\sqrt2$, and the factor is $26$.

*The version.* The numbers $N(T, d, \varepsilon)$ are finite, so $T$ has a countable dense subset $D$. Let $\omega(\delta)$ be the supremum of $\lvert X_s - X_t \rvert$ over $s, t \in D$ with $d(s, t) < \delta$. By monotone convergence (@thm:mct-monotone) $\mathbb{E} \omega(\delta)$ is at most the right side of @eq:chn-modulus-finite. The integral is finite, so $\mathbb{E} \omega(\delta) \to 0$ for $\delta \to 0$. But $\omega(\delta)$ does not increase when $\delta$ falls, so its limit exists for every path. This limit has the mean $0$, and $\omega(\delta) \to 0$ almost surely. On this event the path is uniformly continuous on $D$, and by @thm:cmpl-extension it has a uniformly continuous extension $\tilde X$ to $T$. Outside of this event put $\tilde X = 0$.

Let $t \in T$ and $s_k \in D$ with $s_k \to t$. Then $X_{s_k} \to \tilde X_t$ almost surely, and $X_{s_k} \to X_t$ in probability. So $\tilde X_t = X_t$ almost surely, and $\tilde X$ is a version. Because its paths are continuous, the supremum in @eq:chn-modulus is $\omega(\delta)$ almost surely.
:::

## Brownian motion

::: corollary cor:chn-brownian (The modulus of Brownian motion) {lean="none: it rests on thm:chn-continuity"}
Let $(B_t)$ be a Brownian motion. There are universal constants $c, C > 0$ such that for $0 < \delta \le 1$
$$ c \, \sqrt{\delta \log(e/\delta)} \le \mathbb{E} \max_{s, t \in [0, 1], \; \lvert s - t \rvert \le \delta} \lvert B_s - B_t \rvert \le C \sqrt{\delta \log(e/\delta)} , $$ {#eq:chn-brownian-modulus}
and $C = 37$ is large enough.
:::

::: proof
*Upper bound.* Let $d(s, t) = \sqrt{\lvert s - t \rvert}$. By @eq:chn-line-cover $N([0, 1], d, \varepsilon) \le \varepsilon^{-2}$ for $\varepsilon \le 1$: for $\varepsilon^2 > \frac12$ the left side is $1$, and for $\varepsilon^2 \le \frac12$ it is at most $\frac{1}{2\varepsilon^2} + 1 \le \varepsilon^{-2}$. Put $\varepsilon = \sqrt\delta \, v$. The root is concave and $\int_0^1 \log(1/v) \, dv = 1$, so
$$ \int_0^{\sqrt\delta} \sqrt{\log N} \, d\varepsilon \le \sqrt\delta \int_0^1 \sqrt{\log(1/\delta) + 2 \log(1/v)} \, dv \le \sqrt{\delta \, ( \log(1/\delta) + 2 )} \le \sqrt{2 \delta \log(e/\delta)} . $$
By @eq:chn-modulus with the factor $26$ the mean of the supremum over $\lvert s - t \rvert < \delta$ is at most $26 \sqrt2 \sqrt{\delta \log(e/\delta)}$. The paths are continuous, so pairs with $\lvert s - t \rvert = \delta$ change nothing.

*Lower bound.* Let $m = \lfloor 1/\delta \rfloor \ge 1$. The increments over the intervals $[(i-1)\delta, i \delta]$, $i \le m$, are $\sqrt\delta \, g_i$ with independent standard Gaussian variables $g_i$. By @prop:sgv-gaussian-maximum there is a constant $c_1 > 0$ with $\mathbb{E} \max_{i \le m} \lvert g_i \rvert \ge c_1 \sqrt{\log(em)}$ for all $m \ge 1$. Since $m \ge 1/(2\delta)$ and $\log(e/\delta) \ge 1$, we have $\log(em) \ge \log(e/\delta) - \log 2 \ge (1 - \log 2) \log(e/\delta)$.
:::

For small $\delta$ the number $\log(e/\delta)$ is nearly $\log(1/\delta)$. @fig:chn-modulus shows the order for one path.

::: figure fig:chn-modulus {fig=p8-chn-modulus width=0.95 panels=2}
(a) A path of Brownian motion on $[0, 1]$. (b) The largest $\lvert B_s - B_t \rvert$ with $\lvert s - t \rvert \le \delta$ for this path (dots), against $\delta$. The solid curve is $\sqrt{2 \delta \log(1/\delta)}$ and the dashed curve is $\sqrt\delta$. Both axes are logarithmic.
:::

## A random sum of cosines

::: example ex:chn-cosines (Coefficients $1/k$)
Let $g_1, g_2, \ldots$ be independent standard Gaussian variables, and for $t \in [0, 2\pi]$ let
$$ X_t = \sum_{k=1}^\infty \frac{g_k}{k} \cos kt . $$
For each $t$ the series converges in $L^2$, and $(X_t)$ is a centred Gaussian process. But $\sum \frac1k \lvert g_k \rvert = \infty$ almost surely, so it is not evident that the paths are continuous. For $h = \lvert s - t \rvert$ we have $\lvert \cos ks - \cos kt \rvert \le 2 \lvert \sin(kh/2) \rvert$, and therefore
$$ d(s, t)^2 \le \sum_{k=1}^\infty \frac{4 \sin^2(kh/2)}{k^2} = \sum_{k=1}^\infty \frac{2 (1 - \cos kh)}{k^2} = \pi h - \frac{h^2}{2} \le \pi h . $$
The last sum is the Fourier series of a parabola. So $N([0, 2\pi], d, \varepsilon) \le \pi^2/\varepsilon^2 + 1$, the entropy integral is finite, and the process has a version with continuous paths. By @eq:chn-modulus its increments over a distance $h$ are at most of the order $\sqrt{h \log(1/h)}$, as for Brownian motion. @exr:chn-cosines treats other coefficients.
:::

## Moments in place of tails {#sec:chn-p4-link link=P4}

P4 proves continuity from moments: if $\mathbb{E} \lvert X_s - X_t \rvert^p \le C \lvert s - t \rvert^{1+b}$ with $b > 0$, then there is a continuous version (@thm:bmc-kolmogorov-chentsov, with $\alpha = p$ and $\beta = b$). For $1 + b \le p$ this is also chaining on $[0, 1]$. Put $d(s, t) = \lvert s - t \rvert^{(1+b)/p}$. The maximum of $M$ variables with $p$-th moments of at most $r^p$ has a mean of at most $M^{1/p} r$. So $\sqrt{\log N}$ is replaced by $N^{1/p}$. The covering numbers have the order $\varepsilon^{-p/(1+b)}$, and the integral of $\varepsilon^{-1/(1+b)}$ over $(0, 1)$ is finite because $b > 0$. @exr:chn-moments has the details.

For Brownian motion the moments give Hölder orders below $\frac12$, and the sub-Gaussian tails give the order $\sqrt{\delta \log(1/\delta)}$. P4 also has the exact constant: by @thm:bpth-levy-modulus the ratio of the modulus and $\sqrt{2\delta \log(1/\delta)}$ tends to $1$ almost surely.

::: check chk:chn-continuity
1. The process $(Y_t)$ of @ex:chn-bad-version has the constant $K$ as small as we like. Which version does @thm:chn-continuity give?
2. A centred process on $[0, 1]$ satisfies @eq:chn-exponential with $d(s, t) = \lvert s - t \rvert^{1/10}$. Does it have a continuous version?
3. Why is the limit of $\omega(\delta)$ almost surely $0$, if we know only that its mean tends to $0$?
:::
