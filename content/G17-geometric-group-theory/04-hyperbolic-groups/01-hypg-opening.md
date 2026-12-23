---
title: Two kinds of triangle
---

Take the triangle in the plane with the corners $(0, 0)$, $(n, 0)$ and $(0, n)$. The middle $(\frac n2, \frac n2)$ of the long side has the distance $\frac n2$ from the two other sides. This number grows with $n$.

In a tree two points are joined by exactly one geodesic. The three sides of a triangle form a tripod: they meet in one point, and each side lies in the union of the two others. The distance is always $0$.

In the hyperbolic plane the distance is not $0$, but there is one bound for all triangles.

## Ideal triangles

Let $\mathbb{H}^2$ be the upper half-plane. A line of $\mathbb{H}^2$ is a vertical half-line or a half-circle with its centre on the real axis. Its ends are two different points of $\mathbb{R} \cup \{\infty\}$, and each two different points there are the ends of exactly one line. An ideal triangle consists of three different points of $\mathbb{R} \cup \{\infty\}$, its corners, and the three lines between them, its sides. The corners are not points of $\mathbb{H}^2$, and the sides are infinitely long.

::: lemma lem:hypg-vertical (Distance to a vertical line)
The distance $s$ of the point $x + iy$ from the line $\operatorname{Re} z = x_0$ satisfies $\sinh s = \frac{\lvert x - x_0 \rvert}{y}$.
:::

::: proof
Let $h = \lvert x - x_0 \rvert$. By @eq:qiso-half-plane the distance $d$ to $x_0 + it$ satisfies
$$ \cosh d = 1 + \frac{h^2 + (t - y)^2}{2ty} = \frac{h^2 + y^2}{2ty} + \frac{t}{2y} \geq \frac{\sqrt{h^2 + y^2}}{y} , $$
with equality for $t = \sqrt{h^2 + y^2}$. So $\cosh^2 s = 1 + \frac{h^2}{y^2}$.
:::

::: proposition prop:hypg-plane (Triangles in the hyperbolic plane)
Let a triangle in $\mathbb{H}^2$ have its corners in $\mathbb{H}^2$, or let it be ideal. Each point of a side has at most the distance $\log(1 + \sqrt2) = 0.8814$ from the union of the two other sides. For the triangles with corners in $\mathbb{H}^2$ no smaller constant is possible.
:::

::: proof
*Ideal triangles.* The maps $z \mapsto -\frac{1}{z - a}$ and $z \mapsto \lambda z + t$ with $\lambda > 0$ are isometries. The first moves the corner $a$ to $\infty$, and the second moves two real points to $-1$ and $1$. So let the corners be $-1, 1, \infty$, and let $p$ lie on the side between $-1$ and $1$. This is the half-circle $\lvert z \rvert = 1$, and $p = e^{i\theta}$ with $0 < \theta < \pi$. By @lem:hypg-vertical its distances $s_1$ and $s_2$ from the two vertical sides satisfy
$$ \sinh s_1 \sinh s_2 = \frac{1 - \cos\theta}{\sin\theta} \cdot \frac{1 + \cos\theta}{\sin\theta} = 1 . $$
So the smaller one is at most the number $s$ with $\sinh s = 1$, which is $\log(1 + \sqrt2)$. For $p = i$ both are equal to it.

*Corners in $\mathbb{H}^2$.* If the three corners lie on one line, then one side is the union of the two others, and each of these lies in the first. So let $x, y, z$ not lie on a line, and let $p$ be an inner point of the side $[x, y]$. Use the disc model with $p$ at the centre $0$. The rays from $0$ through $x$, $y$ and $z$ are radii. They end at points $x', y', z'$ of the unit circle, and $x' = -y'$. By the first part we may assume that a point $q$ on the line from $x'$ to $z'$ has $d(p, q) \leq \log(1 + \sqrt2)$, since the other case is the same with $y$. The line from $x'$ to $z'$ cuts the disc in two parts. The points $x$ and $z$ lie on the radii to $x'$ and $z'$, so they are in the part of $0$. The line through $x$ and $z$ meets the line from $x'$ to $z'$ in at most one point, so $[x, z]$ stays in the part of $0$. It meets the diameters through $x$ and through $z$ only at its ends, so it stays in the sector between the radii to $x'$ and $z'$. So it crosses the radius through $q$ at a point $q'$ between $0$ and $q$, and $d(p, q') \leq d(p, q)$.

*No smaller constant.* Let the corners be $x_n = e^{i/n}$, $y_n = e^{i(\pi - 1/n)}$ and $z_n = in$, and let $p = i$. The point $p$ lies on $[x_n, y_n]$. The line through $x_n$ and $z_n$ is a half-circle with the equation $x^2 + y^2 - 1 = 2c_n(x - \cos\frac1n)$, and $z_n$ gives $c_n = -\frac{n^2 - 1}{2\cos(1/n)}$. So $\lvert c_n \rvert \to \infty$. On a compact part of $\mathbb{H}^2$ the left side is bounded, so the points of the line there have a real part that tends to $1$ uniformly. The points at distance at most $1$ from $p$ form a compact set. Hence the distance of $p$ from $[x_n, z_n]$ has a lower limit of at least the distance from $\operatorname{Re} z = 1$, which is $\log(1 + \sqrt2)$. By the reflection $z \mapsto -\bar z$ the same holds for $[y_n, z_n]$.
:::

::: example ex:hypg-ideal (The inscribed circle of an ideal triangle)
Let the corners be $-1, 1, \infty$ (@fig:hypg-ideal). The Euclidean circle with the centre $2i$ and the radius $1$ touches the three sides at $i$ and at $\pm 1 + 2i$. It meets the imaginary axis at $i$ and $3i$, so its hyperbolic centre is $i\sqrt3$ and its hyperbolic radius is $\frac12 \log 3 = 0.5493$. The three points of contact have the distance $\operatorname{arcosh} \frac32 = 0.9624$ from each other. They are not the nearest points: the point of the side $\operatorname{Re} z = 1$ that is nearest to $i$ is $1 + i\sqrt2$, at the distance $0.8814$.
:::

::: figure fig:hypg-ideal {fig=g17-hypg-ideal width=1.0}
An ideal triangle with its inscribed circle. (a) In the half-plane, with the corners $-1$, $1$ and $\infty$. The coloured segments join $i$ to the nearest points $\pm 1 + i\sqrt2$ of the two other sides, at the distance $0.8814$. (b) The same in the disc.
:::

::: check chk:hypg-opening
1. What is the distance of the point $e^{i\theta}$ with $\cos\theta = \frac35$ from the line $\operatorname{Re} z = 1$?
2. The corners of a triangle in the plane have the coordinates $(0, 0)$, $(0.1, 0)$, $(0, 0.1)$. How far is a side at most from the two others? Why does this say nothing about large triangles?
:::
