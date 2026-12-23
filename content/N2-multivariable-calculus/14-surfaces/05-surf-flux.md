---
title: Orientation and flux
---

Let a fluid flow through space with the velocity field $\mathbf{F}$, and hold a small flat net of area $\Delta S$ in the flow. How much fluid passes through the net in a short time $\Delta t$? If $\mathbf{F}$ is constant, the fluid that passes through fills a slanted prism with the net as its base and the edge $\mathbf{F} \, \Delta t$. Let $\mathbf{n}$ be a unit normal of the net. The height of the prism is the component $|\mathbf{F} \cdot \mathbf{n}| \, \Delta t$ of the edge along $\mathbf{n}$, so its volume is $|\mathbf{F} \cdot \mathbf{n}| \, \Delta t \, \Delta S$.

The sign of $\mathbf{F} \cdot \mathbf{n}$ tells us the direction. It is positive when the fluid crosses towards the side to which $\mathbf{n}$ points, and negative when it crosses the other way. So the rate of flow through the net is $(\mathbf{F} \cdot \mathbf{n}) \, \Delta S$, counted with a sign, and the rate of flow through a curved surface is the integral of $\mathbf{F} \cdot \mathbf{n}$. This number depends on the choice of $\mathbf{n}$, so first we must choose a side of the surface.

## Orientation

::: definition def:orientation-surface (Orientation of a surface)
Let $S$ be a surface. An **orientation** of $S$ is a continuous map $\mathbf{n}$ that assigns to each smooth point $\mathbf{p}$ of $S$ a unit vector $\mathbf{n}(\mathbf{p})$ orthogonal to the tangent plane of $S$ at $\mathbf{p}$. A surface together with an orientation is an [oriented surface]{.idx}, and a surface that has an orientation is [orientable]{.idx}.
:::

::: lean def:orientation-surface
:::

At each smooth point there are two unit vectors orthogonal to the tangent plane, and an orientation picks one of them in a continuous way. If $\mathbf{n}$ is an orientation, then so is $-\mathbf{n}$.

A regular surface patch $\mathbf{r}$ gives an orientation of the points $\mathbf{r}(u, v)$ with $(u, v)$ inside $D$:
$$ \mathbf{n} = \frac{\mathbf{r}_u \times \mathbf{r}_v}{\lVert \mathbf{r}_u \times \mathbf{r}_v \rVert} . $$
We call it the orientation of the patch. For the sphere of @ex:surf-sphere-normal it is the outward unit normal $\mathbf{r}/a$, and this formula is continuous on the whole sphere, so the sphere is orientable. The same holds for the torus. For a graph, the orientation of the patch $(x, y, f(x, y))$ points upward, by @eq:surf-graph-normal. For a closed surface, as a sphere, a torus or the boundary of a cube, we use the [outward normal]{.idx} unless we say otherwise.

## The Möbius band

