---
title: Solutions
---

## Check yourself

::: answer chk:cop-axes
1. $\left( \frac{-3 + 7}{2}, \frac{5 - 1}{2} \right) = (2, 2)$.
2. By @eq:cop-section with $m = 2$ and $n = 1$: $\left( \frac{0 + 2 \cdot 9}{3}, \frac{0 + 2 \cdot 6}{3} \right) = (6, 4)$.
3. The feet come from @thm:pll-perpendicular-exists. The proof of @thm:cop-coordinates uses the parallel axiom through @cor:pll-perp-to-parallel: a line perpendicular to the $y$-axis meets each vertical line and is perpendicular to it.
:::

::: answer chk:cop-lines
1. The slope is $\frac{-4 - 4}{3 - (-1)} = -2$, and the line is $y - 4 = -2(x + 1)$, or $y = -2x + 2$.
2. The second line is $y = -\frac32 x + \frac52$. The product of the slopes is $\frac23 \cdot \left( -\frac32 \right) = -1$, so the lines are perpendicular.
3. If $m_1 = m_2$, the lines are parallel or the same, and they need not meet. The proof needs a common point $P$.
:::

::: answer chk:cop-choosing
1. A rectangle is fixed by two adjacent sides once the axes are chosen, so it needs 2 letters, for example $A = (0, 0)$, $B = (a, 0)$, $C = (a, c)$, $D = (0, c)$. A square needs 1 letter.
2. The placement has only 2 letters, and it has a right angle at $A$. So the student has proved the fact only for rectangles.
3. By @eq:cop-median, $AD^2 = \frac{2 \cdot 16 + 2 \cdot 36 - 64}{4} = 10$, so $AD = \sqrt{10} \approx 3.16$.
4. $p = 4$, $q = 1$, $u = 1$, $v = 3$, so the area is $\frac12 |12 - 1| = \frac{11}{2}$.
:::

::: answer chk:cop-centres
1. $\left( \frac{-2 + 4 + 1}{3}, \frac{1 - 3 + 8}{3} \right) = (1, 2)$.
2. $H = \left( 0, -\frac{(-1) \cdot 4}{2} \right) = (0, 2)$, $O = \left( \frac32, \frac{4 - 4}{4} \right) = \left( \frac32, 0 \right)$ and $G = \left( 1, \frac23 \right)$. Then $\frac13 (0 + 3) = 1$ and $\frac13 (2 + 0) = \frac23$. Here $H = A$ and $O$ is the midpoint of $BC$: the triangle has a right angle at $A$.
3. The line $BC$ is the $x$-axis, so the perpendicular to it through $A$ is the vertical line through $A$, which is the $y$-axis.
:::

::: answer chk:cop-circles
1. $(x + 4)^2 + (y - 1)^2 = 16 + 1 - 8 = 9$, so the centre is $(-4, 1)$ and the radius is 3.
2. By @eq:cop-tangent, $x - 3y = 10$.
3. Put $y = 4 - x$: $x^2 + (4 - x)^2 = 4$ gives $x^2 - 4x + 6 = 0$, with the discriminant $16 - 24 < 0$. So the line does not meet the circle.
:::

::: answer chk:cop-compare
1. Many answers are possible. For example, Varignon's theorem is better with coordinates, because the proof is two lines and covers all quadrilaterals. The inscribed angle theorem is better synthetic, because it is about angles.
2. The tools of this chapter can only test whether an angle is a right angle, with slopes. They cannot compare two angles that are not right angles.
3. Chapter 3. This chapter used it in the proof of @thm:cop-coordinates, through @cor:pll-perp-to-parallel, and so in every later result.
:::

## Exercises

::: solution exr:cop-midpoints
(a) $(2, 1)$.

(b) $AB = \sqrt{8^2 + 4^2} = \sqrt{80} = 4\sqrt5 \approx 8.94$.

(c) $AP = \frac14 AB$, so $t = \frac14$ in @prop:cop-section: $P = (-2 + 2, 3 - 1) = (0, 2)$.
:::

::: solution exr:cop-slopes-classify
(a) The second line is $y = 3x - \frac72$. Both slopes are 3, so the lines are parallel.

(b) The product of the slopes is $-1$, so they are perpendicular.

