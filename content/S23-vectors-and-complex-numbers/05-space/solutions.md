---
title: Solutions
---

## Check yourself

::: answer chk:three-axes
1. The box has the edges 2, 5 and 1 along the $x$-axis, the $y$-axis and the $z$-axis. Its corner $(0, 5, 0)$ lies on the $y$-axis.
2. $\sqrt{4 + 9 + 36} = 7$. The difference is $(2, 4, 4)$, so the distance is $\sqrt{4 + 16 + 16} = 6$.
3. Yes. With the usual names, the new axes are the old $z$-axis, $x$-axis and $y$-axis, in this order. This is the old order turned in a cycle, so the hand rule gives the same result.
:::

::: answer chk:dot-product-in-space
1. $2 - 4 + 3 = 1$. This is not 0, so the vectors are not perpendicular.
2. $3 + k - 2 = 0$, so $k = -1$.
3. $\cos\theta = 1 / (\sqrt{2}\sqrt{2}) = \tfrac{1}{2}$, so $\theta = 60^\circ$.
:::

::: answer chk:lines-in-space
1. The direction is $(3, 1, -1) - (1, 0, 2) = (2, 1, -3)$, so $\mathbf{r} = (1, 0, 2) + t(2, 1, -3)$. Yes: $t = 3$ gives $(7, 3, -7)$.
2. Parallel and different. The directions are parallel, since $(-2, -4, -6) = -2(1, 2, 3)$. The point $(1, 0, 0)$ is not on the first line, since $x = 1$ needs $t = 1$, and then $y = 2$.
3. For example, the edge from $(1, 0, 1)$ to $(1, 1, 1)$ and the edge from $(0, 0, 0)$ to $(0, 0, 1)$. The first has $x = 1$ and the second has $x = 0$, so they do not meet. Their directions $\mathbf{e}_2$ and $\mathbf{e}_3$ are not parallel.
:::

::: answer chk:planes
1. $2(x - 1) + 0(y - 2) - (z - 3) = 0$, that is, $2x - z = -1$.
2. At $(8, 0, 0)$, $(0, 4, 0)$ and $(0, 0, 2)$.
3. $|0 - 9| / \sqrt{4 + 1 + 4} = 9/3 = 3$.
4. No. On the line, $x - 2y + z = (1 + t) - 2t + t = 1$ for each $t$, and $1 \ne 5$. The line is parallel to the plane, since $(1, -2, 1) \cdot (1, 1, 1) = 0$.
:::

## Exercises

::: solution exr:space-plot-points
The corners are $(0, 0, 0)$, $(3, 0, 0)$, $(0, 1, 0)$, $(0, 0, 2)$, $(3, 1, 0)$, $(3, 0, 2)$, $(0, 1, 2)$ and $(3, 1, 2)$. Each coordinate is either 0 or the coordinate of $P$. The corners on an axis are $O$, $(3, 0, 0)$, $(0, 1, 0)$ and $(0, 0, 2)$.
:::

::: solution exr:space-lengths
(a) $\sqrt{4 + 9 + 36} = 7$ and $\sqrt{1 + 16 + 64} = 9$.

(b) $\overrightarrow{AB} = (2, -3, 6)$, so $AB = 7$.

(c) $\tfrac{1}{7}(2, 3, 6) = (\tfrac{2}{7}, \tfrac{3}{7}, \tfrac{6}{7})$.
:::

::: solution exr:space-dot
$\mathbf{u} \cdot \mathbf{v} = 2 + 2 - 4 = 0$, $\mathbf{u} \cdot \mathbf{w} = 2 - 4 + 2 = 0$ and $\mathbf{v} \cdot \mathbf{w} = 4 - 2 - 2 = 0$. Each vector has the length $\sqrt{1 + 4 + 4} = 3$.
:::

::: solution exr:space-line-eq
$\overrightarrow{AB} = (2, 3, 2)$, so $\mathbf{r} = (2, 0, -1) + t(2, 3, 2)$, that is, $x = 2 + 2t$, $y = 3t$ and $z = -1 + 2t$. The value $t = 3$ gives $(8, 9, 5)$, so this point is on the line. The line meets $z = 0$ when $t = \tfrac{1}{2}$, at $(3, \tfrac{3}{2}, 0)$.
:::

::: solution exr:space-plane-read
A normal vector is $(3, -1, 2)$. For $(2, 2, 1)$: $6 - 2 + 2 = 6$. The plane meets the axes at $(2, 0, 0)$, $(0, -6, 0)$ and $(0, 0, 3)$.
:::

