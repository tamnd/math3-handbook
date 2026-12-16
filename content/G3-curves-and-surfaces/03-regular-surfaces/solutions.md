---
title: Solutions
---

## Check yourself

::: answer chk:rsf-definition
1. The map $\mathbf{x}(u, v) = (u, v, 0)$ on $\mathbb{R}^2$ is smooth, its inverse is the restriction of the projection $(x, y, z) \mapsto (x, y)$, and $\mathbf{x}_u \times \mathbf{x}_v = \mathbf{e}_3 \ne \mathbf{0}$. The open sets of $\mathbb{R}^3$ that meet the plane in the open unit disc are the open sets $V$ with $V \cap \{ z = 0 \} = \{ x^2 + y^2 < 1, \ z = 0 \}$, for example the open unit ball and the solid cylinder $x^2 + y^2 < 1$.
2. Here $1 - z = \frac95$, so $\pi_{\mathbf{n}}(\mathbf{p}) = (0, \frac13)$. In @eq:rsf-stereo-inverse, $u = 0$ and $v = \frac13$ give $u^2 + v^2 + 1 = \frac{10}{9}$ and $\frac{9}{10}(0, \frac23, -\frac89) = (0, \frac35, -\frac45)$.
3. $\mathbf{x}_u \times \mathbf{x}_v = (3u^2, 0, 0) \times (0, 1, 0) = (0, 0, 3u^2)$, which is $\mathbf{0}$ on the line $u = 0$. So the condition on the differential fails there. The plane is still a regular surface, since the definition asks for some chart around each point, and $(u, v, 0)$ is one.
:::

::: answer chk:rsf-graphs-levels
1. $\nabla F = (2x, 2y, 0)$ is $\mathbf{0}$ only on the $z$-axis, where $F = 0 \ne 1$. So $1$ is a regular value, and the level set is the cylinder $x^2 + y^2 = 1$.
2. It is the graph $x = z^3$ over the $yz$-plane, which is regular by @thm:rsf-graph after the coordinates are renamed. It is also the level set $F = 0$ of $F = x - z^3$, with $\nabla F = (1, 0, -3z^2) \ne \mathbf{0}$.
3. $\nabla F = 2(x, y, -z)$ is $\mathbf{0}$ only at the origin, where $F = 0$. So each $c \ne 0$ is a regular value. For $c = 0$ the theorem says nothing, and the level set is the cone of @prop:rsf-cone.
:::

::: answer chk:rsf-change-of-parameters
1. The chart from the south pole has the inverse $\pi_{-\mathbf{n}}(x, y, z) = (x, y)/(1 + z)$. For $\mathbf{p} = \pi_{\mathbf{n}}^{-1}(u, v)$ with $r^2 = u^2 + v^2 > 0$ we get $1 + z = 2r^2/(r^2 + 1)$, so $\pi_{-\mathbf{n}}(\mathbf{p}) = \frac{(2u, 2v)}{r^2 + 1} \cdot \frac{r^2 + 1}{2r^2} = \frac{(u, v)}{r^2}$.
2. $f \circ \mathbf{x}(u, v) = (u^2 + v^2 - 1)/(u^2 + v^2 + 1)$, a quotient of polynomials whose denominator is at least $1$, so it is smooth. At $\mathbf{n}$ the chart from the south pole gives $(1 - r^2)/(1 + r^2)$, which is smooth too.
3. Continuity makes $\boldsymbol{\varphi}^{-1}(\mathbf{y}(V))$ open in $S_1$. So the local representation is defined on an open set of $\mathbb{R}^2$, where smoothness has a meaning.
:::

::: answer chk:rsf-tangent-plane
1. For $F = x^2 + y^2 - z^2$, $\nabla F(\mathbf{p}) = (2, 2, -2)$. By @cor:rsf-level-tangent, $T_{\mathbf{p}}S = \{ \mathbf{w} : w_1 + w_2 - w_3 = 0 \}$, and the affine tangent plane is $x + y - z = 1$.
2. $\boldsymbol{\varphi}$ is the restriction of the linear map $-I$, so $d\boldsymbol{\varphi}_{\mathbf{p}}(\mathbf{w}) = -\mathbf{w}$. It maps $T_{\mathbf{p}}S^2 = \mathbf{p}^\perp$ onto $T_{-\mathbf{p}}S^2 = \mathbf{p}^\perp$ and is invertible. By @thm:rsf-inverse-function, $\boldsymbol{\varphi}$ is a local diffeomorphism at each point. It is also a diffeomorphism, since it is its own inverse.
3. The chart $\mathbf{x}(u, v) = (u, v, f(u, v))$ has $\mathbf{x}_u = (1, 0, f_x)$ and $\mathbf{x}_v = (0, 1, f_y)$. By @thm:rsf-tangent-plane they span $T_{\mathbf{p}}S$.
:::

