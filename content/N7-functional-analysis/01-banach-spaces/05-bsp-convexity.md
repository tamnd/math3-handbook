---
title: The shape of the unit ball
---

Take $x = (1, 0)$ and $y = (0, 1)$ in the plane. With the norm $\lVert \cdot \rVert_1$ both are unit vectors, and so is their midpoint $m = (\frac12, \frac12)$. With the norm $\lVert \cdot \rVert_2$ the midpoint has the norm $\frac12 \sqrt2 \approx 0.707$, well inside the ball. @fig:bsp-convexity shows the two cases. A flat piece of the unit sphere lets a midpoint stay on the sphere, and this section shows that it also spoils nearest points.

::: figure fig:bsp-convexity {fig=n7-bsp-convexity width=0.7}
The unit spheres of $\lVert \cdot \rVert_1$ and $\lVert \cdot \rVert_2$ in the plane, with $x = (1, 0)$, $y = (0, 1)$ and their midpoint $m = \frac12 (x + y)$. In $\ell^1$ the segment from $x$ to $y$ lies on the sphere. In $\ell^2$ the midpoint lies inside the ball.
:::

::: definition def:bsp-uniformly-convex (Strictly and uniformly convex spaces)
Let $X$ be a normed space.

1. $X$ is a **strictly convex space** if $\lVert x \rVert = \lVert y \rVert = 1$ and $x \ne y$ give $\lVert \frac12 (x + y) \rVert < 1$.
2. $X$ is **uniformly convex** if for each $\varepsilon \in (0, 2]$ there is a $\delta > 0$ such that $\lVert x \rVert \le 1$, $\lVert y \rVert \le 1$ and $\lVert x - y \rVert \ge \varepsilon$ give $\lVert \frac12 (x + y) \rVert \le 1 - \delta$.
:::

::: lean def:bsp-uniformly-convex
:::

A uniformly convex space is strictly convex: for unit vectors $x \ne y$, take $\varepsilon = \lVert x - y \rVert$.

::: proposition prop:bsp-not-strictly-convex (Flat unit spheres)
The spaces $\ell^1$, $\ell^\infty$, $c_0$, $C[0, 1]$ and $L^1[0, 1]$ are not strictly convex.
:::

::: proof
In each space we give unit vectors $x \ne y$ with $\lVert \frac12 (x + y) \rVert = 1$. In $\ell^1$, take $e_1$ and $e_2$. In $\ell^\infty$ and $c_0$, take $e_1 + e_2$ and $e_1 - e_2$, with the midpoint $e_1$. In $C[0, 1]$, take the constant $1$ and the function $t \mapsto t$, with the midpoint $t \mapsto \frac12 (1 + t)$, whose largest value is $1$ at $t = 1$. In $L^1[0, 1]$, take $2 \cdot \mathbf{1}_{[0, 1/2]}$ and $2 \cdot \mathbf{1}_{[1/2, 1]}$, with the midpoint $1$.
:::

::: lean prop:bsp-not-strictly-convex
:::

::: example ex:bsp-l2-uniformly-convex (Hilbert spaces)
The norm of $L^2(\mu)$ satisfies the parallelogram law $\lVert x + y \rVert^2 + \lVert x - y \rVert^2 = 2 \lVert x \rVert^2 + 2 \lVert y \rVert^2$. For $\lVert x \rVert, \lVert y \rVert \le 1$ and $\lVert x - y \rVert \ge \varepsilon$ it gives
$$ \Big\lVert \frac{x + y}{2} \Big\rVert^2 \le 1 - \frac{\varepsilon^2}{4} , \qquad \delta = 1 - \sqrt{1 - \varepsilon^2/4} . $$
So $L^2(\mu)$, and with it $\ell^2$, is uniformly convex. The same holds in each space with an inner product (Chapter 2).
:::

## Clarkson's inequalities

For $p \ne 2$ the parallelogram law fails, but Clarkson found inequalities that play its part.

::: proposition prop:bsp-clarkson (Clarkson)
For $1 < p < \infty$ and each measure $\mu$, the space $L^p(\mu)$ is uniformly convex. In particular $\ell^p$ is uniformly convex.
:::

::: proof
Let $\lVert f \rVert_p, \lVert g \rVert_p \le 1$ and $\lVert f - g \rVert_p \ge \varepsilon$. For $p \ge 2$, part 2 of @exr:lsp-clarkson gives
$$ \Big\lVert \frac{f + g}{2} \Big\rVert_p^p + \Big\lVert \frac{f - g}{2} \Big\rVert_p^p \le \frac12 \big( \lVert f \rVert_p^p + \lVert g \rVert_p^p \big) \le 1 . $$
So $\lVert \frac12 (f + g) \rVert_p^p \le 1 - (\varepsilon/2)^p$, and $\delta = 1 - (1 - (\varepsilon/2)^p)^{1/p}$ works. For $1 < p < 2$ we state Clarkson's second inequality without proof [@clarkson1936]. With $q = p/(p - 1)$ it reads
$$ \Big\lVert \frac{f + g}{2} \Big\rVert_p^q + \Big\lVert \frac{f - g}{2} \Big\rVert_p^q \le \Big( \frac12 \lVert f \rVert_p^p + \frac12 \lVert g \rVert_p^p \Big)^{q - 1} , $$
and the same steps give $\delta = 1 - (1 - (\varepsilon/2)^q)^{1/q}$.
:::