Take a long strip of paper, give one end half a turn, and glue the two ends together. The result is a **Möbius band**. We parametrize it with a segment of length 1 whose centre runs around the circle of radius 2 in the $xy$-plane, and which turns by half a turn while the centre goes once around:
$$ \mathbf{r}(u, v) = \Big( \big( 2 + v \cos\tfrac{u}{2} \big) \cos u, \ \big( 2 + v \cos\tfrac{u}{2} \big) \sin u, \ v \sin\tfrac{u}{2} \Big) , \quad (u, v) \in [0, 2\pi] \times \big[ -\tfrac{1}{2}, \tfrac{1}{2} \big] . $$ {#eq:surf-mobius}
For $u = 0$ the segment is horizontal and runs from $(1.5, 0, 0)$ to $(2.5, 0, 0)$. When $u$ goes from 0 to $2\pi$ the angle $u/2$ goes from 0 to $\pi$, so the segment turns upside down. The two ends of the strip are glued with a twist: $\mathbf{r}(2\pi, v) = \mathbf{r}(0, -v)$.

The formula defines $\mathbf{r}$ for all real $u$, and it repeats with $\mathbf{r}(u + 2\pi, v) = \mathbf{r}(u, -v)$. So the same map on $[u_0 - \pi, u_0 + \pi] \times [-\tfrac12, \tfrac12]$ covers the band as well, with the seam on the other side, and each point of the band that is not on its edge is a smooth point.

::: proposition prop:mobius-not-orientable (The Möbius band has no orientation)
The Möbius band @eq:surf-mobius is not orientable.
:::

::: proof
On the centre circle $\mathbf{c}(u) = \mathbf{r}(u, 0) = (2\cos u, 2\sin u, 0)$ we have $\mathbf{r}_u = (-2\sin u, 2\cos u, 0)$ and $\mathbf{r}_v = (\cos\tfrac{u}{2} \cos u, \ \cos\tfrac{u}{2} \sin u, \ \sin\tfrac{u}{2})$. Their cross product is
$$ \mathbf{N}(u, 0) = 2 \Big( \cos u \sin\tfrac{u}{2}, \ \sin u \sin\tfrac{u}{2}, \ -\cos\tfrac{u}{2} \Big) , $$
a vector of length 2. So $\mathbf{N}(0, 0) = (0, 0, -2)$, while $\mathbf{N}(2\pi, 0) = (0, 0, 2)$, at the same point $\mathbf{c}(0) = \mathbf{c}(2\pi) = (2, 0, 0)$.

Suppose that $\mathbf{n}$ is an orientation of the band. At the point $\mathbf{c}(u)$ the vector $\mathbf{n}(\mathbf{c}(u))$ is a unit vector orthogonal to the tangent plane, so it is $\pm \mathbf{N}(u, 0)/2$. Let
$$ \lambda(u) = \mathbf{n}\big( \mathbf{c}(u) \big) \cdot \frac{\mathbf{N}(u, 0)}{2} , \quad 0 \le u \le 2\pi . $$
Then $\lambda(u)$ is $1$ or $-1$ for each $u$, and $\lambda$ is continuous, since $\mathbf{n}$, $\mathbf{c}$ and $\mathbf{N}$ are. By the intermediate value theorem a continuous function on an interval with the values $\pm 1$ only is constant. But $\mathbf{n}(\mathbf{c}(2\pi)) = \mathbf{n}(\mathbf{c}(0))$ and $\mathbf{N}(2\pi, 0) = -\mathbf{N}(0, 0)$, so $\lambda(2\pi) = -\lambda(0)$. This is a contradiction.
:::

::: lean prop:mobius-not-orientable
:::

@fig:surf-mobius shows the proof: carry a normal vector once around the centre circle, keeping it continuous, and it comes back pointing to the other side. The band has only one side. An ant that walks along the centre circle returns to its starting point upside down: it stands on the paper at the same place, but on the face that was under it at the start.

::: figure fig:surf-mobius {fig=n2-mobius width=0.75}
The Möbius band @eq:surf-mobius. The arrows show the normal $\mathbf{N}(u, 0)/2$ at eight points of the centre circle, for $u = 0, \pi/4, \dots, 7\pi/4$, and at the end $u = 2\pi$. The normal turns continuously, and at the end it points up where it started pointing down. The dark arrow at $u = 0$ and the light arrow at $u = 2\pi$ sit at the same point. The parts of the arrows behind the band show through it, dimmed.
:::

## Flux

::: definition def:flux-integral (Flux integral)
Let $\mathbf{r}$ be a regular surface patch with the parameter domain $D$, let $S = \mathbf{r}(D)$, and let $\mathbf{F}$ be a continuous vector field on an open set that contains $S$. The **flux integral** of $\mathbf{F}$ through $S$ is
$$ \iint_S \mathbf{F} \cdot d\mathbf{S} = \iint_D \mathbf{F}\big( \mathbf{r}(u, v) \big) \cdot \big( \mathbf{r}_u \times \mathbf{r}_v \big) \, dA . $$ {#eq:surf-flux}
Take an oriented surface made of finitely many patches whose images meet only along their edges, and give each patch the orientation of the surface. Then the flux integral is the sum of the integrals over the patches.
:::

::: lean def:flux-integral
:::

The symbol $d\mathbf{S} = (\mathbf{r}_u \times \mathbf{r}_v) \, du \, dv$ is the [vector area element]{.idx}. Since $\mathbf{r}_u \times \mathbf{r}_v = \mathbf{n} \, \lVert \mathbf{r}_u \times \mathbf{r}_v \rVert$ inside $D$, where $\mathbf{n}$ is the orientation of the patch, we get $d\mathbf{S} = \mathbf{n} \, dS$ and
$$ \iint_S \mathbf{F} \cdot d\mathbf{S} = \iint_S \mathbf{F} \cdot \mathbf{n} \, dS . $$ {#eq:surf-flux-normal}
The flux is the surface integral of the normal component of $\mathbf{F}$, as in the fluid picture at the start of this section. @fig:surf-flux-through-surface shows a field that crosses a surface, and its normal component at several points.

::: figure fig:surf-flux-through-surface {fig=n2-flux-through-surface width=0.7}
The constant field $\mathbf{F} = (0.4, 0.2, 1)$, drawn in grey, crosses the graph of $f(x, y) = 0.3 \sin(x) \cos(y)$ over the square $[-1.5, 1.5]^2$. The arrows in colour are the unit normals $\mathbf{n}$ of the upward orientation. The flux through the surface is the integral of $\mathbf{F} \cdot \mathbf{n}$, which is positive at each point here, since the field crosses upward everywhere.
:::

If we use $-\mathbf{n}$ instead of $\mathbf{n}$, the flux changes its sign. On an orientable surface a flux has a meaning only after we fix the orientation. On the Möbius band it has no meaning at all.

## Examples

::: example ex:surf-radial-flux (A radial field through a sphere)
Let $\mathbf{F}(\mathbf{x}) = \mathbf{x}$, and let $S$ be the sphere of radius $a$ with the outward normal. By @eq:surf-sphere-normal, $\mathbf{N} = a \sin\varphi \, \mathbf{r}$, so
$$ \mathbf{F}(\mathbf{r}) \cdot \mathbf{N} = a \sin\varphi \, \lVert \mathbf{r} \rVert^2 = a^3 \sin\varphi , \qquad \iint_S \mathbf{F} \cdot d\mathbf{S} = \int_0^{2\pi} \int_0^\pi a^3 \sin\varphi \, d\varphi \, d\theta = 4\pi a^3 . $$
With @eq:surf-flux-normal it is faster: on the sphere $\mathbf{F} \cdot \mathbf{n} = \mathbf{x} \cdot \mathbf{x}/a = a$, so the flux is $a$ times the area $4\pi a^2$.
:::

::: example ex:surf-inverse-square (An inverse square field)
The electric field of a point charge at the origin is a multiple of $\mathbf{E}(\mathbf{x}) = \mathbf{x} / \lVert \mathbf{x} \rVert^3$. Its length $1/\lVert \mathbf{x} \rVert^2$ falls with the square of the distance. On the sphere of radius $a$ with the outward normal, $\mathbf{E} \cdot \mathbf{n} = (\mathbf{x}/a^3) \cdot (\mathbf{x}/a) = 1/a^2$, so
$$ \iint_S \mathbf{E} \cdot d\mathbf{S} = \frac{1}{a^2} \cdot 4\pi a^2 = 4\pi . $$
The flux is the same for each radius. The field becomes weaker with the distance at the same rate at which the area of the sphere grows. In Chapter 15 the theorem of Gauss explains this, and shows that the flux is $4\pi$ through each closed surface around the origin.
:::

For a graph $z = f(x, y)$ over $D$ with the upward orientation, @eq:surf-graph-normal gives the flux of $\mathbf{F} = (P, Q, R)$ as
$$ \iint_S \mathbf{F} \cdot d\mathbf{S} = \iint_D \big( -P f_x - Q f_y + R \big) \, dA , $$ {#eq:surf-graph-flux}
where $P$, $Q$ and $R$ are evaluated at $(x, y, f(x, y))$. Rain that falls straight down has a field $\mathbf{F} = (0, 0, -c)$, and the formula gives $-c \operatorname{area}(D)$ for each roof $z = f(x, y)$ over $D$. The rain that a roof catches depends only on its shadow, not on its shape.

::: example ex:surf-cube-flux (The flux out of a cube)
Let $S$ be the boundary of the cube $[0, 1]^3$ with the outward normal, and let $\mathbf{F}(x, y, z) = (x, y, z)$. On each face the outward normal is a constant vector $\pm \mathbf{e}_i$, and we use @eq:surf-flux-normal face by face. On the face $x = 1$ we have $\mathbf{n} = \mathbf{e}_1$ and $\mathbf{F} \cdot \mathbf{n} = x = 1$, so this face gives its area 1. On the face $x = 0$ we have $\mathbf{n} = -\mathbf{e}_1$ and $\mathbf{F} \cdot \mathbf{n} = -x = 0$. The other four faces behave the same way, and the flux out of the cube is $1 + 1 + 1 = 3$. This is 3 times the volume of the cube. In Chapter 15 we see why: the number 3 is the divergence $\partial x/\partial x + \partial y/\partial y + \partial z/\partial z$ of this field.
:::

::: check chk:surf-flux
1. Compute the flux of $\mathbf{F} = (0, 0, z)$ out of the sphere of radius $a$. Use @ex:surf-sphere-z2.
2. Compute the flux of $\mathbf{F} = (y, -x, 0)$ out of the sphere of radius $a$. Explain the result with the direction of the field.
:::
