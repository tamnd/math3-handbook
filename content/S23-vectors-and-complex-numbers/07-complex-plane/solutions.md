---
title: Solutions
---

## Check yourself

::: answer chk:plane-points
1. The point $2 - 3i$ is 2 to the right and 3 down, and $-1 + i$ is 1 to the left and 1 up. The number $-4$ lies on the real axis and $3i$ on the imaginary axis.
2. $z + w = 1 + 4i$, $w - z = -3 + 2i$ and $3z = 6 + 3i$.
3. The fourth corner is $(1 + 2i) + (3 + i) = 4 + 3i$.
:::

::: answer chk:plane-modulus
1. $10$, $7$, $5$ and $\sqrt{13}$.
2. $|3 - 4i|^3 = 125$, and $\frac{|1 + i|}{|1 - i|} = \frac{\sqrt{2}}{\sqrt{2}} = 1$.
3. $|(2 - i) - (-1 + 3i)| = |3 - 4i| = 5$.
4. Yes. $(2 - i)(-1 + 2i) = -2 + 4i + i - 2i^2 = 5i$ is purely imaginary. The dot product $2 \cdot (-1) + 1 \cdot 2 = 0$ agrees.
:::

::: answer chk:plane-circles
1. Centre $3 - i$ and radius 4. The second equation is $2|z - 2| = 6$, that is $|z - 2| = 3$: centre 2 and radius 3.
2. $|(1 + 2i) - (4 + 6i)| = |-3 - 4i| = 5$, so the point is on the circle.
3. The points at the same distance from $-i$ and from $i$: the perpendicular bisector of the segment from $-i$ to $i$, which is the real axis.
:::

::: answer chk:plane-reflections
1. $\overline{z} = -2 - 5i$, $-z = 2 - 5i$, $iz = -2i + 5i^2 = -5 - 2i$, and the mirror image in the imaginary axis is $-\overline{z} = 2 + 5i$.
2. The corners go to $0$, $i$, $-1 + i$ and $-1$. The image is the square turned by $90^\circ$ about 0.
3. $2 + i(5 - 2) = 2 + 3i$.
:::

## Exercises

::: solution exr:plane-draw
$z = 1 + 3i$, $\overline{z} = 1 - 3i$, $-z = -1 - 3i$, $iz = -3 + i$, $2z = 2 + 6i$ and $z - 4 = -3 + 3i$.
:::

::: solution exr:plane-modulus-compute
(a) $\sqrt{144 + 25} = 13$. (b) $6$. (c) $\sqrt{3 + 1} = 2$. (d) $\sqrt{\frac{9}{25} + \frac{16}{25}} = 1$. (e) $|2 - i|\,|2 + i| = \sqrt{5}\sqrt{5} = 5$; indeed the product is $5$.
:::

::: solution exr:plane-distance-compute
(a) $|3 + 4i| = 5$. (b) $|5 - 12i| = 13$. (c) $|2i| = 2$.
:::

::: solution exr:plane-sum-draw
$z + w = 5 + i$ and $z - w = -1 + 3i$. The arrow of $z - w$ goes from the point $w$ to the point $z$.
:::

::: solution exr:plane-circle-read
(a) Centre $4i$, radius 3. (b) Centre $-2 - 5i$, radius 1. (c) $3|z - 2| = 9$, so centre 2 and radius 3. (d) $z - 1 + i = z - (1 - i)$, so centre $1 - i$ and radius $\sqrt{2}$. This circle passes through 0.
:::

::: solution exr:plane-reflect
In the real axis: $\overline{z} = 4 + 3i$. In the imaginary axis: $-\overline{z} = -4 - 3i$. The turn: $iz = 4i - 3i^2 = 3 + 4i$.
:::

::: solution exr:plane-fourth-corner
Let $A = 1$, $B = 3 + 2i$ and $C = -1 + 3i$. The fourth corner is opposite to one of the three points, and it is the sum of the two neighbours minus the opposite point. Opposite to $C$: $A + B - C = 5 - i$. Opposite to $B$: $A + C - B = -3 + i$. Opposite to $A$: $B + C - A = 1 + 5i$.
:::

::: solution exr:plane-modulus-rules
(a) $5^5 = 3125$. (b) $(\sqrt{2})^{10} = 32$. (c) $\frac{(\sqrt{5})^3}{(\sqrt{5})^2} = \sqrt{5}$. (d) $|1 + i\sqrt{3}| = 2$ and $|1 - i| = \sqrt{2}$, so $|z| = \frac{2^4}{(\sqrt{2})^6} = \frac{16}{8} = 2$.
:::

