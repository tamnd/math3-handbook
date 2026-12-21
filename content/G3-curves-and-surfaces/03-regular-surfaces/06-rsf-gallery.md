---
title: Surfaces of revolution, ruled surfaces and tubes
---

Three constructions give most of the surfaces in the later chapters. A plane curve turns about an axis, a line moves along a curve, or a small circle moves along a space curve. For each one we find where it is regular.

## Surfaces of revolution

Let $\boldsymbol{\beta}(v) = (f(v), g(v))$, $v \in I$, be a curve in the half plane $f > 0$ of the $xz$-plane. When it turns about the $z$-axis it sweeps the [[surface-of-revolution|surface of revolution]]
$$ \mathbf{x}(u, v) = \big( f(v) \cos u, \ f(v) \sin u, \ g(v) \big) . $$ {#eq:rsf-revolution}
The curves $u = \text{const}$ are the [meridians]{.idx}, and the curves $v = \text{const}$ are the [parallels]{.idx}.

::: proposition prop:rsf-revolution (Surfaces of revolution are regular)
Let $\boldsymbol{\beta}$ be regular and one to one on an open interval $I$, with a continuous inverse on its image. Then the image $S$ of @eq:rsf-revolution is a regular surface, and $\lVert \mathbf{x}_u \times \mathbf{x}_v \rVert = f\sqrt{f'^2 + g'^2}$.
:::

::: proof
The norm is @eq:surf-revolution-normal of N2, and it is positive, since $f > 0$ and $\boldsymbol{\beta}' \ne \mathbf{0}$. Take the restrictions of $\mathbf{x}$ to $(0, 2\pi) \times I$ and to $(-\pi, \pi) \times I$. They cover $S$. On the first, a point $(x, y, z)$ of the image determines $u$ as its polar angle in $(0, 2\pi)$, which is continuous off the half plane $\{y = 0, x \ge 0\}$, and $v = \boldsymbol{\beta}^{-1}\big( \sqrt{x^2 + y^2}, z \big)$, which is continuous. So the restriction is one to one with a continuous inverse, and its image, $S$ minus a meridian, is open in $S$. The second chart is the same.
:::

The [[torus|torus]] with $f = A + R\cos v$, $g = R\sin v$ and $A > R > 0$ has a closed profile circle. Restrict $v$ to two open intervals of length less than $2\pi$ that cover the circle, and the same proof applies with four charts. Its area element is $R(A + R\cos v)$. The [catenoid]{.idx} has $f = \cosh v$ and $g = v$ on $I = \mathbb{R}$. It is the surface of revolution of a catenary, and Chapter 11 shows that it is a minimal surface.

## Ruled surfaces

::: definition def:rsf-ruled-surface (Ruled surface)
Let $\boldsymbol{\alpha}$ and $\mathbf{w}$ be smooth maps of an open interval $J$ into $\mathbb{R}^3$ with $\mathbf{w}(t) \ne \mathbf{0}$. A **ruled surface** is a regular surface given near each point by a chart of the form
$$ \mathbf{x}(t, v) = \boldsymbol{\alpha}(t) + v\,\mathbf{w}(t) . $$ {#eq:rsf-ruled}
The lines $v \mapsto \boldsymbol{\alpha}(t) + v\,\mathbf{w}(t)$ are the [rulings]{.idx}, and $\boldsymbol{\alpha}$ is a [directrix]{.idx}.
:::

::: lean def:rsf-ruled-surface
:::

From @eq:rsf-ruled, $\mathbf{x}_t = \boldsymbol{\alpha}' + v\,\mathbf{w}'$ and $\mathbf{x}_v = \mathbf{w}$, so the map is regular where
$$ \mathbf{x}_t \times \mathbf{x}_v = \boldsymbol{\alpha}' \times \mathbf{w} + v\,\mathbf{w}' \times \mathbf{w} \ne \mathbf{0} . $$ {#eq:rsf-ruled-normal}

::: example ex:rsf-ruled (Cylinders, cones and the helicoid)
1. A [general cylinder]{.idx} has a constant $\mathbf{w}$. For a regular plane curve $\boldsymbol{\alpha}$ in $z = 0$ and $\mathbf{w} = \mathbf{e}_3$, @eq:rsf-ruled-normal is $\boldsymbol{\alpha}' \times \mathbf{e}_3 \ne \mathbf{0}$.
2. A [general cone]{.idx} has a constant $\boldsymbol{\alpha}$, the vertex. For a regular curve $\mathbf{w}$ on the unit sphere and $v > 0$, @eq:rsf-ruled-normal is $v\,\mathbf{w}' \times \mathbf{w} \ne \mathbf{0}$, since $\mathbf{w}' \perp \mathbf{w}$. The vertex $v = 0$ is not on the surface, as @prop:rsf-cone requires.
3. The [helicoid]{.idx} $\mathbf{x}(t, v) = (v\cos t, v\sin t, ct)$ with $c \ne 0$ has $\boldsymbol{\alpha} = (0, 0, ct)$ and $\mathbf{w} = (\cos t, \sin t, 0)$. Here $\mathbf{x}_t \times \mathbf{x}_v = (-c\sin t, c\cos t, -v)$, of length $\sqrt{c^2 + v^2} > 0$. A point $(x, y, z)$ of the image gives back $t = z/c$ and $v = x\cos t + y\sin t$, both continuous. So $\mathbf{x}$ is one chart on all of $\mathbb{R}^2$.
:::

A surface can contain more than one family of lines.

::: definition def:rsf-doubly-ruled (Doubly ruled surface)
A regular surface is a **doubly ruled surface** when through each of its points there are two different lines whose open segments near the point lie in the surface.
:::

::: lean def:rsf-doubly-ruled
:::

::: proposition prop:rsf-hyperboloid-ruled (The hyperboloid is doubly ruled)
Through each point $\mathbf{p}$ of the hyperboloid $S \colon x^2 + y^2 - z^2 = 1$ there are exactly two lines that lie in $S$. With $\boldsymbol{\alpha}(t) = (\cos t, \sin t, 0)$ they are the lines $\boldsymbol{\alpha}(t) + v\,\big( \boldsymbol{\alpha}'(t) \pm \mathbf{e}_3 \big)$.
:::

::: proof
Let $\mathbf{d} \ne \mathbf{0}$. Since $\mathbf{p} \in S$, the point $\mathbf{p} + s\mathbf{d}$ is on $S$ if and only if
$$ 2s\,(p_1d_1 + p_2d_2 - p_3d_3) + s^2\,(d_1^2 + d_2^2 - d_3^2) = 0 . $$
This holds for all $s$ if and only if both brackets are $0$. If $d_3 = 0$ the second gives $\mathbf{d} = \mathbf{0}$, so we can scale $\mathbf{d}$ to $d_3 = 1$. Then $(d_1, d_2)$ is on the unit circle and on the line $p_1x + p_2y = p_3$. The distance of this line from the origin is $|p_3|/\sqrt{p_1^2 + p_2^2} = |p_3|/\sqrt{1 + p_3^2} < 1$, so it meets the circle in exactly two points.

For the second claim, the point $\boldsymbol{\alpha}(t) + v\,(\boldsymbol{\alpha}' \pm \mathbf{e}_3) = (\cos t - v\sin t, \ \sin t + v\cos t, \ \pm v)$ has $x^2 + y^2 = 1 + v^2 = 1 + z^2$, so these lines lie in $S$. Its first two coordinates are the vector $(1, v)$ turned by the angle $t$. Let $\mathbf{p} \in S$ and $v = \pm p_3$. The vectors $(1, v)$ and $(p_1, p_2)$ have the same length $\sqrt{1 + p_3^2}$, so a rotation by some angle $t$ maps one to the other. Then $\mathbf{p}$ is on the line with this $t$, for each sign. The two lines have the directions $\boldsymbol{\alpha}' \pm \mathbf{e}_3$, so they are different.
:::

::: lean prop:rsf-hyperboloid-ruled
:::

@fig:rsf-ruled shows the two families on the hyperboloid, with the helicoid and a tube. The hyperbolic paraboloid $z = xy$ is doubly ruled as well (@exr:rsf-saddle-ruled), and a plane contains a line through each point in each of its directions.

## Tubes

Let $\boldsymbol{\beta}$ be a curve parametrized by arc length with curvature $\kappa > 0$, so that it has a [[frenet-frame|Frenet frame]] $\mathbf{T}, \mathbf{N}, \mathbf{B}$, and let $r > 0$.

::: definition def:rsf-tube (Tube)
The **tube** of radius $r$ about $\boldsymbol{\beta}$ is the image of
$$ \mathbf{x}(s, \theta) = \boldsymbol{\beta}(s) + r\,\big( \cos\theta\,\mathbf{N}(s) + \sin\theta\,\mathbf{B}(s) \big) . $$ {#eq:rsf-tube}
:::

::: lean def:rsf-tube
:::

Let $\mathbf{n} = \cos\theta\,\mathbf{N} + \sin\theta\,\mathbf{B}$ and $\mathbf{e} = -\sin\theta\,\mathbf{N} + \cos\theta\,\mathbf{B}$. The Frenet equations @eq:cur-frenet give
$$ \mathbf{x}_s = (1 - r\kappa\cos\theta)\,\mathbf{T} + r\tau\,\mathbf{e} , \qquad \mathbf{x}_\theta = r\,\mathbf{e} , \qquad \mathbf{x}_s \times \mathbf{x}_\theta = -r\,(1 - r\kappa\cos\theta)\,\mathbf{n} . $$ {#eq:rsf-tube-normal}
So the tube is regular where $r\kappa\cos\theta \ne 1$, and at each point when $r\kappa < 1$. The unit normal is $\pm\mathbf{n}$, the direction from the centre of the circle to the point. The map can still meet itself if two distant arcs of $\boldsymbol{\beta}$ come close. For a closed curve without double points and a small enough $r$ the tube is a regular surface, a knotted torus if $\boldsymbol{\beta}$ is knotted. We do not prove this here.

::: figure fig:rsf-ruled {fig=g3-rsf-ruled width=1.0}
Left: the helicoid, with its rulings. Middle: the hyperboloid $x^2 + y^2 - z^2 = 1$ with the two families of lines of @prop:rsf-hyperboloid-ruled. Right: the tube of radius $r = 0.3$ about the helix $(\cos t, \sin t, 0.4t)$, $0 \le t \le 4\pi$, where $r\kappa = 0.26$.
:::

::: check chk:rsf-gallery
1. Find the meridians and parallels of the sphere as a surface of revolution with $f = \cos v$, $g = \sin v$.
2. Where is the ruled surface $\mathbf{x}(t, v) = (t, 0, 0) + v\,(0, \cos t, \sin t)$ regular?
3. Show that the tube about a circle of radius $A > r$ is the torus of @eq:surf-torus with $a = r$ and $R = A$, after the change $\theta \mapsto \pi - \theta$.
:::
