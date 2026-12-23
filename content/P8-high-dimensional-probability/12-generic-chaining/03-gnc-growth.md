---
title: How the supremum grows
---

From here on $(X_t)_{t \in T}$ is a centred Gaussian process, and $d$ is its canonical metric (@def:gcp-canonical-metric). For a nonempty set $H \subseteq T$ we write
$$ F(H) = \mathbb{E} \sup_{t \in H} X_t , $$ {#eq:gnc-functional}
with the rule @eq:gcp-sup-finite for infinite sets. Then $F(\{t\}) = 0$, and $F(H) \le F(H')$ for $H \subseteq H'$. Sudakov's inequality bounds $F(T)$ from below with one distance. We need a form that also sees what happens near each point.

::: example ex:gnc-clusters (One hundred clusters)
Let $g_l$ and $g_{l,j}$ be independent standard Gaussian variables for $l, j \le 100$. The variables $X_{l,j} = g_l + 0.1 \, g_{l,j}$ form $100$ clusters. For one cluster $\mathbb{E} \max_j X_{l,j} = 0.1 \cdot 2.51 = 0.25$, and for the centres $\mathbb{E} \max_l g_l = 2.51$. A sample gives $\mathbb{E} \max_{l,j} X_{l,j} \approx 2.76$. The two numbers add up. The reason: the maximum of a cluster differs from its mean only by about $0.04$, so the cluster with the largest $g_l$ also has nearly its full share of $0.25$.
:::

@fig:gnc-growth shows the points and the balls of the next statement. As in Chapter 6, $B(t, \rho)$ is the open ball in $T$.

::: figure fig:gnc-growth {fig=p8-gnc-growth width=0.62}
A set $T$ (light) with separated points $t_1, \ldots, t_6$. The large dashed circles have the radius $a/2$. They do not meet, so the distances of the points are at least $a$. The small discs have the radius $a/r$, and $H_l$ is any nonempty part of the disc around $t_l$. Here $r = 6$.
:::

::: proposition prop:gnc-growth (Growth of the supremum) {lean="none: it rests on thm:gcp-sudakov, which has no tie"}
There are universal constants $c > 0$ and $r \ge 2$ with the following property. Let $N \ge 2$ and $a > 0$, let $t_1, \ldots, t_N \in T$ satisfy $d(t_l, t_m) \ge a$ for $l \ne m$, and let $H_l \subseteq B(t_l, a/r)$ be nonempty sets. Then
$$ F\Big( \bigcup_{l \le N} H_l \Big) \ge c \, a \sqrt{\log N} + \min_{l \le N} F(H_l) . $$ {#eq:gnc-growth}
:::

::: proof
By @eq:gcp-separated and the lines after it there is a universal constant $c_2 > 0$ with $\mathbb{E} \max_{l \le N} X_{t_l} \ge c_2 a \sqrt{\log N}$. Here $c_2 \le 1$, because $\mathbb{E} \max_{l \le N} g_l \le \sqrt{2 \log N}$. We show @eq:gnc-growth with $r = 2\pi/c_2$ and $c = c_2/2$.

*Finite sets.* Let all $H_l$ be finite, and let $Y_l = \max_{s \in H_l} (X_s - X_{t_l})$. Then $\mathbb{E} Y_l = F(H_l)$. For $s \in H_l$ we have $X_s = X_{t_l} + (X_s - X_{t_l})$, so
$$ \max_{l} \max_{s \in H_l} X_s = \max_l (X_{t_l} + Y_l) \ge \max_l X_{t_l} + \min_l \mathbb{E} Y_l - \max_l \lvert Y_l - \mathbb{E} Y_l \rvert . $$ {#eq:gnc-growth-split}
The variables $X_s - X_{t_l}$, $s \in H_l$, are linear functions of one standard Gaussian vector, and their standard deviations are less than $a/r$. So $Y_l$ is a Lipschitz function of this vector with the constant $a/r$. By @eq:cms-gauss-mgf, applied to $Y_l$ and to $-Y_l$,
$\mathbb{E} e^{\lambda (Y_l - \mathbb{E} Y_l)} \le e^{\sigma^2 \lambda^2 / 2}$ for all $\lambda \in \mathbb{R}$, with $\sigma = \frac{\pi a}{2r}$. @prop:sgv-maximum for the $2N$ variables $\pm(Y_l - \mathbb{E} Y_l)$ gives
$$ \mathbb{E} \max_l \lvert Y_l - \mathbb{E} Y_l \rvert \le \sigma \sqrt{2 \log(2N)} \le 2 \sigma \sqrt{\log N} = \frac{\pi a}{r} \sqrt{\log N} , $$
because $2N \le N^2$. Take the mean of @eq:gnc-growth-split:
$$ F\Big( \bigcup_l H_l \Big) \ge \Big( c_2 - \frac{\pi}{r} \Big) a \sqrt{\log N} + \min_l F(H_l) = \frac{c_2}{2} \, a \sqrt{\log N} + \min_l F(H_l) . $$

*General sets.* Let $M < \min_l F(H_l)$. Each $H_l$ has a finite subset $H_l'$ with $F(H_l') > M$. The finite case and the monotonicity of $F$ give $F(\bigcup_l H_l) \ge c a \sqrt{\log N} + M$. Now let $M$ increase to $\min_l F(H_l)$.
:::

The clusters need not be independent, because concentration makes all their maxima nearly constant at the same time. Numerically $\mathbb{E} \max_{l \le N} g_l / \sqrt{\log N}$ is least for $N = 2$, and this gives $c_2 = 0.479$ and $r \approx 13$.

Section 12.4 uses only @eq:gnc-growth and not the Gaussian law, so we give the property a name. With $N = 2^{2^n}$ the root is $\sqrt{\log N} = \sqrt{\log 2} \cdot 2^{n/2}$.

::: definition def:gnc-growth (Growth condition) {lean="none: a condition for this text, not in Mathlib"}
Let $T$ be a set with a distance $d$, and let $F$ map the nonempty subsets of $T$ to $[0, \infty]$ with $F(H) \le F(H')$ for $H \subseteq H'$. The functional $F$ satisfies the **growth condition** with the constants $c_0 > 0$ and $r \ge 2$ if for all $n \ge 0$, $a > 0$ and $N = 2^{2^n}$ the following holds. If $t_1, \ldots, t_N \in T$ have $d(t_l, t_m) \ge a$ for $l \ne m$ and if the sets $H_l \subseteq B(t_l, a/r)$ are nonempty, then
$$ F\Big( \bigcup_{l \le N} H_l \Big) \ge c_0 \, a \, 2^{n/2} + \min_{l \le N} F(H_l) . $$ {#eq:gnc-growth-condition}
:::

By @prop:gnc-growth the functional @eq:gnc-functional satisfies the growth condition with $c_0 = c \sqrt{\log 2}$ and a universal $r$.

::: check chk:gnc-growth
1. Take $H_l = \{t_l\}$ in @prop:gnc-growth. Which theorem of Chapter 8 appears?
2. Let $r$ be so small that one set $H$ lies in all balls $B(t_l, a/r)$, and take $H_l = H$ for all $l$. Why is @eq:gnc-growth false?
:::
