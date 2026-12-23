---
title: Where the integral is too large
---

Is the entropy integral also a lower bound for a Gaussian process? @thm:gcp-sudakov bounds the supremum from below by one scale, and the integral adds all scales. For the next set the difference is infinite.

::: proposition prop:chn-gap (A bounded process with an infinite integral) {lean="none: not in Mathlib"}
Let $g_1, g_2, \ldots$ be independent standard Gaussian variables, and put
$$ X_k = \frac{g_k}{\sqrt{1 + \log k}} \qquad (k = 1, 2, 3, \ldots) . $$
Then $\mathbb{E} \sup_k \lvert X_k \rvert \le 2.1$, but $\int_0^\infty \sqrt{\log N(\mathbb{N}, d, \varepsilon)} \, d\varepsilon = \infty$ for the canonical metric $d$.
:::

Here $X_k = \langle g, t_k \rangle$ with the points $t_k = e_k/\sqrt{1 + \log k}$ of a Hilbert space (@fig:chn-gap).

::: proof
*The supremum.* A standard Gaussian variable has $\mathbb{P}(\lvert g_1 \rvert \ge x) \le e^{-x^2/2}$. For $u \ge 2$ the union bound gives
$$ \mathbb{P}\big( \sup_k \lvert X_k \rvert \ge u \big) \le \sum_{k=1}^\infty e^{-u^2(1 + \log k)/2} = e^{-u^2/2} \sum_{k=1}^\infty k^{-u^2/2} \le \frac{\pi^2}{6} e^{-u^2/2} . $$
The integral of this probability over $u > 0$ is at most $2 + \frac{\pi^2}{6} \int_2^\infty e^{-u^2/2} \, du < 2.1$.

*The integral.* Put $a_k = 1/\sqrt{1 + \log k}$. For $j \ne k$ we have $d(j, k) = \sqrt{a_j^2 + a_k^2} > a_k$. So for $\varepsilon \le a_k$ the point $k$ is in no ball of radius $\varepsilon$ around another point, and it must be a centre itself. Hence $N(\mathbb{N}, d, \varepsilon)$ is at least the number of $k$ with $a_k \ge \varepsilon$, that is, with $k \le e^{\varepsilon^{-2} - 1}$. For $\varepsilon \le \frac12$ this gives $\log N(\mathbb{N}, d, \varepsilon) \ge \varepsilon^{-2} - 1 - \log 2 \ge \frac12 \varepsilon^{-2}$, and the integral of $\frac{1}{\sqrt 2 \, \varepsilon}$ over $(0, \frac12)$ is infinite.
:::

The union bound for all points at once is good here, because it can give a small variance a large deviation. A chain cannot do this. At the scale $\varepsilon$ it treats all points with $a_k \approx \varepsilon$ in the same way, and it pays for each scale again.

::: figure fig:chn-gap {fig=p8-chn-gap width=1.0 panels=2}
(a) The points $t_1$, $t_2$ and $t_3$ on the axes of $\mathbb{R}^3$. (b) For the first $n$ points: the entropy integral (upper dots) and the mean of the supremum (lower dots). The axis of $n$ is logarithmic.
:::

::: example ex:chn-gap-numbers (Finitely many points)
For the first $n$ points both numbers are finite, and they can be computed (@exr:chn-compute).

| $n$ | $\mathbb{E} \max_{k \le n} X_k$ | Entropy integral |
|---|---|---|
| $10$ | $1.043$ | $1.547$ |
| $10^3$ | $1.376$ | $2.037$ |
| $10^6$ | $1.460$ | $2.360$ |

The means stay bounded, and the integral grows without end, but only like $\log \log n$: the bound $\frac{1}{\sqrt2 \, \varepsilon}$ holds for $\varepsilon \ge a_n$. At $n = 10^6$ the integral is still less than twice the mean, so a table cannot show that it has no limit.
:::

## Sets in $\mathbb{R}^n$

For an ellipsoid the gap is a power of the logarithm. Let $\mathcal{E} = \{ x \in \mathbb{R}^n : \sum_k k \, x_k^2 \le 1 \}$, with the half-axes $1/\sqrt k$. By the inequality of Cauchy and Schwarz $\sup_{x \in \mathcal{E}} \langle g, x \rangle = \big( \sum_k g_k^2/k \big)^{1/2}$, so
$$ w(\mathcal{E}) \le \Big( \sum_{k=1}^n \frac1k \Big)^{1/2} \le \sqrt{1 + \log n} . $$ {#eq:chn-ellipsoid}
But the entropy integral of $\mathcal{E}$ is at least $c \log n$ (@exr:chn-ellipsoid). It is too large by a factor of the order $\sqrt{\log n}$. In the direction of a short axis the ellipsoid is thin, and a net with one radius for all parts does not use this (@fig:chn-ellipsoid).

::: figure fig:chn-ellipsoid {fig=p8-chn-ellipsoid width=1.0 panels=2}
The ellipse with the half-axes $1$ and $1/\sqrt2$, with nets for the radii $\frac12$ (a) and $\frac14$ (b). The circles have the radius of the net.
:::

The loss is never much larger. All scales together cost at most a factor $\log n$ more than the best scale.

::: proposition prop:chn-two-sided (Dudley and Sudakov together) {lean="none: it rests on thm:chn-dudley and thm:gcp-sudakov"}
Let $n \ge 2$, let $T \subset \mathbb{R}^n$ be nonempty and bounded, and put $S = \sup_{\varepsilon > 0} \varepsilon \sqrt{\log N(T, \varepsilon)}$. There are universal constants $c, C > 0$ with
$$ c \, S \le w(T) \le C \, S \log n . $$ {#eq:chn-two-sided}
:::

The left inequality is @thm:gcp-sudakov. For the right one, the scales between $\Delta(T)/n$ and $\Delta(T)$ give $S \int d\varepsilon/\varepsilon = S \log n$. Below $\Delta(T)/n$ the volume bound of @prop:rmn-volume is enough. The proof is @exr:chn-two-sided.

To close the gap, the nets must be finer where the set is large and coarser where it is thin. Chapter 12 does this with sequences of partitions, and it finds a number that is equal to $w(T)$ up to a constant.

::: check chk:chn-gap
1. Find the entropy integral for the set of the two points $t_1$ and $t_2$.
2. Is $X_k \to 0$ almost surely in @prop:chn-gap?
3. For which sets of @prop:gcp-width-table do you expect that $S$ and $w(T)$ have the same order?
:::
