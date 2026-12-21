---
title: Simple regions
---

The local Gauss-Bonnet theorem is about a region of a surface bounded by a closed curve with corners. This section fixes the kind of region and the angles at the corners, and it carries the theorem of turning tangents with corners (@thm:gpc-hopf-piecewise) from the plane to a chart.

## Curvilinear polygons

::: definition def:lgb-curvilinear-polygon (Curvilinear polygon)
Let $S$ be an oriented surface. A **curvilinear polygon** on $S$ is a continuous closed curve $\boldsymbol{\alpha} \colon [0, \ell] \to S$ with $\boldsymbol{\alpha}(s) \ne \boldsymbol{\alpha}(s')$ for $0 \le s < s' < \ell$, together with a partition $0 = s_0 < s_1 < \dots < s_k = \ell$ such that the restriction $\boldsymbol{\alpha}_i$ of $\boldsymbol{\alpha}$ to $[s_{i-1}, s_i]$ is of class $C^2$ with $\lVert \boldsymbol{\alpha}_i' \rVert = 1$, for each $i$. The points $\boldsymbol{\alpha}(s_i)$ are its [vertices]{.idx} and the curves $\boldsymbol{\alpha}_i$ are its [sides]{.idx}.
:::

::: lean def:lgb-curvilinear-polygon
:::

So the parameter is the arc length on each side. At the vertex $\boldsymbol{\alpha}(s_i)$ the curve arrives with the unit tangent $\mathbf{T}_i^- = \boldsymbol{\alpha}_i'(s_i)$ and leaves with $\mathbf{T}_i^+ = \boldsymbol{\alpha}_{i+1}'(s_i)$, where the side after the last one is the first one and $s_k$ stands for $s_0$. The vertex is a cusp when $\mathbf{T}_i^+ = -\mathbf{T}_i^-$.

::: definition def:lgb-exterior-angle (Exterior angle)
Let $\boldsymbol{\alpha}(s_i)$ be a vertex of a curvilinear polygon that is not a cusp. The **exterior angle of a curvilinear polygon** at this vertex is the number $\theta_i \in (-\pi, \pi)$ with
$$ \mathbf{T}_i^+ = \cos\theta_i \, \mathbf{T}_i^- + \sin\theta_i \, (\mathbf{N} \times \mathbf{T}_i^-) . $$ {#eq:lgb-exterior-angle}
:::

::: lean def:lgb-exterior-angle
:::

The number $\lvert \theta_i \rvert$ is the angle between $\mathbf{T}_i^-$ and $\mathbf{T}_i^+$, and $\theta_i > 0$ when the curve turns to the left at the vertex, toward $\mathbf{N} \times \mathbf{T}_i^-$. In the plane, with $\mathbf{N} = (0, 0, 1)$, the vector $\mathbf{N} \times \mathbf{T}$ is $\mathbf{T}$ turned by $\pi/2$ counterclockwise, and $\theta_i$ is the exterior angle $\varepsilon_i$ of @sec:gpc-turning-tangents. A vertex where the curve does not turn has $\theta_i = 0$, so we may add vertices to a polygon without a change in the sums below. The number $\pi - \theta_i \in (0, 2\pi)$ is the [interior angle]{.idx} at the vertex.

## Simple regions in a chart

::: definition def:lgb-simple-region (Simple region)
Let $\mathbf{x} \colon U \to S$ be a positive chart. Let $\boldsymbol{\beta}$ be a closed curve in $U$ such that $\boldsymbol{\alpha} = \mathbf{x} \circ \boldsymbol{\beta}$ is a curvilinear polygon with no cusps. Let $D$ be the union of $\boldsymbol{\beta}$ and its inside (@thm:jordan-curve), and suppose that $D \subseteq U$. Then $R = \mathbf{x}(D)$ is a **simple region** of $S$. If $\boldsymbol{\beta}$ runs counterclockwise, that is with $D$ on its left, then $\boldsymbol{\alpha}$ is the [positively oriented boundary]{.idx} of $R$.
:::

The condition $D \subseteq U$ matters. A latitude of the sphere is a closed curve in the chart of @ex:lgb-latitude, but the cap north of it contains the north pole, which this chart misses. The cap is a simple region all the same, in another chart. The stereographic chart of @prop:rsf-stereographic from the south pole contains the whole cap, and the inside of the latitude in this chart is a disc.

Since $\mathbf{x}$ is positive, its differential maps a positive basis of $\mathbb{R}^2$ to a basis $\mathbf{w}_1, \mathbf{w}_2$ of the tangent plane with $(\mathbf{w}_1 \times \mathbf{w}_2) \cdot \mathbf{N} > 0$. So if $\boldsymbol{\alpha}$ is the positively oriented boundary of $R$, the vector $\mathbf{N} \times \boldsymbol{\alpha}'$ points into $R$: seen from the side to which $\mathbf{N}$ points, the region lies on the left of its boundary. @fig:lgb-polygon shows a simple region with four vertices.

::: figure fig:lgb-polygon {fig=g3-lgb-polygon width=1.0}
(a) A closed curve $\boldsymbol{\beta}$ with four corners in the domain $U$ of a chart, run counterclockwise. (b) Its image $\boldsymbol{\alpha} = \mathbf{x} \circ \boldsymbol{\beta}$ on the surface $z = \frac14(u^2 - v^2)$, a curvilinear polygon that bounds a simple region. At each vertex the arrows give $\mathbf{T}_i^-$ and $\mathbf{T}_i^+$, and the arc marks the exterior angle $\theta_i$.
:::

## Turning tangents in a chart

Let $\boldsymbol{\alpha}$ be the positively oriented boundary of a simple region, with the frame $\mathbf{e}_1$, $\mathbf{e}_2$ of the chart. On each side $\boldsymbol{\alpha}_i$ let $\varphi_i$ be an angle of $\boldsymbol{\alpha}_i'$ against $\mathbf{e}_1$, as in @sec:lgb-angles. Then $\varphi_i(s_i) - \varphi_i(s_{i-1})$ is the angle by which the tangent turns against the frame along the side.

::: theorem thm:lgb-turning-tangents-patch (Turning tangents in a chart)
Let $\boldsymbol{\alpha}$ be the positively oriented boundary of a simple region in a positive chart, with the exterior angles $\theta_1, \dots, \theta_k$ and the angles $\varphi_i$ of its sides against $\mathbf{e}_1$. Then
$$ \sum_{i=1}^{k} \big( \varphi_i(s_i) - \varphi_i(s_{i-1}) \big) + \sum_{i=1}^{k} \theta_i = 2\pi . $$ {#eq:lgb-turning}
:::

::: proof
The idea is to deform the first fundamental form of the chart into the dot product of the plane, where @thm:gpc-hopf-piecewise applies, and to watch the left side of @eq:lgb-turning on the way.

For $0 \le \tau \le 1$ and $(u, v) \in U$ let $g_\tau$ be the inner product on $\mathbb{R}^2$ with the matrix
$$ (1 - \tau) \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} + \tau \begin{pmatrix} E & F \\ F & G \end{pmatrix} . $$
It is positive definite, since both matrices are. Let $\mathbf{f}_1$ be the multiple of $(1, 0)$ with length $1$ for $g_\tau$, and let $\mathbf{f}_2$ be the vector with length $1$ for $g_\tau$ that is orthogonal to $\mathbf{f}_1$ for $g_\tau$ and makes $\mathbf{f}_1$, $\mathbf{f}_2$ a positive basis of $\mathbb{R}^2$. These vectors depend continuously on $\tau$ and $(u, v)$. Measure the velocity of $\boldsymbol{\beta}$ in this frame: on the side $i$ let
$$ \mathbf{c}_i(\tau, s) = \frac{\big( g_\tau(\boldsymbol{\beta}', \mathbf{f}_1), \ g_\tau(\boldsymbol{\beta}', \mathbf{f}_2) \big)}{\sqrt{g_\tau(\boldsymbol{\beta}', \boldsymbol{\beta}')}} \in S^1 , $$
with $\mathbf{f}_1$, $\mathbf{f}_2$ and $g_\tau$ taken at $\boldsymbol{\beta}(s)$ and $\boldsymbol{\beta}' = \boldsymbol{\beta}_i'(s)$. This is continuous on the rectangle $[0, 1] \times [s_{i-1}, s_i]$, which is compact and convex. By @thm:gpc-lifting it has a continuous angle function $\varphi_i(\tau, s)$. At a vertex let $\theta_i(\tau) \in (-\pi, \pi)$ be the angle from $\mathbf{c}_i(\tau, s_i)$ to $\mathbf{c}_{i+1}(\tau, s_i)$. This is well defined, since the two vectors are never opposite: they are opposite exactly when $\boldsymbol{\beta}_{i+1}'(s_i)$ is a negative multiple of $\boldsymbol{\beta}_i'(s_i)$, a condition that does not involve $\tau$, and at $\tau = 1$ it would make the vertex a cusp. The angle of two unit vectors that are not opposite depends continuously on them, so $\theta_i$ is continuous. Let
$$ I(\tau) = \sum_{i=1}^{k} \big( \varphi_i(\tau, s_i) - \varphi_i(\tau, s_{i-1}) \big) + \sum_{i=1}^{k} \theta_i(\tau) . $$
This is a continuous function of $\tau$. It is a multiple of $2\pi$ for each $\tau$: the number $\varphi_i(\tau, s_i) + \theta_i(\tau)$ is an angle of $\mathbf{c}_{i+1}(\tau, s_i)$, so it differs from $\varphi_{i+1}(\tau, s_i)$ by a multiple of $2\pi$, and the sum telescopes from an angle of $\mathbf{c}_1(\tau, 0)$ to another angle of the same vector. A continuous function with values in $2\pi\mathbb{Z}$ on an interval is constant, so $I(0) = I(1)$.

At $\tau = 0$ the frame is the standard basis, $\mathbf{c}_i$ is the unit tangent of $\boldsymbol{\beta}$ in the plane, and $\theta_i(0)$ is its exterior angle. So $I(0)$ is the left side of @eq:gpc-hopf-piecewise for $\boldsymbol{\beta}$. It is $2\pi$, since $\boldsymbol{\beta}$ runs counterclockwise.

At $\tau = 1$ the inner product $g_1$ is the first fundamental form, so $d\mathbf{x}$ maps $(\mathbb{R}^2, g_1)$ onto the tangent plane with its dot product, and keeps lengths and angles. It maps $(1, 0)$ to $\mathbf{x}_u$, so it maps $\mathbf{f}_1$ to $\mathbf{e}_1$. It maps $\mathbf{f}_2$ to a unit vector at a right angle to $\mathbf{e}_1$, and, since the chart is positive, to the one with $\mathbf{e}_1 \times d\mathbf{x}(\mathbf{f}_2) = \mathbf{N}$, which is $\mathbf{e}_2$. So $\mathbf{c}_i(1, s) = (\boldsymbol{\alpha}' \cdot \mathbf{e}_1, \ \boldsymbol{\alpha}' \cdot \mathbf{e}_2)$, whose angle functions are the angles $\varphi_i$ of the theorem. In the frame $\mathbf{e}_1$, $\mathbf{e}_2$ the map $\mathbf{T} \mapsto \mathbf{N} \times \mathbf{T}$ is the turn by $\pi/2$, so $\theta_i(1)$ is the exterior angle of @def:lgb-exterior-angle. So $I(1)$ is the left side of @eq:lgb-turning, and it equals $I(0) = 2\pi$.
:::

The proof uses only the first fundamental form, through the inner products $g_\tau$. So the theorem is a statement about the angles of the surface: the turning of the tangent against a frame and the exterior angles add up to $2\pi$, however the surface bends.

::: check chk:lgb-simple-regions
1. A square of the plane is run clockwise. What are its exterior angles, and what is the left side of @eq:lgb-turning?
2. Why is the equator of the sphere, with the chart of @ex:lgb-latitude, not the boundary of a simple region in that chart?
3. A curvilinear polygon has three vertices with the interior angles $\frac{\pi}{2}$, $\frac{\pi}{2}$ and $\frac{\pi}{3}$. Find its exterior angles.
:::
