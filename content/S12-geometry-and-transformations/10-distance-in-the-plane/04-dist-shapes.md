---
title: Shapes from lengths
---

With the distance formula, you can find every side of a shape from the coordinates of its corners. Then the theorems of the earlier chapters tell you what kind of shape it is. Often you do not need the roots: the squares of the lengths are enough.

## A right angle without a protractor

By the converse of the Pythagorean theorem (@thm:pyth-converse), a triangle with $AB^2 + BC^2 = AC^2$ has a right angle at $B$. The squares of the sides come straight from the distance formula, with no roots.

::: example ex:dist-right-test (Is there a right angle?)
Show that the triangle with the corners $A(-1, 0)$, $B(3, 2)$ and $C(1, 6)$ has a right angle, and that it is isosceles. Find its area.

Solution. Find the squares of the three sides.
$$
AB^2 = 4^2 + 2^2 = 20, \qquad BC^2 = (-2)^2 + 4^2 = 20, \qquad AC^2 = 2^2 + 6^2 = 40 .
$$
Since $20 + 20 = 40$, the angle opposite $AC$ is a right angle by @thm:pyth-converse. This is the angle at $B$. Since $AB^2 = BC^2$, the sides $AB$ and $BC$ are equal by @thm:sqr-one-root, so the triangle is isosceles. The legs $AB$ and $BC$ are perpendicular, so the area is $\frac{1}{2} \cdot AB \cdot BC = \frac{1}{2} \cdot 20 = 10$. @fig:dist-right-test shows the triangle.
:::

::: figure fig:dist-right-test {fig=s12-dist-right-test width=0.4}
The triangle $A(-1, 0)$, $B(3, 2)$, $C(1, 6)$. The squares of the sides are 20, 20 and 40, so the angle at $B$ is a right angle and $AB = BC$.
:::

In the example, the product $AB \cdot BC$ was $\sqrt{20} \cdot \sqrt{20} = 20$. You can check it with a rectangle around the triangle. The rectangle from $(-1, 0)$ to $(3, 6)$ has the area 24, and the three right triangles outside $ABC$ have the areas 4, 4 and 6. So the area of $ABC$ is $24 - 14 = 10$.

## Points at equal distances

By @thm:cng-equidistant of Chapter 5, the points at equal distances from $A$ and $B$ are the points of the perpendicular bisector of $AB$. With coordinates you can find such points by an equation.

::: example ex:dist-equal (A point on the axis)
Find the point $P$ on the $x$-axis at equal distances from $A(1, 3)$ and $B(5, 1)$.

Solution. Write $P(x, 0)$. The condition $PA = PB$ is the same as $PA^2 = PB^2$, because both lengths are positive. So
$$
(x - 1)^2 + 3^2 = (x - 5)^2 + 1^2 .
$$
Multiply out: $x^2 - 2x + 1 + 9 = x^2 - 10x + 25 + 1$. The $x^2$ on both sides cancel, and $8x = 16$. So $x = 2$ and $P = (2, 0)$. Check: $PA^2 = 1 + 9 = 10$ and $PB^2 = 9 + 1 = 10$.
:::

The squares $x^2$ always cancel in such an equation. This is why the points at equal distances from two points make a straight line.

## The fourth corner of a parallelogram

In a parallelogram, the diagonals halve each other (@thm:cng-parallelogram). So the two diagonals have the same midpoint. With the midpoint formula, this fact gives the fourth corner.

::: example ex:dist-parallelogram (The fourth corner)
The points $A(-2, -1)$, $B(3, 0)$ and $D(0, 3)$ are three corners of a parallelogram $ABCD$. Find the corner $C$.

Solution. The diagonal $BD$ has the midpoint $M\left(\frac{3 + 0}{2}, \frac{0 + 3}{2}\right) = M(1.5, 1.5)$. The diagonal $AC$ must have the same midpoint. So $C$ is the other end of the segment from $A$ through $M$, as in @ex:dist-other-end and @fig:dist-parallelogram:
$$
C = (2 \cdot 1.5 - (-2), \ 2 \cdot 1.5 - (-1)) = (5, 4) .
$$
Check the answer. From $A$ to $B$ you go 5 to the right and 1 up. From $D$ to $C$ you also go 5 to the right and 1 up. So $DC$ is a slide of $AB$, and the two sides are equal and parallel. By @prop:cng-para-test, $ABCD$ is a parallelogram. The lengths agree: $AB^2 = DC^2 = 26$ and $AD^2 = BC^2 = 4 + 16 = 20$.
:::

::: figure fig:dist-parallelogram {fig=s12-dist-parallelogram width=0.5}
The parallelogram with the corners $A(-2, -1)$, $B(3, 0)$, $C(5, 4)$ and $D(0, 3)$. The diagonals $AC$ and $BD$ have the same midpoint $M(1.5, 1.5)$.
:::

The order of the letters matters. If the three corners are $A$, $B$ and $C$ with $B$ in the middle, the missing corner is opposite $B$, and you use the midpoint of $AC$.

::: check chk:dist-shapes
1. Does the triangle with the corners $(0, 0)$, $(4, 1)$ and $(3, 5)$ have a right angle? Use the squares of the sides.
2. Show that the triangle with the corners $(1, 1)$, $(7, 1)$ and $(4, 5)$ is isosceles.
3. The points $P(1, 1)$, $Q(4, 2)$ and $S(2, 5)$ are three corners of a parallelogram $PQRS$. Find $R$.
:::
