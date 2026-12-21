---
title: The Gauss map
---

A plane has the same unit normal at each point. On a curved surface the normal turns as the point moves, and the rate at which it turns measures how the surface bends. Gauss made this rate the starting point of the theory: he moved each normal to the origin, so that its tip lies on the unit sphere.

## The definition

Let $S$ be an oriented regular surface with the unit normal field $\mathbf{N}$ (@def:rsf-unit-normal-field, @def:rsf-orientable). Each $\mathbf{N}(\mathbf{p})$ is a unit vector, so it is a point of the unit sphere $S^2 = \{ \mathbf{y} \in \mathbb{R}^3 : \lVert \mathbf{y} \rVert = 1 \}$.

::: definition def:gmap-gauss-map (Gauss map)
The **Gauss map** of the oriented surface $S$ is the map $\mathbf{N} \colon S \to S^2$ that sends each point $\mathbf{p}$ to its unit normal $\mathbf{N}(\mathbf{p})$.
:::

::: lean def:gmap-gauss-map
:::

The Gauss map is smooth. In a chart $\mathbf{x}$ that agrees with the orientation, $\mathbf{N} \circ \mathbf{x} = \mathbf{x}_u \times \mathbf{x}_v / \lVert \mathbf{x}_u \times \mathbf{x}_v \rVert$ by @eq:rsf-chart-normal. The numerator is smooth and the denominator is smooth and positive. A surface that is not orientable still has a Gauss map on each chart, defined up to sign, and all the results of this chapter are local. So we work on the image of one chart, with the normal $\mathbf{N} = \mathbf{x}_u \times \mathbf{x}_v / \lVert \mathbf{x}_u \times \mathbf{x}_v \rVert$, which we call the chart normal. In a chart we write $\mathbf{N}(u, v)$ for $\mathbf{N}(\mathbf{x}(u, v))$ and $\mathbf{N}_u$, $\mathbf{N}_v$ for its partial derivatives.

## Five examples

1. A plane through $\mathbf{p}_0$ with the unit normal $\mathbf{a}$ has $\mathbf{N} = \mathbf{a}$ at each point. The image of the Gauss map is one point.
2. The sphere of radius $r$ about $\mathbf{0}$ has the unit normals $\pm\mathbf{p}/r$. With the outward normal $\mathbf{N}(\mathbf{p}) = \mathbf{p}/r$, the Gauss map is a scaling by $1/r$ onto $S^2$. With the inward normal it is this scaling followed by the antipodal map.
3. The cylinder $x^2 + y^2 = 1$ has the outward normal $\mathbf{N}(x, y, z) = (x, y, 0)$. The whole cylinder goes onto the equator of $S^2$, and each ruling goes to one point.
4. The paraboloid $z = (x^2 + y^2)/2$, with the chart $(x, y) \mapsto (x, y, (x^2 + y^2)/2)$, has $\mathbf{x}_x \times \mathbf{x}_y = (-x, -y, 1)$. So $\mathbf{N} = (-x, -y, 1)/\sqrt{1 + x^2 + y^2}$, and the image is the open upper hemisphere $z > 0$ of $S^2$.
5. The saddle $z = xy$ has $\mathbf{x}_x \times \mathbf{x}_y = (-y, -x, 1)$, so $\mathbf{N} = (-y, -x, 1)/\sqrt{1 + x^2 + y^2}$. The image is again the open upper hemisphere.

The paraboloid and the saddle have the same image, but they are not mapped in the same way. Take a small loop $t \mapsto (\varepsilon\cos t, \varepsilon\sin t)$ around the origin. On the paraboloid the first two coordinates of $\mathbf{N}$ are a positive multiple of $(-\cos t, -\sin t)$. This is the loop turned by the angle $\pi$, and it runs counterclockwise around the north pole, like the loop itself. On the saddle they are a positive multiple of $(-\sin t, -\cos t)$, which runs clockwise. So the Gauss map of the paraboloid keeps the sense of rotation of small loops, and that of the saddle reverses it. @fig:gmap-images shows the three images.

::: figure fig:gmap-images {fig=g3-gmap-images width=1.0}
Top: a cylinder with a parallel and a ruling, a paraboloid and a saddle, each with a small loop around the origin. Bottom: their Gauss images. The cylinder goes onto the equator, and the ruling to one point. The disc $x^2 + y^2 \le 1$ of the paraboloid and of the saddle goes onto a cap, and the image loop turns the same way for the paraboloid and the other way for the saddle.
:::

## The differential of the Gauss map

The differential $d\mathbf{N}_{\mathbf{p}}$ of @def:rsf-differential maps $T_{\mathbf{p}}S$ to the tangent plane of $S^2$ at $\mathbf{N}(\mathbf{p})$. That tangent plane is the plane through $\mathbf{0}$ orthogonal to $\mathbf{N}(\mathbf{p})$, which is $T_{\mathbf{p}}S$ again. We can see this without the sphere. Let $\boldsymbol{\alpha}$ be a curve on $S$ with $\boldsymbol{\alpha}(0) = \mathbf{p}$ and $\boldsymbol{\alpha}'(0) = \mathbf{w}$. Then $\langle \mathbf{N}(\boldsymbol{\alpha}(t)), \mathbf{N}(\boldsymbol{\alpha}(t)) \rangle = 1$ for all $t$, and the derivative at $t = 0$ gives
$$ 2 \, \langle d\mathbf{N}_{\mathbf{p}}(\mathbf{w}), \mathbf{N}(\mathbf{p}) \rangle = 0 . $$
So $d\mathbf{N}_{\mathbf{p}}(\mathbf{w})$ is orthogonal to $\mathbf{N}(\mathbf{p})$, and $d\mathbf{N}_{\mathbf{p}}$ is a linear map of the plane $T_{\mathbf{p}}S$ into itself. In a chart, $d\mathbf{N}_{\mathbf{p}}(\mathbf{x}_u) = \mathbf{N}_u$ and $d\mathbf{N}_{\mathbf{p}}(\mathbf{x}_v) = \mathbf{N}_v$, by the chain rule along the coordinate curves.

In the examples, $d\mathbf{N} = 0$ on the plane, and $d\mathbf{N} = \frac{1}{r}\,\mathrm{id}$ on the sphere with the outward normal. On the cylinder $d\mathbf{N}$ sends the vertical direction $(0, 0, 1)$ to $\mathbf{0}$, because $\mathbf{N}$ is constant along the rulings. It sends the horizontal unit tangent $(-y, x, 0)$ to itself, because along the parallel $t \mapsto (\cos t, \sin t, z_0)$ the normal is $(\cos t, \sin t, 0)$, with the same velocity as the point. The plane does not bend, the sphere bends the same way in each direction, and the cylinder bends in one direction only. The linear map $d\mathbf{N}_{\mathbf{p}}$ records all of this.

::: check chk:gmap-gauss-map
1. Find the Gauss map of the plane $z = 2x - y + 3$ with the normal that has a positive $z$-coordinate.
2. On the paraboloid of example 4, find the image of the circle $x^2 + y^2 = 3$ under the Gauss map.
:::
