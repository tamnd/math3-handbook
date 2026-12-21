---
title: Geodesics and shortest curves
---

A straight segment is the shortest curve between its end points. On a surface the geodesics take this role, but only locally: the long arc of a great circle is a geodesic and not the shortest curve. In this section we prove the two halves of the statement. A radial geodesic in a normal neighbourhood is shorter than every other curve with the same ends, and a shortest curve, run with constant speed, is a geodesic.

We allow curves with corners. A curve $\boldsymbol{\alpha} \colon [a, b] \to S$ is piecewise smooth if it is continuous and there are points $a = t_0 < t_1 < \dots < t_k = b$ such that $\boldsymbol{\alpha}$ is smooth on each $[t_{i-1}, t_i]$. Its length is the sum of the lengths of the pieces, as in @def:ffm-length.

## Distance on a surface

::: definition def:geo-distance (Intrinsic distance)
Let $S$ be a connected surface. The **intrinsic distance** $d(\mathbf{p}, \mathbf{q})$ between two points of $S$ is the infimum of the lengths of the piecewise smooth curves on $S$ from $\mathbf{p}$ to $\mathbf{q}$.
:::

::: lean def:geo-distance
:::

Each curve on $S$ is a curve in space, so $d(\mathbf{p}, \mathbf{q}) \ge \lVert \mathbf{p} - \mathbf{q} \rVert$. The distance depends only on the first fundamental form, so a local isometry does not increase it and an isometry keeps it. The infimum need not be attained. On the plane without the origin, the points $(-1, 0)$ and $(1, 0)$ have the distance $2$, and every curve between them on this surface is longer than $2$.

::: theorem thm:geo-locally-shortest (Radial geodesics are the shortest curves)
Let $V$ be a normal neighbourhood of $\mathbf{p}$ of radius $\varepsilon$, and let $\mathbf{q} = \exp_{\mathbf{p}}(\mathbf{w})$ with $0 < \lVert \mathbf{w} \rVert = r < \varepsilon$. The radial geodesic $\boldsymbol{\gamma}(t) = \exp_{\mathbf{p}}(t\mathbf{w}/r)$, $0 \le t \le r$, from $\mathbf{p}$ to $\mathbf{q}$ has the length $r$. Every piecewise smooth curve on $S$ from $\mathbf{p}$ to $\mathbf{q}$ has a length at least $r$. If the length is $r$, the curve runs along $\boldsymbol{\gamma}$ and its parameter is a monotone function of the parameter of $\boldsymbol{\gamma}$. In particular $d(\mathbf{p}, \mathbf{q}) = r$.
:::

::: proof
On $V$ let $\rho(\mathbf{y}) = \lVert \exp_{\mathbf{p}}^{-1}(\mathbf{y}) \rVert$. It is continuous on $V$ and smooth on $V \setminus \{\mathbf{p}\}$, where it is the coordinate $\rho$ of each chart of geodesic polar coordinates. Let $\boldsymbol{\alpha} \colon [a, b] \to S$ be piecewise smooth with $\boldsymbol{\alpha}(a) = \mathbf{p}$ and $\boldsymbol{\alpha}(b) = \mathbf{q}$.

First let $\boldsymbol{\alpha}$ lie in $V$. Let $a_0$ be the last time with $\boldsymbol{\alpha}(a_0) = \mathbf{p}$. On $(a_0, b]$ the point $\boldsymbol{\alpha}(t)$ lies in the image of a chart of polar coordinates, and on each piece $\boldsymbol{\alpha}' = \rho'\,\mathbf{x}_\rho + \theta'\,\mathbf{x}_\theta$, with $\rho' = (\rho \circ \boldsymbol{\alpha})'$. By @thm:geo-gauss-lemma the vectors $\mathbf{x}_\rho$ and $\mathbf{x}_\theta$ are orthogonal and $\lVert \mathbf{x}_\rho \rVert = 1$, so
$$ \lVert \boldsymbol{\alpha}' \rVert = \sqrt{\rho'^2 + G\,\theta'^2} \ge \lvert \rho' \rvert \ge \rho' . $$ {#eq:geo-radial-bound}
For $a_0 < c < b$ the length of $\boldsymbol{\alpha}$ on $[c, b]$ is at least $\int_c^b \rho'\,dt = r - \rho(\boldsymbol{\alpha}(c))$. As $c \to a_0$, $\rho(\boldsymbol{\alpha}(c)) \to 0$, so the length of $\boldsymbol{\alpha}$ is at least $r$.

If the length is $r$, then all the inequalities are equalities. The curve has length $0$ on $[a, a_0]$, so it stays at $\mathbf{p}$ there. On $(a_0, b]$, $\theta' = 0$ since $G > 0$, and $\rho' \ge 0$. So $\theta$ is constant, and the curve runs out along one radial geodesic with $\rho$ increasing, which must be the one that ends at $\mathbf{q}$.

