---
title: Axes
---

An isometry of $H$ without a fixed point can move each point along a line, as a translation of the plane does. For an isometry $\varphi$ of $H$ let $\delta_\varphi(x) = d(x, \varphi(x))$. If $c$ is a geodesic, then $\varphi \circ c$ is one too, so $\delta_\varphi$ is geodesically convex by @prop:chad-convex, 2.

::: definition def:chad-axial (Axis)
An isometry $\varphi$ of $H$ is an **axial isometry** if there are a unit speed geodesic $c \colon \mathbb{R} \to H$ and a number $\ell > 0$ with $\varphi(c(t)) = c(t + \ell)$ for all $t$. The set $c(\mathbb{R})$ is then an *axis* of $\varphi$.
:::

::: proposition prop:chad-axis (Least displacement)
Let $\varphi$ be an isometry of $H$.

1. If $\delta_\varphi$ has a positive least value and takes it at $x$, then the geodesic through $x$ and $\varphi(x)$ is an axis of $\varphi$.
2. If $\varphi$ has an axis with the number $\ell$, then $\delta_\varphi \ge \ell$ on $H$, with equality exactly on the axes. So $\varphi$ has no fixed point, and all axes have the same $\ell$.
3. Let $M$ be compact and connected with $K \le 0$. Each deck transformation of the universal cover except $\mathrm{id}$ is axial.
:::

::: proof
For 1, let $\ell = \delta_\varphi(x) > 0$, and let $c$ be the unit speed geodesic with $c(0) = x$ and $c(\ell) = \varphi(x)$. Let $m = c(\frac{\ell}{2})$. The curve that runs along $c$ from $m$ to $\varphi(x)$, and then along $\varphi \circ c$ from $\varphi(x)$ to $\varphi(m)$, has the length $\frac{\ell}{2} + \frac{\ell}{2} = \ell \le \delta_\varphi(m)$. So it is a shortest curve, and by @cor:rgeo-shortest-is-geodesic it has no corner at $\varphi(x)$. Hence $\varphi \circ c$ and $t \mapsto c(t + \ell)$ have the same velocity at $t = 0$, and they are equal.

For 2, let $x \in H$, let $c$ be the axis, and let $D = d(x, c(0))$. For $k \ge 1$ the isometry $\varphi^k$ takes $c(0)$ to $c(k\ell)$. So
$$ k\ell = d(c(0), \varphi^k(c(0))) \le D + d(x, \varphi^k(x)) + D \le 2D + k \, \delta_\varphi(x) . $$
Divide by $k$ and let $k \to \infty$. This gives $\delta_\varphi(x) \ge \ell$. On each axis $\delta_\varphi$ is its number, so all numbers are equal. If $\delta_\varphi(x) = \ell$, then by 1 there is an axis through $x$.

For 3, the solution of @exr:hori-deck shows that the least displacement is positive and taken. It belongs to the shortest closed curve in a free homotopy class. Now use 1.
:::

::: example ex:chad-plane-isometries (Three isometries of the hyperbolic plane)
Let $\mathbb{H}^2$ be the upper half plane with $z = x + iy$. By @eq:rmet-half-space-distance $\sinh^2 \frac{d(z, w)}{2} = \frac{|z - w|^2}{4 \operatorname{Im} z \operatorname{Im} w}$.

For $\varphi(z) = 4z$ we get $\sinh \frac{\delta(z)}{2} = \frac{3}{4} \cdot \frac{|z|}{y}$. The least value $\log 4 \approx 1.386$ is taken exactly on the line $x = 0$, which is the only axis.

For $\varphi(z) = z + 1$ we get $\sinh \frac{\delta(z)}{2} = \frac{1}{2y}$. The displacement is positive, but it tends to $0$ for $y \to \infty$. There is no fixed point and no axis.

The isometry $\varphi(z) = -1/z$ has the fixed point $i$, so it has no axis.
:::

Beside the axis the displacement is larger, as in @fig:chad-axis.

::: figure fig:chad-axis {fig=g8-chad-axis width=0.8}
An axial isometry of $\mathbb{H}^2$ with $\ell = 0.9$. It moves the points $y$ of the axis by $0.9$, and the point $x$ at the distance $1$ from the axis by $1.335$. The points $\varphi^k(x)$ lie on a curve of constant distance from the axis, which is not a geodesic.
:::

The quotients of the first two show the same difference. The metric $dr^2 + \cosh^2(r) \, d\theta^2$ on $\mathbb{R} \times S^1$ has $K = -1$ and exactly one closed geodesic up to the parameter, the circle $r = 0$. The metric $dr^2 + e^{2r} d\theta^2$ has $K = -1$ and no closed geodesic (@exr:chad-no-closed). Both spaces are complete with the group $\mathbb{Z}$, and neither is compact.

## Two axes

A translation of the plane has infinitely many axes, and they are parallel. The next lemma shows that parallel geodesics force curvature $0$.

