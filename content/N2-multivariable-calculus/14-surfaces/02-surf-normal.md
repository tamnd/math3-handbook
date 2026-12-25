---
title: The normal vector and the tangent plane
---

At a point of a curve the velocity $\boldsymbol{\gamma}'(t)$ gives the direction of the tangent line. At a point of a surface there are two velocities, $\mathbf{r}_u$ and $\mathbf{r}_v$, one along each coordinate curve. When they are not parallel, they span a plane, and their cross product is orthogonal to this plane.

::: definition def:normal-vector (Normal vector of a patch)
Let $\mathbf{r}$ be a parametrized surface with the parameter domain $D$. The **normal vector of the patch** at $(u, v) \in D$ is
$$ \mathbf{N}(u, v) = \mathbf{r}_u(u, v) \times \mathbf{r}_v(u, v) . $$
:::

::: lean def:normal-vector
:::

By @prop:cross-orthogonal the vector $\mathbf{N}$ is orthogonal to $\mathbf{r}_u$ and to $\mathbf{r}_v$, and its length is the area of the parallelogram on $\mathbf{r}_u$ and $\mathbf{r}_v$. The same proposition says that $\mathbf{N} = \mathbf{0}$ exactly when $\mathbf{r}_u$ and $\mathbf{r}_v$ are parallel, that is, when one of them is a multiple of the other. In coordinates,
$$ \mathbf{N} = \big( y_u z_v - z_u y_v, \ z_u x_v - x_u z_v, \ x_u y_v - y_u x_v \big) . $$ {#eq:surf-normal-coordinates}
Each coordinate is a $2 \times 2$ determinant of two rows of the Jacobian matrix of $\mathbf{r}$, so $\mathbf{N} \ne \mathbf{0}$ exactly when this $3 \times 2$ matrix has rank 2.

## Regular patches

A parametrization can have $\mathbf{N} = \mathbf{0}$ at some points, and it can cover a point twice. We allow both on the boundary of $D$, where they happen for the sphere and the torus, but not inside $D$.

::: definition def:regular-surface-patch (Regular surface patch)
A parametrized surface $\mathbf{r}$ with the parameter domain $D$ is a **regular surface patch** if $\mathbf{r}$ is one to one on the interior of $D$ and $\mathbf{N}(u, v) \ne \mathbf{0}$ for each $(u, v)$ in the interior of $D$.
:::

::: lean def:regular-surface-patch
:::

The boundary of $D$ has content zero, so it does not change the integrals of the next sections. That is why we allow the bad points there.

::: definition def:surf-tangent-plane (Tangent plane of a patch)
Let $\mathbf{r}$ be a regular surface patch, let $(u_0, v_0)$ be an interior point of $D$, and let $\mathbf{p} = \mathbf{r}(u_0, v_0)$ and $\mathbf{N} = \mathbf{N}(u_0, v_0)$. The [tangent plane of the patch]{.idx} at $\mathbf{p}$ is the plane through $\mathbf{p}$ spanned by $\mathbf{r}_u(u_0, v_0)$ and $\mathbf{r}_v(u_0, v_0)$. Its equation is
$$ \mathbf{N} \cdot (\mathbf{x} - \mathbf{p}) = 0 . $$
:::

::: lean def:surf-tangent-plane
:::

The two descriptions give the same plane. Both vectors $\mathbf{r}_u$ and $\mathbf{r}_v$ are orthogonal to $\mathbf{N}$, so the points $\mathbf{p} + s\mathbf{r}_u + t\mathbf{r}_v$ satisfy the equation. Conversely, the plane $\mathbf{N} \cdot (\mathbf{x} - \mathbf{p}) = 0$ is two-dimensional, and it contains the plane spanned by $\mathbf{r}_u$ and $\mathbf{r}_v$, which is two-dimensional since $\mathbf{N} \ne \mathbf{0}$.

The tangent plane contains the velocity of each curve on the surface through $\mathbf{p}$. Let $t \mapsto (u(t), v(t))$ be a curve of class $C^1$ in $D$ with $(u(0), v(0)) = (u_0, v_0)$. By the chain rule (@thm:chain-rule-rn) the curve $\boldsymbol{\gamma}(t) = \mathbf{r}(u(t), v(t))$ on the surface has the velocity
$$ \boldsymbol{\gamma}'(0) = u'(0) \, \mathbf{r}_u(u_0, v_0) + v'(0) \, \mathbf{r}_v(u_0, v_0) , $$ {#eq:surf-curve-velocity}
a combination of $\mathbf{r}_u$ and $\mathbf{r}_v$. @fig:surf-tangent-vectors shows the two velocities, the parallelogram that they span, and the normal vector.

::: figure fig:surf-tangent-vectors {fig=n2-tangent-vectors width=0.65}
The paraboloid $z = 2 - (x^2 + y^2)/2$ as a graph. At the point $\mathbf{p} = \mathbf{r}(0.6, 0.4)$ the velocities $\mathbf{r}_x = (1, 0, -0.6)$ and $\mathbf{r}_y = (0, 1, -0.4)$ of the two coordinate curves span a piece of the tangent plane. Their cross product $\mathbf{N} = (0.6, 0.4, 1)$ is orthogonal to both.
:::

## Examples

::: example ex:surf-graph-normal (The normal of a graph)
For the graph $\mathbf{r}(x, y) = (x, y, f(x, y))$ we have $\mathbf{r}_x = (1, 0, f_x)$ and $\mathbf{r}_y = (0, 1, f_y)$, and @eq:surf-normal-coordinates gives
$$ \mathbf{N} = \mathbf{r}_x \times \mathbf{r}_y = \big( -f_x, \ -f_y, \ 1 \big) . $$ {#eq:surf-graph-normal}
The third coordinate is 1, so $\mathbf{N} \ne \mathbf{0}$ everywhere, and the map is one to one since it keeps $x$ and $y$. So each graph of a function of class $C^1$ is a regular surface patch. The vector $\mathbf{N}$ points upward, and it is $-1$ times the normal $(f_x, f_y, -1)$ of @def:tangent-plane, so the tangent plane of the patch is the tangent plane of Chapter 4.
:::

::: example ex:surf-sphere-normal (The normal of the sphere)
For the sphere of @ex:surf-sphere,
$$ \mathbf{r}_\varphi = (a \cos\varphi \cos\theta, \ a \cos\varphi \sin\theta, \ -a \sin\varphi) , \qquad \mathbf{r}_\theta = (-a \sin\varphi \sin\theta, \ a \sin\varphi \cos\theta, \ 0) . $$
By @eq:surf-normal-coordinates,
$$ \mathbf{N} = \big( a^2 \sin^2\varphi \cos\theta, \ a^2 \sin^2\varphi \sin\theta, \ a^2 \sin\varphi \cos\varphi \big) = a \sin\varphi \, \mathbf{r}(\varphi, \theta) . $$ {#eq:surf-sphere-normal}
So $\mathbf{N}$ is a multiple of the position vector, and $\lVert \mathbf{N} \rVert = a \sin\varphi \cdot a = a^2 \sin\varphi$. For $0 < \varphi < \pi$ we have $\sin\varphi > 0$: the normal is not $\mathbf{0}$ and points out of the sphere. At the poles $\varphi = 0$ and $\varphi = \pi$ it is $\mathbf{0}$, because there the whole side of the rectangle goes to one point and $\mathbf{r}_\theta = \mathbf{0}$. These points are on the boundary of the domain, so the sphere is a regular surface patch.
:::

::: example ex:surf-torus-normal (The normal of the torus)
For the torus @eq:surf-torus, let $w = R + a \cos v$. Then
$$ \mathbf{r}_u = (-w \sin u, \ w \cos u, \ 0) , \qquad \mathbf{r}_v = (-a \sin v \cos u, \ -a \sin v \sin u, \ a \cos v) , $$
and
$$ \mathbf{N} = a w \, \big( \cos u \cos v, \ \sin u \cos v, \ \sin v \big) . $$
The vector in the brackets has length 1, so $\lVert \mathbf{N} \rVert = a (R + a \cos v)$, which is at least $a(R - a) > 0$. The torus is a regular surface patch, and its normal is never $\mathbf{0}$, not even on the boundary of the square.
:::

::: example ex:surf-revolution-normal (The normal of a surface of revolution)
For the surface of revolution @eq:surf-revolution, $\mathbf{r}_t = (g' \cos\theta, \ g' \sin\theta, \ h')$ and $\mathbf{r}_\theta = (-g \sin\theta, \ g \cos\theta, \ 0)$, so
$$ \mathbf{N} = g \, \big( -h' \cos\theta, \ -h' \sin\theta, \ g' \big) , \qquad \lVert \mathbf{N} \rVert = g \sqrt{g'^2 + h'^2} . $$ {#eq:surf-revolution-normal}
The normal is $\mathbf{0}$ where the profile curve meets the axis ($g = 0$) or stops ($g' = h' = 0$). The cone of @ex:surf-cylinder-cone has $g(s) = h(s) = s$, so $\mathbf{N} = (-s \cos\theta, -s \sin\theta, s)$. It is $\mathbf{0}$ at the tip, where the cone has no tangent plane.
:::

::: pitfall pit:surf-bad-parameters (The normal belongs to the map)
A zero normal can come from a bad choice of parameters and not from the surface. The map $\mathbf{r}(u, v) = (u^3, v, 0)$ on $[-1, 1]^2$ parametrizes a square in the $xy$-plane, but $\mathbf{r}_u = (3u^2, 0, 0)$ is $\mathbf{0}$ for $u = 0$, so $\mathbf{N} = \mathbf{0}$ on a whole line inside the domain. The map $\mathbf{r}(u, v) = (u, v, 0)$ parametrizes the same square with $\mathbf{N} = (0, 0, 1)$. At the tip of a cone, on the other hand, no parametrization helps, because the cone has no tangent plane there.
:::

## Smooth points of a surface

A surface $S$ in the sense of @sec:surf-parametrized can be covered by several patches, and a point can lie on the boundary of one domain and inside another. For the sphere, the points of the half circle $\theta = 0$ lie on the boundary of the domain of @ex:surf-sphere, but they lie inside the domain of the same map with $\theta$ in $[-\pi, \pi]$.

We call a point $\mathbf{p}$ of $S$ a [smooth point]{.idx} if some regular surface patch $\mathbf{r}$ covers all points of $S$ near $\mathbf{p}$ and $\mathbf{p} = \mathbf{r}(u_0, v_0)$ for an interior point $(u_0, v_0)$ of its domain. Then $S$ has the tangent plane of @def:surf-tangent-plane at $\mathbf{p}$. Two such patches give the same tangent plane, as we show in @sec:surf-reparametrization, so the tangent plane belongs to $S$. Each point of a sphere or a torus is a smooth point. The tip of a cone and the points on the edges of a cube are not.

::: check chk:surf-normal
1. Compute $\mathbf{N}$ for $\mathbf{r}(u, v) = (u, \ v, \ u^2 - v^2)$ at $(1, 1)$, and give the equation of the tangent plane there.
2. Show that the cylinder of @ex:surf-cylinder-cone has $\mathbf{N} = (a \cos\theta, a \sin\theta, 0)$. Does it point into the cylinder or out of it?
:::