Now let $\boldsymbol{\alpha}$ leave $V$, and let $r < r' < \varepsilon$. The set $\exp_{\mathbf{p}}(\overline{B}_{r'}(\mathbf{0}))$ is compact, so it is closed in $S$, and it contains the open set $\exp_{\mathbf{p}}(B_{r'}(\mathbf{0}))$. Let $t_1$ be the first time with $\boldsymbol{\alpha}(t_1) \notin \exp_{\mathbf{p}}(B_{r'}(\mathbf{0}))$. Then $\boldsymbol{\alpha}(t_1)$ lies on the geodesic circle of radius $r'$, and by the first case the part of $\boldsymbol{\alpha}$ on $[a, t_1]$ has a length at least $r' > r$.
:::

So a geodesic is the shortest curve between any two of its points that are close enough. On the sphere each $\varepsilon \le \pi$ gives a normal neighbourhood, so the short arc of a great circle between two points at the distance $r < \pi$ is the only shortest curve between them, up to the parameter. @exr:geo-sphere-shortest proves this in another way.

## The first variation

To prove the converse we deform a curve and compute how its length changes. Let $\boldsymbol{\alpha} \colon [a, b] \to S$ be piecewise smooth, smooth on each $[t_{i-1}, t_i]$, with $\boldsymbol{\alpha}(a) = \mathbf{p}$ and $\boldsymbol{\alpha}(b) = \mathbf{q}$. A variation of $\boldsymbol{\alpha}$ with fixed ends is a continuous map $\mathbf{H} \colon [a, b] \times (-\delta, \delta) \to S$ that is smooth on each $[t_{i-1}, t_i] \times (-\delta, \delta)$, with $\mathbf{H}(t, 0) = \boldsymbol{\alpha}(t)$, $\mathbf{H}(a, s) = \mathbf{p}$ and $\mathbf{H}(b, s) = \mathbf{q}$. Its variation field is $\mathbf{W}(t) = \mathbf{H}_s(t, 0)$, a piecewise smooth tangent field along $\boldsymbol{\alpha}$ with $\mathbf{W}(a) = \mathbf{W}(b) = \mathbf{0}$. Let $L(s)$ be the length of the curve $t \mapsto \mathbf{H}(t, s)$. At a corner $t_i$ we write $\Delta\boldsymbol{\alpha}'(t_i) = \boldsymbol{\alpha}'(t_i^+) - \boldsymbol{\alpha}'(t_i^-)$ for the jump of the velocity.

::: definition def:geo-energy (Energy of a curve)
The **energy** of a piecewise smooth curve $\boldsymbol{\alpha} \colon [a, b] \to S$ is
$$ \mathcal{E}(\boldsymbol{\alpha}) = \frac12 \int_a^b \lVert \boldsymbol{\alpha}'(t) \rVert^2\,dt . $$ {#eq:geo-energy}
:::

::: lean def:geo-energy
:::

By the inequality of Cauchy and Schwarz, $L(\boldsymbol{\alpha})^2 \le 2(b - a)\,\mathcal{E}(\boldsymbol{\alpha})$, with equality exactly when the speed is constant (@exr:geo-energy-length). The energy, unlike the length, depends on the parameter, and it has the advantage that its integrand has no root. We use it in the exercises. Here we compute the first variation of the length itself.

::: theorem thm:geo-first-variation (First variation of length)
Let $\boldsymbol{\alpha}$ have the constant speed $c > 0$ on each piece, and let $\mathbf{H}$ be a variation with fixed ends and the variation field $\mathbf{W}$. Then $L$ is differentiable at $0$, and
$$ L'(0) = -\frac{1}{c} \Big( \int_a^b \Big\langle \frac{D\boldsymbol{\alpha}'}{dt}, \mathbf{W} \Big\rangle\,dt + \sum_{i=1}^{k-1} \big\langle \mathbf{W}(t_i), \Delta\boldsymbol{\alpha}'(t_i) \big\rangle \Big) . $$ {#eq:geo-first-variation}
This formula is the **first variation of length**.
:::

