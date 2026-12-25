---
title: Lines of curvature and asymptotic curves
---

At each point the shape operator singles out its principal directions and, where the normal curvature changes sign, the directions with $k_n = 0$. Curves that follow these directions from point to point form nets on the surface. The determinant of $W_{\mathbf{p}}$ sorts the points into four kinds, and Dupin's conic shows each kind as a picture in the tangent plane.

## Lines of curvature

::: definition def:gmap-line-of-curvature (Line of curvature)
A regular connected curve on $S$ is a **line of curvature** when its tangent at each point is a principal direction.
:::

::: lean def:gmap-line-of-curvature
:::

Each curve on a plane or a sphere is a line of curvature, since all directions there are principal. On the cylinder the lines of curvature are the rulings and the circles of latitude, and @exr:gmap-revolution-lines shows that the meridians and the parallels of each surface of revolution are lines of curvature. Rodrigues found a test that does not mention the principal directions.

::: theorem thm:gmap-rodrigues (Rodrigues)
A regular curve $\boldsymbol{\alpha}$ on $S$ is a line of curvature if and only if
$$ (\mathbf{N} \circ \boldsymbol{\alpha})'(t) = \lambda(t)\, \boldsymbol{\alpha}'(t) $$
for a function $\lambda$. Then $-\lambda(t)$ is the principal curvature in the direction $\boldsymbol{\alpha}'(t)$.
:::

::: lean thm:gmap-rodrigues
:::

The proof is @exr:gmap-rodrigues-proof. Along a line of curvature the normal lines of the surface at nearby points meet to first order (@exr:gmap-rodrigues-proof). Near a point that is not an umbilic, the two principal directions are smooth fields of orthogonal lines. So the surface carries two families of lines of curvature that cross at right angles, as on the ellipsoid of @fig:gmap-lines-curvature. At an umbilic the families meet in a singular pattern.

::: figure fig:gmap-lines-curvature {fig=g3-gmap-lines-curvature width=0.62}
The lines of curvature of the ellipsoid with the semi-axes $1.5$, $1.1$ and $0.7$. They are the curves on which one ellipsoidal coordinate is constant. The two families cross at right angles, and they turn around the four umbilics, marked as dots, in the plane of the longest and the shortest axis.
:::

## Asymptotic directions and curves

::: definition def:gmap-asymptotic (Asymptotic directions and curves)
A unit vector $\mathbf{T} \in T_{\mathbf{p}}S$ is an **asymptotic direction** of $S$ at $\mathbf{p}$ when $II_{\mathbf{p}}(\mathbf{T}) = 0$. A regular connected curve on $S$ is an **asymptotic curve** when its tangent at each point is an asymptotic direction.
:::

::: lean def:gmap-asymptotic
:::

::: proposition prop:gmap-asymptotic (Asymptotic directions)
Let $k_1 \ge k_2$ be the principal curvatures at $\mathbf{p}$ with the principal directions $\mathbf{e}_1$, $\mathbf{e}_2$.

1. If $k_1 k_2 > 0$ there is no asymptotic direction at $\mathbf{p}$. If $k_1 k_2 < 0$ there are two lines of them, at the angles $\pm\theta_0$ from $\mathbf{e}_1$ with $\tan^2\theta_0 = -k_1/k_2$, and the principal directions bisect the angles between them. If exactly one of $k_1$, $k_2$ is $0$, its principal direction is the only asymptotic line, and if $k_1 = k_2 = 0$ all directions are asymptotic.
2. A regular curve on $S$ is an asymptotic curve if and only if $\langle \boldsymbol{\alpha}'', \mathbf{N} \rangle = 0$ at each point. Where its curvature is not $0$, this says that its osculating plane is the tangent plane of $S$. Each segment of a straight line on $S$ is an asymptotic curve.
:::