(c) The slopes are $-\frac23$ and $\frac32$, with the product $-1$, so they are perpendicular.

(d) The slopes are $2$ and $-2$, with the product $-4$. They are neither.
:::

::: solution exr:cop-circle-centre
(a) $(x + 1)^2 + (y - 2)^2 = 9$.

(b) $x^2 + (y - 5)^2 = 25$: the centre is $(0, 5)$ and the radius is 5.

(c) The circle is $(x - 2)^2 + (y + 1)^2 = 9$. For $(4, 1)$ the left side is $4 + 4 = 8 < 9$, so the point is nearer to the centre than 3, and it is inside.
:::

::: solution exr:cop-right-check
Let $P = (1, 1)$, $Q = (5, 3)$ and $R = (3, 7)$. Then $PQ^2 = 16 + 4 = 20$, $QR^2 = 4 + 16 = 20$ and $PR^2 = 4 + 36 = 40$. Since $PQ^2 + QR^2 = PR^2$, @thm:pyt-converse gives a right angle at $Q$. With slopes: $PQ$ has the slope $\frac{2}{4} = \frac12$ and $QR$ has the slope $\frac{4}{-2} = -2$, with the product $-1$ (@thm:cop-perpendicular). Since $PQ = QR$, the triangle is also isosceles.
:::

::: solution exr:cop-tangent-line
By @eq:cop-tangent, $3x - 4y = 25$ at $(3, -4)$, and $-5x = 25$, that is $x = -5$, at $(-5, 0)$.
:::

::: solution exr:cop-centroid-numbers
(a) $(2, 3)$.

(b) $x_C = 3 \cdot 1 - 2 + 1 = 2$ and $y_C = 3 \cdot 2 - 5 - 1 = 0$, so $C = (2, 0)$.
:::

::: solution exr:cop-parallelogram-fourth
The diagonals $AC$ and $BD$ have the same midpoint, so $x_D = x_A + x_C - x_B = 2$ and $y_D = y_A + y_C - y_B = 6$: $D = (2, 6)$. Check: $AB$ and $DC$ have the slope $\frac14$, and $BC$ and $AD$ have the slope 4.
:::

::: solution exr:cop-rhombus-diagonals
With $A = (0, 0)$, $B = (a, 0)$, $D = (b, c)$ and $C = (a + b, c)$, the condition $AB = AD$ is $a^2 = b^2 + c^2$. If $b = a$ or $b = -a$, then $c = 0$, which is false. So $AC$ has the slope $\frac{c}{a + b}$ and $BD$ has the slope $\frac{c}{b - a}$. The product is $\frac{c^2}{b^2 - a^2} = \frac{c^2}{-c^2} = -1$, so $AC \perp BD$.
:::

::: solution exr:cop-rectangle-diagonals
With the same placement, $AC^2 = (a + b)^2 + c^2$ and $BD^2 = (b - a)^2 + c^2$. They are equal when $4ab = 0$, so $b = 0$ since $a > 0$. Then $D = (0, c)$ and $C = (a, c)$. The sides $AB$ and $DC$ are horizontal and the sides $AD$ and $BC$ are vertical, so all four angles are right angles (@thm:cop-perpendicular), and $ABCD$ is a rectangle. This proves @thm:pgm-rectangle-rhombus (a) again.
:::

::: solution exr:cop-parallelogram-law
With the same placement, $AC^2 + BD^2 = (a + b)^2 + c^2 + (b - a)^2 + c^2 = 2a^2 + 2(b^2 + c^2) = 2\,AB^2 + 2\,AD^2$. Second way: the diagonals bisect each other at $M$, so $AM$ is a median of the triangle $ABD$, with $AM = \frac12 AC$ and $BM = \frac12 BD$. By @thm:cop-apollonius, $AB^2 + AD^2 = 2 \cdot \frac14 AC^2 + 2 \cdot \frac14 BD^2$. Multiply by 2.
:::

