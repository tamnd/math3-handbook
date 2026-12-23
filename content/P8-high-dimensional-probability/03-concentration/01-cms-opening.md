---
title: Near every equator
---

How large is the part of the sphere that is far from an equator? A **spherical cap** is the set of the points $\xi$ of $S^{n-1}$ with $\langle \xi, u \rangle \ge \varepsilon$, for a unit vector $u$ and a number $\varepsilon \in [0, 1]$. The vector $u$ is the centre of the cap, and $\varepsilon = 0$ gives a half of the sphere. The zone $\lvert x_1 \rvert < \varepsilon$ is what two opposite caps leave.

By @eq:rvd-sphere-tail the two caps have together at most the measure $2 e^{-3n\varepsilon^2/8}$. The next proof uses no Gaussian vector. It compares two volumes, and it gives a better exponent.

::: proposition prop:cms-cap (The measure of a cap) {lean="none: Mathlib has the surface measure but no caps"}
Let $n \ge 1$, let $u \in \mathbb{R}^n$ be a unit vector, and let $0 \le \varepsilon \le 1$. Then
$$ \sigma_{n-1}\big( \{ \xi \in S^{n-1} : \langle \xi, u \rangle \ge \varepsilon \} \big) \le e^{-n \varepsilon^2 / 2} . $$ {#eq:cms-cap}
:::

The measure of a set $A \subseteq S^{n-1}$ is the share of the unit ball that the cone over $A$ takes. A flat cap has a thin cone, and @fig:cms-cap shows that the cone fits into a ball with a smaller radius. In high dimension a slightly smaller radius means a much smaller volume.

::: figure fig:cms-cap {fig=p8-cms-cap width=0.62}
The cap $\langle \xi, u \rangle \ge \varepsilon$ for $\varepsilon = 0.45$ and the cone over it (shaded). The cone is in the ball with the centre $\varepsilon u$ and the radius $\sqrt{1 - \varepsilon^2} = 0.893$ (dashed). This ball passes through the edge of the cap.
:::

::: proof
For $\varepsilon = 0$ the bound is $1$. Let $\varepsilon > 0$, let $A$ be the cap, and let $K = \{ r\xi : 0 < r \le 1, \ \xi \in A \}$ be the cone over it. By the definition of the surface measure (@def:cvar-surface-measure), $\sigma_{n-1}(A)$ is the volume of $K$ divided by the volume of the unit ball. We find a ball of radius $\rho$ that contains $K$. Then $\sigma_{n-1}(A) \le \rho^n$.

*The case $\varepsilon \le 1/\sqrt2$.* Take the ball with the centre $\varepsilon u$ and the radius $\rho = \sqrt{1 - \varepsilon^2}$. For $x = r\xi$ in $K$,
$$ \lvert x - \varepsilon u \rvert^2 = r^2 - 2 r \varepsilon \langle \xi, u \rangle + \varepsilon^2 \le r^2 - 2 r \varepsilon^2 + \varepsilon^2 . $$
The right side is a convex function of $r$, so on $[0, 1]$ it is at most the larger one of its values at the ends. These are $\varepsilon^2$ and $1 - \varepsilon^2$, and $\varepsilon^2 \le 1 - \varepsilon^2$ here. So $K$ is in the ball, and $\sigma_{n-1}(A) \le (1 - \varepsilon^2)^{n/2} \le e^{-n\varepsilon^2/2}$.

*The case $\varepsilon > 1/\sqrt2$.* Take the ball with the centre $u/(2\varepsilon)$ and the radius $\rho = 1/(2\varepsilon)$. For $x = r\xi$ in $K$,
$$ \Big\lvert x - \frac{u}{2\varepsilon} \Big\rvert^2 = r^2 - \frac{r}{\varepsilon} \langle \xi, u \rangle + \frac{1}{4\varepsilon^2} \le r^2 - r + \frac{1}{4\varepsilon^2} \le \frac{1}{4\varepsilon^2} . $$
So $\sigma_{n-1}(A) \le (2\varepsilon)^{-n}$. The function $\log(2\varepsilon) - \varepsilon^2/2$ increases on $(0, 1]$, and at $1/\sqrt2$ it is $\frac12 \log 2 - \frac14 > 0$. Therefore $(2\varepsilon)^{-n} \le e^{-n\varepsilon^2/2}$.
:::

::: example ex:cms-band (The zone in four dimensions)
Two opposite caps give $\sigma_{n-1}(\lvert x_1 \rvert \le \varepsilon) \ge 1 - 2e^{-n\varepsilon^2/2}$. For $\varepsilon = \frac1{10}$ the function `Band` of @sec:cms-computing computes the measure itself.

| $n$ | $3$ | $30$ | $100$ | $1{,}000$ | $10{,}000$ |
| --- | --- | --- | --- | --- | --- |
| measure of the zone | $0.100$ | $0.408$ | $0.680$ | $0.998$ | $1 - 1.2 \cdot 10^{-23}$ |
| $1 - 2e^{-n/200}$ | $-0.97$ | $-0.72$ | $-0.21$ | $0.987$ | $1 - 3.9 \cdot 10^{-22}$ |

For $n = 100$ the bound says nothing, although the zone already has two thirds of the sphere. The bound starts to help when $n \varepsilon^2$ is larger than $2 \log 2$, here for $n > 138$. In dimension $3$ the measure is exactly $\varepsilon$, by the theorem of Archimedes on the zones of a sphere (@exr:cms-archimedes).
:::

By @prop:rvd-gallery, $\mathbb{E} \, \theta_1^2 = \frac1n$. So a typical point has a height of the order $1/\sqrt n$, and a zone with a fixed width is wide for large $n$. The whole sphere has the diameter $2$, and a zone of the width $10/\sqrt n$ has at least the measure $1 - 2e^{-25/2} > 0.99999$.

No equator is special: @prop:cms-cap holds for each fixed $u$. It also holds for many $u$ at once. For unit vectors $u_1, \ldots, u_N$ the union bound gives
$$ \mathbb{P}\big( \lvert \langle \theta, u_j \rangle \rvert \le \varepsilon \text{ for all } j \le N \big) \ge 1 - 2N e^{-n\varepsilon^2/2} . $$ {#eq:cms-many-equators}
It does not hold for all $u$ at once, because $u = \theta$ has $\langle \theta, u \rangle = 1$. "Almost all points are near a given equator" is true, and "almost all points are near all equators" is false.

::: check chk:cms-opening
1. What does @eq:cms-cap say for $n = 1$, and what is the measure of the cap?
2. For which $n$ does @eq:cms-cap give at most $10^{-6}$ for the cap with $\varepsilon = \frac1{10}$?
3. Why does the first ball of the proof not contain the cone for $\varepsilon > 1/\sqrt2$?
:::
