---
title: Polar, cylindrical and spherical coordinates
---

A radar screen gives the position of a plane by its distance $r$ and its bearing $\theta$, not by $x$ and $y$. The two descriptions are linked by a map, and the chain rule turns derivatives in one description into derivatives in the other.

::: definition def:polar-map (Polar coordinates)
The polar map is $\mathbf{P} \colon (0, \infty) \times \mathbb{R} \to \mathbb{R}^2$,
$$ \mathbf{P}(r, \theta) = (r \cos\theta, \ r \sin\theta) . $$
The numbers $r$ and $\theta$ with $(x, y) = \mathbf{P}(r, \theta)$ are **polar coordinates** of the point $(x, y)$.
:::

::: lean def:polar-map
:::

Each point other than the origin has the polar coordinates $r = \sqrt{x^2 + y^2}$ and an angle $\theta$, unique up to a multiple of $2\pi$. On the strip $(0, \infty) \times (-\pi, \pi)$ the map $\mathbf{P}$ is a bijection onto the plane without the half line $\{(x, 0) : x \le 0\}$. Its Jacobian matrix and its determinant are
$$ J_{\mathbf{P}}(r, \theta) = \begin{bmatrix} \cos\theta & -r \sin\theta \\ \sin\theta & r \cos\theta \end{bmatrix}, \qquad \det J_{\mathbf{P}}(r, \theta) = r \cos^2\theta + r \sin^2\theta = r . $$ {#eq:chain-polar-jacobian}
The columns are the velocities of the coordinate curves: the first column, $(\cos\theta, \sin\theta)$, is the unit vector along the ray, and the second, $r(-\sin\theta, \cos\theta)$, is the velocity along the circle of radius $r$. The two columns are orthogonal, of lengths 1 and $r$. So $\mathbf{P}$ maps a small rectangle with sides $\Delta r$ and $\Delta\theta$ to a curved piece of a ring that is close to a rectangle with sides $\Delta r$ and $r \, \Delta\theta$. Its area is about $r \, \Delta r \, \Delta\theta$, as @fig:chain-polar-grid shows. Chapter 11 builds the change of variables in double integrals on this factor $r$.

::: figure fig:chain-polar-grid {fig=n2-polar-grid width=0.95}
The polar map. (a) A grid of the rectangle $0.5 \le r \le 2$, $0 \le \theta \le \pi/2$ in the $(r, \theta)$ plane, with one small cell shaded. (b) Its image under $\mathbf{P}$: rays and quarter circles. The shaded cell goes to a piece of a ring with sides $\Delta r$ and about $r \, \Delta\theta$, so the cells far from the origin have larger images. The factor is $\det J_{\mathbf{P}} = r$.
:::

## Derivatives in polar coordinates

Let $u(x, y)$ be differentiable, and let $v(r, \theta) = u(r\cos\theta, r\sin\theta)$ be the same function in polar coordinates. By @eq:chain-classical,
$$ \frac{\partial v}{\partial r} = \cos\theta \, \frac{\partial u}{\partial x} + \sin\theta \, \frac{\partial u}{\partial y}, \qquad \frac{\partial v}{\partial \theta} = -r\sin\theta \, \frac{\partial u}{\partial x} + r\cos\theta \, \frac{\partial u}{\partial y} . $$ {#eq:chain-polar-partials}
In matrices, this is $\begin{bmatrix} v_r & v_\theta \end{bmatrix} = \begin{bmatrix} u_x & u_y \end{bmatrix} J_{\mathbf{P}}$. The first formula says that $\partial v / \partial r$ is the derivative of $u$ in the unit direction $(\cos\theta, \sin\theta)$ along the ray. The second says that $\frac{1}{r} \partial v / \partial \theta$ is the derivative of $u$ in the orthogonal unit direction $(-\sin\theta, \cos\theta)$. These two unit vectors form an orthonormal basis, so the squares of the two components of $\nabla u$ add up to its squared length:
$$ \lVert \nabla u \rVert^2 = \Big( \frac{\partial v}{\partial r} \Big)^2 + \frac{1}{r^2} \Big( \frac{\partial v}{\partial \theta} \Big)^2 . $$ {#eq:chain-polar-gradient}
For $u = x^2 + y^2$ we get $v = r^2$, $v_r = 2r$, $v_\theta = 0$, and $\lVert \nabla u \rVert^2 = 4r^2 = 4(x^2 + y^2)$, as a direct computation confirms. For $u = y/x$ on $x > 0$ we get $v = \tan\theta$, which depends only on $\theta$, and $\lVert \nabla u \rVert^2 = \sec^4\theta / r^2$.

## Cylindrical coordinates

In space, keep $z$ and use polar coordinates in the $(x, y)$ plane. The cylindrical map is
$$ \mathbf{C}(r, \theta, z) = (r\cos\theta, \ r\sin\theta, \ z), \qquad J_{\mathbf{C}} = \begin{bmatrix} \cos\theta & -r\sin\theta & 0 \\ \sin\theta & r\cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix}, \qquad \det J_{\mathbf{C}} = r . $$ {#eq:chain-cylindrical}
The numbers $(r, \theta, z)$ are the **cylindrical coordinates** of the point. The sets $r = \text{const}$ are cylinders around the $z$-axis, which gives the name; see @fig:chain-cylindrical-coordinates.

::: figure fig:chain-cylindrical-coordinates {fig=n2-cylindrical-coordinates width=0.6}
Cylindrical coordinates of a point $\mathbf{p}$ in space. The point lies on the cylinder of radius $r$ around the $z$-axis, at the height $z$, and its shadow in the $(x, y)$ plane has the polar angle $\theta$.
:::

## Spherical coordinates

A point of the Earth is given by its latitude and longitude. In mathematics we measure the angle from the north pole instead of from the equator.

::: definition def:spherical-map (Spherical coordinates)
The spherical map is $\mathbf{S} \colon (0, \infty) \times (0, \pi) \times \mathbb{R} \to \mathbb{R}^3$,
$$ \mathbf{S}(\rho, \varphi, \theta) = (\rho \sin\varphi \cos\theta, \ \rho \sin\varphi \sin\theta, \ \rho \cos\varphi) . $$
The numbers $(\rho, \varphi, \theta)$ are **spherical coordinates** of the point $\mathbf{S}(\rho, \varphi, \theta)$: $\rho$ is its distance from the origin and $\varphi$ is its angle from the positive $z$-axis. The angle $\theta$ is the polar angle of its shadow in the $(x, y)$ plane.
:::

::: lean def:spherical-map
:::

@fig:chain-spherical-coordinates shows the three coordinates. Physics books often swap the names $\varphi$ and $\theta$, so check the convention of each book. The Jacobian matrix of $\mathbf{S}$ is
$$ J_{\mathbf{S}} = \begin{bmatrix} \sin\varphi\cos\theta & \rho\cos\varphi\cos\theta & -\rho\sin\varphi\sin\theta \\ \sin\varphi\sin\theta & \rho\cos\varphi\sin\theta & \rho\sin\varphi\cos\theta \\ \cos\varphi & -\rho\sin\varphi & 0 \end{bmatrix} . $$

::: figure fig:chain-spherical-coordinates {fig=n2-spherical-coordinates width=0.6}
Spherical coordinates of a point $\mathbf{p}$. The segment from the origin to $\mathbf{p}$ has the length $\rho$ and makes the angle $\varphi$ with the $z$-axis. Its shadow in the $(x, y)$ plane has the length $\rho\sin\varphi$ and the polar angle $\theta$, and the height of $\mathbf{p}$ is $\rho\cos\varphi$.
:::

We could expand the determinant of $J_{\mathbf{S}}$ by its last row. The chain rule gives a shorter way. The point $\mathbf{S}(\rho, \varphi, \theta)$ has the cylindrical coordinates $r = \rho\sin\varphi$, the same $\theta$, and $z = \rho\cos\varphi$. So $\mathbf{S} = \mathbf{C} \circ \mathbf{Q}$, where $\mathbf{Q}(\rho, \varphi, \theta) = (\rho\sin\varphi, \ \theta, \ \rho\cos\varphi)$ in the order $(r, \theta, z)$.

::: proposition prop:chain-spherical-determinant (The determinant of the spherical map)
$\det J_{\mathbf{S}}(\rho, \varphi, \theta) = \rho^2 \sin\varphi$.
:::

::: proof
The Jacobian matrix of $\mathbf{Q}$ is
$$ J_{\mathbf{Q}} = \begin{bmatrix} \sin\varphi & \rho\cos\varphi & 0 \\ 0 & 0 & 1 \\ \cos\varphi & -\rho\sin\varphi & 0 \end{bmatrix} . $$
Expand by the second row: the only entry that is not 0 is the 1 in row 2 and column 3, with the sign $(-1)^{2+3} = -1$, so
$$ \det J_{\mathbf{Q}} = -\det \begin{bmatrix} \sin\varphi & \rho\cos\varphi \\ \cos\varphi & -\rho\sin\varphi \end{bmatrix} = -(-\rho\sin^2\varphi - \rho\cos^2\varphi) = \rho . $$
By @eq:chain-det and @eq:chain-cylindrical, $\det J_{\mathbf{S}} = \det J_{\mathbf{C}}(\mathbf{Q}) \cdot \det J_{\mathbf{Q}} = \rho\sin\varphi \cdot \rho$.
:::

::: lean prop:chain-spherical-determinant
:::

The factor $\rho^2\sin\varphi$ has a picture. A small box with sides $\Delta\rho$, $\Delta\varphi$ and $\Delta\theta$ goes to a piece of a spherical shell with sides about $\Delta\rho$, $\rho\,\Delta\varphi$ along a meridian, and $\rho\sin\varphi\,\Delta\theta$ along a circle of latitude. That circle has the radius $\rho\sin\varphi$. The product of the three sides is $\rho^2\sin\varphi \, \Delta\rho \, \Delta\varphi \, \Delta\theta$.

::: check chk:chain-coordinates
1. Find the polar coordinates of $(-1, \sqrt 3)$ and the spherical coordinates of $(0, 1, 1)$.
2. Let $u(x, y) = x$. Find $v(r, \theta)$ and check @eq:chain-polar-gradient.
:::