::: solution exr:plane-regions-draw
(a) The inside of the circle with centre $-2i$ and radius 2; the edge is dashed. (b) The ring between the circles with centre 1 and radii 2 and 3; the inner circle is dashed and the outer one is solid. (c) The right half of the disc $|z| \le 2$, with its edges solid, including the segment from $-2i$ to $2i$. (d) The horizontal strip between the lines $y = -1$ and $y = 1$, with dashed edges.
:::

::: solution exr:plane-bisector
For $z = x + yi$: $(x + 1)^2 + y^2 = x^2 + (y - 3)^2$, so $2x + 1 = -6y + 9$, and $x + 3y = 4$. This is the perpendicular bisector of the segment from $-1$ to $3i$. Check: the midpoint $-\frac{1}{2} + \frac{3}{2}i$ satisfies $-\frac{1}{2} + \frac{9}{2} = 4$.
:::

::: solution exr:plane-lattice
We need $a^2 + b^2 = 25$ with whole numbers. The squares up to 25 are $0, 1, 4, 9, 16, 25$, and the pairs with the sum 25 are $0 + 25$ and $9 + 16$. So $z$ is one of $\pm 5$, $\pm 5i$, $\pm 3 \pm 4i$ and $\pm 4 \pm 3i$: 12 numbers.
:::

::: solution exr:plane-sqrt-modulus
For $15 + 8i$: $x^2 - y^2 = 15$ and $x^2 + y^2 = |15 + 8i| = 17$, so $x^2 = 16$ and $y^2 = 1$. Since $2xy = 8 > 0$, the roots are $\pm(4 + i)$. Check: $(4 + i)^2 = 16 + 8i - 1 = 15 + 8i$.

For $-3 - 4i$: $x^2 - y^2 = -3$ and $x^2 + y^2 = 5$, so $x^2 = 1$ and $y^2 = 4$. Since $2xy = -4 < 0$, the roots are $\pm(1 - 2i)$. Check: $(1 - 2i)^2 = 1 - 4i - 4 = -3 - 4i$.
:::

::: solution exr:plane-perpendicular
(a) $\overline{z}w = (3 - 2i)(-2 + 3i) = -6 + 9i + 4i - 6i^2 = 13i$, purely imaginary: perpendicular. (b) $\overline{z}w = (1 + 2i)(-3 + 6i) = -3 + 6i - 6i + 12i^2 = -15$, real: parallel. Indeed $w = -3z$. (c) $\overline{z}w = (2 - i)(1 + 3i) = 2 + 6i - i - 3i^2 = 5 + 5i$: neither.
:::

::: solution exr:plane-apollonius
For $z = x + yi$: $(x - 4)^2 + y^2 = 9(x^2 + y^2)$, so $8x^2 + 8x + 8y^2 = 16$ and $x^2 + x + y^2 = 2$. Complete the square: $\left(x + \frac{1}{2}\right)^2 + y^2 = \frac{9}{4}$. The set is the circle with centre $-\frac{1}{2}$ and radius $\frac{3}{2}$. Check: $z = 1$ gives $|1 - 4| = 3 = 3|1|$, and $z = -2$ gives $|-6| = 6 = 3|-2|$.
:::

::: hint exr:plane-diagonals
Write $|z + w|^2$ and $|z - w|^2$ as in the proof of @thm:plane-triangle.
:::

::: solution exr:plane-diagonals
(a) As in the proof of @thm:plane-triangle,
$$ |z + w|^2 = |z|^2 + |w|^2 + 2\operatorname{Re}(\overline{z}w), \qquad |z - w|^2 = |z|^2 + |w|^2 - 2\operatorname{Re}(\overline{z}w). $$
Add the two lines.

(b) The parallelogram with the corners $0$, $z$, $w$ and $z + w$ has two sides of length $|z|$, two sides of length $|w|$, and the diagonals $|z + w|$ and $|z - w|$. So the sum of the squares of the two diagonals is the sum of the squares of the four sides.
:::

::: hint exr:plane-reverse-triangle
Write $z = (z - w) + w$ and use @thm:plane-triangle. Then exchange $z$ and $w$.
:::

::: solution exr:plane-reverse-triangle
By @thm:plane-triangle, $|z| = |(z - w) + w| \le |z - w| + |w|$, so $|z| - |w| \le |z - w|$. Exchange $z$ and $w$: $|w| - |z| \le |w - z| = |z - w|$. The number $\big||z| - |w|\big|$ is one of $|z| - |w|$ and $|w| - |z|$, so it is at most $|z - w|$.

In the triangle with the corners $0$, $z$ and $w$, the sides have lengths $|z|$, $|w|$ and $|z - w|$. The inequality says that a side is at least as long as the difference of the other two sides.
:::

