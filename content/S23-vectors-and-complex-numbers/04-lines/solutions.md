---
title: Solutions
---

## Check yourself

::: answer chk:vector-equation
1. $\mathbf{r} = (1, -2) + t(3, 5)$. The value $t = -1$ gives $(-2, -7)$.
2. With the direction $(2, 0) - (0, 4) = (2, -4)$: $x = 2t$ and $y = 4 - 4t$. The point $(1, 2)$ has $t = \tfrac{1}{2}$.
3. Yes. $(-2, 2) = -2(1, -1)$, and $(3, -1) = (1, 1) + 2(1, -1)$, so @prop:line-same-line applies.
4. $2\sqrt{5} \approx 4.47$ km, since $t$ goes from 0 to 2 and $\lVert \mathbf{d} \rVert = \sqrt{5}$.
:::

::: answer chk:normal-vector
1. A normal vector is $(5, -2)$, and a direction vector is $(2, 5)$.
2. A normal vector is $(3, -1)$, and $c = (3, -1) \cdot (2, -1) = 7$. So the line is $3x - y = 7$.
3. Parallel. The second line has the normal $(3, -2)$ and so the direction $(2, 3)$. The point $(0, 0)$ is not on the second line, so the lines are different.
4. Directions $(1, 1)$ and $(1, 0)$: $\cos\theta = 1 / \sqrt{2}$, so $\theta = 45^\circ$.
:::

::: answer chk:intersections
1. $t = 4 - s$ and $t = s$, so $t = s = 2$, and the point is $(2, 2)$.
2. No. The directions are parallel, since $(-4, 2) = -2(2, -1)$. The point $(0, 3)$ is not on the first line: $x = 0$ needs $t = -\tfrac{1}{2}$, and then $y = \tfrac{1}{2}$.
3. Put $x = t$ and $y = 2 + t$ into the equation: $t + 6 + 3t = 10$, so $t = 1$, and the point is $(1, 3)$.
:::

::: answer chk:distance
1. $|4 \cdot 2 - 3 \cdot 3 - 5| / 5 = 6/5$.
2. $t_0 = (1, 2) \cdot (0, 5) / 5 = 2$, so $F = (2, 4)$. Check: $(0, 5) - (2, 4) = (-2, 1)$ is perpendicular to $(1, 2)$.
3. $P$ lies on the line.
:::

## Exercises

::: solution exr:line-points-on
(a) $(2, -1)$, $(5, 1)$ and $(-4, -5)$.

(b) $(8, 3)$: from $2 + 3t = 8$ we get $t = 2$, and then $-1 + 2 \cdot 2 = 3$. So $(8, 3)$ is on $\ell$. $(5, 2)$: from $2 + 3t = 5$ we get $t = 1$, and then $y = 1 \ne 2$. So $(5, 2)$ is not on $\ell$.
:::

::: solution exr:line-through-two
$\mathbf{b} - \mathbf{a} = (2, -6)$, so $\mathbf{r} = (1, 4) + t(2, -6)$, that is, $x = 1 + 2t$ and $y = 4 - 6t$. The midpoint has $t = \tfrac{1}{2}$; it is $(2, 1)$. The value $t = 2$ gives $(5, -8)$.
:::

::: solution exr:line-normal-read
A normal vector is $(2, -5)$. A direction vector is $(5, 2)$, since $(2, -5) \cdot (5, 2) = 0$. The point $(1, -1)$ is on the line, since $2 + 5 = 7$. So $\mathbf{r} = (1, -1) + t(5, 2)$. Other answers are correct too, by @prop:line-same-line.
:::

::: solution exr:line-to-normal-form
(a) A normal vector is $(1, 3)$, and $c = (1, 3) \cdot (1, 2) = 7$: the line is $x + 3y = 7$.

(b) A normal vector is $(4, -1)$, and $c = (4, -1) \cdot (0, -2) = 2$: the line is $4x - y = 2$.
:::

