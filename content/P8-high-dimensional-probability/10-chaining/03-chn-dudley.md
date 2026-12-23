---
title: Dudley's inequality
---

Now nets take the place of the dyadic points. The method is called **chaining**: a point is reached from a fixed point by a chain of links through finer and finer nets, and the union bound is used once for each scale. @fig:chn-chain shows a chain.

::: figure fig:chn-chain {fig=p8-chn-chain width=1.0 panels=4}
A point $t$ (cross) of a set in the plane, and four nets of the set with radii that are halved from left to right. The large dot is the point of the net that is nearest to $t$, and the circle has the radius of the net. The polygon joins these points for all nets up to this one.
:::

::: theorem thm:chn-dudley (Dudley's inequality) {lean="none: Mathlib has no entropy bound for a process; the tie is planned"}
Let $(X_t)_{t \in T}$ be a centred process with sub-Gaussian increments for $d$ with the constant $K$. Then
$$ \mathbb{E} \sup_{t \in T} X_t \le 8 K \int_0^{\Delta(T)/2} \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon \le 8 K \int_0^\infty \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon . $$ {#eq:chn-dudley}
If @eq:chn-exponential holds, then $8K$ can be replaced by $4 \sqrt2$.
:::

The inequality is called **Dudley's inequality**, and the integral over $(0, \infty)$ is the **entropy integral**, because $\log N(T, d, \varepsilon)$ is called the metric entropy of $T$. For $\varepsilon > \Delta(T)$ one point is a net, so the integrand is $0$. Only small $\varepsilon$ can make the integral infinite. @fig:chn-integral shows it for Brownian motion.

::: figure fig:chn-integral {fig=p8-chn-integral width=1.0 panels=2}
The function $\sqrt{\log N(\varepsilon)}$ for $[0, 1]$ with the distance $\sqrt{\lvert s - t \rvert}$. (a) The entropy integral is the area below the steps. (b) The sum $\sum_{k \ge 1} 2^{-k} \sqrt{\log N(2^{-k})}$ is twice the area of the grey rectangles, which lie below the steps.
:::

The idea of the proof is a count. A link from the net $k$ to the net $k - 1$ has a length of about $2^{-k} \Delta(T)$. Each point of the net $k$ gets one fixed parent. So there are only as many links as points in the net $k$, and not as many as pairs of points.

::: proof
Let $\Delta = \Delta(T)$. If $\Delta = 0$, then all $X_t$ are equal almost surely and both sides are $0$. If the first integral is infinite, nothing is to be shown. So let $0 < \Delta < \infty$, or $\Delta = \infty$ with a finite integral. The second case is impossible: a finite integral gives a finite $N(T, d, \varepsilon)$ for some $\varepsilon > 0$, and then $T$ is bounded.

*The nets.* Put $\varepsilon_k = 2^{-k} \Delta$ and $N_k = N(T, d, \varepsilon_k)$ for $k \ge 1$. These numbers are finite, since the integral is. Let $T_k \subseteq T$ be a net with $N_k$ points: each $t \in T$ has a distance less than $\varepsilon_k$ from a point of $T_k$. Let $T_0 = \{t_0\}$ with any $t_0 \in T$. Each $t \in T$ has a distance of at most $\varepsilon_0 = \Delta$ from $t_0$. For $k \ge 1$ choose for each $s \in T_k$ one parent $\pi_k(s) \in T_{k-1}$ with $d(s, \pi_k(s)) \le \varepsilon_{k-1}$.

*The chain.* Let $F \subseteq T$ be finite and $m \ge 1$. For $t \in F$ choose $t_m \in T_m$ with $d(t, t_m) < \varepsilon_m$, and put $t_{k-1} = \pi_k(t_k)$ for $k = m, \ldots, 1$. The chain ends in $t_0$, and
$$ X_t - X_{t_0} = ( X_t - X_{t_m} ) + \sum_{k=1}^m ( X_{t_k} - X_{t_{k-1}} ) \le \max_{s \in F} ( X_s - X_{s_m} ) + \sum_{k=1}^m \max_{s \in T_k} ( X_s - X_{\pi_k(s)} ) . $$
The right side does not depend on $t$. Take the maximum over $t \in F$ and then the mean. Since $\mathbb{E} X_{t_0} = 0$, @eq:chn-links gives
$$ \mathbb{E} \max_{t \in F} X_t \le 2 K \varepsilon_m \sqrt{\log \lvert F \rvert} + \sum_{k=1}^m 2 K \varepsilon_{k-1} \sqrt{\log N_k} . $$ {#eq:chn-chain-sum}
Let $m \to \infty$ with $F$ fixed. The first term tends to $0$. As $\varepsilon_{k-1} = 2 \varepsilon_k$, the supremum over $F$ gives
$$ \mathbb{E} \sup_{t \in T} X_t \le 4 K \sum_{k=1}^\infty 2^{-k} \Delta \sqrt{\log N(T, d, 2^{-k} \Delta)} . $$ {#eq:chn-dudley-sum}

*From the sum to the integral.* We have $\varepsilon_k = 2 (\varepsilon_k - \varepsilon_{k+1})$, and $N(T, d, \varepsilon) \ge N_k$ for $\varepsilon \le \varepsilon_k$. So
$$ \varepsilon_k \sqrt{\log N_k} \le 2 \int_{\varepsilon_{k+1}}^{\varepsilon_k} \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon . $$
The intervals for $k \ge 1$ fill $(0, \Delta/2]$, and the sum over $k$ gives @eq:chn-dudley. Under @eq:chn-exponential the factor $2K$ in @eq:chn-chain-sum is $\sqrt2$, and the final factor is $4 \sqrt 2$.
:::

The sum @eq:chn-dudley-sum is a version of the theorem without an integral. For a finite set it has only finitely many terms if we stop when $\varepsilon_m$ is below the least positive distance: then $d(s, s_m) = 0$, and the first term of @eq:chn-chain-sum is $0$. @fig:chn-levels shows all links for a finite set. @exr:chn-sum-integral shows that the sum and the integral have the same order.

::: figure fig:chn-levels {fig=p8-chn-levels width=1.0 panels=3}
All links for $200$ points in the plane. Each point of the net $k$ (dots) is joined to its parent in the net $k - 1$, for $k = 1, 2, 3$. The number of links grows and their lengths fall.
:::

::: example ex:chn-brownian (Brownian motion on $[0, 1]$)
For $d(s, t) = \sqrt{\lvert s - t \rvert}$ an open ball of radius $\varepsilon$ is an interval of length $2 \varepsilon^2$ around its centre, without the end points. So $N$ balls cover $[0, 1]$ if and only if $2 N \varepsilon^2 > 1$, and
$$ N([0, 1], d, \varepsilon) = \Big\lfloor \frac{1}{2 \varepsilon^2} \Big\rfloor + 1 . $$ {#eq:chn-line-cover}
For $\varepsilon \to 0$ this has the order $\varepsilon^{-2}$, and its logarithm grows so slowly that the integral is finite: $\int_0^{1/2} \sqrt{\log N} \, d\varepsilon = 0.794$ and $\int_0^\infty \sqrt{\log N} \, d\varepsilon = 0.966$. With the factor $4\sqrt2$ we get $\mathbb{E} \max_{t \le 1} B_t \le 4.49$. This is a bit better than @eq:chn-dyadic-bound, and the true value is $0.798$.
:::

::: example ex:chn-sphere (The sphere)
The unit sphere of $\mathbb{R}^n$ has the diameter $2$, and $N(S^{n-1}, \varepsilon) \le (1 + 2/\varepsilon)^n$ by @prop:rmn-volume. For $X_t = \langle g, t \rangle$ or $X_t = \sum_i \varepsilon_i t_i$ the theorem gives
$$ \mathbb{E} \sup_{t \in S^{n-1}} X_t \le 4 \sqrt2 \, \sqrt n \int_0^1 \sqrt{\log(1 + 2/\varepsilon)} \, d\varepsilon = 7.65 \sqrt n . $$
For the signs the supremum is $\lvert (\varepsilon_1, \ldots, \varepsilon_n) \rvert = \sqrt n$ exactly, and for the Gaussian vector its mean is between $\sqrt{n - 1}$ and $\sqrt n$. So the order is right in every dimension.

The set $S^{n-1} \times S^{m-1}$ of the fourth process in @ex:chn-processes has the diameter $4$ and at most $(1 + 4/\varepsilon)^{m + n}$ balls of radius $\varepsilon$ in a cover. So $\mathbb{E} \lVert A \rVert \le C K \sqrt{m + n}$, which is the order of @thm:rmn-upper.
:::

The proof can lose in two places. It adds the largest links of all scales, although no chain needs to contain all of them. And it uses the same radius $\varepsilon_k$ in all parts of the set. @prop:chn-gap shows that the loss can be more than a constant factor.

::: check chk:chn-dudley
1. Let $T$ be a finite set with $M \ge 2$ points and all distances equal to $1$. Compute the entropy integral.
2. Which step of the proof uses that $\mathbb{E} X_t = 0$?
3. Let $X_t = g_t/\sqrt2$ for $t \in \mathbb{N}$, with independent standard Gaussian variables $g_t$. Find the canonical metric, the entropy integral and $\mathbb{E} \sup_t X_t$.
:::