::: lean prop:bsp-clarkson
:::

::: example ex:bsp-delta-numbers (The number $\delta$ for $\varepsilon = 1$)
Take $\varepsilon = 1$. In $L^2(\mu)$, @ex:bsp-l2-uniformly-convex gives $\delta = 1 - \sqrt3/2 \approx 0.134$. In $L^4(\mu)$ the proof above gives $\delta = 1 - (15/16)^{1/4} \approx 0.0160$, which is smaller but still positive. The unit vectors $e_1$ and $e_2$ of $\ell^4$ have $\lVert e_1 - e_2 \rVert_4 = 2^{1/4} \ge 1$ and $\lVert \frac12 (e_1 + e_2) \rVert_4 = 2^{-3/4} \approx 0.595$, far below $1 - \delta$. In $\ell^1$ no $\delta > 0$ works. The unit vectors $x = e_1$ and $y = \frac12 (e_1 + e_2)$ have $\lVert x - y \rVert_1 = 1$, and their midpoint $(\frac34, \frac14, 0, \ldots)$ has the norm $1$.
:::

## Nearest points

::: theorem thm:bsp-nearest-point (Nearest points)
Let $X$ be a uniformly convex Banach space, let $C$ be a nonempty closed convex subset, and let $x \in X$. There is exactly one $c \in C$ with $\lVert x - c \rVert = \inf_{z \in C} \lVert x - z \rVert$.
:::

::: proof
Replace $C$ by $C - x$; then $x = 0$. Let $d = \inf_{z \in C} \lVert z \rVert$. If $d = 0$, then $0$ is a limit of points of $C$, so $0 \in C$, and $0$ is the only point of norm $0$. Let $d > 0$, and take $c_n \in C$ with $\lVert c_n \rVert \to d$.

1. The sequence $(c_n)$ is a Cauchy sequence. Let $0 < \varepsilon \le 2$, and let $\delta$ belong to $\varepsilon/(d + 1)$ in @def:bsp-uniformly-convex. Take $N$ with $\lVert c_n \rVert < \min(d + 1, d/(1 - \delta))$ for $n \ge N$. Let $m, n \ge N$ and $r = \max(\lVert c_m \rVert, \lVert c_n \rVert)$. Suppose $\lVert c_m - c_n \rVert \ge \varepsilon$. Then $c_m/r$ and $c_n/r$ lie in the unit ball at distance at least $\varepsilon/r \ge \varepsilon/(d + 1)$. So $\lVert \frac12 (c_m + c_n) \rVert \le r (1 - \delta) < d$. But $\frac12 (c_m + c_n) \in C$, since $C$ is convex, and its norm is at least $d$. So $\lVert c_m - c_n \rVert < \varepsilon$.
2. $X$ is complete and $C$ is closed, so $c_n \to c \in C$, and $\lVert c \rVert = d$.
3. If $c' \in C$ also has $\lVert c' \rVert = d$ and $c' \ne c$, then strict convexity applied to $c/d$ and $c'/d$ gives $\lVert \frac12 (c + c') \rVert < d$, with $\frac12 (c + c') \in C$. This is impossible, so $c$ is unique.
:::

::: lean thm:bsp-nearest-point
:::

For a Hilbert space $X$ this is part 1 of @thm:lsp-projection. Without uniform convexity the theorem fails. In the plane with $\lVert \cdot \rVert_1$, each point $(t, t)$ with $0 \le t \le 1$ is at distance $1$ from $(1, 0)$, and so is nearest to it on the line through $(1, 1)$ (@exr:bsp-l1-nearest). In $c_0$ even the existence fails.

::: example ex:bsp-no-nearest (No nearest point in $c_0$)
In $c_0$ let $\varphi(x) = \sum_{k \ge 1} 2^{-k} x_k$ and $C = \{ x \in c_0 : \varphi(x) = 1 \}$. Since $|\varphi(x)| \le \lVert x \rVert_\infty$, $\varphi$ is bounded, and $C$ is closed and convex. Each $x \in C$ has $\lVert x \rVert_\infty > 1$. Indeed, $1 = \varphi(x) \le \sum_k 2^{-k} |x_k| \le \lVert x \rVert_\infty$, and equality in the second step needs $|x_k| = \lVert x \rVert_\infty$ for each $k$. This fails, since $x \ne 0$ and $x_k \to 0$. But the point $x^{(n)}$ with the first $n$ terms equal to $t_n = 1/(1 - 2^{-n})$ and the rest $0$ lies in $C$, and $\lVert x^{(n)} \rVert_\infty = t_n \to 1$. So the distance from $0$ to $C$ is $1$, and no point of $C$ attains it.
:::

::: check chk:bsp-convexity
1. For $x = (1, 0)$ and $y = (0, 1)$ in the plane, find $\lVert \frac34 x + \frac14 y \rVert_4$, and compare it with $\lVert \frac34 x + \frac14 y \rVert_1$.
2. Find $\delta$ for $\varepsilon = \frac12$ in $\ell^2$ and in $\ell^4$.
3. Which step of the proof of @thm:bsp-nearest-point uses that $C$ is convex?
:::