::: solution exr:line-parallel-perp
Direction vectors: $\ell_1$ has $(2, 3)$; $\ell_2$ has the normal $(3, -2)$, so the direction $(2, 3)$; $\ell_3$ has $(-3, 2)$; $\ell_4$ has the normal $(2, 3)$, so the direction $(-3, 2)$. So $\ell_1$ and $\ell_2$ are parallel, and $\ell_3$ and $\ell_4$ are parallel. Since $(2, 3) \cdot (-3, 2) = 0$, each of $\ell_1$ and $\ell_2$ is perpendicular to each of $\ell_3$ and $\ell_4$. No two of the lines are equal: $(0, 1)$ is not on $\ell_2$, and $(4, 0)$ is not on $\ell_4$.
:::

::: solution exr:line-distance-compute
(a) $|5 - 24 - 6| / \sqrt{25 + 144} = 25 / 13$.

(b) $|0 + 0 - 4| / \sqrt{2} = 4 / \sqrt{2} = 2\sqrt{2}$.
:::

::: solution exr:line-meet-compute
The equations are $1 + t = s$ and $2t = 5 - s$. Then $2t = 5 - 1 - t$, so $t = \tfrac{4}{3}$ and $s = \tfrac{7}{3}$. The point is $(1, 0) + \tfrac{4}{3}(1, 2) = (\tfrac{7}{3}, \tfrac{8}{3})$. Check: $(0, 5) + \tfrac{7}{3}(1, -1) = (\tfrac{7}{3}, \tfrac{8}{3})$.
:::

::: solution exr:line-same-or-not
(a) The direction $(-4, 2) = -2(2, -1)$ is parallel, and $(5, -1) = (1, 1) + 2(2, -1)$ is on $\ell$. By @prop:line-same-line, this is $\ell$.

(b) The direction is parallel. The point $(3, 1)$ is not on $\ell$: $x = 3$ needs $t = 1$, and then $y = 0$. So the line is parallel to $\ell$ and different.

(c) The directions $(2, -1)$ and $(1, 1)$ are not parallel, so the lines meet in one point. From $1 + 2t = 3 + s$ and $1 - t = 1 + s$ we get $s = -t$ and $t = \tfrac{2}{3}$. The point is $(\tfrac{7}{3}, \tfrac{1}{3})$.
:::

::: solution exr:line-angle-compute
Let the lines have normals $\mathbf{n}$ and $\mathbf{m}$. Then $\mathbf{d} = (-n_2, n_1)$ and $\mathbf{e} = (-m_2, m_1)$ are direction vectors, with $\lVert \mathbf{d} \rVert = \lVert \mathbf{n} \rVert$, $\lVert \mathbf{e} \rVert = \lVert \mathbf{m} \rVert$ and $\mathbf{d} \cdot \mathbf{e} = n_2 m_2 + n_1 m_1 = \mathbf{n} \cdot \mathbf{m}$. So @eq:line-angle gives the same $\cos\theta$ with the normals as with the directions.

For the two lines, $\mathbf{n} = (1, -2)$ and $\mathbf{m} = (3, 1)$, so $\cos\theta = |3 - 2| / (\sqrt{5}\,\sqrt{10}) = 1 / \sqrt{50} \approx 0.141$ and $\theta \approx 81.9^\circ$.
:::

::: solution exr:line-ship-speed
(a) At 14:30, $t = 2.5$: $(2, -1) + 2.5(3, 4) = (9.5, 9)$.

(b) $\lVert (3, 4) \rVert = 5$, so 5 km/h.

(c) $-1 + 4t = 11$ gives $t = 3$, so at 15:00, at the point $(11, 11)$.

(d) The unit vector $\tfrac{1}{5}(3, 4) = (0.6, 0.8)$ gives $\mathbf{r} = (2, -1) + s(0.6, 0.8)$, where $s$ is the distance in km from the start.
:::