::: solution exr:space-right-handed
(a) Right-handed. The order $y$, $z$, $x$ is the order $x$, $y$, $z$ turned in a cycle, and the hand rule turns with it. You can test this with your hand: curl the fingers from the old $y$-axis to the old $z$-axis, and the thumb points along the old $x$-axis.

(b) Left-handed. This is the system of @fig:space-axes (b).

(c) Left-handed. The turn from $\mathbf{e}_1$ to $\mathbf{e}_2$ is the same, but the thumb of the right hand points up, and the new $z$-axis points down.
:::

::: solution exr:space-face-diagonals
$\overrightarrow{VA} = (0, -1, -1)$ and $\overrightarrow{VB} = (-1, 0, -1)$. Their dot product is 1, and each has the length $\sqrt{2}$. So $\cos\theta = \tfrac{1}{2}$ and $\theta = 60^\circ$. Without vectors: $VA$, $VB$ and $AB$ are all diagonals of faces, of length $\sqrt{2}$. So the triangle $AVB$ is equilateral, and each of its angles is $60^\circ$.
:::

::: solution exr:space-lines-classify
(a) They meet. From $1 + t = 2 + s$ and $2 = 3 - s$ we get $s = 1$ and $t = 2$. Then the third equation $t = 2s$ holds too. The point is $(3, 2, 2)$.

(b) Parallel and different. $(-4, 2, -2) = -2(2, -1, 1)$, and $(0, 1, 0)$ is not on the first line: $x = 0$ needs $t = -\tfrac{1}{2}$, and then $y = \tfrac{1}{2}$.

(c) Skew. The directions $(1, 2, 0)$ and $(0, 1, 1)$ are not parallel. The equations $t = 1$, $2t = s$ and $1 = s$ give $s = 2$ and $s = 1$, which is impossible. So the lines do not meet.
:::

::: solution exr:space-distance-plane-compute
By @thm:space-distance-plane, the distance is $|2 - 2 + 6 - 1| / 3 = 5/3$. The nearest point is $F = P - \tfrac{5}{9}(2, -1, 2) = (-\tfrac{1}{9}, \tfrac{23}{9}, \tfrac{17}{9})$. Check: $-\tfrac{2}{9} - \tfrac{23}{9} + \tfrac{34}{9} = 1$.
:::

::: solution exr:space-line-plane-parallel
On $\ell$, $x + y + z = (1 + t) + 2 + (3 - t) = 6$ for each $t$. So each point of $\ell$ is on the plane $x + y + z = 6$, and no point of $\ell$ is on $x + y + z = 0$. For the third plane, $(1 + t) + 4 + 3(3 - t) = 14 - 2t = 8$ gives $t = 3$, and the point is $(4, 2, 0)$.
:::

::: solution exr:space-direction-cosines
(a) $\lVert \mathbf{v} \rVert = 3$, so $\cos\alpha = \tfrac{1}{3}$, $\cos\beta = \tfrac{2}{3}$ and $\cos\gamma = \tfrac{2}{3}$. The angles are about $70.5^\circ$, $48.2^\circ$ and $48.2^\circ$.

(b) For $\mathbf{v} = (x, y, z)$, $\cos\alpha = \mathbf{v} \cdot \mathbf{e}_1 / \lVert \mathbf{v} \rVert = x / \lVert \mathbf{v} \rVert$, and in the same way for $y$ and $z$. So the sum of the squares is $(x^2 + y^2 + z^2) / \lVert \mathbf{v} \rVert^2 = 1$.
:::

::: solution exr:space-sphere
$(x - 1)^2 + (y + 2)^2 + (z - 2)^2 = 9$. For the origin, $1 + 4 + 4 = 9$. On the $z$-axis, $x = y = 0$, so $(z - 2)^2 = 4$ and $z = 0$ or $z = 4$. The points are $(0, 0, 0)$ and $(0, 0, 4)$.
:::

::: solution exr:space-shadow
(a) $\operatorname{proj}_{\mathbf{e}_3} \mathbf{v} = (\mathbf{v} \cdot \mathbf{e}_3)\mathbf{e}_3 = (0, 0, z)$, since $\mathbf{e}_3 \cdot \mathbf{e}_3 = 1$. So $\mathbf{v} - \operatorname{proj}_{\mathbf{e}_3} \mathbf{v} = (x, y, 0) = \mathbf{s}$, and $\mathbf{s} \cdot \mathbf{e}_3 = 0$.