::: proof
On each rectangle $[t_{i-1}, t_i] \times (-\delta, \delta)$ the map $\mathbf{H}$ is smooth and $\lVert \mathbf{H}_t(t, 0) \rVert = c > 0$. By compactness, $\mathbf{H}_t \ne \mathbf{0}$ for $\lvert s \rvert$ small, so $\lVert \mathbf{H}_t \rVert$ is smooth there, and we may differentiate under the integral sign. Since $\mathbf{H}_{ts} = \mathbf{H}_{st}$ and $\mathbf{H}_t$ is tangent,
$$ \frac{\partial}{\partial s} \lVert \mathbf{H}_t \rVert = \frac{\langle \mathbf{H}_{st}, \mathbf{H}_t \rangle}{\lVert \mathbf{H}_t \rVert} = \frac{1}{\lVert \mathbf{H}_t \rVert} \Big\langle \frac{D\mathbf{H}_s}{\partial t}, \mathbf{H}_t \Big\rangle , $$
where $D/\partial t$ is the covariant derivative along the curves $s = \text{const}$. At $s = 0$ this is $\frac1c \langle D\mathbf{W}/dt, \boldsymbol{\alpha}' \rangle$, and by @eq:geo-covariant-rules
$$ \Big\langle \frac{D\mathbf{W}}{dt}, \boldsymbol{\alpha}' \Big\rangle = \frac{d}{dt} \langle \mathbf{W}, \boldsymbol{\alpha}' \rangle - \Big\langle \mathbf{W}, \frac{D\boldsymbol{\alpha}'}{dt} \Big\rangle . $$
Integrate over each piece and add. The first term gives $\sum_{i=1}^{k} \big( \langle \mathbf{W}(t_i), \boldsymbol{\alpha}'(t_i^-) \rangle - \langle \mathbf{W}(t_{i-1}), \boldsymbol{\alpha}'(t_{i-1}^+) \rangle \big)$. Since $\mathbf{W}(t_0) = \mathbf{W}(t_k) = \mathbf{0}$, this sum is $-\sum_{i=1}^{k-1} \langle \mathbf{W}(t_i), \Delta\boldsymbol{\alpha}'(t_i) \rangle$.
:::

Each tangent field is the variation field of a variation. Let $\mathbf{W}$ be a piecewise smooth tangent field along $\boldsymbol{\alpha}$ with $\mathbf{W}(a) = \mathbf{W}(b) = \mathbf{0}$, and put
$$ \mathbf{H}(t, s) = \exp_{\boldsymbol{\alpha}(t)}\big(s\,\mathbf{W}(t)\big) . $$ {#eq:geo-variation-exp}
The compact set $\boldsymbol{\alpha}([a, b])$ is covered by finitely many of the sets $V$ of part 3 of @thm:geo-existence, so there is a $\delta > 0$ for which $\mathbf{H}$ is defined and smooth on each rectangle. It has $\mathbf{H}(t, 0) = \boldsymbol{\alpha}(t)$, fixed ends, and $\mathbf{H}_s(t, 0) = \mathbf{W}(t)$ by @thm:geo-exp-diffeo.

::: proposition prop:geo-shortest-is-geodesic (Shortest curves are geodesics)
Let $\boldsymbol{\alpha} \colon [a, b] \to S$ be a piecewise smooth curve with constant speed from $\mathbf{p}$ to $\mathbf{q}$, whose length is $d(\mathbf{p}, \mathbf{q})$. Then $\boldsymbol{\alpha}$ is smooth, and it is a geodesic.
:::

::: proof
If $\mathbf{p} = \mathbf{q}$, then $\boldsymbol{\alpha}$ has length $0$ and is constant. Otherwise the speed $c$ is positive. For each variation with fixed ends, $L(s) \ge d(\mathbf{p}, \mathbf{q}) = L(0)$, so $L$ has a minimum at $0$ and $L'(0) = 0$.

Let $f \colon [a, b] \to \mathbb{R}$ be smooth, positive on each $(t_{i-1}, t_i)$ and zero at each $t_i$, for example $f(t) = \prod_i (t - t_i)^2$. Take the variation @eq:geo-variation-exp with $\mathbf{W} = f\,D\boldsymbol{\alpha}'/dt$. Its field vanishes at all $t_i$, and @eq:geo-first-variation gives $\int_a^b f\,\lVert D\boldsymbol{\alpha}'/dt \rVert^2\,dt = 0$. So $D\boldsymbol{\alpha}'/dt = \mathbf{0}$ on each piece, and each piece is a geodesic.

Now fix a corner $t_j$. Let $\mathbf{P}$ be the parallel field along $\boldsymbol{\alpha}$ near $t_j$ with $\mathbf{P}(t_j) = \Delta\boldsymbol{\alpha}'(t_j)$, and let $g$ be a smooth function with $g(t_j) = 1$ that vanishes outside a small interval about $t_j$ that contains no other $t_i$. With $\mathbf{W} = g\,\mathbf{P}$, the integral in @eq:geo-first-variation is $0$ by the first step, and the sum is $\lVert \Delta\boldsymbol{\alpha}'(t_j) \rVert^2$. So $\boldsymbol{\alpha}'$ has no jump at $t_j$. The two pieces at $t_j$ are geodesics with the same point and velocity at $t_j$, so by @thm:geo-existence they are parts of one geodesic.
:::

The condition of constant speed costs nothing: a curve of the shortest length can be reparametrized by arc length, which does not change its length. So each shortest curve runs along a geodesic. A shortest curve need not exist, as the plane without a point showed, and need not be unique, as two opposite points of the sphere show. The theorem of Hopf and Rinow, in G8, gives a condition for existence: if every geodesic is defined for all $t$, then any two points are joined by a shortest geodesic.

::: check chk:geo-shortest
1. On the unit sphere, what is $d(\mathbf{p}, -\mathbf{p})$? How many shortest curves join $\mathbf{p}$ and $-\mathbf{p}$?
2. A curve of the plane has the speed $1$ on $[0, 1]$ and $2$ on $[1, 2]$. Compute its length and its energy, and compare $L^2$ with $2(b - a)\mathcal{E}$.
3. Why does @thm:geo-first-variation need the ends of the variation to be fixed?
:::
