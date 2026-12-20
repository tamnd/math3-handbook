---
title: Parametrized surfaces
---

A curve has one parameter $t$, which runs through an interval. A surface has two parameters $u$ and $v$, which run through a region $D$ of the plane. In this chapter a region is of the kind of Chapter 10: a closed and bounded set that is Jordan measurable (@def:jordan-measurable), so that continuous functions on it have an integral. Rectangles, discs and the regions between two graphs are of this kind.

::: definition def:parametrized-surface (Parametrized surface)
Let $D \subseteq \mathbb{R}^2$ be a closed and bounded Jordan measurable set. A **parametrized surface** with the parameter domain $D$ is a map $\mathbf{r} \colon U \to \mathbb{R}^3$ of class $C^1$ on an open set $U$ that contains $D$, of which we use the values on $D$. We write
$$ \mathbf{r}(u, v) = \big( x(u, v), \ y(u, v), \ z(u, v) \big) , $$
and we call the image $S = \mathbf{r}(D)$ the surface that $\mathbf{r}$ parametrizes.
:::

::: lean def:parametrized-surface
:::

We also call a parametrized surface a [patch]{.idx}, since its image is often one piece of a larger surface.

We ask for an open set $U$ around $D$ for the same reason as in Chapter 13. Then the partial derivatives $\mathbf{r}_u = \partial \mathbf{r} / \partial u$ and $\mathbf{r}_v = \partial \mathbf{r} / \partial v$ exist also on the boundary of $D$, and they are continuous on $D$. Each coordinate of $\mathbf{r}_u$ is the partial derivative of the coordinate of $\mathbf{r}$, so $\mathbf{r}_u = (x_u, y_u, z_u)$.

If we fix $v = v_0$, the map $u \mapsto \mathbf{r}(u, v_0)$ is a curve on the surface, and its velocity is $\mathbf{r}_u(u, v_0)$. If we fix $u = u_0$, we get a second curve, with the velocity $\mathbf{r}_v(u_0, v)$. These are the **coordinate curves** of the parametrization. A grid of lines on $D$ becomes a grid of coordinate curves on $S$, as @fig:surf-patch shows for a part of a sphere.

::: figure fig:surf-patch {fig=n2-surface-patch width=0.95}
A parametrized surface. On the left, the parameter domain $D = [\pi/6, \pi/2] \times [0, \pi/2]$ in the $(\varphi, \theta)$-plane with a grid of lines. On the right, its image under $\mathbf{r}(\varphi, \theta) = (\sin\varphi \cos\theta, \sin\varphi \sin\theta, \cos\varphi)$, a piece of the unit sphere. Each vertical line of the grid becomes a circle of latitude and each horizontal line becomes a meridian. The point $\mathbf{r}(\varphi_0, \theta_0)$ is the image of the marked point $(\varphi_0, \theta_0)$.
:::

In this chapter a [surface]{.idx} is the image of a parametrized surface, or a union of finitely many such images, as the six square faces of a cube. We need the unions because some surfaces, as the boundary of a cube, are not the image of one map of class $C^1$ without corners.

## Graphs

::: example ex:surf-graph (The graph of a function)
Let $f$ be a function of class $C^1$ on an open set that contains a region $D$. The map
$$ \mathbf{r}(x, y) = \big( x, \ y, \ f(x, y) \big) , \quad (x, y) \in D , $$
parametrizes the graph of $f$ over $D$. Here the parameters are the coordinates $x$ and $y$ themselves. The partial derivatives are $\mathbf{r}_x = (1, 0, f_x)$ and $\mathbf{r}_y = (0, 1, f_y)$. The coordinate curves are the sections of the graph by the planes $y = y_0$ and $x = x_0$, which we used in Chapter 4 to define the partial derivatives.
:::

A plane is a graph if it is not vertical. We can also parametrize the plane through a point $\mathbf{p}$ with two vectors $\mathbf{a}$ and $\mathbf{b}$ that are not parallel by $\mathbf{r}(u, v) = \mathbf{p} + u\mathbf{a} + v\mathbf{b}$, as in A1. Then $\mathbf{r}_u = \mathbf{a}$ and $\mathbf{r}_v = \mathbf{b}$ at each point.

## Spheres, cylinders and cones

::: example ex:surf-sphere (The sphere)
Spherical coordinates (@def:spherical-map) with a fixed radius $a > 0$ give the map
$$ \mathbf{r}(\varphi, \theta) = \big( a \sin\varphi \cos\theta, \ a \sin\varphi \sin\theta, \ a \cos\varphi \big) , \quad (\varphi, \theta) \in [0, \pi] \times [0, 2\pi] . $$
Its image is the sphere $x^2 + y^2 + z^2 = a^2$, since $a^2 \sin^2\varphi (\cos^2\theta + \sin^2\theta) + a^2 \cos^2\varphi = a^2$. The angle $\varphi$ is measured from the positive $z$-axis, as in Chapter 5, and $\theta$ is the angle in the $xy$-plane. The coordinate curves are the circles of latitude, where $\varphi$ is constant, and the meridians, where $\theta$ is constant. @fig:surf-sphere-parametrization shows both angles.
:::

