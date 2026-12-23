---
title: Horocycles and tilings
---

In the Euclidean plane the circles of a large radius look like lines, and the curves at a fixed distance from a line are lines. In the hyperbolic plane neither is true. Each gives a new kind of curve, and each is a Euclidean circle in the models.

## Horocycles and equidistant curves

::: definition def:pdh-horocycle (Horocycle) {lean="none: the definition uses connected curves that meet lines at right angles, which this library has not defined yet"}
Let $p$ be an ideal point. A **horocycle** with the centre $p$ is a connected curve that meets each line with the end $p$ at a right angle.
:::

In $\mathbb{U}$ with $p = \infty$, the lines with the end $p$ are the vertical half-lines, so a horocycle has a horizontal tangent at each point and is a line $\operatorname{Im} z = c$. A Möbius isometry that moves $\infty$ to a real point $p$ sends this line to a circle through $p$ that touches the real axis there. In $\mathbb{D}$ the horocycles are the circles inside $\mathbb{D}$ that touch the unit circle, as in @fig:pdh-horocycles. The circle with the lowest point $i$ and the Euclidean radius $\rho$ is a hyperbolic circle, and as $\rho$ grows it tends to the horocycle $\operatorname{Im} z = 1$. So a horocycle is a circle with its centre at infinity. The parabolic isometries $z \mapsto z + t$ (@def:hyb-parabolic) move each horocycle $\operatorname{Im} z = c$ along itself, as the rotations about a point move each circle about that point along itself. The arc of $\operatorname{Im} z = c$ from $x_1 + ic$ to $x_2 + ic$ has the length $|x_2 - x_1|/c$, so two lines with the end $\infty$ come closer as they go up, and their distance tends to $0$, as in @def:hyb-limiting-parallel.

::: definition def:pdh-equidistant (Equidistant curve) {lean="none: the definition uses the distance from a point to a line, which this library has not defined yet"}
Let $\ell$ be a line and $h > 0$. An **equidistant curve** of $\ell$ is the set of the points on one side of $\ell$ whose distance from $\ell$ is $h$. The distance from $z$ to $\ell$ is the least distance from $z$ to a point of $\ell$.
:::

Take $\ell$ to be the imaginary axis of $\mathbb{U}$, and $z = s e^{i\varphi}$ with $0 < \varphi < \pi/2$. The isometry $z \mapsto z/s$ keeps $\ell$, so we can take $s = 1$. For a point $iy$ of $\ell$,
$$\cosh d(e^{i\varphi}, iy) = 1 + \frac{\cos^2 \varphi + (y - \sin \varphi)^2}{2 y \sin \varphi} = \frac{1 + y^2}{2 y \sin \varphi} \ \ge\ \frac{1}{\sin \varphi},$$
with equality at $y = 1$. So the distance from $s e^{i\varphi}$ to $\ell$ is $h$ with $\cosh h = 1/\sin \varphi$, and the equidistant curves of $\ell$ are the rays $\arg z = \varphi$ from $0$. They have the same ends as $\ell$ but are not lines, since they do not meet the real axis at a right angle. In $\mathbb{D}$ the equidistant curves of a diameter are the arcs of circles through its two ends.

::: figure fig:pdh-horocycles {fig=g2-pdh-horocycles width=0.5}
Horocycles with the centre $1$ (circles that touch the unit circle at $1$) and equidistant curves of the diameter from $-i$ to $i$ (accent), which are arcs through $\pm i$.
:::

## Ideal triangles

::: definition def:pdh-ideal-triangle (Ideal triangle)
An **ideal triangle** has three ideal points as its vertices and the three lines that join them as its sides. @fig:pdh-ideal shows one in $\mathbb{U}$.
:::

::: lean def:pdh-ideal-triangle
:::

::: proposition prop:pdh-ideal-area (Ideal triangles) {lean="none: the proof needs the area of a triangle as its defect, which this library has not stated yet"}
All ideal triangles are congruent, and each has the area $\pi$.
:::

::: proof
Let $p$, $q$, $r$ be the vertices in $\mathbb{U}$. The map $T(z) = (z, q; p, r)$ of the proof of @prop:pdh-three-points sends $p$, $q$, $r$ to $0$, $1$, $\infty$, and by @lem:pmap-cross-ratio-coordinates it is $z \mapsto (az + b)/(cz + d)$ with real $a$, $b$, $c$, $d$. If $ad - bc > 0$, $T$ is an isometry. If $ad - bc < 0$, the map $z \mapsto T(\overline{z})$ is an isometry (@thm:pdh-half-plane-isometries), and it agrees with $T$ on the real line. In both cases an isometry maps the triangle onto the ideal triangle with the vertices $0$, $1$, $\infty$. Its area is $\pi$ by @thm:pdh-area-defect.
:::

::: figure fig:pdh-ideal {fig=g2-pdh-ideal width=0.62}
The ideal triangle with the vertices $-1$, $1$ and $\infty$ in $\mathbb{U}$ (shaded). It reaches to infinity, but its area is $\int_{-1}^{1} dx / \sqrt{1 - x^2} = \pi$.
:::

An ideal triangle has no angles to make smaller, so $\pi$ is the largest area of a triangle.

## Regular tilings

::: definition def:pdh-regular-tiling (Regular tiling) {lean="none: the definition uses convex polygons that tile the hyperbolic plane, which this library has not defined yet"}
A **regular tiling** $\{p, q\}$ of the hyperbolic plane is a family of congruent convex polygons that cover the plane. Each has $p$ equal sides and $p$ equal angles, two of them meet in nothing, in a common vertex or in a common side, and $q$ of them meet at each vertex.
:::