::: lemma lem:chad-flat-strip (Flat strip)
Let $c_0, c_1 \colon \mathbb{R} \to H$ be unit speed geodesics such that $d(c_0(s), c_1(s))$ is bounded for $s \in \mathbb{R}$. Then a shift of the parameter of $c_1$ makes $c_1(s)$ the nearest point of $c_1(\mathbb{R})$ to $c_0(s)$ for each $s$, and the distance $a = d(c_0(s), c_1(s))$ is constant. If $a > 0$, there is a map $F \colon \mathbb{R} \times [0, a] \to H$ with $F(s, 0) = c_0(s)$, $F(s, a) = c_1(s)$ and
$$ d(F(u), F(v)) = |u - v| \qquad \text{for all } u, v \in \mathbb{R} \times [0, a] . $$ {#eq:chad-strip}
So the image is an embedded, totally geodesic, flat strip.
:::

This is the **flat strip lemma**. *Plan:* a bounded convex function on $\mathbb{R}$ is constant. So $E'' = 0$ in @eq:chad-second, and both terms of the integral vanish.

::: proof
*The shift.* For $b \in \mathbb{R}$ the function $D_b(s) = d(c_0(s), c_1(s + b))$ is convex, and $|D_b - D_0| \le |b|$. So it is bounded on $\mathbb{R}$, and therefore constant. The number $D_b$ depends continuously on $b$, and $D_b \ge |b| - D_0$. So it takes a least value $a$. We shift the parameter of $c_1$ so that this happens at $b = 0$. Then $d(c_0(s), c_1(s')) = D_{s' - s} \ge a = d(c_0(s), c_1(s))$ for all $s, s'$. So $c_1(s)$ is the nearest point of $c_1(\mathbb{R})$ to $c_0(s)$, and $c_0(s)$ is the nearest point of $c_0(\mathbb{R})$ to $c_1(s)$. If $a = 0$, the geodesics are equal. Let $a > 0$.

*The strip.* Let $F(s, \cdot) \colon [0, a] \to H$ be the unit speed geodesic from $c_0(s)$ to $c_1(s)$, with $T = \partial_t F$ and $J = \partial_s F$. By @cor:rgeo-perpendicular $\langle J, T \rangle = 0$ at $t = 0$ and $t = a$. The distance is constant, so $E'' = 0$ in @eq:chad-second, applied to $F(s, at)$. Both terms under the integral are at least $0$, so $D_t J = 0$ and $\langle R(J, T)T, J \rangle = 0$. From $D_t J = 0$ and $D_t T = 0$ we get that $|J|$ and $\langle J, T \rangle$ do not depend on $t$. So $J, T$ is orthonormal at each point.

*Lines go to geodesics.* We have $D_t T = 0$ and $D_s T = D_t J = 0$. It remains to show that $D_s J = 0$. For a fixed point the form $w \mapsto \langle R(w, J)J, w \rangle$ is symmetric and at most $0$, since $K \le 0$, and it is $0$ at $w = T$. A vector at which such a form is $0$ lies in its kernel, so $R(T, J)J = 0$. By @eq:jac-commute
$$ D_t D_s J = D_s D_t J + R(T, J)J = 0 . $$
So $D_s J$ is parallel along $F(s, \cdot)$. At $t = 0$ it is $D_s c_0' = 0$, so it is $0$ everywhere. Now let $u(\tau) = (s_0 + \alpha\tau, t_0 + \beta\tau)$ be a line in the strip. The velocity of $F \circ u$ is $\alpha J + \beta T$, with the constant length $|(\alpha, \beta)|$, and its covariant derivative is $0$. So $F \circ u$ is a geodesic, and each geodesic of $H$ is shortest. This is @eq:chad-strip.
:::

@fig:chad-strip shows a strip that comes from a cylinder.

::: figure fig:chad-strip {fig=g8-chad-strip width=1.0}
(a) A surface of revolution with $K \le 0$. The two thick circles are closed geodesics, and the part between them is a flat cylinder. (b) The strip between two lifts $c_0$ and $c_1$ of the circles in the universal cover. Both are axes of the same deck transformation. Outside the strip $K < 0$. The thin lines there have constant distance from the strip. They are not geodesics.
:::

::: corollary cor:chad-one-axis (Two axes)
Two different axes of an isometry of $H$ bound a flat strip. If $K < 0$ on $H$, then each axial isometry has exactly one axis.
:::

::: proof
Let $\varphi(c_i(t)) = c_i(t + \ell)$ for $i = 0, 1$, with the same $\ell$ by @prop:chad-axis. Then $d(c_0(s), c_1(s))$ has the period $\ell$ in $s$. It is continuous, so it is bounded, and @lem:chad-flat-strip applies. A strip of width $a > 0$ has a plane with $K = \langle R(J, T)T, J \rangle = 0$ in each of its points.
:::

::: check chk:chad-axes
1. Which translations of $\mathbb{R}^2$ have the $x$-axis as an axis? What are all their axes?
2. Can a deck transformation of the universal cover of a compact $M$ with $K \le 0$ have the displacement $\delta(z)$ of $z \mapsto z + 1$?
3. Where does the proof of the flat strip lemma use that $c_0$ and $c_1$ are defined on all of $\mathbb{R}$?
:::