::: solution exr:line-foot-compute
Here $\mathbf{p} - \mathbf{a} = (5, -1)$ and $\mathbf{d} = (1, 1)$, so $t_0 = 4 / 2 = 2$ and $F = (2, 3)$. Then $\overrightarrow{FP} = (3, -3)$, which is perpendicular to $(1, 1)$, and $PF = \sqrt{18} = 3\sqrt{2}$. With the formula: a normal is $(1, -1)$, and $c = (1, -1) \cdot (0, 1) = -1$, so the line is $x - y = -1$. The distance is $|5 - 0 + 1| / \sqrt{2} = 6 / \sqrt{2} = 3\sqrt{2}$.
:::

::: solution exr:line-parallel-distance
(a) The point $(2, -1)$ is on the first line, since $6 - 4 = 2$. Its distance to the second line is $|6 - 4 - 17| / 5 = 3$.

(b) Let $P$ be a point of the first line, so $\mathbf{n} \cdot \mathbf{p} = c_1$. By @thm:distance-point-line, its distance to the second line is $|\mathbf{n} \cdot \mathbf{p} - c_2| / \lVert \mathbf{n} \rVert = |c_1 - c_2| / \lVert \mathbf{n} \rVert$, the same for every point $P$.
:::

::: solution exr:line-reflect
By @exr:line-foot-compute, the line $x - y = -1$ is the line of that exercise, and the foot from $P$ is $F = (2, 3)$. Then $\overrightarrow{FP} = (3, -3)$, and $\mathbf{p}' = \mathbf{f} - (3, -3) = (-1, 6)$. Check: $-1 - 6 = -7$, so $P'$ is at the distance $|-7 + 1| / \sqrt{2} = 3\sqrt{2}$ on the other side.
:::

::: hint exr:line-two-ships
For (a), use two different parameters for the two paths. For (c), look at the vector from ship 1 to ship 2 at time $t$. It is $\mathbf{w}_0 + t\mathbf{v}$ for two fixed vectors, so its end moves on a line, and you want the point of that line closest to the origin.
:::

::: solution exr:line-two-ships
(a) Solve $(3t, t) = (6 + s, -2 + 3s)$. The second component gives $t = -2 + 3s$, and the first gives $3(-2 + 3s) = 6 + s$, so $s = \tfrac{3}{2}$ and $t = \tfrac{5}{2}$. The paths cross at $(7.5, 2.5)$.

(b) No. Ship 1 is at the crossing at 14:30 and ship 2 at 13:30.

(c) The vector from ship 1 to ship 2 is $(6, -2) + t(-2, 2)$. By @prop:line-foot with $\mathbf{a} = (6, -2)$, $\mathbf{d} = (-2, 2)$ and $\mathbf{p} = \mathbf{0}$, the closest time is $t_0 = (-2, 2) \cdot (-6, 2) / 8 = 16/8 = 2$. At 14:00 the ships are at $(6, 2)$ and $(8, 4)$, at the distance $\lVert (2, 2) \rVert = 2\sqrt{2} \approx 2.83$ km.
:::

::: hint exr:line-bisectors
Write the $x$-axis as $0x + 1y = 0$ and set the two distances of @thm:distance-point-line equal. An equation $|u| = |v|$ means $u = v$ or $u = -v$.
:::

::: solution exr:line-bisectors
A point $(x, y)$ has the distance $|3x + 4y - 12| / 5$ from the first line and $|y|$ from the $x$-axis. They are equal when $3x + 4y - 12 = 5y$ or $3x + 4y - 12 = -5y$, that is, on the line $3x - y = 12$ or on the line $x + 3y = 4$. The normals $(3, -1)$ and $(1, 3)$ have the dot product $3 - 3 = 0$, so the two lines are perpendicular. They meet at $(4, 0)$, where the two given lines meet.
:::

::: hint exr:line-triangle-area
For (b), the line $AB$ has the normal $(u_2, -u_1)$. Use @eq:distance-point-line in the form $|\mathbf{n} \cdot (\mathbf{c} - \mathbf{a})| / \lVert \mathbf{n} \rVert$.
:::

