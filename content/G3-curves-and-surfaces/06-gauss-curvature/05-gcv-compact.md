---
title: Compact surfaces
---

The torus has points where $K > 0$ and points where $K < 0$, and the sphere has $K > 0$ everywhere. A cylinder has $K = 0$, and a saddle has $K < 0$ near its centre, but neither is compact. This section shows that a compact surface in $\mathbb{R}^3$ always has a point where $K > 0$.

## The farthest point

::: theorem thm:gcv-compact-elliptic (A compact surface has an elliptic point)
Let $S$ be a compact regular surface, and let $\mathbf{p}_0$ be a point of $S$ farthest from the origin, at the distance $r > 0$. Then $K(\mathbf{p}_0) \ge 1/r^2$. In particular, $S$ has a point where $K > 0$.
:::

::: proof
The function $f(\mathbf{q}) = \lVert \mathbf{q} \rVert^2$ is continuous on the [[compact-set|compact set]] $S$, so it has a largest value $r^2$ at a point $\mathbf{p}_0$ (@thm:extreme-value-rn). A surface has points other than $\mathbf{0}$, so $r > 0$.

Let $\boldsymbol{\alpha}$ be a curve on $S$ with unit speed and $\boldsymbol{\alpha}(0) = \mathbf{p}_0$, and let $g(t) = \lVert \boldsymbol{\alpha}(t) \rVert^2$. Then $g$ has a local maximum at $0$. So $g'(0) = 2\langle \boldsymbol{\alpha}'(0), \mathbf{p}_0 \rangle = 0$, and $\mathbf{p}_0$ is orthogonal to each tangent vector at $\mathbf{p}_0$. Choose the unit normal near $\mathbf{p}_0$ with $\mathbf{N}(\mathbf{p}_0) = \mathbf{p}_0/r$. Also
$$ g''(0) = 2\big( \lVert \boldsymbol{\alpha}'(0) \rVert^2 + \langle \boldsymbol{\alpha}''(0), \mathbf{p}_0 \rangle \big) = 2\big( 1 + r\,k_n \big) \le 0 , $$
where $k_n = \langle \boldsymbol{\alpha}''(0), \mathbf{N}(\mathbf{p}_0) \rangle$ is the normal curvature of $\boldsymbol{\alpha}$ (@def:gmap-normal-curvature). So $k_n \le -1/r$. Each unit tangent vector at $\mathbf{p}_0$ is the tangent of such a curve, so $k_1 \le -1/r$ and $k_2 \le -1/r$. Then $K(\mathbf{p}_0) = k_1k_2 \ge 1/r^2$.
:::

The sphere of radius $r$ about the origin contains $S$ and touches it at $\mathbf{p}_0$. Near $\mathbf{p}_0$ the surface lies inside this sphere, so it bends at least as much as the sphere in each direction. @fig:gcv-compact shows a surface with a bump, its farthest point and the sphere.

::: figure fig:gcv-compact {fig=g3-gcv-compact width=1.0}
Left: a closed surface, a unit sphere with a smooth bump, and the sphere of radius $r = 1.4$ about the origin that contains it, drawn by two of its circles. They touch at the farthest point $\mathbf{p}_0$. Right: the section by the plane through the origin, $\mathbf{p}_0$ and the vertical axis. Near $\mathbf{p}_0$ the section lies inside the circle of radius $r$.
:::

The proof uses only the second derivatives of curves on $S$. So the theorem holds for each compact surface of class $C^2$, where the shape operator and $K$ are defined as for smooth surfaces.

## Two consequences

::: corollary cor:gcv-no-compact-nonpositive (No compact surface has K ≤ 0)
There is no compact regular surface in $\mathbb{R}^3$ with $K \le 0$ at all points. In particular, no compact surface has $K = 0$ at all points.
:::

So a flat torus, with $K = 0$ at all points, cannot be a smooth surface in $\mathbb{R}^3$. Chapter 7 shows that the square with opposite sides glued has a first fundamental form with $K = 0$, and Chapter 12 returns to the question of embedding it.

::: corollary cor:gcv-no-compact-minimal (No compact surface has H = 0)
There is no compact regular surface in $\mathbb{R}^3$ with $H = 0$ at all points.
:::

::: proof
In the proof of @thm:gcv-compact-elliptic, $k_1 \le -1/r$ and $k_2 \le -1/r$ at $\mathbf{p}_0$. So $H(\mathbf{p}_0) \le -1/r$, and with the other normal $H(\mathbf{p}_0) \ge 1/r$. In both cases $H(\mathbf{p}_0) \ne 0$.
:::

Surfaces with $H = 0$ at all points are the minimal surfaces of Chapter 11. A soap film spanned by a wire is a model of one. The corollary says that a soap film needs its wire: it cannot close up into a compact surface without a boundary.

::: check chk:gcv-compact
1. Let $a > b > c > 0$. Find the farthest point from the origin of the ellipsoid $x^2/a^2 + y^2/b^2 + z^2/c^2 = 1$ and the bound for $K$ there from @thm:gcv-compact-elliptic. Compare with the formula $K = a^2/(b^2c^2)$ at this point.
2. Find the farthest points of the torus of @eq:gmap-torus, and check the bound of @thm:gcv-compact-elliptic with @eq:gcv-torus.
:::
