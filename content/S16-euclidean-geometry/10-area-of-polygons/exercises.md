---
title: Exercises
---

::: exercise exr:ara-numbers {level=1}
Find the areas, in cm².

(a) A parallelogram with the base 12 cm and the height 5 cm.

(b) A triangle with the base 9 cm and the height 4 cm.

(c) A trapezoid with the parallel sides 8 cm and 14 cm, 6 cm apart.

(d) A rhombus with the diagonals 10 cm and 24 cm. Find also its side and its height.
:::

::: exercise exr:ara-which-part {level=1}
Name the part of Axiom 7, or the theorem of this chapter, that gives each fact.

(a) Two congruent triangles have the same area.

(b) A square with the side 7 cm has the area 49 cm².

(c) An L made of a square and a rectangle has the sum of their areas.

(d) A triangle with the base 6 and the height 5 has the area 15.

(e) The triangles $ABP$ and $ABQ$ have equal areas when $PQ \parallel AB$.
:::

::: exercise exr:ara-heights {level=1}
A triangle has the sides 13 cm, 14 cm and 15 cm, and the height on the side 14 cm is 12 cm. Find its area and its other two heights.
:::

::: exercise exr:ara-grid {level=1}
Find the area of the quadrilateral with the vertices $(1, 1)$, $(7, 2)$, $(6, 6)$ and $(2, 5)$ by the method of @ex:ara-coordinates. Check the answer by cutting the quadrilateral along a diagonal.
:::

::: exercise exr:ara-perimeter {level=1}
(a) Draw three rectangles with the perimeter 24 cm and different areas. Which rectangle with this perimeter has the largest area?

(b) Draw a rectangle with the area 24 cm² and a perimeter of more than 100 cm.
:::

::: exercise exr:ara-parallelogram-point {level=2}
Let $P$ be a point inside the parallelogram $ABCD$. Prove that $\operatorname{area}(PAB) + \operatorname{area}(PCD) = \tfrac12 \operatorname{area}(ABCD)$.
:::

::: exercise exr:ara-butterfly {level=2}
The diagonals of the trapezoid $ABCD$ with $AB \parallel DC$ meet at $O$. Prove that the triangles $AOD$ and $BOC$ have equal areas.
:::

::: exercise exr:ara-varignon {level=2}
Let $P$, $Q$, $R$, $S$ be the midpoints of the sides $AB$, $BC$, $CD$, $DA$ of a convex quadrilateral $ABCD$. Prove that the parallelogram $PQRS$ (@thm:pgm-varignon) has half the area of $ABCD$. (Hint: first show that the triangle $APS$ has a quarter of the area of $ABD$.)
:::

::: exercise exr:ara-midpoint-triangle {level=2}
Let $D$, $E$, $F$ be the midpoints of the sides $BC$, $CA$, $AB$ of the triangle $ABC$. Prove with medians, without similar triangles, that the triangle $DEF$ has a quarter of the area of $ABC$.
:::

::: exercise exr:ara-dart {level=2}
A quadrilateral $ABCD$ with a dent at $D$ has perpendicular diagonal lines: the line $BD$ is perpendicular to $AC$ and meets the segment $AC$. Prove that its area is still $\tfrac12 \cdot AC \cdot BD$.
:::

::: exercise exr:ara-divide {level=2}
(a) A point $D$ on the side $BC$ of the triangle $ABC$ has $BD : DC = 2 : 3$. Find the ratio of the areas of $ABD$ and $ADC$.

(b) A line parallel to $BC$ cuts the triangle $ABC$ into a triangle and a trapezoid with equal areas. It meets $AB$ at $D$. Find $AD$ when $AB = 10$ cm.

(c) Where must a line parallel to $BC$ meet $AB$ to cut off a triangle with a third of the area?
:::

::: exercise exr:ara-pentagon {level=2}
Draw a convex pentagon $ABCDE$. With a ruler and a set square, construct a triangle with the same area, by two steps of @ex:ara-quad-to-triangle. Explain why each step keeps the area.
:::

::: exercise exr:ara-hexagon {level=2}
A regular hexagon has the side 6 cm. Its centre $O$ is joined to the six vertices, and this cuts the hexagon into six equilateral triangles. Find the area of the hexagon, and the distance from $O$ to each side. Check the area with @prop:ara-inradius.
:::

::: exercise exr:ara-opposite-sides {level=2}
The points $P$ and $Q$ lie on opposite sides of the line $AB$, and $\operatorname{area}(ABP) = \operatorname{area}(ABQ)$. Prove that the line $AB$ bisects the segment $PQ$.
:::

::: exercise exr:ara-equal-thirds {level=3}
A point $P$ inside the triangle $ABC$ has $\operatorname{area}(PAB) = \operatorname{area}(PBC) = \operatorname{area}(PCA)$. Prove that the line $CP$ passes through the midpoint of $AB$. Conclude that $P$ lies on all three medians.
:::

::: exercise exr:ara-fractions {level=3}
Use only parts (a), (b) and (c) of Axiom 7 and the rule that the unit square has the area 1. Prove, as in @rem:ara-rectangle-axiom, that a rectangle with the sides $\tfrac23$ and $\tfrac54$ has the area $\tfrac56$.
:::

::: exercise exr:ara-heron {level=3}
Prove Heron's formula: a triangle with the sides $a$, $b$, $c$ has the area
$$ \sqrt{s (s - a)(s - b)(s - c)} , \qquad s = \tfrac12 (a + b + c) . $$
Check it for the triangle with the sides 13, 14 and 15 of @exr:ara-heights.
:::

::: exercise exr:ara-cut-parallelogram {level=3}
The parallelogram $ABCD$ has the vertices $A = (0, 0)$, $B = (2, 0)$, $C = (7, 1)$ and $D = (5, 1)$. Follow the proof of @lem:ara-shear from $ABCD$ to the rectangle with the vertices $A$, $B$, $(2, 1)$ and $(0, 1)$.

(a) List the top sides of the parallelograms in the chain.

(b) In the last step of the chain, which triangle is cut off, and where does it go?
:::

::: exercise exr:ara-two-squares {level=3}
Two squares have the sides 3 cm and 4 cm.

(a) Why can they be cut into pieces that make one square? What is its side?

(b) Put the squares side by side on a line, the larger one on the left, so that they make a figure of width 7 cm. Let $P$ be the point of the bottom line 3 cm from the left end. Cut from $P$ to the top left corner of the large square and to the top right corner of the small square. Show that the three pieces make a square with the side 5 cm.
:::

::: exercise exr:ara-shoelace {level=4}
Let $O = (0, 0)$, $P = (x_1, y_1)$ and $Q = (x_2, y_2)$ with $0 < x_2 < x_1$ and $0 < y_1 < y_2$. Prove that
$$ \operatorname{area}(OPQ) = \tfrac12 (x_1 y_2 - x_2 y_1) . $$
Then use the formula to find the area of a triangle with the vertices $(2, 1)$, $(7, 3)$ and $(4, 8)$.
:::
