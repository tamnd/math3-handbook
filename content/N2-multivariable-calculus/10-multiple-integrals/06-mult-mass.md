---
title: Area, volume and mass
---

The integral over a region adds up small contributions $f(\mathbf{x}) \, v(R)$, one for each small box $R$. Each quantity that is built this way from small pieces is an integral. With $f = 1$ we get the area of a plane region or the volume of a solid. With $f$ a density we get a mass.

Let a thin plate fill a region $D$ of the plane, and let $\rho(x, y) > 0$ be its density, the mass per unit of area. A small rectangle $R$ around the point $(x, y)$ has a mass close to $\rho(x, y) \, v(R)$. The sum of these masses is a Riemann sum of $\rho$, so the mass of the plate is $m = \iint_D \rho \, dA$. The same holds for a solid in $\mathbb{R}^3$, with the mass per unit of volume.

## The centre of mass

A plate rests on the point of a needle without falling when the needle is under its centre of mass. For two masses $m_1$ and $m_2$ at the points $x_1$ and $x_2$ of a rod, the balance point $\bar x$ has $m_1 (x_1 - \bar x) + m_2 (x_2 - \bar x) = 0$, so $\bar x = (m_1 x_1 + m_2 x_2)/(m_1 + m_2)$. For a plate, the sum becomes an integral.

::: definition def:centre-of-mass (Centre of mass)
Let $D \subseteq \mathbb{R}^n$ be Jordan measurable with $v(D) > 0$, and let $\rho$ be continuous and positive on the closure of $D$. The mass of $D$ with the density $\rho$ is $m = \int_D \rho$. The **centre of mass** of $D$ is the point $\bar{\mathbf{x}}$ with the coordinates
$$ \bar x_i = \frac{1}{m} \int_D x_i \, \rho(\mathbf{x}) \, d\mathbf{x} , \qquad i = 1, \dots, n . $$
When $\rho$ is constant, $\bar{\mathbf{x}}$ does not depend on $\rho$, and it is the centroid of $D$.
:::

::: lean def:centre-of-mass
:::

The definition says that $\int_D (x_i - \bar x_i) \rho(\mathbf{x}) \, d\mathbf{x} = 0$ for each $i$: the plate balances on each line through $\bar{\mathbf{x}}$ that is parallel to an axis. The integral $\int_D x_i \rho$ is the moment of the plate about the plane $x_i = 0$. A centroid is an average: $\bar x_i$ is the average value $\frac{1}{v(D)} \int_D x_i$ of the coordinate $x_i$ over $D$.

Symmetry saves work. Suppose that $D$ and $\rho$ do not change under the reflection $x_1 \mapsto -x_1$. Then the contributions of $\mathbf{x}$ and of its mirror point to $\int_D x_1 \rho$ cancel, so $\bar x_1 = 0$. For a region of the second type, this is the fact that the integral of an odd function over $[-q, q]$ is 0, applied to the inner integral.

::: example ex:mult-half-disc (The centre of a half disc)
Let $D = \{(x, y) : x^2 + y^2 \le 1, \ y \ge 0\}$ with the constant density 1. Its area is $\pi/2$, half the area of the unit disc. It is symmetric in $x \mapsto -x$, so $\bar x = 0$. It is of the first type with $g = 0$ and $h(x) = \sqrt{1 - x^2}$, so
$$ \iint_D y \, dA = \int_{-1}^1 \Big( \int_0^{\sqrt{1 - x^2}} y \, dy \Big) dx = \int_{-1}^1 \frac{1 - x^2}{2} \, dx = \frac23 . $$
Hence $\bar y = \frac{2/3}{\pi/2} = \frac{4}{3\pi} \approx 0.424$. The centroid lies below the middle height $\frac12$ of the half disc, because the half disc is wider near the bottom, as @fig:mult-centre-of-mass shows.
:::

::: figure fig:mult-centre-of-mass {fig=n2-centre-of-mass width=0.5}
The half disc $x^2 + y^2 \le 1$, $y \ge 0$, and its centroid $(0, 4/(3\pi)) \approx (0, 0.424)$. A plate of this shape balances on a knife edge along the dashed line.
:::

## Moments of inertia

A body that turns about an axis resists a change of its speed of rotation. A small piece of mass $\rho \, v(R)$ at the distance $r$ from the axis moves with the speed $r\omega$ when the body turns with the angular speed $\omega$, so its kinetic energy is $\frac12 \rho \, v(R) \, r^2 \omega^2$. Adding over the pieces gives $\frac12 I \omega^2$, where $I$ is the following integral.

::: definition def:moment-of-inertia (Moment of inertia)
Let $D$ and $\rho$ be as in @def:centre-of-mass, and let $r(\mathbf{x})$ be the distance from $\mathbf{x}$ to a fixed line, the axis. The **moment of inertia** of $D$ about the axis is
$$ I = \int_D r(\mathbf{x})^2 \, \rho(\mathbf{x}) \, d\mathbf{x} . $$
:::

::: lean def:moment-of-inertia
:::

For a plate in the $xy$-plane and the axis through the origin perpendicular to the plate, $r^2 = x^2 + y^2$.

::: example ex:mult-rectangle-inertia (A rectangular plate)
Let $D = [-a, a] \times [-b, b]$ with the density 1, so the mass is $m = 4ab$. About the axis through the centre and perpendicular to the plate,
$$ I = \iint_D (x^2 + y^2) \, dA = 2b \int_{-a}^a x^2 \, dx + 2a \int_{-b}^b y^2 \, dy = \frac{4ab}{3} (a^2 + b^2) = \frac{m}{3} (a^2 + b^2) . $$
For a square plate with $a = b$, $I = \frac23 m a^2$.
:::

::: check chk:mult-mass
1. Find the centroid of the triangle with corners $(0, 0)$, $(1, 0)$ and $(0, 1)$.
2. A square plate $[0, 1]^2$ has the density $\rho(x, y) = x + y$. Find its mass and its centre of mass.
:::
