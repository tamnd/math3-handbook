---
title: Cylindrical and spherical coordinates
---

In space, solids with an axis of symmetry are simple in cylindrical coordinates, and balls, cones and shells are simple in spherical coordinates. Both are changes of variables with a known Jacobian determinant from Chapter 5.

## Cylindrical coordinates

The cylindrical map $\mathbf{C}(r, \theta, z) = (r\cos\theta, \, r\sin\theta, \, z)$ has the Jacobian determinant $r$ (@eq:chain-cylindrical). The proof of @thm:polar-integral works without change, with an extra variable $z$. If $E$ is the image under $\mathbf{C}$ of a compact Jordan measurable set $D$ of points $(r, \theta, z)$ with $r \ge 0$, and $\mathbf{C}$ is one to one on the interior of $D$, then
$$ \iiint_E f \, dV = \iiint_D f(r\cos\theta, \, r\sin\theta, \, z) \, r \, dr \, d\theta \, dz . $$ {#eq:cov-cylindrical}
@fig:cov-cylindrical-element shows the small cylindrical box with the sides $\Delta r$, $r \, \Delta\theta$ and $\Delta z$.

::: figure fig:cov-cylindrical-element {fig=n2-cylindrical-element width=0.6}
A small cylindrical box: the points with $r \le \rho \le r + \Delta r$, $\theta \le \phi \le \theta + \Delta\theta$ and $z \le \zeta \le z + \Delta z$. Its sides are $\Delta r$, about $r \, \Delta\theta$ and $\Delta z$, so its volume is about $r \, \Delta r \, \Delta\theta \, \Delta z$.
:::

::: example ex:cov-cylinder-inertia (A solid cylinder)
Let $E$ be the solid cylinder $x^2 + y^2 \le R^2$, $0 \le z \le H$, with constant density $\rho_0$ and mass $m = \rho_0 \pi R^2 H$. Its moment of inertia about the $z$-axis (@def:moment-of-inertia) is
$$ I = \iiint_E (x^2 + y^2) \, \rho_0 \, dV = \rho_0 \int_0^H \int_0^{2\pi} \int_0^R r^2 \cdot r \, dr \, d\theta \, dz = \rho_0 \, H \, 2\pi \, \frac{R^4}{4} = \frac12 m R^2 . $$
A thin ring of the same mass and radius has $I = mR^2$, since all of its mass is at the distance $R$. The solid cylinder has half of that, because much of its mass is near the axis.
:::

## Spherical coordinates

::: theorem thm:spherical-integral (Integrals in spherical coordinates) {lean="none: Mathlib has no spherical coordinates"}
Let $0 \le a < b$, $0 \le \varphi_1 < \varphi_2 \le \pi$ and $\theta_1 < \theta_2 \le \theta_1 + 2\pi$, and let $E$ be the image of the box $D = [a, b] \times [\varphi_1, \varphi_2] \times [\theta_1, \theta_2]$ under the spherical map $\mathbf{S}$ (@def:spherical-map). Then for each function $f$ that is continuous on $E$,
$$ \iiint_E f \, dV = \int_{\theta_1}^{\theta_2} \int_{\varphi_1}^{\varphi_2} \int_a^b f\big( \mathbf{S}(\rho, \varphi, \theta) \big) \, \rho^2 \sin\varphi \, d\rho \, d\varphi \, d\theta . $$ {#eq:cov-spherical}
:::

::: proof
The map $\mathbf{S}$ is of class $C^1$ on $\mathbb{R}^3$, and its Jacobian determinant is $\rho^2 \sin\varphi$ (@prop:chain-spherical-determinant). At an interior point of $D$ we have $\rho > 0$ and $0 < \varphi < \pi$, so the determinant is positive. The map is one to one there: $\rho$ is the distance to the origin, $\varphi$ is the angle from the positive $z$-axis, which lies in $(0, \pi)$. The angle $\theta$ is determined up to a multiple of $2\pi$ by the shadow of the point in the $(x, y)$-plane, which is not the origin. So @cor:cov-boundary applies, and Fubini's theorem on the box $D$ (@cor:mult-iterated) gives the iterated integral.
:::

The same proof works when $\rho$ runs between two continuous functions of $(\varphi, \theta)$. @fig:cov-spherical-element shows the factor: a small spherical box has the sides $\Delta\rho$, $\rho \, \Delta\varphi$ along a meridian and $\rho\sin\varphi \, \Delta\theta$ along a circle of latitude, as Chapter 5 explained.

::: figure fig:cov-spherical-element {fig=n2-spherical-element width=0.6}
A small spherical box, the set of points with $\rho$, $\varphi$ and $\theta$ in small intervals. Its three sides are $\Delta\rho$ along the ray from the origin, $\rho \, \Delta\varphi$ along the meridian, and $\rho \sin\varphi \, \Delta\theta$ along the circle of latitude of radius $\rho\sin\varphi$. Its volume is about $\rho^2 \sin\varphi \, \Delta\rho \, \Delta\varphi \, \Delta\theta$.
:::

::: example ex:cov-ball-volume (The volume of a ball)
The ball of radius $R$ about the origin is the image of $[0, R] \times [0, \pi] \times [0, 2\pi]$. Its volume is
$$ \int_0^{2\pi} \int_0^\pi \int_0^R \rho^2 \sin\varphi \, d\rho \, d\varphi \, d\theta = 2\pi \cdot 2 \cdot \frac{R^3}{3} = \frac43 \pi R^3 . $$
The middle factor is $\int_0^\pi \sin\varphi \, d\varphi = 2$.
:::

::: example ex:cov-cone (An ice cream cone)
Let $E$ be the part of the unit ball that lies inside the cone $\varphi \le \pi/6$ around the positive $z$-axis. Its volume is
$$ \int_0^{2\pi} \int_0^{\pi/6} \int_0^1 \rho^2 \sin\varphi \, d\rho \, d\varphi \, d\theta = 2\pi \cdot \Big( 1 - \frac{\sqrt3}{2} \Big) \cdot \frac13 \approx 0.2806 . $$
In cylindrical coordinates the same solid needs two pieces, because its top is a sphere and its side is a cone.
:::

::: example ex:cov-ball-inertia (The moment of inertia of a ball)
A solid ball of radius $R$ with constant density and mass $m$ has the density $\rho_0 = 3m/(4\pi R^3)$. In spherical coordinates the squared distance to the $z$-axis is $x^2 + y^2 = \rho^2 \sin^2\varphi$, so
$$ I = \rho_0 \int_0^{2\pi} \int_0^\pi \int_0^R \rho^2 \sin^2\varphi \cdot \rho^2 \sin\varphi \, d\rho \, d\varphi \, d\theta = \rho_0 \cdot 2\pi \cdot \frac43 \cdot \frac{R^5}{5} = \frac25 m R^2 , $$
since $\int_0^\pi \sin^3\varphi \, d\varphi = \frac43$. A ball rolls down a slope faster than a hollow ball of the same mass and radius, because less of its kinetic energy goes into the rotation.
:::

## Singularities in space

The function $\rho^{-p} = (x^2 + y^2 + z^2)^{-p/2}$ on the shell $\varepsilon \le \rho \le 1$ has the integral
$$ \int_0^{2\pi} \int_0^\pi \int_\varepsilon^1 \rho^{-p} \rho^2 \sin\varphi \, d\rho \, d\varphi \, d\theta = 4\pi \int_\varepsilon^1 \rho^{2 - p} \, d\rho . $$
As $\varepsilon \to 0$ this has a finite limit if and only if $p < 3$. The gravitational potential of a point mass is proportional to $1/\rho$ and its force to $1/\rho^2$. Both have finite integrals near the point, so the potential and the force of a solid body with a bounded density are finite, also at points inside the body.

::: check chk:cov-spherical
1. Use cylindrical coordinates to find the volume of the solid $x^2 + y^2 \le z \le 1$.
2. Compute $\iiint_B (x^2 + y^2 + z^2) \, dV$ over the unit ball $B$.
3. Find the volume of the shell $1 \le \rho \le 2$ with $0 \le \varphi \le \pi/2$.
:::