::: solution exr:line-triangle-area
(a) $\overrightarrow{AB} = (4, 1)$, so $AB = \sqrt{17}$. A normal of the line $AB$ is $(1, -4)$, and $c = 1 - 4 = -3$, so the line is $x - 4y = -3$. The distance from $C$ is $|2 - 24 + 3| / \sqrt{17} = 19 / \sqrt{17}$. The area is $\tfrac{1}{2} \sqrt{17} \cdot 19 / \sqrt{17} = \tfrac{19}{2}$.

(b) With $\mathbf{n} = (u_2, -u_1)$, which has $\lVert \mathbf{n} \rVert = \lVert \overrightarrow{AB} \rVert$, the height from $C$ is $|u_2 v_1 - u_1 v_2| / \lVert \overrightarrow{AB} \rVert$. The area is half the base times the height, $\tfrac{1}{2}|u_1 v_2 - u_2 v_1|$. For (a), $u = (4, 1)$ and $v = (1, 5)$ give $\tfrac{1}{2}|20 - 1| = \tfrac{19}{2}$.
:::

::: hint exr:line-sides
The segment $PQ$ is $\mathbf{r} = \mathbf{p} + t(\mathbf{q} - \mathbf{p})$ with $0 \le t \le 1$. Show that $g(t) = \mathbf{n} \cdot \mathbf{r} - c$ equals $(1 - t)g(0) + t\,g(1)$.
:::

::: solution exr:line-sides
With the hint, $g(t) = \mathbf{n} \cdot \mathbf{p} - c + t\,\mathbf{n} \cdot (\mathbf{q} - \mathbf{p}) = (1 - t)g(0) + t\,g(1)$, where $g(0) = \mathbf{n} \cdot \mathbf{p} - c$ and $g(1) = \mathbf{n} \cdot \mathbf{q} - c$. Neither is 0, since $P$ and $Q$ are not on $\ell$. If they have the same sign, then for $0 \le t \le 1$ the number $g(t)$ is a sum of two terms that are 0 or of that sign, not both 0. So $g(t) \ne 0$, and the segment does not meet $\ell$. If they have different signs, then $t = g(0) / (g(0) - g(1))$ lies between 0 and 1 and gives $g(t) = 0$. So the segment meets $\ell$.
:::

::: hint exr:line-perp-bisector
$PA = PB$ means $\lVert \mathbf{r} - \mathbf{a} \rVert^2 = \lVert \mathbf{r} - \mathbf{b} \rVert^2$. Expand both sides with the rules of the dot product.
:::

::: solution exr:line-perp-bisector
Expanding, $\mathbf{r} \cdot \mathbf{r} - 2\mathbf{a} \cdot \mathbf{r} + \mathbf{a} \cdot \mathbf{a} = \mathbf{r} \cdot \mathbf{r} - 2\mathbf{b} \cdot \mathbf{r} + \mathbf{b} \cdot \mathbf{b}$, which is $2(\mathbf{b} - \mathbf{a}) \cdot \mathbf{r} = \lVert \mathbf{b} \rVert^2 - \lVert \mathbf{a} \rVert^2$. Since $\mathbf{b} - \mathbf{a} \ne \mathbf{0}$, @prop:line-normal-equation says that this is a line with the normal $\mathbf{b} - \mathbf{a}$, so it is perpendicular to $AB$. The midpoint $\tfrac{1}{2}(\mathbf{a} + \mathbf{b})$ satisfies it, because $(\mathbf{b} - \mathbf{a}) \cdot (\mathbf{a} + \mathbf{b}) = \lVert \mathbf{b} \rVert^2 - \lVert \mathbf{a} \rVert^2$. For $A = (1, 2)$ and $B = (5, 4)$: $2(4x + 2y) = 41 - 5$, that is, $2x + y = 9$. The midpoint $(3, 3)$ is on it.
:::

::: hint exr:bisectors-meet
Use the equations of @exr:line-perp-bisector for the sides $AB$ and $BC$. These two lines are not parallel, so they meet at a point $M$. Add the two equations, and compare the sum with the equation for the side $CA$.
:::
