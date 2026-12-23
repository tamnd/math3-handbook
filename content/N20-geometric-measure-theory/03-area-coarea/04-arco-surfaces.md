---
title: Curves, graphs and submanifolds
---

Earlier volumes have four definitions of length and area: by polygons for curves, by an integral for graphs, by cones for the sphere and by a volume form for submanifolds. All four are Hausdorff measure.

::: proposition prop:arco-surfaces (One measure for curves and surfaces)

1. Let $a < b$ and let $\gamma \colon [a, b] \to \mathbb{R}^N$ be Lipschitz. The length of $\gamma$ is $\int_a^b |\gamma'(t)| \, dt$. If $\gamma$ is injective, this is $\mathcal{H}^1(\gamma([a, b]))$.
2. Let $U \subset \mathbb{R}^m$ be open and let $u \colon U \to \mathbb{R}$ be Lipschitz on each compact subset of $U$. For every measurable $A \subset U$
$$ \mathcal{H}^m \big( \{ (x, u(x)) : x \in A \} \big) = \int_A \sqrt{1 + |Du|^2} \, dx . $$ {#eq:arco-graph}
3. The surface measure $\sigma$ of $S^{n-1}$, $n \ge 1$, satisfies $\sigma(A) = \mathcal{H}^{n-1}(A)$ for each Borel set $A \subset S^{n-1}$. In particular $\mathcal{H}^{n-1}(S^{n-1}) = n \omega_n$.
4. Let $M \subset \mathbb{R}^N$ be an oriented embedded submanifold of dimension $m \ge 1$ with the metric of $\mathbb{R}^N$. Then $\int_M h \, dV_g = \int_M h \, d\mathcal{H}^m$ for every continuous function $h$ on $M$ with compact support.
:::

::: proof
*Part 1.* The coordinates of $\gamma$ are Lipschitz, hence absolutely continuous. So $\gamma(t) - \gamma(s) = \int_s^t \gamma'$ by @thm:ldiff-ftc, and $|\gamma(t) - \gamma(s)| \le \int_s^t |\gamma'|$. The sum over a partition shows that the length is at most $\int_a^b |\gamma'|$. For the other direction divide $[a, b]$ into $j$ equal parts, and let $g_j$ be the function that on each part is the constant slope $\frac{\gamma(t_i) - \gamma(t_{i-1})}{t_i - t_{i-1}}$. Then $\int_a^b |g_j|$ is the length of the polygon, so it is at most the length of $\gamma$. If $\gamma$ is differentiable at $t$, then $g_j(t) \to \gamma'(t)$ along the $j$ for which $t$ is not a point of the partition. This holds for all $j$ at almost every $t$. All $|g_j|$ are at most the constant of $\gamma$, so $\int |g_j| \to \int |\gamma'|$ by dominated convergence (@thm:mct-dominated). The last statement is the area formula for $m = 1$, where $J\gamma = |\gamma'|$.

*Part 2.* The map $f(x) = (x, u(x))$ is injective, and $Jf = \sqrt{1 + |Du|^2}$. This is @thm:arco-area on the open set $U$.

*Part 3.* For $n = 1$ both measures give the value $1$ to each of the points $1$ and $-1$. Let $n \ge 2$ and let $B$ be the open unit ball of $\mathbb{R}^{n-1}$. The map $\Phi(p) = (p, \sqrt{1 - |p|^2})$ sends $B$ one-to-one onto the open upper half of the sphere. Let $A$ be a Borel subset of this half sphere, and $P = \Phi^{-1}(A)$. The cone $C_A$ is, up to a set of measure $0$, the image of $(0, 1) \times P$ under the injective map $F(r, p) = r \Phi(p)$. Since $|\Phi|^2 = 1$, the vector $\Phi$ is a unit vector orthogonal to all $\partial_i \Phi$. The columns of $DF$ are $\Phi$ and $r \, \partial_i \Phi$. So $JF = r^{n-1} J\Phi$, and
$$ \sigma(A) = n |C_A| = n \int_0^1 r^{n-1} \, dr \int_P J\Phi \, dp = \mathcal{H}^{n-1}(A) $$ {#eq:arco-cone}
by the area formula for $F$ and for $\Phi$ and Tonelli's theorem. The lower half is a mirror image. The equator has measure $0$ for $\sigma$, because its cone lies in a hyperplane. It is the unit sphere of $\mathbb{R}^{n-1}$, a set of Lebesgue measure $0$ there, so it has $\mathcal{H}^{n-1}$-measure $0$ too. The total is $n \omega_n$ by @prop:cvar-sphere-area.

*Part 4.* Let $\varphi$ be a chart on an open set $V \subset M$ that fits the orientation, and let $\psi = \varphi^{-1} \colon \varphi(V) \to \mathbb{R}^N$. The metric in the chart has the entries $g_{ij} = \partial_i \psi \cdot \partial_j \psi$, so $\sqrt{\det(g_{ij})} = J\psi$. If $h$ has its support in $V$, then @eq:stk-volume-chart and @eq:arco-change-injective give
$$ \int_M h \, dV_g = \int_{\varphi(V)} h(\psi(x)) \, J\psi(x) \, dx = \int_V h \, d\mathcal{H}^m , $$
first for $h \ge 0$ and then for $h = h^+ - h^-$. A general $h$ is a finite sum of functions of this kind, by a partition of unity (@thm:pou-partition-exists).
:::

By part 2 the surface measure of N11 on the boundary of a Lipschitz domain is $\mathcal{H}^{n-1}$ too: in each chart it is the integral of $\sqrt{1 + |\nabla \psi|^2}$ (@eq:esb-surface), and a rotation of the axes changes no Hausdorff measure. By part 3 the measure $\sigma$ in polar coordinates (@thm:cvar-polar) is $\mathcal{H}^{n-1}$ on the sphere.

@fig:arco-graph shows the contrast to the lantern. The flat pieces are tangent to the graph. So they have the right slope, and the sum of their areas converges to the integral @eq:arco-graph.

::: figure fig:arco-graph {fig=n20-arco-graph width=0.75}
The graph of $u(x, y) = \frac14 (2 + x^2 - y^2)$ over the unit square, with the tangent parallelograms at the centers of $16$ cells. The parallelogram over a cell $Q$ with the center $c$ has the area $\sqrt{1 + |Du(c)|^2} \, |Q|$. The sum of these areas is $1.0779$, and the area of the graph is $1.0790$ (both rounded).
:::

::: example ex:arco-torus (The torus)
Let $0 < a < R$. The circle of radius $a$ with its center at the distance $R$ from the $x_3$-axis turns around this axis. The surface has the map
$$ f(s, t) = \big( (R + a \cos s) \cos t , \, (R + a \cos s) \sin t , \, a \sin s \big) , \qquad s, t \in [0, 2\pi) . $$
It is injective. The vectors $\partial_s f$ and $\partial_t f$ are orthogonal, with the lengths $a$ and $R + a \cos s$. So
$$ \mathcal{H}^2(\text{torus}) = \int_0^{2\pi} \! \int_0^{2\pi} a (R + a \cos s) \, ds \, dt = 4 \pi^2 a R . $$ {#eq:arco-torus}
For $R = 2$ and $a = 1$ this is $8\pi^2 = 78.96$ (rounded).
:::

::: example ex:arco-archimedes (The sphere from a cylinder)
Move each point of the cylinder $x_1^2 + x_2^2 = 1$, $|x_3| < 1$, horizontally toward the axis until it meets the unit sphere. In coordinates
$$ f(\theta, z) = \big( \sqrt{1 - z^2} \cos \theta , \, \sqrt{1 - z^2} \sin \theta , \, z \big) , \qquad 0 \le \theta < 2\pi , \ |z| < 1 . $$
Here $\partial_\theta f$ has the length $\sqrt{1 - z^2}$. The vector $\partial_z f$ is orthogonal to it, with the length $\sqrt{ \frac{z^2}{1 - z^2} + 1 } = \frac{1}{\sqrt{1 - z^2}}$. So $Jf = 1$, and the map keeps all areas. The sphere without its two poles has the area $2\pi \cdot 2 = 4\pi$. A slice of the sphere between two parallel planes has an area that depends only on their distance, $2\pi$ times this distance.

The function $\sqrt{1 - z^2}$ is not Lipschitz on $(-1, 1)$, but it is Lipschitz on compact subsets. This is all that we need.
:::

::: check chk:arco-surfaces
1. Let $\gamma(t) = (\cos t, \sin t)$ on $[0, 4\pi]$. What is the length of $\gamma$, and what is $\mathcal{H}^1$ of its image?
2. A plane graph $u(x) = c \cdot x$ over a set $A \subset \mathbb{R}^2$ has the area $5|A|$. What is $|c|$?
3. Which slice of the unit sphere between parallel planes at the distance $\frac12$ has the largest area?
:::
