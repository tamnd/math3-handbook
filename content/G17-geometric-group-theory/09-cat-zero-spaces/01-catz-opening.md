---
title: Triangles as a definition
---

A triangle in a geodesic space $X$ consists of three points and three geodesics between them, its sides. The triangle inequality for its corners $p, x, y$ is the condition for a plane triangle with the same sides. So there are points $\bar p, \bar x, \bar y \in E^2$ with
$$ |\bar p - \bar x| = d(p, x) , \qquad |\bar p - \bar y| = d(p, y) , \qquad |\bar x - \bar y| = d(x, y) . $$
They form the comparison triangle, which is unique up to a motion of the plane. A point $z$ on a side, say at the fraction $t$ of $[x, y]$, has a comparison point $\bar z$ at the fraction $t$ of $[\bar x, \bar y]$.

In the plane the distance from a corner to a point of the opposite side follows from the three sides. Let $\bar z = (1 - t)\bar x + t\bar y$. The vectors $u = \bar x - \bar p$ and $v = \bar y - \bar p$ satisfy $|(1 - t)u + tv|^2 = (1 - t)|u|^2 + t|v|^2 - t(1 - t)|u - v|^2$, as one sees by multiplying out. So
$$ |\bar p - \bar z|^2 = (1 - t)\, d(p, x)^2 + t\, d(p, y)^2 - t(1 - t)\, d(x, y)^2 . $$ {#eq:catz-stewart}

::: example ex:catz-medians (Three medians)
Take $t = \frac12$ in @eq:catz-stewart.

1. *Plane.* In a triangle with the sides $3, 4, 5$ let $m$ be the midpoint of the side $5$. Then $|\bar p - \bar m|^2 = \frac{9 + 16}{2} - \frac{25}{4} = \frac{25}{4}$, so the median has the length $2.5$. This is the radius of the circle through the corners.
2. *Tree.* A tripod is a tree with one inner vertex $o$ and three legs. Let each leg have the length $1$. The ends $p, x, y$ have the distance $2$ from each other, and the midpoint of $[x, y]$ is $o$. So the median is $1$. In the plane it is $\sqrt3 = 1.732$.
3. *Sphere.* The north pole $p$ and two points $x, y$ on the equator with the longitudes $0$ and $\frac\pi2$ have the distance $\frac\pi2$ from each other on the unit sphere. Each point of the equator has the distance $\frac\pi2 = 1.571$ from $p$. In the plane the median is $\frac{\sqrt3}{2} \cdot \frac\pi2 = 1.360$.
:::

So triangles in a tree are thinner than in the plane, and on a sphere they are thicker. In G8 a theorem says that in a complete simply connected manifold the triangles are not thicker than in the plane if the curvature is at most $0$. Its proof uses the curvature tensor. A tree has no curvature tensor, but it has triangles. So we turn the theorem around and take the comparison as the definition.

::: check chk:catz-opening
1. A tripod has the legs $1, 1, 4$. Compute the median from the end of the long leg, and the median of the comparison triangle.
2. For which triangles in the plane is the median to the side $a$ equal to $\frac a2$?
3. Two points $x, y$ on the unit sphere are opposite to each other. What are the comparison triangles for the corners $x$, $y$ and a third point? Why do the sides not follow from the corners here?
:::
