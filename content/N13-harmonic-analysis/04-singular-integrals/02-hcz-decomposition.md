---
title: Cutting a function
---

In Chapter 2 we cut $f$ at a height $\alpha$: one part was $f$ where $|f| \le \alpha$, and the other was the rest. For an operator with cancellation this is not enough, because the large part has no cancellation of its own. We want to replace it by a function with integral $0$ on each piece of its support. The pieces should be cubes, and they must not depend on each other. The stopping cubes of @sec:hmx-dyadic have these properties.

::: theorem thm:hcz-decomposition (Calderón-Zygmund decomposition) {lean="none: new; Mathlib has no dyadic cubes and no decomposition of this kind"}
Let $f \in L^1(\mathbb{R}^n)$ and $\alpha > 0$. Let $Q_1, Q_2, \dots$ be the largest dyadic cubes on which the mean of $|f|$ is above $\alpha$. They are disjoint, and their number can be finite or $0$. Then
$$ f = g + b , \qquad b = \sum_k b_k , $$ {#eq:hcz-decomposition}
where $g$ and the $b_k$ have these properties.

1. $|g| \le 2^n \alpha$ almost everywhere, $\lVert g \rVert_1 \le \lVert f \rVert_1$ and $\lVert g \rVert_2^2 \le 2^n \alpha \, \lVert f \rVert_1$.
2. $b_k = 0$ outside $Q_k$, $\int b_k \, dx = 0$, and $\lVert b_k \rVert_1 \le 2 \int_{Q_k} |f| \, dx \le 2^{n+1} \alpha \, |Q_k|$.
3. $\sum_k |Q_k| \le \frac1\alpha \lVert f \rVert_1$.
4. If $f \in L^p(\mathbb{R}^n)$ too, with $1 \le p < \infty$, then $\lVert g \rVert_p \le \lVert f \rVert_p$, $\lVert b_k \rVert_p \le 2 \lVert f 1_{Q_k} \rVert_p$, and $\sum_k b_k$ converges in $L^p$.
:::

::: proof
The mean of $|f|$ over a cube $Q$ is at most $\lVert f \rVert_1 / |Q|$. So the dyadic cubes with a mean above $\alpha$ have bounded sides, and by @prop:hmx-dyadic-cubes each lies in a largest one, and the largest ones are disjoint. By @eq:hmx-stopping and @eq:hmx-stopping-outside,
$$ \alpha < \frac{1}{|Q_k|} \int_{Q_k} |f| \, dx \le 2^n \alpha , \qquad |f| \le \alpha \ \text{ almost everywhere outside } \bigcup_k Q_k . $$ {#eq:hcz-stopping}
The left inequality says $|Q_k| < \frac1\alpha \int_{Q_k} |f| \, dx$. The sum over $k$ gives part 3.

Let $m_k$ be the mean of $f$ over $Q_k$. Put $g = m_k$ on $Q_k$ for each $k$ and $g = f$ outside the cubes, and let $b_k = (f - m_k) 1_{Q_k}$. Then $f = g + \sum_k b_k$ at each point, since at most one term of the sum is not $0$, and $\int b_k \, dx = 0$. On $Q_k$ we have $|g| = |m_k| \le 2^n \alpha$ by @eq:hcz-stopping.

For $1 \le p < \infty$ Hölder's inequality gives $|m_k|^p |Q_k| \le \int_{Q_k} |f|^p \, dx$. Outside the cubes $g = f$, so $\lVert g \rVert_p \le \lVert f \rVert_p$. Also $\lVert b_k \rVert_p \le \lVert f 1_{Q_k} \rVert_p + |m_k| |Q_k|^{1/p} \le 2 \lVert f 1_{Q_k} \rVert_p$. For $p = 1$ these are the remaining claims of parts 1 and 2, with $\int |g|^2 \, dx \le 2^n \alpha \int |g| \, dx$. The $b_k$ live on disjoint sets, so
$$ \Big\lVert \sum_{k > N} b_k \Big\rVert_p^p = \sum_{k > N} \lVert b_k \rVert_p^p \le 2^p \sum_{k > N} \int_{Q_k} |f|^p \, dx . $$
This tends to $0$ for $N \to \infty$ if $f \in L^p$. So the series converges in $L^p$.
:::

This is the **Calderón-Zygmund decomposition** of $f$ at the height $\alpha$. We call $g$ the good part and the $b_k$ the bad parts. The good part is bounded, so it is in $L^2$. The bad parts can be unbounded, but they live on a set of measure at most $\frac1\alpha \lVert f \rVert_1$, and each has integral $0$. The union of the cubes is the set $\{M_d f > \alpha\}$ of @thm:hmx-dyadic.

::: example ex:hcz-one-cube (One cube)
On the line let $f = 8 \cdot 1_{[0, 1/8)}$, so $\lVert f \rVert_1 = 1$, and let $\alpha = 1$. The means over $[0, \frac18)$, $[0, \frac14)$, $[0, \frac12)$ and $[0, 1)$ are $8$, $4$, $2$ and $1$. The last one is not above $\alpha$, so the only stopping cube is $Q_1 = [0, \frac12)$. The good part is $g = 2 \cdot 1_{[0, 1/2)}$, and it has the largest value $2^n \alpha = 2$ that is allowed. The bad part $b_1$ is $6$ on $[0, \frac18)$ and $-2$ on $[\frac18, \frac12)$, with integral $\frac68 - \frac68 = 0$. In part 3 the two sides are $\frac12$ and $1$.
:::

@fig:hcz-good-bad shows the three functions for another $f$, with two cubes of different size. The cubes in the plane in @fig:hcz-cubes are small where $f$ has a sharp top, and large where $f$ is only a little above the height.

::: figure fig:hcz-good-bad {fig=n13-hcz-good-bad width=0.95}
A step function $f$ on $[0, 8)$, its good part $g$ and its bad part $b$, for the height $\alpha = 1$ (dashed). The two stopping intervals $[0, 2)$ and $[4, 8)$ are shaded. On each of them $g$ is the mean of $f$, which is $\frac32$ and $\frac98$, and the integral of $b$ is $0$. Outside them $g = f$ and $b = 0$.
:::

::: figure fig:hcz-cubes {fig=n13-hcz-cubes width=0.95}
Left: a function $f$ on the unit square, constant on $4096$ small squares and darker where it is larger, with its $19$ stopping squares at the height $\alpha = 1$. The mean of $f$ over each of them is above $1$ and at most $4$. Right: the good part $g$ with the same gray scale. It has the constant mean value on each stopping square, and it is $f$ outside.
:::

The bound $|g| \le 2^n \alpha$ uses that we stop at the largest cube. The parent of $Q_k$ has a mean of at most $\alpha$, so the mean over $Q_k$ cannot be much larger. If we took small cubes, for example all cubes of one small size on which the mean is high, the mean could be as large as we like.

::: check chk:hcz-decomposition
1. Find the decomposition of $f = 8 \cdot 1_{[0, 1/8)}$ at the heights $\alpha = 3$ and $\alpha = 9$.
2. What is the decomposition if $|f| \le \alpha$ almost everywhere?
3. Let $f \ge 0$. Is $g \ge 0$? Is $|b| \le f$?
:::