::: answer chk:rsf-orientation
1. $\mathbf{N}(x, y, z) = (x, y, 0)$. It is continuous, it has length $1$ on the cylinder, and it is $\nabla F / \lVert \nabla F \rVert$ for $F = x^2 + y^2$.
2. $\mathbf{x}_u \times \mathbf{x}_v = (1, 0, f_u) \times (0, 1, f_v) = (-f_u, -f_v, 1)$. Its third coordinate is positive, so the chart normal points up.
3. On a disc, which is path-connected, the sign in $\mathbf{N} = \pm\mathbf{N}_{\mathbf{x}}$ is the same at all points. On an open set with two pieces the sign can differ on them, and one swap of $u$ and $v$ does not fix both. The swap also maps a disc to a disc.
:::

::: answer chk:rsf-gallery
1. The chart is $\mathbf{x}(u, v) = (\cos v\cos u, \ \cos v\sin u, \ \sin v)$ with $-\pi/2 < v < \pi/2$, so that $f > 0$. It is @eq:rsf-spherical. The meridians are half great circles from the south pole to the north pole, without the poles. The parallels are the circles of latitude, with the radius $\cos v$ at the height $\sin v$.
2. $\mathbf{x}_t = (1, -v\sin t, v\cos t)$ and $\mathbf{x}_v = (0, \cos t, \sin t)$, so $\mathbf{x}_t \times \mathbf{x}_v = (-v, -\sin t, \cos t)$. Its length is $\sqrt{1 + v^2} \ge 1$, so the surface is regular everywhere.
3. Let $\boldsymbol{\beta}(s) = A(\cos(s/A), \sin(s/A), 0)$ and $u = s/A$. Then $\mathbf{N} = -(\cos u, \sin u, 0)$ and $\mathbf{B} = \mathbf{e}_3$, so @eq:rsf-tube gives $\big( (A - r\cos\theta)\cos u, \ (A - r\cos\theta)\sin u, \ r\sin\theta \big)$. The change $\theta \mapsto \pi - \theta$ turns this into @eq:surf-torus with $a = r$, $R = A$ and $v = \theta$.
:::

::: answer chk:rsf-numeric
1. The test says nothing between the grid points. The function $a$ can be $0$ at a point between them, and the test also says nothing about whether the chart is one to one. A proof needs a bound on the derivatives of $a$, or a computation by hand.
2. The data give the error $25.8/n^2$, for example $6.46 \cdot 10^{-4} \cdot 200^2 = 25.8$. It is below $10^{-6}$ for $n > 5100$, that is, for about $2n^2 \approx 5 \cdot 10^7$ cells. At this size rounding errors in the sum also start to matter.
:::

## Exercises

::: solution exr:rsf-ellipsoid
1. $\mathbf{x}_u = (-a\cos v\sin u, \ b\cos v\cos u, \ 0)$ and $\mathbf{x}_v = (-a\sin v\cos u, \ -b\sin v\sin u, \ c\cos v)$. The cross product has the coordinates $bc\cos^2 v\cos u$, $ac\cos^2 v\sin u$ and $ab\cos v\sin v$, which is the given vector. On $U$, $\cos v > 0$. The first two coordinates of the bracket are both $0$ only if $\cos v = 0$, so the bracket is not $\mathbf{0}$.
2. $L$ is linear and invertible, and it maps $S^2$ onto $E$. So $L \circ \mathbf{y}$ is smooth, its differential $L \circ d\mathbf{y}$ has rank $2$, and its inverse $\mathbf{y}^{-1} \circ L^{-1}$ is continuous. Its image $L(\mathbf{y}(V))$ is open in $E$, since $L^{-1}$ is continuous. The two stereographic charts composed with $L$ cover $E$ without $(0, 0, c)$ and without $(0, 0, -c)$.
:::

