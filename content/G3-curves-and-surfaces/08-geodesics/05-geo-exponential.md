---
title: The exponential map
---

From a point $\mathbf{p}$ the geodesics go out in all directions. If we follow each of them for the time $1$, we get a map from the tangent plane at $\mathbf{p}$ to the surface. Near $\mathbf{0}$ it is a diffeomorphism, and it gives coordinates centred at $\mathbf{p}$ in which the radial geodesics are the coordinate lines. In these coordinates the first fundamental form is as simple as it can be.

## Definition

::: definition def:geo-exponential-map (Exponential map)
Let $\mathbf{p} \in S$. For $\mathbf{w} \in T_{\mathbf{p}}S$ such that the geodesic $\boldsymbol{\gamma}_{\mathbf{w}}$ with $\boldsymbol{\gamma}_{\mathbf{w}}(0) = \mathbf{p}$ and $\boldsymbol{\gamma}_{\mathbf{w}}'(0) = \mathbf{w}$ is defined on $[0, 1]$, the **exponential map** at $\mathbf{p}$ is
$$ \exp_{\mathbf{p}}(\mathbf{w}) = \boldsymbol{\gamma}_{\mathbf{w}}(1) . $$ {#eq:geo-exp}
:::

By part 4 of @thm:geo-existence, $\exp_{\mathbf{p}}(t\mathbf{w}) = \boldsymbol{\gamma}_{t\mathbf{w}}(1) = \boldsymbol{\gamma}_{\mathbf{w}}(t)$. So the image of the segment from $\mathbf{0}$ to $\mathbf{w}$ is the geodesic from $\mathbf{p}$ with the initial velocity $\mathbf{w}$, up to the time $1$. Its length is $\lVert \mathbf{w} \rVert$, since the geodesic has the constant speed $\lVert \mathbf{w} \rVert$. The map lays the tangent plane on the surface without stretching the radial lines.

The map is defined on a ball about $\mathbf{0}$. Let $V$, $\delta$ and $\varepsilon$ be as in part 3 of @thm:geo-existence, for the point $\mathbf{p}$. If $\lVert \mathbf{w} \rVert < \delta\varepsilon/2$, then $\mathbf{w} = (\varepsilon/2)\,\mathbf{w}_1$ with $\lVert \mathbf{w}_1 \rVert < \delta$, and $\boldsymbol{\gamma}_{\mathbf{w}}(t) = \boldsymbol{\gamma}_{\mathbf{w}_1}(\varepsilon t/2)$ is defined for $\lvert t \rvert < 2$. So $\exp_{\mathbf{p}}$ is defined on the ball $B_{\delta\varepsilon/2}(\mathbf{0})$ of $T_{\mathbf{p}}S$, and by part 3 it is smooth there. On the plane $\exp_{\mathbf{p}}(\mathbf{w}) = \mathbf{p} + \mathbf{w}$ on all of $T_{\mathbf{p}}S$. On the unit sphere @prop:geo-sphere gives, for $\mathbf{w} \ne \mathbf{0}$,
$$ \exp_{\mathbf{p}}(\mathbf{w}) = \cos\lVert \mathbf{w} \rVert\,\mathbf{p} + \sin\lVert \mathbf{w} \rVert\,\frac{\mathbf{w}}{\lVert \mathbf{w} \rVert} . $$ {#eq:geo-exp-sphere}
This is defined on all of $T_{\mathbf{p}}S^2$. It maps the open ball of radius $\pi$ one to one onto the sphere without the point $-\mathbf{p}$, and it maps the whole circle $\lVert \mathbf{w} \rVert = \pi$ to $-\mathbf{p}$.

::: figure fig:geo-exponential {fig=g3-geo-exponential width=1.0}
The exponential map of the unit sphere at the north pole $\mathbf{p}$. Right: the tangent plane $T_{\mathbf{p}}S^2$ with rays from $\mathbf{0}$ and the circles of radius $0.6$, $1.2$, $1.8$ and $2.4$. The dashed circle has radius $\pi$. Left: their images under $\exp_{\mathbf{p}}$, the meridians and the circles of latitude of length $2\pi\sin r$. The whole dashed circle goes to the south pole. The computer checked @eq:geo-exp-sphere against the geodesics of @alg:geo-integrate to $10^{-9}$, and the lengths $2\pi\sin r$ to $10^{-4}$.
:::

::: theorem thm:geo-exp-diffeo (The exponential map is a local diffeomorphism)
The differential of $\exp_{\mathbf{p}}$ at $\mathbf{0}$ is the identity of $T_{\mathbf{p}}S$. There is $\varepsilon > 0$ such that $\exp_{\mathbf{p}}$ maps the ball $B_\varepsilon(\mathbf{0})$ of $T_{\mathbf{p}}S$ diffeomorphically onto an open set of $S$.
:::

::: proof
For $\mathbf{w} \in T_{\mathbf{p}}S$, the curve $t \mapsto t\mathbf{w}$ has the velocity $\mathbf{w}$ at $t = 0$, and its image $\exp_{\mathbf{p}}(t\mathbf{w}) = \boldsymbol{\gamma}_{\mathbf{w}}(t)$ has the velocity $\mathbf{w}$. So $d(\exp_{\mathbf{p}})_{\mathbf{0}}(\mathbf{w}) = \mathbf{w}$. The plane $T_{\mathbf{p}}S$ is a regular surface, and the identity is an isomorphism. By the inverse function theorem on surfaces (@thm:rsf-inverse-function), $\exp_{\mathbf{p}}$ maps an open set $W \ni \mathbf{0}$ diffeomorphically onto an open set of $S$. Choose $\varepsilon$ with $B_\varepsilon(\mathbf{0}) \subseteq W$. For an abstract surface, use the inverse function theorem of N2 in the chart.
:::

## Normal neighbourhoods and polar coordinates

::: definition def:geo-normal-neighbourhood (Normal neighbourhood and geodesic circle)
If $\exp_{\mathbf{p}}$ maps $B_\varepsilon(\mathbf{0})$ diffeomorphically onto an open set $V$, then $V$ is a **normal neighbourhood** of $\mathbf{p}$, of radius $\varepsilon$. For $0 < r < \varepsilon$, the image of the circle $\lVert \mathbf{w} \rVert = r$ is the **geodesic circle** of radius $r$ about $\mathbf{p}$, and the curves $t \mapsto \exp_{\mathbf{p}}(t\mathbf{v})$ with $\lVert \mathbf{v} \rVert = 1$ and $0 \le t < \varepsilon$ are the **radial geodesics**.
:::

On the sphere each $\varepsilon \le \pi$ gives a normal neighbourhood, and the geodesic circles about the north pole are the circles of latitude. On the cylinder of @prop:geo-cylinder, $\exp_{\mathbf{p}}$ is the unrolling map after a translation of the plane. It is one to one on $B_\varepsilon(\mathbf{0})$ exactly when no two points of the ball differ by $(2\pi, 0)$, that is when $\varepsilon \le \pi$. A geodesic circle of radius $r > \pi$ about $\mathbf{p}$ on the cylinder would overlap itself.

Polar coordinates in the tangent plane give coordinates on the normal neighbourhood. Let $\mathbf{e}_1$, $\mathbf{e}_2$ be an orthonormal basis of $T_{\mathbf{p}}S$.

::: definition def:geo-polar-coordinates (Geodesic polar coordinates)
Let $V$ be a normal neighbourhood of $\mathbf{p}$ of radius $\varepsilon$. The **geodesic polar coordinates** about $\mathbf{p}$ are given by
$$ \mathbf{x}(\rho, \theta) = \exp_{\mathbf{p}}(\rho\cos\theta\,\mathbf{e}_1 + \rho\sin\theta\,\mathbf{e}_2) , \qquad 0 < \rho < \varepsilon . $$ {#eq:geo-polar}
On each set $0 < \rho < \varepsilon$, $\theta_0 < \theta < \theta_0 + 2\pi$, the map $\mathbf{x}$ is a chart. Its image is $V$ without $\mathbf{p}$ and without the radial geodesic in the direction $\theta_0$.
:::

The chart property holds because $\mathbf{x}$ is the composition of the polar coordinates of the plane, a diffeomorphism of this set onto the ball $B_\varepsilon(\mathbf{0})$ without a radius, with the diffeomorphism $\exp_{\mathbf{p}}$. The $\rho$-lines are the radial geodesics with unit speed, and the $\theta$-lines are the geodesic circles. The point $\mathbf{p}$ itself is not in the image, since the polar coordinates of the plane fail at $\mathbf{0}$.

The next theorem is Gauss's. It says that the radial geodesics cross the geodesic circles at right angles. @fig:geo-gauss-lemma shows this on a saddle, where the circles are not round in space.

::: theorem thm:geo-gauss-lemma (The lemma of Gauss)
In geodesic polar coordinates $E = 1$ and $F = 0$, so the first fundamental form is
$$ ds^2 = d\rho^2 + G(\rho, \theta)\,d\theta^2 . $$ {#eq:geo-polar-metric}
:::

::: proof
For fixed $\theta$, the curve $\rho \mapsto \mathbf{x}(\rho, \theta)$ is the geodesic with the unit initial velocity $\cos\theta\,\mathbf{e}_1 + \sin\theta\,\mathbf{e}_2$. So $E = \langle \mathbf{x}_\rho, \mathbf{x}_\rho \rangle = 1$, and $\mathbf{x}_{\rho\rho}$ is normal to $S$. Then
$$ F_\rho = \langle \mathbf{x}_{\rho\rho}, \mathbf{x}_\theta \rangle + \langle \mathbf{x}_\rho, \mathbf{x}_{\theta\rho} \rangle = 0 + \tfrac12\,\frac{\partial}{\partial\theta}\langle \mathbf{x}_\rho, \mathbf{x}_\rho \rangle = \tfrac12\,E_\theta = 0 . $$
So $F$ does not depend on $\rho$. Now let $\rho \to 0$ with $\theta$ fixed. By the chain rule, $\mathbf{x}_\theta = d(\exp_{\mathbf{p}})_{\mathbf{w}}\big(\rho(-\sin\theta\,\mathbf{e}_1 + \cos\theta\,\mathbf{e}_2)\big)$ with $\mathbf{w} = \rho\cos\theta\,\mathbf{e}_1 + \rho\sin\theta\,\mathbf{e}_2$. The differential is continuous in $\mathbf{w}$, so it is bounded near $\mathbf{0}$, and $\mathbf{x}_\theta \to \mathbf{0}$. Since $\lVert \mathbf{x}_\rho \rVert = 1$, we get $F = \langle \mathbf{x}_\rho, \mathbf{x}_\theta \rangle \to 0$. A function of $\theta$ alone with the limit $0$ is $0$.
:::

On an abstract surface the same proof works with the covariant derivatives in place of $\mathbf{x}_{\rho\rho}$ and $\mathbf{x}_{\theta\rho}$. The first term is $0$ by @eq:geo-geodesic, and the second uses the rule @eq:geo-covariant-rules and the symmetry $\Gamma^k_{ij} = \Gamma^k_{ji}$, which makes the covariant derivative of $\mathbf{x}_\theta$ along a $\rho$-line equal to that of $\mathbf{x}_\rho$ along a $\theta$-line.

::: figure fig:geo-gauss-lemma {fig=g3-geo-gauss-lemma width=0.75}
Geodesic polar coordinates on the saddle $z = 0.4(x^2 - y^2)$ about the origin: sixteen radial geodesics of length $1.5$, and the geodesic circles of radius $0.5$, $1.0$ and $1.5$. They cross at right angles, as @thm:geo-gauss-lemma says, although the circles rise and fall in space. The computer found the geodesics by @alg:geo-integrate and checked the right angles to $10^{-6}$.
:::

The function $G$ holds all the information about the surface near $\mathbf{p}$. The geodesic circle of radius $r$ has the length
$$ C(r) = \int_0^{2\pi} \sqrt{G(r, \theta)}\,d\theta , $$ {#eq:geo-circle-length}
and @sec:geo-polar-curvature shows that $\sqrt{G}$ satisfies a differential equation in $\rho$ with the Gauss curvature as its coefficient. On the sphere about the north pole, $\rho$ is the distance $\pi/2 - v$ from the pole along a meridian and $\theta$ is the longitude, so $\sqrt{G} = \sin\rho$ and $C(r) = 2\pi\sin r$.

::: check chk:geo-exponential
1. What is $\exp_{\mathbf{p}}$ for the plane, and what are the geodesic polar coordinates?
2. On the unit sphere, find $\exp_{\mathbf{p}}(\mathbf{w})$ for $\mathbf{p} = (0, 0, 1)$ and $\mathbf{w} = (\pi/2, 0, 0)$, and for $\mathbf{w} = (2\pi, 0, 0)$.
3. On the cylinder, the point $\mathbf{p}$ and a point $\mathbf{q}$ on the opposite side at the same height are at the distance $\pi$ along the circle. Through how many radial geodesics from $\mathbf{p}$ of length $\pi$ is $\mathbf{q}$ reached?
:::