(b) With $\mathbf{n} = (1, 1, 1)$: $\operatorname{proj}_{\mathbf{n}} \mathbf{v} = \tfrac{6}{3}(1, 1, 1) = (2, 2, 2)$, so the shadow is $(-1, 0, 1)$. It lies in the plane, since $-1 + 0 + 1 = 0$.
:::

::: solution exr:space-reflect-plane
The line through $P$ along the normal $(2, -1, -2)$ is $\mathbf{r} = (1, 1, 3) + t(2, -1, -2)$. It meets the plane when $2(1 + 2t) - (1 - t) - 2(3 - 2t) = -5 + 9t = 4$, so $t = 1$, at the midpoint $(3, 0, 1)$. The mirror image has $t = 2$: $P' = (5, -1, -1)$.
:::

::: hint exr:space-cube-diagonals-angle
Use the unit cube. Two long diagonals through its centre go along $(1, 1, 1)$ and $(-1, 1, 1)$.
:::

::: solution exr:space-cube-diagonals-angle
The four long diagonals go along $(1, 1, 1)$, $(-1, 1, 1)$, $(1, -1, 1)$ and $(1, 1, -1)$. Each has the length $\sqrt{3}$. The dot product of two different ones is $1 + 1 - 1 = 1$ or $-1$, since they differ in the sign of exactly one or two components. So the angle between the lines has $\cos\theta = \tfrac{1}{3}$, and $\theta \approx 70.5^\circ$. When the dot product is $-1$, the angle between the vectors is $180^\circ - 70.5^\circ$, and the angle between the lines is again $70.5^\circ$.
:::

::: hint exr:space-plane-normal
$\overrightarrow{AB} = (1, 1, 0)$ and $\overrightarrow{AC} = (0, 2, 2)$. Write $\mathbf{n} = (a, b, c)$, and choose $a = 1$.
:::

::: solution exr:space-plane-normal
The equations are $a + b = 0$ and $2b + 2c = 0$. With $a = 1$ we get $b = -1$ and $c = 1$, so $\mathbf{n} = (1, -1, 1)$. Then $c = \mathbf{n} \cdot \mathbf{a} = 1 + 1 = 2$, and the plane is $x - y + z = 2$. Check: $A$ gives $1 - 0 + 1 = 2$, $B$ gives $2 - 1 + 1 = 2$, and $C$ gives $1 - 2 + 3 = 2$.
:::

::: hint exr:space-line-foot
As in @prop:line-foot, $F = \mathbf{a} + t_0\mathbf{d}$ with $t_0 = \overrightarrow{AP} \cdot \mathbf{d} / (\mathbf{d} \cdot \mathbf{d})$. For the second part, use @pit:space-many-perpendicular.
:::

::: solution exr:space-line-foot
$\overrightarrow{AP} = (4, 0, 1)$ and $\mathbf{d} = (1, 1, 2)$, so $t_0 = 6/6 = 1$ and $F = (2, 2, 2)$. Check: $\overrightarrow{FP} = (3, -1, -1)$ and $\overrightarrow{FP} \cdot \mathbf{d} = 3 - 1 - 2 = 0$. The distance is $\lVert \overrightarrow{FP} \rVert = \sqrt{11}$. The formula of @thm:distance-point-line uses the one normal direction of a line in the plane. In space a line has many perpendicular directions, so no single normal vector exists. The foot $F$ uses only the direction $\mathbf{d}$ and the dot product, and this works in space too.
:::

::: hint exr:space-two-planes-angle
The normals are $(1, 1, 0)$ and $(0, 1, 1)$. A direction of the line of meeting lies in both planes.
:::

::: solution exr:space-two-planes-angle
$\cos\theta = 1 / (\sqrt{2}\sqrt{2}) = \tfrac{1}{2}$, so $\theta = 60^\circ$. The line lies in the first plane, so its direction $\mathbf{d}$ is perpendicular to the first normal, by @prop:space-plane-equation. In the same way, $\mathbf{d}$ is perpendicular to the second normal. Solve $d_1 + d_2 = 0$ and $d_2 + d_3 = 0$ with $d_1 = 1$: $\mathbf{d} = (1, -1, 1)$. Check: the point $(3, 0, 5)$ is on both planes, and so is $(3, 0, 5) + t(1, -1, 1)$ for each $t$.
:::

::: hint exr:space-skew-distance
Write $\overrightarrow{PQ} = (1 - s, t - s, -s)$ and set its dot products with $(1, 1, 1)$ and with $(0, 1, 0)$ to 0. For the shortest distance, write any $\overrightarrow{P'Q'}$ as $\overrightarrow{P'P} + \overrightarrow{PQ} + \overrightarrow{QQ'}$ and use Pythagoras.
:::