::: solution exr:rsf-graph-tangent
$f(1, 1) = -2$, $f_x = 3x^2 - 3y^2 = 0$ and $f_y = -6xy = -6$ at $(1, 1)$. The tangent plane is $z = -2 - 6(y - 1) = 4 - 6y$. By @chk:rsf-orientation the upward normal is $(-f_x, -f_y, 1) = (0, 6, 1)$, so the unit normals are $\pm(0, 6, 1)/\sqrt{37}$. At the origin $f_x = f_y = 0$, and the tangent plane is $z = 0$. The surface meets this plane in the three lines $x = 0$ and $x = \pm\sqrt3\,y$, since $f = x(x - \sqrt3 y)(x + \sqrt3 y)$.
:::

::: solution exr:rsf-level-normal
1. At $\mathbf{x}(u, v)$, $\rho = \sqrt{x^2 + y^2} = A + R\cos v > 0$ and $\rho - A = R\cos v$. So $\nabla F = 2\big( (\rho - A)x/\rho, \ (\rho - A)y/\rho, \ z \big) = 2R(\cos v\cos u, \ \cos v\sin u, \ \sin v)$. Its length is $2R \ne 0$, so $R^2$ is a regular value.
2. $\mathbf{x}_u = \rho\,(-\sin u, \cos u, 0)$ and $\mathbf{x}_v = R\,(-\sin v\cos u, \ -\sin v\sin u, \ \cos v)$. Their cross product is $R\rho\,(\cos v\cos u, \ \cos v\sin u, \ \sin v) = R(A + R\cos v)\,\nabla F/\lVert \nabla F \rVert$. The factor is positive, so the two unit normals are equal. Both point away from the core circle.
:::

::: solution exr:rsf-cylinder
1. $\mathbf{x}_u \times \mathbf{x}_v = (-\sin u, \cos u, 0) \times (0, 0, 1) = (\cos u, \sin u, 0) \ne \mathbf{0}$. The point $(\cos u, \sin u)$ fixes $u \in (0, 2\pi)$, so $\mathbf{x}$ is one to one. Its image is $C$ without the line $\{ (1, 0, z) \}$, which is open in $C$ since the line is closed. The inverse is $(\theta(x, y), z)$ with the angle function $\theta$ of @sec:rsf-definition, which is continuous. The chart $\mathbf{y}$ is the same with the cut along the line $\{ (-1, 0, z) \}$. The two images cover $C$.
2. The common part is $C$ without both lines. For $u \in (0, \pi)$, $\mathbf{h}(u, v) = (u, v)$, and for $u \in (\pi, 2\pi)$, $\mathbf{h}(u, v) = (u - 2\pi, v)$. In both pieces $D\mathbf{h} = I$, with determinant $1$.
3. $\mathbf{N}_{\mathbf{x}} = (\cos u, \sin u, 0) = (x, y, 0)$, which is the normal $\nabla F/\lVert \nabla F \rVert$ of $F = x^2 + y^2$ from @chk:rsf-orientation. The atlas $\{ \mathbf{x}, \mathbf{y} \}$ has the property of @thm:rsf-orientable-atlas, although the common part is not path-connected.
:::

::: solution exr:rsf-cone-tangent
1. $\mathbf{x}_t = v\,\mathbf{w}'$ and $\mathbf{x}_v = \mathbf{w}$, so $\mathbf{x}_t \times \mathbf{x}_v = v\,\mathbf{w}' \times \mathbf{w} \ne \mathbf{0}$ for $v > 0$. The tangent plane at $\mathbf{x}(t, v)$ is spanned by $\mathbf{w}(t)$ and $\mathbf{w}'(t)$, which do not depend on $v$.
2. $\mathbf{p} - \mathbf{a} = v\,\mathbf{w}(t)$ is in $T_{\mathbf{p}}S$, so $\mathbf{a} = \mathbf{p} - v\,\mathbf{w}(t)$ is in $\mathbf{p} + T_{\mathbf{p}}S$.
3. With $\mathbf{a} = \mathbf{0}$ and $\mathbf{w}(t) = (\cos t, \sin t, 1)$, we get $\mathbf{w} \times \mathbf{w}' = (-\cos t, -\sin t, 1) \ne \mathbf{0}$. For $F = x^2 + y^2 - z^2$, $\nabla F(\mathbf{p}) = 2(x, y, -z)$, and the affine tangent plane is $(\mathbf{q} - \mathbf{p}) \cdot (x, y, -z) = 0$. The point $\mathbf{q} = \mathbf{0}$ gives $-(x^2 + y^2 - z^2) = 0$, so it is on the plane. Along the ruling, $\nabla F(\lambda\mathbf{p}) = \lambda\nabla F(\mathbf{p})$ for $\lambda > 0$, so the plane is the same.
:::

