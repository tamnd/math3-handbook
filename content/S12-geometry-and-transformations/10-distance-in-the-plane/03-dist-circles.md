---
title: The equation of a circle
---

A [[circle]] is the set of all points at one distance from a fixed point. The fixed point is the [[centre-of-circle|centre]], and the distance is the [[radius]]. With the distance formula, this sentence becomes an equation in $x$ and $y$.

## From the distance to the equation

Take the centre $C(a, b)$ and the radius $r$. A point $P(x, y)$ is on the circle when $CP = r$. @fig:dist-circle shows the right triangle with the legs $x - a$ and $y - b$ and the hypotenuse $r$.

::: figure fig:dist-circle {fig=s12-dist-circle width=0.45}
The circle with the centre $C(a, b)$ and the radius $r$. The point $P(x, y)$ on the circle makes a right triangle with the legs $x - a$ and $y - b$ and the hypotenuse $r$.
:::

::: theorem thm:dist-circle (The equation of a circle)
The point $P(x, y)$ is on the circle with the centre $C(a, b)$ and the radius $r$ exactly when
$$
(x - a)^2 + (y - b)^2 = r^2 .
$$
:::

::: proof
By @thm:dist-formula, $CP^2 = (x - a)^2 + (y - b)^2$. If $P$ is on the circle, then $CP = r$, so $CP^2 = r^2$, and the equation is true. Now suppose that the equation is true. Then $CP^2 = r^2$, and $r^2$ is not 0, so $P$ is not $C$. The lengths $CP$ and $r$ are positive numbers with the same square, so $CP = r$ by @thm:sqr-one-root. So $P$ is on the circle.
:::

The equation in @thm:dist-circle is the **equation of a circle**. The points of the circle are exactly the points whose coordinates make the equation true. When the centre is the origin, $a = b = 0$, and the equation is $x^2 + y^2 = r^2$. For example, $x^2 + y^2 = 13$ is the circle with the centre $O$ and the radius $\sqrt{13}$, by @prop:dist-origin.

::: example ex:dist-circle-read (Reading the equation)
Find the centre and the radius of the circle $(x - 2)^2 + (y + 1)^2 = 9$. Is the point $(2, 2)$ on the circle? Find three more points of the circle.

Solution. Write $y + 1$ as $y - (-1)$. Then the equation has the form of @thm:dist-circle with $a = 2$, $b = -1$ and $r^2 = 9$. So the centre is $(2, -1)$ and the radius is 3. For the point $(2, 2)$, the left side is $(2 - 2)^2 + (2 + 1)^2 = 0 + 9 = 9$. So $(2, 2)$ is on the circle. It is 3 units above the centre. The points 3 units below, to the left and to the right of the centre are on the circle too: $(2, -4)$, $(-1, -1)$ and $(5, -1)$, as in @fig:dist-circle-example.
:::

::: figure fig:dist-circle-example {fig=s12-dist-circle-example width=0.45}
The circle $(x - 2)^2 + (y + 1)^2 = 9$ with the centre $(2, -1)$ and the radius 3. The four points 3 units above, below, to the left and to the right of the centre are on it.
:::

::: pitfall pit:dist-circle-signs (Signs and squares in the equation)
In $(x + 3)^2 + (y - 4)^2 = 16$, the centre is not $(3, -4)$. Write $x + 3 = x - (-3)$: the centre is $(-3, 4)$. The radius is not 16 either. The right side is the square of the radius, so the radius is $\sqrt{16} = 4$.
:::

A circle can pass through points that are not straight above or beside its centre. @fig:dist-lattice shows the circle $x^2 + y^2 = 25$. It goes through the point $(3, 4)$, because $9 + 16 = 25$. The mirror images $(\pm 3, \pm 4)$ and $(\pm 4, \pm 3)$ are on it too, and so are $(\pm 5, 0)$ and $(0, \pm 5)$. These are 12 points with whole coordinates.

::: figure fig:dist-lattice {fig=s12-dist-lattice width=0.45}
The circle $x^2 + y^2 = 25$ and its 12 points with whole coordinates. The point $(3, 4)$ comes from the triple 3, 4, 5.
:::

## Inside, on or outside

A point $P$ is inside the circle when $CP < r$, and outside when $CP > r$. For positive numbers, the larger number has the larger square (@prop:sqr-root-order). So you can compare the squares and leave out the roots.

::: proposition prop:dist-inside (Inside, on or outside)
Let $P(x, y)$ be a point, and compare $(x - a)^2 + (y - b)^2$ with $r^2$. If it is smaller, $P$ is inside the circle with the centre $(a, b)$ and the radius $r$. If it is equal, $P$ is on the circle. If it is larger, $P$ is outside.
:::

::: example ex:dist-mast (A phone mast)
On a map with a grid of 1 km, a phone mast is at $M(2, -1)$. It reaches all places up to 10 km away. Which of the villages $A(8, 7)$, $B(-5, 4)$ and $D(10, -8)$ have a signal?

Solution. Compare each square of the distance with $10^2 = 100$.

- For $A$: $(8 - 2)^2 + (7 + 1)^2 = 36 + 64 = 100$. The village is on the edge of the circle, exactly 10 km away.
- For $B$: $(-5 - 2)^2 + (4 + 1)^2 = 49 + 25 = 74$. This is less than 100, so $B$ is inside and has a signal.
- For $D$: $(10 - 2)^2 + (-8 + 1)^2 = 64 + 49 = 113$. This is more than 100, so $D$ is outside and has no signal.

@fig:dist-mast shows the three villages. No root was needed.
:::

::: figure fig:dist-mast {fig=s12-dist-mast width=0.5}
The circle with the centre $M(2, -1)$ and the radius 10. The village $A$ is on the circle, $B$ is inside and $D$ is outside.
:::

::: check chk:dist-circles
1. Write the equation of the circle with the centre $(-1, 3)$ and the radius 5.
2. Find the centre and the radius of the circle $(x - 4)^2 + y^2 = 7$.
3. Is the point $(1, 1)$ inside, on or outside the circle $x^2 + (y + 2)^2 = 9$?
:::