::: proof
Part 1 is @eq:gmap-euler: $k_1\cos^2\theta + k_2\sin^2\theta = 0$ has no solution when $k_1$ and $k_2$ have the same sign, and otherwise it means $\tan^2\theta = -k_1/k_2$. For part 2, the normal curvature of the curve is $II(\mathbf{T})$ by @eq:gmap-kn-second, and in an arc length parameter it is $\langle \boldsymbol{\alpha}'', \mathbf{N} \rangle = \kappa\cos\theta$. Where $\kappa \ne 0$ it vanishes exactly when the principal normal $\mathbf{n}$ lies in $T_{\mathbf{p}}S$, that is when the plane of $\mathbf{T}$ and $\mathbf{n}$ is $T_{\mathbf{p}}S$. A segment of a line has $\boldsymbol{\alpha}'' = \mathbf{0}$.
:::

::: lean prop:gmap-asymptotic
:::

So the rulings of the saddle $z = xy$, of the hyperbolic paraboloid and of the hyperboloid of one sheet (@prop:rsf-hyperboloid-ruled) are asymptotic curves. On $z = xy$ the chart $(x, y, xy)$ has $\mathbf{x}_{xx} = \mathbf{x}_{yy} = \mathbf{0}$, so $e = g = 0$ at each point, and the asymptotic curves are exactly the two families of rulings. @fig:gmap-asymptotic shows them, and next to them the asymptotic curves of the inner half of a torus, which are not straight.

::: figure fig:gmap-asymptotic {fig=g3-gmap-asymptotic width=1.0}
Left: the saddle $z = xy$ and its asymptotic curves, the lines $x = \text{const}$ and $y = \text{const}$. Right: the torus with $A = 2$ and $R = 0.8$ and the asymptotic curves of its inner half, which solve $du/dv = \pm\sqrt{R/(-\cos v\,(A + R\cos v))}$. They run between the top and the bottom circle and meet them tangentially. The outer half has no asymptotic directions.
:::

## Four kinds of points

The determinant of $W_{\mathbf{p}}$ is $k_1 k_2$. When the orientation changes, $W_{\mathbf{p}}$ changes sign, and the determinant of a $2 \times 2$ matrix does not. So the sign of $k_1 k_2$ belongs to the surface.

::: definition def:gmap-point-types (Elliptic, hyperbolic, parabolic and planar points)
A point $\mathbf{p}$ of $S$ is an **elliptic point** when $\det W_{\mathbf{p}} > 0$, a **hyperbolic point** when $\det W_{\mathbf{p}} < 0$, a **parabolic point** when $\det W_{\mathbf{p}} = 0$ and $W_{\mathbf{p}} \ne 0$, and a **planar point** when $W_{\mathbf{p}} = 0$.
:::

::: lean def:gmap-point-types
:::

All points of a sphere are elliptic, and so is the vertex of the paraboloid. The origin of the saddle $z = xy$ is hyperbolic. All points of a cylinder are parabolic, and all points of a plane are planar. By @prop:gmap-height a planar point is one where the surface agrees with its tangent plane to second order. A planar point need not lie on a plane: the monkey saddle $z = x^3 - 3xy^2$ of @fig:gmap-monkey has all second derivatives $0$ at the origin. Its Hessian at $(r\cos\phi, r\sin\phi)$ has the determinant $-36 r^2$, so all its other points are hyperbolic.

::: figure fig:gmap-monkey {fig=g3-gmap-monkey width=0.9}
The monkey saddle $z = x^3 - 3xy^2 = r^3\cos 3\phi$, with a planar point at the origin. Left: the surface with the three lines through the origin on which $z = 0$. Right: its level curves $z = \pm 0.1, \pm 0.3, \pm 0.6$ (solid for $z > 0$, dashed for $z < 0$), in six sectors of alternating sign.
:::

The four kinds of points come with four pictures of the second fundamental form.

## Dupin's indicatrix