::: figure fig:surf-sphere-parametrization {fig=n2-sphere-parametrization width=0.55}
The sphere of radius $a$ in spherical coordinates. The point $\mathbf{r}(\varphi, \theta)$ has the angle $\varphi$ from the positive $z$-axis and the angle $\theta$ from the positive $x$-axis, measured in the $xy$-plane. Through it run a circle of latitude, where $\varphi$ is constant, and a meridian, where $\theta$ is constant.
:::

The map is not one to one on the edges of the rectangle. The whole side $\varphi = 0$ goes to the north pole $(0, 0, a)$, the side $\varphi = \pi$ goes to the south pole, and the sides $\theta = 0$ and $\theta = 2\pi$ both go to the same half circle. In the interior of the rectangle the map is one to one. We see in @sec:surf-normal that these edges do no harm, because they have area 0.

::: example ex:surf-cylinder-cone (A cylinder and a cone)
Cylindrical coordinates with a fixed radius $a$ give the cylinder $x^2 + y^2 = a^2$ between the heights $0$ and $h$:
$$ \mathbf{r}(\theta, z) = (a \cos\theta, \ a \sin\theta, \ z) , \quad (\theta, z) \in [0, 2\pi] \times [0, h] . $$
The cone $z = \sqrt{x^2 + y^2}$ with $0 \le z \le h$ has the parametrization
$$ \mathbf{r}(s, \theta) = (s \cos\theta, \ s \sin\theta, \ s) , \quad (s, \theta) \in [0, h] \times [0, 2\pi] , $$
in which $s$ is the height and also the distance from the $z$-axis. The whole side $s = 0$ goes to the tip $\mathbf{0}$ of the cone. The cone is also the graph of $f(x, y) = \sqrt{x^2 + y^2}$ over the disc of radius $h$. But $f$ has no partial derivatives at the origin, so this graph is not a parametrized surface in the sense of @def:parametrized-surface.
:::

## The torus

Take the circle of radius $a$ with the centre $(R, 0, 0)$ in the $xz$-plane, where $0 < a < R$, and turn it around the $z$-axis. The surface it sweeps out is a **torus**, the surface of a ring. A point of the circle has the coordinates $x = R + a \cos v$ and $z = a \sin v$. When we turn it by the angle $u$ around the $z$-axis, it moves to
$$ \mathbf{r}(u, v) = \big( (R + a \cos v) \cos u, \ (R + a \cos v) \sin u, \ a \sin v \big) , \quad (u, v) \in [0, 2\pi] \times [0, 2\pi] . $$ {#eq:surf-torus}
The coordinate curves with $v$ fixed are horizontal circles around the $z$-axis, of the radius $R + a \cos v$. The coordinate curves with $u$ fixed are copies of the first circle, of radius $a$. @fig:surf-torus shows both. The map is one to one on the interior of the square, and on the boundary it glues the opposite sides: $\mathbf{r}(0, v) = \mathbf{r}(2\pi, v)$ and $\mathbf{r}(u, 0) = \mathbf{r}(u, 2\pi)$.

::: figure fig:surf-torus {fig=n2-torus width=0.7}
The torus @eq:surf-torus with $R = 2$ and $a = 0.7$. The horizontal circle in colour has $v = 0$; it is the outer equator, of radius $R + a$. The small circle in colour has $u = 0$; it is the circle of radius $a$ that we turn around the $z$-axis.
:::

## Surfaces of revolution

The sphere, the cylinder, the cone and the torus all come from a curve in the $xz$-plane that we turn around the $z$-axis. Let $t \mapsto (g(t), h(t))$ for $c \le t \le d$ be a curve of class $C^1$ with $g(t) \ge 0$. Turning the point $(g(t), 0, h(t))$ by the angle $\theta$ around the $z$-axis gives the **surface of revolution**
$$ \mathbf{r}(t, \theta) = \big( g(t) \cos\theta, \ g(t) \sin\theta, \ h(t) \big) , \quad (t, \theta) \in [c, d] \times [0, 2\pi] . $$ {#eq:surf-revolution}
The curve $(g, h)$ is the **profile curve** of the surface, and $g(t)$ is the distance of the point from the axis. The coordinate curves with $t$ fixed are the circles of radius $g(t)$ at the height $h(t)$, and the coordinate curves with $\theta$ fixed are copies of the profile curve, as @fig:surf-revolution shows.

::: figure fig:surf-revolution {fig=n2-surface-of-revolution width=0.85}
A surface of revolution. On the left, the profile curve $(g(t), h(t))$ in the $xz$-plane, with $g(t) = 1 + 0.4 \sin(2t)$ and $h(t) = t$ for $0 \le t \le 3$. On the right, the surface that it sweeps out when it turns around the $z$-axis. The circle in colour has the radius $g(t)$ at the height $h(t)$ for $t = 2$.
:::

The sphere of radius $a$ has the profile $g(t) = a \sin t$, $h(t) = a \cos t$ for $0 \le t \le \pi$. The cylinder has $g = a$ and $h(t) = t$, the cone has $g(t) = h(t) = t$, and the torus has $g(v) = R + a \cos v$ and $h(v) = a \sin v$.

::: check chk:surf-parametrized
1. Parametrize the part of the plane $x + y + z = 1$ with $x \ge 0$, $y \ge 0$ and $z \ge 0$ as a graph over a region of the $xy$-plane.
2. Parametrize the paraboloid $z = x^2 + y^2$ with $z \le 4$ as a surface of revolution. What are $g$ and $h$?
:::