::: solution exr:cop-isosceles-medians
The midpoint of $AC$ is $(b, h)$, so the median from $B$ has the square $(3b)^2 + h^2$. The midpoint of $AB$ is $(-b, h)$, so the median from $C$ has the square $(3b)^2 + h^2$ too. The placement is allowed because the theorem is only about isosceles triangles. Every isosceles triangle can be placed in this way: put $BC$ on the $x$-axis and the origin at the midpoint of $BC$. Then $A$ is on the perpendicular bisector of $BC$ (@thm:iso-perp-bisector), which is the $y$-axis.
:::

::: solution exr:cop-perp-bisector-equation
The midpoint is $(3, 3)$, and $AB$ has the slope $\frac12$. So the bisector has the slope $-2$: $y - 3 = -2(x - 3)$, or $2x + y = 9$. Second way: $(x - 1)^2 + (y - 2)^2 = (x - 5)^2 + (y - 4)^2$ gives $-2x - 4y + 5 = -10x - 8y + 41$, so $8x + 4y = 36$, or $2x + y = 9$.
:::

::: solution exr:cop-centres-numbers
Here $a = 4$, $b = -2$ and $c = 6$. So $H = \left( 0, \frac{12}{4} \right) = (0, 3)$, $O = \left( 2, \frac{16 - 12}{8} \right) = \left( 2, \frac12 \right)$ and $G = \left( \frac43, \frac43 \right)$. Then $OA^2 = 4 + \frac{49}{4}$, $OB^2 = 16 + \frac14$ and $OC^2 = 16 + \frac14$, all equal to $\frac{65}{4}$. Also $\frac13 (0 + 4) = \frac43$ and $\frac13 (3 + 1) = \frac43$.
:::

::: solution exr:cop-enlargement
(a) A point $(X, Y)$ of the image is $(3x, 3y)$ with $y = 2x + 1$. So $\frac{Y}{3} = 2 \cdot \frac{X}{3} + 1$, that is $Y = 2X + 3$. The image is the line $y = 2x + 3$, parallel to the first line.

(b) In the same way $\left( \frac{X}{3} \right)^2 + \left( \frac{Y}{3} \right)^2 = 4$, so the image is the circle $x^2 + y^2 = 36$, with the radius 6.
:::

::: solution exr:cop-line-circle
(a) $x^2 + (2x - 5)^2 = 10$ gives $5x^2 - 20x + 15 = 0$, or $x^2 - 4x + 3 = 0$. So $x = 1$ or $x = 3$, and the points are $(1, -3)$ and $(3, 1)$.

(b) $x^2 + (2x + k)^2 = 5$ gives $5x^2 + 4kx + k^2 - 5 = 0$. The discriminant is $16k^2 - 20(k^2 - 5) = 100 - 4k^2$. It is 0 when $k = 5$ or $k = -5$. Check: by @exr:cop-distance-line the distance from the origin to $2x - y = -k$ is $\frac{|k|}{\sqrt5} = \sqrt5$, which is the radius.
:::

::: solution exr:cop-trapezoid-midsegment
Put $A = (0, 0)$, $B = (2a, 0)$, $D = (2c, 2h)$ and $C = (2b, 2h)$, with $a > 0$, $h \ne 0$ and $b > c$. Then $DC$ is horizontal, so $DC \parallel AB$. The midpoints are $M = (c, h)$ and $N = (a + b, h)$. So $MN$ is horizontal and parallel to $AB$, and $MN = a + b - c = \frac12 (2a + (2b - 2c)) = \frac12 (AB + DC)$. The placement has 4 letters: 4 points need $2 \cdot 4 - 3 = 5$, and the condition $AB \parallel DC$ removes one.
:::

::: solution exr:cop-shoelace
(a) $p = 5$, $q = 2$, $u = 2$, $v = 7$, so the area is $\frac12 |35 - 4| = \frac{31}{2}$.

(b) The four numbers $x_i y_{i+1} - x_{i+1} y_i$ are $2 - 7 = -5$, $42 - 12 = 30$, $30 - 12 = 18$ and $2 - 5 = -3$. Their sum is 40, so the area is 20.
:::

::: solution exr:cop-thales-converse
Let $P = (x, y)$. Then $P \ne A$ and $P \ne B$. If $PA$ were vertical, then $PB$ would be horizontal by @thm:cop-perpendicular, so $y = 0$ and $x = -r$, and $P = A$, which is false. So $PA$ is not vertical, and in the same way $PB$ is not vertical. By @thm:cop-perpendicular,
$$ \frac{y}{x + r} \cdot \frac{y}{x - r} = -1 , $$
so $y^2 = r^2 - x^2$, and $x^2 + y^2 = r^2$.
:::