::: solution exr:rsf-saddle-ruled
1. $(a + sd_1)(b + sd_2) = ab + sd_3$ for all $s$ means $d_1d_2 = 0$ and $d_3 = ad_2 + bd_1$. Up to a factor the solutions are $(1, 0, b)$ and $(0, 1, a)$. So there are exactly two lines through each point.
2. $\mathbf{x}(t, v) = (t, 0, 0) + v\,(0, 1, t) = (t, v, tv)$. Here $\boldsymbol{\alpha}' \times \mathbf{w} = (0, -t, 1)$ and $\mathbf{w}' \times \mathbf{w} = (-1, 0, 0)$, so @eq:rsf-ruled-normal is $(-v, -t, 1) \ne \mathbf{0}$. The second family is $(0, t, 0) + v\,(1, 0, t) = (v, t, tv)$, with $\boldsymbol{\alpha}' \times \mathbf{w} + v\,\mathbf{w}' \times \mathbf{w} = (t, v, -1) \ne \mathbf{0}$.
:::

::: solution exr:rsf-helix-tube
Let $c^2 = a^2 + b^2$. Then $\boldsymbol{\beta}' \times \boldsymbol{\beta}'' = (ab\sin t, -ab\cos t, a^2)$ has length $ac$, and $\det(\boldsymbol{\beta}', \boldsymbol{\beta}'', \boldsymbol{\beta}''') = a^2 b$. So $\kappa = ac/c^3 = a/c^2$ and $\tau = a^2b/(ac)^2 = b/c^2$. By @eq:rsf-tube-normal the tube is regular at each point when $r\kappa\cos\theta \ne 1$ for all $\theta$. This holds exactly when $r\kappa < 1$, that is, for $r < (a^2 + b^2)/a$. For $b = 0$ the helix is the circle of radius $a$, and the condition $r < a$ is the condition of the torus in @chk:rsf-gallery. The regular map can still meet itself, for example when $r$ is large compared with the distance $2\pi\lvert b \rvert$ between two turns.
:::

::: solution exr:rsf-torus-height
1. $h \circ \mathbf{x} = (A + R\cos v)\cos u$, with $\partial_u = -(A + R\cos v)\sin u$ and $\partial_v = -R\sin v\cos u$. By @prop:rsf-differential, $dh_{\mathbf{p}} = 0$ exactly when both are $0$. Since $A + R\cos v > 0$, $\sin u = 0$, so $\cos u = \pm 1$ and $\sin v = 0$. The four points have $u, v \in \{ 0, \pi \}$. The chart with $u \in (0, 2\pi)$ misses $u = 0$, but the same formula holds in the chart with $u \in (-\pi, \pi)$.
2. $dh_{\mathbf{p}}(\mathbf{w}) = w_1$ is $0$ on $T_{\mathbf{p}}S$ exactly when $T_{\mathbf{p}}S = \mathbf{e}_1^\perp$, that is, when $\mathbf{N} = \pm\mathbf{e}_1$. The four points are $(\pm(A + R), 0, 0)$ and $(\pm(A - R), 0, 0)$, with $h = \pm(A + R)$ and $\pm(A - R)$. The largest value is $A + R$ and the smallest is $-(A + R)$. At $(A - R, 0, 0)$, $h = (A - R)\cos u$ along the parallel has a maximum and $h = A + R\cos v$ along the meridian has a minimum, so this is no extremum. The same holds at $(-(A - R), 0, 0)$.
:::

::: solution exr:rsf-stereo-diffeo
1. Take the chart $\mathbf{x}$ of @eq:rsf-stereo-inverse on $S^2 \setminus \{\mathbf{n}\}$ and the chart $(u, v) \mapsto (u, v, 0)$ of $P$. In these charts both $\pi_{\mathbf{n}}$ and its inverse have the local representation $(u, v) \mapsto (u, v)$, which is smooth. So $\pi_{\mathbf{n}}$ is a diffeomorphism.
2. $T_{\mathbf{s}}S^2 = \mathbf{s}^\perp$ is the plane $z = 0$. Let $\boldsymbol{\alpha}$ be a curve on $S^2$ with $\boldsymbol{\alpha}(0) = \mathbf{s}$ and $\boldsymbol{\alpha}'(0) = \mathbf{w}$. Then $\pi_{\mathbf{n}} \circ \boldsymbol{\alpha} = (\alpha_1, \alpha_2)/(1 - \alpha_3)$. Since $\alpha_1(0) = \alpha_2(0) = 0$ and $\alpha_3(0) = -1$, the derivative at $0$ is $(w_1, w_2)/2$. By @eq:rsf-stereo-metric, $\mathbf{x}_u = (2, 0, 0)$ and $\mathbf{x}_v = (0, 2, 0)$ at $(0, 0)$. So $d\mathbf{x}_{\mathbf{0}}$ multiplies by $2$, and its inverse $d(\pi_{\mathbf{n}})_{\mathbf{s}}$ divides by $2$.
:::

::: solution exr:rsf-enneper
1. $\mathbf{x}_u = (1 - u^2 + v^2, \ 2uv, \ 2u)$ and $\mathbf{x}_v = (2uv, \ 1 - v^2 + u^2, \ -2v)$. Then $\mathbf{x}_u \cdot \mathbf{x}_v = 2uv(1 - u^2 + v^2) + 2uv(1 - v^2 + u^2) - 4uv = 0$. Also $(1 - u^2 + v^2)^2 + 4u^2v^2 = (1 + u^2 + v^2)^2 - 4u^2$, so $\lVert \mathbf{x}_u \rVert^2 = (1 + u^2 + v^2)^2$, and $\mathbf{x}_v$ is the same with $u$ and $v$ swapped. The area element is $\lVert \mathbf{x}_u \rVert\,\lVert \mathbf{x}_v \rVert = (1 + u^2 + v^2)^2$.
2. The map $(u, v) \mapsto (-u, v)$ changes the sign of the first coordinate $u(1 - u^2/3 + v^2)$ and keeps the other two. The first coordinate is $0$ when $u^2 = 3(1 + v^2)$, and then $(u, v) \ne (-u, v)$ have the same image. These points have $u^2 + v^2 = 3 + 4v^2$, which is close to $3$ for small $v$. For $v = 0$ the points $(\pm\sqrt3, 0)$ both map to $(0, 0, 3)$.
3. The values are about $0.51$, $0.47$, $0.12$, $0.013$ and $0.003$. The value falls between $s = 1.7$ and $s = 1.75$. The square contains the pair $(\pm\sqrt3, 0)$ once $s \ge \sqrt3 \approx 1.732$. For $s = 1.7$ the least distance is that of the images of $(\pm 1.7, 0)$, which is $2(1.7 - 1.7^3/3) \approx 0.12$. The values above $\sqrt3$ are not $0$, since the grid misses the exact pairs.
:::

::: solution exr:rsf-lean
The denominator is positive, `field_simp` clears it, and `ring` checks $(2u)^2 + (2v)^2 + (r^2 - 1)^2 = (r^2 + 1)^2$. For the second part the left side minus $1$ is $(1 + w^2)(\sin^2 t + \cos^2 t - 1)$, which `linear_combination` checks with the identity `Real.sin_sq_add_cos_sq`.

```lean
example (u v : ℝ) :
    (2 * u / (u ^ 2 + v ^ 2 + 1)) ^ 2 + (2 * v / (u ^ 2 + v ^ 2 + 1)) ^ 2
      + ((u ^ 2 + v ^ 2 - 1) / (u ^ 2 + v ^ 2 + 1)) ^ 2 = 1 ∧
    ∀ t w : ℝ, (Real.cos t - w * Real.sin t) ^ 2 + (Real.sin t + w * Real.cos t) ^ 2 - w ^ 2 = 1 := by
  constructor
  · have hd : u ^ 2 + v ^ 2 + 1 ≠ 0 := by positivity
    field_simp
    ring
  · intro t w
    linear_combination (1 + w ^ 2) * Real.sin_sq_add_cos_sq t
```

The point is $\boldsymbol{\alpha}(t) + w\,(\boldsymbol{\alpha}'(t) + \mathbf{e}_3)$, so the line with fixed $t$ is the line of @prop:rsf-hyperboloid-ruled with the sign $+$.
:::

::: solution exr:rsf-two-orientations
1. Let $\mathbf{M}$ be a unit normal field. At each point $\mathbf{M}(\mathbf{p})$ and $\mathbf{N}(\mathbf{p})$ are unit vectors on the line $(T_{\mathbf{p}}S)^\perp$, so $\mathbf{M} \cdot \mathbf{N} = \pm 1$. This function is continuous on the path-connected set $S$, so by @prop:path-connected-ivt it is constant. So $\mathbf{M} = \mathbf{N}$ or $\mathbf{M} = -\mathbf{N}$.
2. The two open hemispheres are path-connected, and on each the normal is $\mathbf{p}$ or $-\mathbf{p}$, by part 1. The choices are free, so there are four.
:::

::: solution exr:rsf-abs-not-regular
Suppose that $S$ is regular. By @prop:rsf-local-graph there is an open $V \ni \mathbf{0}$ such that $V \cap S$ is a graph over an open set $D$ of a coordinate plane.

- Over the $xy$-plane: for small $(x, y)$ the only point of $S$ over $(x, y)$ is $(x, y, \lvert x \rvert)$, and it is in $V$. So $f(x, y) = \lvert x \rvert$ near $(0, 0)$, which has no partial derivative in $x$ at $(0, 0)$.
- Over the $xz$-plane: the points $(0, y, 0)$ with small $y$ are in $V \cap S$, and they all lie over $(0, 0)$.
- Over the $yz$-plane: the points $(\varepsilon, 0, \varepsilon)$ and $(-\varepsilon, 0, \varepsilon)$ are in $V \cap S$ for small $\varepsilon > 0$, and both lie over $(0, \varepsilon)$.

Each case is impossible, so $S$ is not a regular surface.
:::

::: solution exr:rsf-compact-normals
The function $h(\mathbf{p}) = \mathbf{p} \cdot \mathbf{w}$ is continuous on the compact set $S$, so it has a largest value at some $\mathbf{p}$. Let $\boldsymbol{\alpha}$ be a curve on $S$ with $\boldsymbol{\alpha}(0) = \mathbf{p}$. Then $h \circ \boldsymbol{\alpha}$ has a maximum at $0$, so $\boldsymbol{\alpha}'(0) \cdot \mathbf{w} = 0$, as in @ex:rsf-height. So $T_{\mathbf{p}}S \subseteq \mathbf{w}^\perp$, and both are planes, so they are equal. Then $\mathbf{w}$ is orthogonal to $T_{\mathbf{p}}S$, so it is a normal of $S$ at $\mathbf{p}$.
:::

::: solution exr:rsf-mobius-surface
1. Let $c = \cos\frac{u}{2}$, $s = \sin\frac{u}{2}$, $\rho = 2 + vc$, and use the orthonormal frame $\mathbf{e}_r = (\cos u, \sin u, 0)$, $\mathbf{e}_\theta = (-\sin u, \cos u, 0)$, $\mathbf{e}_3$. Then $\mathbf{r}_u = -\frac{v}{2}s\,\mathbf{e}_r + \rho\,\mathbf{e}_\theta + \frac{v}{2}c\,\mathbf{e}_3$ and $\mathbf{r}_v = c\,\mathbf{e}_r + s\,\mathbf{e}_3$. Their cross product is $\rho s\,\mathbf{e}_r + \frac{v}{2}\,\mathbf{e}_\theta - \rho c\,\mathbf{e}_3$, with the length $\sqrt{\rho^2 + v^2/4} \ge \rho \ge 2 - \frac12$.
2. A point of $M$ with $y = 0$ and $x > 0$ has $\sin u = 0$ and $\cos u = 1$, so it is $\mathbf{r}(0, v)$. So the image of $\mathbf{x}$ is $M$ without its points in the closed half plane $\{ y = 0, \ x \ge 0 \}$, which is open in $M$. For $\mathbf{q} = \mathbf{r}(u, v)$ we have $(x, y) = \rho\,(\cos u, \sin u)$ with $\rho > 0$, so $u \in (0, 2\pi)$ is the angle of $(x, y)$. Then $\rho = \sqrt{x^2 + y^2}$, $\rho - 2 = vc$ and $z = vs$, so $v = (\rho - 2)\cos\frac{u}{2} + z\sin\frac{u}{2}$. Both are continuous functions of $\mathbf{q}$. The chart $\mathbf{y}$ is the same with the cut along the segment $\mathbf{r}(\pi, v) = (-2, 0, v)$.
3. By parts 1 and 2, $\mathbf{x}$ and $\mathbf{y}$ are charts. Each point of $M$ is $\mathbf{r}(u, v)$ with $0 \le u < 2\pi$, so it is in the image of $\mathbf{x}$, or of $\mathbf{y}$ when $u = 0$.
:::

::: solution exr:rsf-gauss-tangent
Article 3 says that a surface has continuous curvature at a point $A$ when the lines from $A$ to the nearby points of the surface come close to one plane, the tangent plane. Gauss excludes the points where this fails, "as happens, for example, at the vertex of a cone", and notes that his methods give indeterminate solutions there. @prop:rsf-cone proves that the cone is not regular at its vertex, and there $\nabla F = \mathbf{0}$, so his $P$, $Q$, $R$ all vanish.

Article 4 takes the normal with the direction cosines $X$, $Y$, $Z$, and finds $X\,dx + Y\,dy + Z\,dz = 0$ for each direction on the surface. This is $T_{\mathbf{p}}S = \mathbf{N}^\perp$. His first way is an equation $W = 0$, with the normal $\pm(P, Q, R)/\sqrt{P^2 + Q^2 + R^2}$ for $dW = P\,dx + Q\,dy + R\,dz$. This is @thm:rsf-level-set and @cor:rsf-level-tangent. His second way gives $x$, $y$, $z$ as functions of $p$ and $q$, with $dx = a\,dp + a'\,dq$ and so on. The normal is proportional to $(bc' - cb', \ ca' - ac', \ ab' - ba') = \mathbf{x}_p \times \mathbf{x}_q$, as in @eq:rsf-unit-normal. His third way is a graph $z(x, y)$ with $dz = t\,dx + u\,dy$, as in @thm:rsf-graph, with the normal $\pm(-t, -u, 1)/\sqrt{1 + t^2 + u^2}$. It is a particular case of the first way with $W = z - z(x, y)$, and of the second with $p = x$ and $q = y$. Both give the vector $(-t, -u, 1)$. Gauss does not ask that the map be one to one, which @def:rsf-regular-surface does.
:::

::: solution exr:rsf-gauss-orientation
In Article 2 (VII) the determinant $\Delta$ of three unit vectors $L$, $L'$, $L''$ is positive when they lie in the same order as the axes $(1)$, $(2)$, $(3)$, and negative for the opposite order. Then $\pm\Delta/6$ is the volume of the pyramid that they span with the centre. In Article 5 Gauss calls the two sides of the surface the exterior and the interior region, and takes the normal toward the exterior.

- First way: if $W$ is positive toward the exterior, the outward normal is $+(P, Q, R)/\sqrt{P^2 + Q^2 + R^2}$. The rule does not change as long as $P$, $Q$, $R$ do not vanish together, by continuity. This is @prop:rsf-level-orientable for a regular value.
- Second way: take the first solution when the $p$-line, the $q$-line and the outward normal lie like the $x$, $y$, $z$ axes, that is, when $\det(\mathbf{x}_p, \mathbf{x}_q, \mathbf{N}) > 0$. Since $\det(\mathbf{x}_p, \mathbf{x}_q, \mathbf{N}) = (\mathbf{x}_p \times \mathbf{x}_q) \cdot \mathbf{N}$, this says that $\mathbf{N}$ is the chart normal @eq:rsf-chart-normal.
- Third way: take the first solution when an increase of $z$ leads to the exterior.

In Article 6 the measure of curvature is positive when a small figure on the surface and its image on the sphere lie in the same position, and negative when they lie in opposite positions. Gauss notes that this "can hold only when on each surface we choose a definite face", the face from which the normal is drawn. In our words the sign needs an orientation, at least near the point. He adds that the sign does not change when the figure and the normal both move to the other face. Chapter 6 shows this with the determinant of the shape operator.
:::