::: theorem thm:pdh-tilings (The regular tilings) {lean="none: the statement uses regular tilings, which this library has not defined yet"}
For $p, q \ge 3$ there is a regular tiling $\{p, q\}$ of the hyperbolic plane exactly when
$$\frac{1}{p} + \frac{1}{q} < \frac{1}{2}.$$
Its tiles have the area $(p - 2)\pi - 2\pi p / q$, and the distance $R$ from the centre of a tile to its vertices has $\cosh R = \cot(\pi/p) \cot(\pi/q)$.
:::

::: proof
The $q$ angles at a vertex are equal and add up to $2\pi$, so each angle of a tile is $2\pi/q$. Cut a tile into $p - 2$ triangles by the diagonals from one vertex. The angles of the triangles make up the angles of the tile, so by @thm:pdh-area-defect
$$\operatorname{area} = (p - 2)\pi - p \cdot \frac{2\pi}{q},$$
and this is positive exactly when $1/p + 1/q < 1/2$.

Conversely, let $1/p + 1/q < 1/2$. Then $\pi/p + \pi/q < \pi/2$, so $\tan(\pi/p) \tan(\pi/q) < 1$, and there is an $R > 0$ with $\cosh R = \cot(\pi/p) \cot(\pi/q)$. Put $p$ points $V_k = \tanh(R/2) e^{2\pi i k/p}$ in $\mathbb{D}$, at the distance $R$ from $0$, and join them in order by segments. Let $M$ be the midpoint of $V_0 V_1$. The reflection in the line $OM$ swaps $V_0$ and $V_1$, so the triangle $O M V_0$ has a right angle at $M$, and its angle at $O$ is $\pi/p$. Let $\theta$ be its angle at $V_0$. The law of cosines for angles (@thm:hyb-dual-law-cosines), with the right angle opposite the side $O V_0$, gives
$$0 = -\cos \frac{\pi}{p} \cos \theta + \sin \frac{\pi}{p} \sin \theta \cosh R,$$
so $\cot \theta = \tan(\pi/p) \cosh R = \cot(\pi/q)$, and $\theta = \pi/q$. So the polygon has the angles $2\pi/q$. The rotations about $0$ by $2\pi/p$ and the reflections in its sides generate a group of isometries. Poincaré's polygon theorem [@poincare1882; @ratcliffe2019] shows that the images of the polygon under this group cover $\mathbb{D}$ and meet only in sides and vertices. We do not prove that theorem here. @fig:pdh-opening shows the case $\{7, 3\}$.
:::

For $\{7, 3\}$ the formula gives $\cosh R = \cot(\pi/7) \cot(\pi/3) \approx 1.199$, so $R \approx 0.621$ and the vertices lie on $|z| = \tanh(R/2) \approx 0.301$. Each tile has the area $5\pi - 14\pi/3 = \pi/3$. In the plane the same angle count gives $1/p + 1/q = 1/2$ and the three tilings $\{3, 6\}$, $\{4, 4\}$ and $\{6, 3\}$.

## The modular tiling {#sec:pdh-complex link=N5}

Complex analysis uses the half-plane with a group of maps that has integer entries. Let $\Delta$ be the triangle of $\mathbb{U}$ with the vertices $i$, $\omega = e^{i\pi/3}$ and $\infty$. Its sides lie on the lines $\operatorname{Re} z = 0$, $\operatorname{Re} z = 1/2$ and $|z| = 1$, and its angles are $\pi/2$ at $i$, $\pi/3$ at $\omega$ and $0$ at $\infty$. By @thm:pdh-area-defect its area is $\pi - \pi/2 - \pi/3 = \pi/6$. The reflections in its sides are
$$s_1(z) = -\overline{z}, \qquad s_2(z) = 1 - \overline{z}, \qquad s_3(z) = 1/\overline{z}.$$
The products $s_2 s_1(z) = z + 1$ and $s_3 s_1(z) = -1/z$ have integer matrices of determinant $1$, and they generate the action of the modular group of @def:ell-modular-group, acting on $\mathbb{U}$ by Möbius maps (@def:conf-mobius). The images of $\Delta$ under the group generated by $s_1$, $s_2$, $s_3$ tile $\mathbb{U}$, as in @fig:pdh-modular. The union of $\Delta$ and $s_1(\Delta)$ is the fundamental domain of @prop:ell-fundamental-domain, of area $\pi/3$.

::: figure fig:pdh-modular {fig=g2-pdh-modular width=0.9}
The tiling of $\mathbb{U}$ by the triangle $\Delta$ with the angles $\pi/2$, $\pi/3$ and $0$ (accent) and its images under reflections in the sides. Each tile has the area $\pi/6$.
:::

The holomorphic bijections of $\mathbb{D}$ are the maps of @thm:conf-disc-automorphisms, which are the isometries of @thm:pdh-disc-isometries that keep the orientation. The distance of @def:conf-hyperbolic-distance is our distance, since $d(z, w) = d(0, \varphi_w(z)) = 2 \operatorname{artanh} |\varphi_w(z)|$. The Schwarz-Pick lemma (@thm:conf-schwarz-pick) then says that a holomorphic map of $\mathbb{D}$ into itself does not increase the hyperbolic distance.

::: check chk:pdh-tilings
1. Find the horocycle of $\mathbb{U}$ with the centre $0$ that passes through $i$.
2. Which of $\{3, 7\}$, $\{4, 4\}$, $\{5, 4\}$ and $\{3, 6\}$ are hyperbolic tilings? Give the tile area of each one that is.
3. Show that $s_3 s_2$ has order $3$.
:::
