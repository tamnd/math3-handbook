---
title: Free motion and geodesics
---

A point that slides on a surface with no force except the force of the surface has the action $\int \frac12\lvert v \rvert^2 \, dt$. This section shows that it follows the stationary curves of the length. Then it brings back the potential by a change of the metric [@arnold1989, §45].

## Free motion

Let $(Q, g)$ be a Riemannian manifold. A free motion is a motion of the natural system with $U = 0$, that is of $L = \frac12\lvert v \rvert_g^2$. In a chart, Lagrange's equations are $\sum_j \frac{d}{dt}\big(g_{ij}\,(q^j)'\big) = \frac12\sum_{j,k} \partial_i g_{jk}\,(q^j)'(q^k)'$. Carry out the derivative and multiply by the inverse matrix $(g^{ij})$:
$$ (q^k)'' + \sum_{i,j} \Gamma^k_{ij}\,(q^i)'(q^j)' = 0 , \qquad \Gamma^k_{ij} = \frac12\sum_l g^{kl} \big( \partial_i g_{jl} + \partial_j g_{il} - \partial_l g_{ij} \big) . $$ {#eq:varp-geodesic-equation}

The length $L_g(\gamma) = \int \lvert\gamma'\rvert_g \, dt$ of @eq:tlie-length has the Lagrangian $\lvert v \rvert_g$, smooth where $v \ne 0$. So we can ask whether a regular curve is stationary for the length, with the variations of @def:varp-action. The length does not depend on the parameter, and the action does.

::: proposition prop:varp-free-motion (Free motion is geodesic motion) {lean="none: Mathlib has no geodesics of a Riemannian metric"}
Let $\gamma \colon [a, b] \to Q$ be smooth.

1. If $\gamma$ is a free motion, then its speed $\lvert\gamma'\rvert_g$ is constant.
2. If $\gamma$ has a constant speed $c > 0$, then it is a free motion if and only if it is stationary for the length.
3. A regular curve is stationary for the length if and only if it becomes a free motion when it is run through with constant speed.
:::

::: proof
*Part 1.* The energy $\frac12\lvert\gamma'\rvert_g^2$ is constant by @prop:varp-beltrami, in each chart and so on $[a, b]$.

*Part 2.* Let $\gamma_s$ be a variation with fixed ends. For small $\lvert s \rvert$ the speed $B(s, t) = \lvert\gamma_s'(t)\rvert_g$ is positive, so $B$ is smooth. At $s = 0$ we have $B = c$, so $\partial_s(\frac12 B^2) = c \, \partial_s B$. Integrate over $[a, b]$. The derivative of the action at $s = 0$ is $c$ times the derivative of the length. So one is $0$ exactly when the other is, and @thm:varp-hamilton-principle gives the claim.

*Part 3.* Let $\sigma = \gamma \circ \varphi$ have constant speed, where $\varphi$ is smooth with $\varphi' > 0$. If $\gamma_s$ is a variation of $\gamma$, then $\gamma_s \circ \varphi$ is one of $\sigma$ with the same lengths. So $\gamma$ is stationary for the length exactly when $\sigma$ is. Use part 2.
:::

The curves of part 2 are called [geodesics]{.idx}. A constant curve is also a free motion. The equations @eq:varp-geodesic-equation are the [geodesic equations]{.idx}.

::: example ex:varp-great-circles (Great circles)
Let $Q$ be the unit sphere in $\mathbb{R}^3$ with the induced metric (@prop:tlie-induced-metric). A variation of a curve $\mathbf{x}(t)$ on the sphere has a field $\mathbf{h}(t)$ tangent to the sphere, so $\mathbf{h} \cdot \mathbf{x} = 0$. Integration by parts gives
$$ \delta S = \int_a^b \mathbf{x}' \cdot \mathbf{h}' \, dt = -\int_a^b \mathbf{x}'' \cdot \mathbf{h} \, dt . $$
Let $\mathbf{p}$ and $\mathbf{w}$ be orthogonal unit vectors and $c > 0$. The curve $\mathbf{x} = \cos(ct)\,\mathbf{p} + \sin(ct)\,\mathbf{w}$ has $\mathbf{x}'' = -c^2\mathbf{x}$, so $\delta S = 0$. It is a free motion, on the great circle in the plane of $\mathbf{p}$ and $\mathbf{w}$. It has the position $\mathbf{p}$ and the velocity $c\mathbf{w}$ at $t = 0$, and a motion is unique for its initial state. So the great circles, with constant speed, are all the free motions that are not at rest. @fig:varp-great-circles shows three of them. An arc of a great circle that is longer than $\pi$ is stationary, but it is not the shortest path between its ends.
:::

::: figure fig:varp-great-circles {fig=c8-varp-great-circles width=0.6}
Three free motions on the unit sphere from one point with the same speed, computed from @eq:varp-geodesic-equation in the coordinates of latitude and longitude. The dots are at equal times. Each motion stays in a plane through the center.
:::

## The Jacobi metric

Now let $L = \frac12\lvert v \rvert_g^2 - U$ be a natural system on $Q$. A motion of the energy $E$ has $\frac12\lvert v \rvert_g^2 = E - U \ge 0$, so it stays in the region $U \le E$.

::: definition def:varp-jacobi-metric (Jacobi metric)
Let $E$ be a number, and let $Q_E = \{p \in Q : U(p) < E\}$, an open subset of $Q$. The **Jacobi metric** of the energy $E$ is the Riemannian metric on $Q_E$
$$ g_E = 2(E - U)\,g . $$ {#eq:varp-jacobi-metric}
:::

::: lean def:varp-jacobi-metric
:::

::: theorem thm:varp-jacobi-metric (Motions of one energy are geodesics) {lean="none: Mathlib has no geodesics of a Riemannian metric"}
Let $\gamma \colon [a, b] \to Q_E$ be a smooth curve with $\frac12\lvert\gamma'(t)\rvert_g^2 + U(\gamma(t)) = E$ for all $t$. Then $\gamma$ is a motion of the natural system if and only if $\gamma$ is stationary for the length of the Jacobi metric $g_E$.
:::

The proof is @exr:varp-jacobi-metric. It compares $\sqrt{2(E - U)}$ and $\lvert\gamma'\rvert_g$, which are equal along $\gamma$, but not along its variations. For $U = 0$ the metric $g_E$ is a constant times $g$, and the theorem is part 2 of @prop:varp-free-motion. The theorem splits a problem of mechanics in two. The geometry of $g_E$ gives the orbit, and $dt = \lvert d\gamma\rvert_g/\sqrt{2(E - U)}$ then gives the time. @fig:varp-jacobi shows four motions of one energy.

::: figure fig:varp-jacobi {fig=c8-varp-jacobi width=0.6}
Motions with the energy $E = 1$ in the well $U = \frac12(x^2 + 2y^2)$, from one point in four directions. All stay in the region $U \le 1$ inside the ellipse. The Jacobi metric lives on the open region. Where a motion touches the ellipse, it is at rest and turns back.
:::

::: pitfall pit:varp-jacobi-boundary (The metric ends where the motion stops)
The metric $g_E$ needs $U < E$ along the whole curve. Where $U = E$, the speed is $0$ and $g_E$ is $0$, not a metric. A pendulum that swings reaches such points at its two turns (@eq:nwtn-pendulum). For it, the theorem holds only on the pieces between the turns (@fig:varp-jacobi).
:::

::: example ex:varp-jacobi-kepler (The Kepler problem at the energy of the running orbit)
Let $m = k = 1$, $U = -1/r$ and $E = -0.28$, as for the running orbit of Chapter 1. The Jacobi metric is $g_E = 2(1/r - 0.28)(dx^2 + dy^2)$ on the punctured disk $0 < r < 1/0.28 = 3.571429$. The running orbit has $r \le 18/7 = 2.571429$, so it stays inside. Its length for $g_E$ over one period is $\int \lvert\mathbf{x}'\rvert^2 \, dt$, twice the integral of the kinetic energy. By @exr:nwtn-virial the mean of the kinetic energy is $-E$. With the period $14.993321$ this gives
$$ 0.56 \cdot 14.993321 = 8.396260 = 2\pi\sqrt a , \qquad a = \tfrac{25}{14} . $$
The value depends only on $a$. All ellipses of the energy $E$ are closed geodesics of $g_E$ with the same length.
:::

::: check chk:varp-geodesics
1. Write the equations of free motion in the plane in polar coordinates, with $g = dr^2 + r^2 d\theta^2$. Which $\Gamma^k_{ij}$ are not $0$?
2. Find the free motions on the cylinder $x^2 + y^2 = 1$ in $\mathbb{R}^3$. How many geodesics join $(1, 0, 0)$ to $(1, 0, 1)$?
3. Measure $y$ downward, and let $U = -gy$ and $E = 0$ on the half plane $y > 0$, for a unit mass. Compare the Jacobi metric with the metric whose length is the time of descent.
:::
