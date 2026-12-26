---
title: The hyperbolic plane
---

By Minding's theorem all surfaces with $K = -1$ look alike near each point. This section gives one model for all of them. It is an abstract surface in the sense of @def:egr-abstract-metric: a set of the plane with a first fundamental form, but without a map into space.

## The half-plane model

::: definition def:ccs-hyperbolic-plane (Hyperbolic plane)
The **hyperbolic plane** $\mathbb{H}$ is the abstract surface on the open half-plane $\{ (u, v) : v > 0 \}$ with
$$ E = G = \frac{1}{v^2} , \qquad F = 0 , \qquad ds^2 = \frac{du^2 + dv^2}{v^2} . $$ {#eq:ccs-hyperbolic-metric}
:::

::: lean def:ccs-hyperbolic-plane
:::

A curve $\boldsymbol{\alpha}(t) = (u(t), v(t))$, $a \le t \le b$, has the length $\int_a^b \sqrt{u'^2 + v'^2}\,/\,v\;dt$. Its length is the Euclidean length with the weight $1/v$, so lengths grow without bound near the $u$-axis. A region $R$ has the area $\iint_R du\,dv/v^2$. The metric is a multiple of the Euclidean one at each point, so the angle of two curves in $\mathbb{H}$ is their Euclidean angle. We write a point as $z = u + iv$ when complex numbers make a formula shorter.

::: theorem thm:ccs-hyperbolic-curvature (Curvature and isometries of the hyperbolic plane)
The hyperbolic plane has the Gauss curvature $K = -1$ at each point. The following maps of $\mathbb{H}$ onto itself are isometries: the translations $z \mapsto z + b$ with $b \in \mathbb{R}$, the dilations $z \mapsto cz$ with $c > 0$, the reflection $u + iv \mapsto -u + iv$, and the inversion $z \mapsto z/\lvert z \rvert^2$ in the unit circle.
:::

::: proof
The coordinates are isothermal with $\lambda = 1/v^2$. By @thm:egr-isothermal,
$$ K = -\frac{\Delta \log\lambda}{2\lambda} = -\frac{v^2}{2}\,\frac{\partial^2}{\partial v^2}(-2\log v) = -\frac{v^2}{2} \cdot \frac{2}{v^2} = -1 . $$
Each of the maps is a diffeomorphism of $\mathbb{H}$ onto itself, so by @thm:ffm-isometry-criterion it is enough to show that it keeps $\lvert dz \rvert / v$. A translation and the reflection keep $\lvert dz \rvert$ and $v$. A dilation multiplies both by $c$. The inversion is $w = z/\lvert z \rvert^2 = 1/\bar z$, so $\lvert dw \rvert = \lvert dz \rvert/\lvert z \rvert^2$ and $\operatorname{Im} w = v/\lvert z \rvert^2$, and the ratio is $\lvert dz \rvert/v$.
:::

::: lean thm:ccs-hyperbolic-curvature
:::

## Geodesics

The Christoffel symbols of $E = G = \lambda$, $F = 0$ are $\Gamma^1_{11} = -\Gamma^1_{22} = \Gamma^2_{12} = \lambda_u/2\lambda$ and $\Gamma^2_{22} = -\Gamma^2_{11} = \Gamma^1_{12} = \lambda_v/2\lambda$. For $\lambda = v^{-2}$ this gives $\Gamma^2_{11} = 1/v$, $\Gamma^1_{12} = \Gamma^2_{22} = -1/v$, and the others are $0$. So the geodesic equations are
$$ u'' - \frac{2u'v'}{v} = 0 , \qquad v'' + \frac{u'^2 - v'^2}{v} = 0 . $$ {#eq:ccs-hyperbolic-geodesics}

::: theorem thm:ccs-hyperbolic-geodesics (Geodesics of the hyperbolic plane) {lean="none: Lean checks only that the curves on the half circles solve the geodesic equations with unit speed, not that each geodesic runs along a vertical half line or a half circle, nor that exactly one of these curves passes through each point in each direction"}
The geodesics of $\mathbb{H}$ with unit speed run along the vertical half-lines $u = a$ and along the half-circles $(u - a)^2 + v^2 = r^2$, $v > 0$. Through each point in each direction passes exactly one of these curves, and the geodesic with unit speed on it is defined for all $t \in \mathbb{R}$.
:::

::: proof
Let $(u, v)$ be a geodesic with unit speed, so $u'^2 + v'^2 = v^2$. The first equation of @eq:ccs-hyperbolic-geodesics says that $(u'/v^2)' = (u'' - 2u'v'/v)/v^2 = 0$. So $u' = cv^2$ with a constant $c$.

If $c = 0$, then $u$ is constant, $v' = \pm v$ and $v = v_0 e^{\pm t}$. The geodesic runs along a vertical half-line and is defined for all $t$.

If $c \ne 0$, let $a = u + v'/(cv)$. By the second equation, $vv'' - v'^2 = -u'^2 = -c^2v^4$, so
$$ a' = u' + \frac{vv'' - v'^2}{cv^2} = cv^2 - \frac{c^2v^4}{cv^2} = 0 . $$
So $a$ is a constant, $u - a = -v'/(cv)$, and
$$ (u - a)^2 + v^2 = \frac{v'^2 + c^2v^4}{c^2v^2} = \frac{v'^2 + u'^2}{c^2v^2} = \frac{1}{c^2} . $$
The geodesic runs along the half-circle with centre $(a, 0)$ and radius $r = 1/\lvert c \rvert$, and $u$ is monotone since $u' \ne 0$.

Through a point $q$ in a vertical direction passes one vertical half-line. In any other direction, the line through $q$ orthogonal to the direction meets the $u$-axis at one point $(a, 0)$. The half-circle with this centre through $q$ is the only one of the curves with this tangent at $q$. The geodesic with these initial values (@thm:geo-existence) runs along one of the curves, so it runs along this one. In the angle $\phi$ of $u = a + r\cos\phi$, $v = r\sin\phi$, the element of length is $d\phi/\sin\phi$, whose integral diverges at $\phi = 0$ and at $\phi = \pi$. So a geodesic on a half-circle needs infinite time to reach either end, and it is defined for all $t$.
:::

@fig:ccs-half-plane shows the geodesics through one point. Each two points of $\mathbb{H}$ lie on exactly one geodesic. Through a point off a geodesic $\gamma$ pass infinitely many geodesics that do not meet $\gamma$. So Euclid's axiom of parallels fails in $\mathbb{H}$, and the other axioms of plane geometry hold. This is the model of a non-Euclidean geometry that Beltrami found in 1868 [@beltrami1868]. The distance of the points $(0, v_1)$ and $(0, v_2)$ is $\lvert \log(v_2/v_1) \rvert$ (@exr:ccs-distance).

## Triangles

A [geodesic triangle]{.idx} in $\mathbb{H}$ is a simple region bounded by three arcs of geodesics, with three interior angles $\alpha$, $\beta$, $\gamma$ at its vertices.

::: proposition prop:ccs-hyperbolic-area (Area of a hyperbolic triangle)
A geodesic triangle $T$ in $\mathbb{H}$ with the angles $\alpha$, $\beta$, $\gamma$ has the area $\pi - (\alpha + \beta + \gamma)$. In particular $\alpha + \beta + \gamma < \pi$, and the area of each triangle is less than $\pi$.
:::

::: proof
The half-plane is one chart, and $T$ is a simple region in it. By @thm:lgb-angle-sum, $\alpha + \beta + \gamma = \pi + \iint_T K\,dA = \pi - \operatorname{area}(T)$.
:::

::: lean prop:ccs-hyperbolic-area
:::

::: figure fig:ccs-half-plane {fig=g3-ccs-half-plane width=1.0}
Left: geodesics of $\mathbb{H}$ through the point $(0, 1)$, in directions $15^\circ$ apart. Right: a geodesic triangle with the angles $\alpha$, $\beta$, $\gamma$, and the region over the half-circle $u^2 + v^2 = 1$ between the lines $u = \pm 1$, whose area is $\pi$.
:::

The area tends to $\pi$ when the three vertices move to the $u$-axis, where the angles tend to $0$. For the region $\lvert u \rvert < 1$, $v > \sqrt{1 - u^2}$ of @fig:ccs-half-plane, whose sides meet only at the $u$-axis and at infinity,
$$ \int_{-1}^{1} \int_{\sqrt{1 - u^2}}^{\infty} \frac{dv}{v^2}\, du = \int_{-1}^{1} \frac{du}{\sqrt{1 - u^2}} = \pi . $$
So a triangle of the hyperbolic plane can be large in its sides, but never in its area.

## The pseudosphere in the half-plane

Let $\mathbf{x}(s, \theta)$ be the chart of the pseudosphere from @prop:ccs-pseudosphere, with $ds^2 + e^{-2s}d\theta^2$, and let $v = e^s$ and $u = \theta$. Then $ds = dv/v$ and $e^{-2s}d\theta^2 = du^2/v^2$, so the metric becomes @eq:ccs-hyperbolic-metric.

::: example ex:ccs-pseudosphere-map (The pseudosphere as a quotient of a part of the hyperbolic plane)
The map $\Phi(u, v) = \mathbf{x}(\log v, u)$ from the region $v > 1$ of $\mathbb{H}$ onto the pseudosphere is a local isometry, and $\Phi(u + 2\pi, v) = \Phi(u, v)$. It maps the strip $0 \le u < 2\pi$, $v > 1$ one to one onto the pseudosphere. The vertical lines go to the meridians, the horizontal lines $v = \text{const}$ to the parallels, and the line $v = 1$ to the edge.
:::

So the geodesics of the pseudosphere are the images of the parts of geodesics of $\mathbb{H}$ in $v > 1$. A half-circle with radius $r > 1$ gives a geodesic that leaves the edge, climbs to the parallel $s = \log r$ and comes back to the edge. @fig:ccs-pseudosphere-map shows the strip, a triangle and their images. Only the meridians climb forever.

::: figure fig:ccs-pseudosphere-map {fig=g3-ccs-pseudosphere-map width=1.0}
Left: the strip $0 \le u \le 2\pi$, $1 \le v \le 5$ of the half-plane with its coordinate lines and a geodesic triangle. Right: their images on the pseudosphere under $\Phi$. The triangle has the same angles and the same area in both pictures.
:::

::: check chk:ccs-hyperbolic-plane
1. Find the hyperbolic length of the horizontal segment from $(0, 1)$ to $(a, 1)$.
2. Find the geodesic through $(0, 1)$ and $(2, 1)$.
3. A geodesic triangle in $\mathbb{H}$ has the angles $\pi/2$, $\pi/4$ and $\pi/6$. Find its area.
:::