::: hint exr:cop-outside
(a) Use @eq:cop-distance to get $AP = t \cdot AB$, $BP = (t - 1) \cdot AB$ and so $AB + BP = AP$. The points satisfy the equation of the line $AB$ from @prop:cop-line. Then use @def:prf-between. (b) $P = (1 + 3 \cdot 2, 1 + 3 \cdot 1) = (7, 4)$.
:::

::: hint exr:cop-varignon-line
The step from $P$ to $Q$ is $\frac12$ of the step from $A$ to $C$, and the step from $Q$ to $R$ is $\frac12$ of the step from $B$ to $D$. Three points $P$, $Q$, $R$ with $P \ne Q$ are on one line exactly when the two steps are vertical or have the same slope (@prop:cop-line). For the example take $A = (0, 0)$, $B = (0, 1)$, $C = (1, 0)$ and $D = (1, 1)$: then $P$, $Q$, $R$, $S$ are all on the line $y = \frac12$.
:::

::: hint exr:cop-distance-line
(a) Check that $F$ satisfies the equation of $\ell$, and that $OF \perp \ell$: if $p$ and $q$ are not 0, the slopes are $\frac{q}{p}$ and $-\frac{p}{q}$. Then $OF^2 = \frac{(p^2 + q^2) r^2}{(p^2 + q^2)^2}$. By @thm:iso-shortest, $OF$ is the distance. (b) In the axes with the origin at $(x_0, y_0)$ and the same directions, the new coordinates are $X = x - x_0$ and $Y = y - y_0$, and $\ell$ is $pX + qY = r - p x_0 - q y_0$. For @ex:cop-foot, the line $2x - y = 1$ and the point $(6, 1)$ give $\frac{|12 - 1 - 1|}{\sqrt5} = 2\sqrt5$.
:::

::: hint exr:cop-line-points
$X_t$ is on $\ell$ because $tv = m \cdot tu$. Then $P X_t^2 = t^2 (u^2 + v^2) = t^2$. A point of $\ell$ with the $x$-coordinate $x$ is $X_t$ for $t = \frac{x - p}{u}$, and for no other $t$.
:::

::: hint exr:cop-euler-isosceles
$AB^2 = a^2 + b^2$ and $AC^2 = a^2 + c^2$, and $b^2 = c^2$ with $b \ne c$ means $c = -b$. Then $x_O = x_G = x_H = 0$. The Euler line is the axis of symmetry of the triangle, the line through $A$ and the midpoint of $BC$.
:::

::: hint exr:cop-incentre
(a) The distance from $(x, y)$ to the $x$-axis is $|y|$, and to the $y$-axis it is $|x|$. The third side is the line $3x + 4y = 12$, so $\frac{|7s - 12|}{5} = s$. Since $I$ is inside the triangle, $7s < 12$, and $s = 1$. (b) $a = 5$, $b = 3$, $c = 4$, and $\frac{5 \cdot (0, 0) + 3 \cdot (4, 0) + 4 \cdot (0, 3)}{12} = (1, 1)$. In general $a$, $b$ and $c$ are square roots by the distance formula, and the computation with them is long.
:::

::: hint exr:cop-nine-point
(a) Average the coordinates of $O$ and $H$, with $y_H = -\frac{2bc}{2a}$. (b) The three points are $D = \left( \frac{b + c}{2}, 0 \right)$, $(0, 0)$ and $\left( 0, \frac{a^2 - bc}{2a} \right)$. For each of them, the differences of the coordinates from $N$ are $\pm\frac{b + c}{4}$ and $\pm\frac{a^2 - bc}{4a}$. (c) Show that $R^2 - 4\,ND^2 = \frac{(c - b)^2 - (b + c)^2}{4} + \frac{(a^2 + bc)^2 - (a^2 - bc)^2}{4a^2} = -bc + bc = 0$. (d) The point $N$ and the number $R$ do not depend on the axes. Put each side in turn on the $x$-axis.
:::