::: hint exr:plane-apollonius-general
Square both sides, collect the terms, and divide by $1 - k^2 \ne 0$. Let $m = \frac{k^2}{k^2 - 1}$ and complete the square.
:::

::: solution exr:plane-apollonius-general
(a) For $z = x + yi$: $x^2 + y^2 = k^2\left((x - 1)^2 + y^2\right)$, so $(1 - k^2)(x^2 + y^2) + 2k^2 x - k^2 = 0$. Divide by $1 - k^2$ and use $m = \frac{k^2}{k^2 - 1}$:
$$ x^2 + y^2 - 2mx + m = 0, \qquad \text{so} \qquad (x - m)^2 + y^2 = m^2 - m. $$
Here $m^2 - m = m(m - 1) = \frac{k^2}{(k^2 - 1)^2} > 0$. So the set is the circle with centre $\frac{k^2}{k^2 - 1}$ and radius $\frac{k}{|k^2 - 1|}$. For $k = 2$: centre $\frac{4}{3}$ and radius $\frac{2}{3}$. It meets the real axis at $2$ and $\frac{2}{3}$, and indeed $|2| = 2|2 - 1|$ and $\frac{2}{3} = 2 \cdot \frac{1}{3}$.

(b) For $k = 1$ the points are equally far from 0 and 1. They form the perpendicular bisector, the line $\operatorname{Re} z = \frac{1}{2}$.
:::

::: hint exr:plane-unit-circle
For (a) use $|z|^2 = z\overline{z}$. For (b), a number $w$ with $\overline{w} = -w$ has the real part $\frac{w + \overline{w}}{2} = 0$. For (c), the arrows from $1$ to $z$ and from $-1$ to $z$ are the vectors of $z - 1$ and $z + 1$.
:::

::: solution exr:plane-unit-circle
(a) If $|z| = 1$, then $z\overline{z} = 1$ and $z \ne 0$, so $\overline{z} = \frac{1}{z}$. If $\overline{z} = \frac{1}{z}$, then $|z|^2 = z\overline{z} = 1$, so $|z| = 1$.

(b) Let $w = \frac{z + 1}{z - 1}$. By (a),
$$ \overline{w} = \frac{\overline{z} + 1}{\overline{z} - 1} = \frac{\frac{1}{z} + 1}{\frac{1}{z} - 1} = \frac{1 + z}{1 - z} = -w. $$
So $\operatorname{Re} w = \frac{w + \overline{w}}{2} = 0$. Also $w \ne 0$ because $z \ne -1$. So $w$ is purely imaginary.

(c) Let $u = z - 1$ and $v = z + 1$. Then $\overline{u}v = |u|^2 \frac{v}{u} = |u|^2 w$ is purely imaginary. By @rem:plane-dot the arrows from $1$ to $z$ and from $-1$ to $z$ are perpendicular. So the triangle with corners $-1$, $1$ and $z$ has a right angle at $z$. This is the angle in a semicircle (@thm:dot-thales): the segment from $-1$ to $1$ is a diameter of the circle $|z| = 1$.
:::

::: hint exr:plane-square-turn
For (a), turn the arrow from the first corner to the second by $90^\circ$ in each direction, as in @ex:plane-square. For (b), compare each side of the quadrilateral with the next side.
:::

::: solution exr:plane-square-turn
(a) Let $A = 2 + i$ and $B = 5 + 3i$, so $B - A = 3 + 2i$. Turned counterclockwise: $i(3 + 2i) = -2 + 3i$, which gives the corners $B + (-2 + 3i) = 3 + 6i$ and $A + (-2 + 3i) = 4i$. Turned clockwise: $-i(3 + 2i) = 2 - 3i$, which gives $7$ and $4 - 2i$.

(b) The arrow of the first side, from $z$ to $iz$, is $iz - z$. The arrow of the second side is $-z - iz = i(iz - z)$, the first arrow turned by $90^\circ$. In the same way $-iz + z = i(-z - iz)$ and $z + iz = i(z - iz)$, so each side is the side before it turned by $90^\circ$. So all four sides have the same length and each angle is a right angle, and the quadrilateral is a square.

(c) For $z = a + bi$, $i\overline{z} = i(a - bi) = b + ai$. The point $(a, b)$ goes to $(b, a)$, and exchanging the coordinates is the reflection in the line $y = x$.
:::

::: hint exr:plane-equilateral
Show that $|z_1 - z_2|^2 = 2 - 2\operatorname{Re}(\overline{z_1}z_2)$. Then use $|z_1 + z_2| = |-z_3| = 1$ to find $\operatorname{Re}(\overline{z_1}z_2)$. Each side turns out to have length $\sqrt{3}$.
:::
