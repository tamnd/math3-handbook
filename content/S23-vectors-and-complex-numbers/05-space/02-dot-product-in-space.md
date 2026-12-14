---
title: The dot product in space
---

The string of @fig:space-opening climbs 2 m while it crosses the room. Is it steep or nearly flat? To answer, we need the angle between two vectors in space. In the plane, Chapter 3 found angles with the dot product. In space the same method works with one more term.

## The dot product with three components

For $\mathbf{u} = (u_1, u_2, u_3)$ and $\mathbf{v} = (v_1, v_2, v_3)$, the [[dot-product>]] is
$$ \mathbf{u} \cdot \mathbf{v} = u_1 v_1 + u_2 v_2 + u_3 v_3. $$ {#eq:space-dot}
For example, $(1, 2, 3) \cdot (4, -5, 6) = 4 - 10 + 18 = 12$. The rules of Chapter 3 hold with the same proofs: $\mathbf{u} \cdot \mathbf{v} = \mathbf{v} \cdot \mathbf{u}$, $\mathbf{u} \cdot (\mathbf{v} + \mathbf{w}) = \mathbf{u} \cdot \mathbf{v} + \mathbf{u} \cdot \mathbf{w}$, $(t\mathbf{u}) \cdot \mathbf{v} = t(\mathbf{u} \cdot \mathbf{v})$, and
$$ \mathbf{v} \cdot \mathbf{v} = v_1^2 + v_2^2 + v_3^2 = \lVert \mathbf{v} \rVert^2 $$
by @thm:space-length.

## The angle between two vectors

The [[angle>]] between two nonzero vectors in space is the angle between their arrows from one point, from $0^\circ$ to $180^\circ$. Two arrows from one point lie in one plane, so this is an angle of plane geometry.

::: proposition prop:space-angle (Angle in space)
Let $\mathbf{u}$ and $\mathbf{v}$ be nonzero vectors in space, and let $\theta$ be the angle between them. Then
$$ \cos\theta = \frac{\mathbf{u} \cdot \mathbf{v}}{\lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert}. $$ {#eq:space-angle}
In particular, $\mathbf{u}$ and $\mathbf{v}$ are perpendicular if and only if $\mathbf{u} \cdot \mathbf{v} = 0$.
:::

::: proof
Let $\overrightarrow{OU} = \mathbf{u}$ and $\overrightarrow{OV} = \mathbf{v}$. If $O$, $U$ and $V$ are not on one line, they lie in one plane and form a triangle with the angle $\theta$ at $O$. The law of cosines from geometry gives
$$ UV^2 = OU^2 + OV^2 - 2 \cdot OU \cdot OV \cos\theta. $$
By the rules of the dot product, $UV^2 = \lVert \mathbf{v} - \mathbf{u} \rVert^2 = (\mathbf{v} - \mathbf{u}) \cdot (\mathbf{v} - \mathbf{u}) = \lVert \mathbf{u} \rVert^2 + \lVert \mathbf{v} \rVert^2 - 2\,\mathbf{u} \cdot \mathbf{v}$. Compare the two equations: $\mathbf{u} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert \cos\theta$. If $O$, $U$ and $V$ are on one line, then $\mathbf{v} = k\mathbf{u}$ with $k \ne 0$, and $\theta$ is $0^\circ$ for $k > 0$ and $180^\circ$ for $k < 0$. Then both sides of @eq:space-angle are $k / |k| = \pm 1$. Finally, $\theta = 90^\circ$ exactly when $\cos\theta = 0$, that is, when $\mathbf{u} \cdot \mathbf{v} = 0$.
:::

::: lean prop:space-angle
:::

So the test for perpendicular vectors is the same as in the plane. For example, $(1, 2, 2) \cdot (2, 1, -2) = 2 + 2 - 4 = 0$, so these two vectors are perpendicular, although no component is $0$. A drawing of the two arrows can hide this, because a flat picture changes angles.

::: example ex:space-cube-diagonal
What angle does a long diagonal of a cube make with an edge? Take the unit cube with the corners $(0, 0, 0)$ and $(1, 1, 1)$. At the corner $V = (1, 0, 0)$, the edge goes along $\mathbf{e}_2 = (0, 1, 0)$, and the long diagonal goes to $(0, 1, 1)$, along $\mathbf{w} = (-1, 1, 1)$ (@fig:space-cube-angle). By @eq:space-angle,
$$ \cos\theta = \frac{(0, 1, 0) \cdot (-1, 1, 1)}{1 \cdot \sqrt{3}} = \frac{1}{\sqrt{3}}, $$
so $\theta \approx 54.7^\circ$. Every cube gives the same angle, because a larger cube is a scaled copy of this one.
:::

::: figure fig:space-cube-angle {fig=s23-space-cube-angle width=0.5}
A long diagonal and an edge of a cube meet at the corner $V$ at an angle of about $54.7^\circ$, with $\cos\theta = 1 / \sqrt{3}$.
:::

## The angle of the string

The angle between a line and the floor is the angle between the line and its shadow on the floor, where the light falls straight down. The shadow of a vector $(x, y, z)$ on the floor is $(x, y, 0)$.

::: example ex:space-string-angle
The string of @ex:space-string goes along $\mathbf{v} = (-3, 6, 2)$, of length 7. Its shadow is $\mathbf{s} = (-3, 6, 0)$, of length $\sqrt{45}$. By @eq:space-angle,
$$ \cos\varphi = \frac{9 + 36 + 0}{7\sqrt{45}} = \frac{\sqrt{45}}{7} \approx 0.958, $$
so the string makes an angle $\varphi \approx 16.6^\circ$ with the floor. It is nearly flat. The angle with the vertical $\mathbf{e}_3$ has $\cos = 2/7$, which is about $73.4^\circ = 90^\circ - 16.6^\circ$, as it should be.
:::

The [[vector-projection]] of Chapter 3 works in space with the same formula, $\operatorname{proj}_{\mathbf{v}} \mathbf{u} = \frac{\mathbf{u} \cdot \mathbf{v}}{\mathbf{v} \cdot \mathbf{v}}\mathbf{v}$. The shadow $\mathbf{s}$ above is a projection of a different kind, on a plane, and @exr:space-shadow connects the two.

::: pitfall pit:space-many-perpendicular (In space, many directions are perpendicular to one vector)
In the plane, all vectors perpendicular to a nonzero vector $\mathbf{n}$ are multiples of one vector; Chapter 4 used this. In space this is false. The vectors $(1, 0, 0)$ and $(0, 1, 0)$ are both perpendicular to $\mathbf{e}_3$, and they are not parallel. All the vectors perpendicular to $\mathbf{e}_3$ lie along the floor. So a line in space has no single normal direction, and a normal vector belongs to a plane, as @sec:planes shows.
:::

::: check chk:dot-product-in-space
1. Compute $(2, -1, 3) \cdot (1, 4, 1)$. Are the two vectors perpendicular?
2. Find a number $k$ with $(1, k, 2) \cdot (3, 1, -1) = 0$.
3. Find the angle between $(1, 1, 0)$ and $(1, 0, 1)$.
:::