::: definition def:gmap-dupin (Dupin's indicatrix)
The **Dupin indicatrix** of $S$ at $\mathbf{p}$ is the set of $\mathbf{w} \in T_{\mathbf{p}}S$ with $II_{\mathbf{p}}(\mathbf{w}) = \pm 1$.
:::

::: lean def:gmap-dupin
:::

::: proposition prop:gmap-dupin (The shape of the indicatrix) {lean="none: this library has only the planar point and the distances on the rays, not the shapes of parts 1 to 3"}
Write $\mathbf{w} = \xi\,\mathbf{e}_1 + \eta\,\mathbf{e}_2$ in principal directions. Then the indicatrix is the set $k_1\xi^2 + k_2\eta^2 = \pm 1$, and:

1. at an elliptic point it is an ellipse with the semi-axes $1/\sqrt{\lvert k_1 \rvert}$ and $1/\sqrt{\lvert k_2 \rvert}$ along the principal directions;
2. at a hyperbolic point it is a pair of conjugate hyperbolas, whose common asymptotes are the asymptotic directions;
3. at a parabolic point it is a pair of parallel lines, parallel to the asymptotic direction;
4. at a planar point it is empty.

For a unit vector $\mathbf{T}$ with $k_n(\mathbf{T}) \ne 0$, the indicatrix meets the ray of $\mathbf{T}$ at the distance $1/\sqrt{\lvert k_n(\mathbf{T}) \rvert}$ from $\mathbf{0}$, and the ray misses it when $k_n(\mathbf{T}) = 0$.
:::

::: proof
By @thm:gmap-euler, $II(\xi\mathbf{e}_1 + \eta\mathbf{e}_2) = k_1\xi^2 + k_2\eta^2$. At an elliptic point $k_1$ and $k_2$ have one sign, so one of the two equations has no solution and the other is an ellipse. At a hyperbolic point the two equations give hyperbolas with the asymptotes $k_1\xi^2 + k_2\eta^2 = 0$, the asymptotic directions of @prop:gmap-asymptotic. At a parabolic point, say $k_2 = 0 \ne k_1$, the set is $\xi = \pm 1/\sqrt{\lvert k_1 \rvert}$. At a planar point $II = 0$. Finally $II(r\mathbf{T}) = r^2 k_n(\mathbf{T})$, which is $\pm 1$ for $r = 1/\sqrt{\lvert k_n(\mathbf{T}) \rvert}$.
:::

The indicatrix has a direct meaning. By @eq:gmap-height, a plane parallel to $T_{\mathbf{p}}S$ at the small height $\varepsilon$ cuts $S$ near $\mathbf{p}$ in a curve close to the set $\frac12 II_{\mathbf{p}}(\mathbf{w}) = \varepsilon$. This is the indicatrix scaled by $\sqrt{2\lvert\varepsilon\rvert}$, the part with $+1$ when $\varepsilon > 0$ and the part with $-1$ when $\varepsilon < 0$. So the indicatrix is the shape of the thin slices of the surface parallel to its tangent plane, as in @fig:gmap-dupin.

::: figure fig:gmap-dupin {fig=g3-gmap-dupin width=1.0}
Dupin's indicatrix $k_1\xi^2 + k_2\eta^2 = \pm 1$ in principal coordinates. (a) An elliptic point with $k_1 = 2$, $k_2 = 1$. (b) A hyperbolic point with $k_1 = 1$, $k_2 = -2$, with the asymptotic directions dashed. (c) A parabolic point with $k_1 = 1$, $k_2 = 0$. (d) The planar point of the monkey saddle, where the indicatrix is empty and the cubic curves $x^3 - 3xy^2 = \pm 1$ describe the slices instead.
:::

::: check chk:gmap-lines
1. Find the asymptotic directions at a point with $k_1 = 3$ and $k_2 = -1$.
2. Classify the points of the graph $z = x^2 + y^3$.
:::
