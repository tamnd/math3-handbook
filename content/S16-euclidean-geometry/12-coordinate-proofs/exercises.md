---
title: Exercises
---

::: exercise exr:cop-midpoints {level=1}
Let $A = (-2, 3)$ and $B = (6, -1)$.

(a) Find the midpoint of $AB$.

(b) Find the length $AB$.

(c) Find the point $P$ of the segment $AB$ with $AP : PB = 1 : 3$.
:::

::: exercise exr:cop-slopes-classify {level=1}
Say whether the two lines are parallel, perpendicular or neither.

(a) $y = 3x - 2$ and $6x - 2y = 7$.

(b) $y = -\frac14 x + 1$ and $y = 4x$.

(c) $2x + 3y = 6$ and $3x - 2y = 1$.

(d) $y = 2x$ and $y = -2x$.
:::

::: exercise exr:cop-circle-centre {level=1}
(a) Write the equation of the circle with the centre $(-1, 2)$ and the radius 3.

(b) Find the centre and the radius of the circle $x^2 + y^2 - 10y = 0$.

(c) Is the point $(4, 1)$ inside, on or outside the circle $x^2 + y^2 - 4x + 2y - 4 = 0$?
:::

::: exercise exr:cop-right-check {level=1}
Show in two ways that the triangle with the vertices $(1, 1)$, $(5, 3)$ and $(3, 7)$ has a right angle: once with the converse of the theorem of Pythagoras, and once with slopes. Is the triangle also isosceles?
:::

::: exercise exr:cop-tangent-line {level=1}
Find the tangent to the circle $x^2 + y^2 = 25$ at the point $(3, -4)$, and at the point $(-5, 0)$.
:::

::: exercise exr:cop-centroid-numbers {level=1}
(a) Find the centroid of the triangle with the vertices $(0, 0)$, $(6, 0)$ and $(0, 9)$.

(b) A triangle $ABC$ has $A = (2, 5)$, $B = (-1, 1)$ and the centroid $G = (1, 2)$. Find $C$.
:::

::: exercise exr:cop-parallelogram-fourth {level=2}
The points $A = (1, 2)$, $B = (5, 3)$ and $C = (6, 7)$ are three vertices of a parallelogram $ABCD$. Find $D$, and check your answer with slopes.
:::

::: exercise exr:cop-rhombus-diagonals {level=2}
Prove with coordinates that the diagonals of a rhombus are perpendicular. Use the placement of @ex:cop-parallelogram with $a^2 = b^2 + c^2$.
:::

::: exercise exr:cop-rectangle-diagonals {level=2}
Prove with coordinates that a parallelogram with equal diagonals is a rectangle.
:::

::: exercise exr:cop-parallelogram-law {level=2}
Prove that in each parallelogram $ABCD$,
$$ AC^2 + BD^2 = 2\,AB^2 + 2\,AD^2 . $$
Then prove it a second way, with @thm:cop-apollonius in the triangle $ABD$.
:::

::: exercise exr:cop-isosceles-medians {level=2}
Prove with coordinates that in a triangle $ABC$ with $AB = AC$, the medians from $B$ and from $C$ are equal. Why may you use the placement $A = (0, 2h)$, $B = (-2b, 0)$, $C = (2b, 0)$ here, when @pit:cop-special-position warns against it?
:::

::: exercise exr:cop-perp-bisector-equation {level=2}
Find the equation of the perpendicular bisector of the segment from $A = (1, 2)$ to $B = (5, 4)$ in two ways: with the midpoint and the slope, and from the condition $PA^2 = PB^2$ for $P = (x, y)$.
:::

::: exercise exr:cop-centres-numbers {level=2}
For the triangle $A = (0, 4)$, $B = (-2, 0)$, $C = (6, 0)$, find the orthocentre $H$, the circumcentre $O$ and the centroid $G$ from the formulas of @sec:cop-centres. Check that $OA = OB = OC$, and that $G$ divides $HO$ in the ratio $2 : 1$.
:::

::: exercise exr:cop-enlargement {level=2}
Let $E$ be the enlargement $(x, y) \mapsto (3x, 3y)$ of @prop:cop-enlargement.

(a) Find the image of the line $y = 2x + 1$.

(b) Find the image of the circle $x^2 + y^2 = 4$.
:::

::: exercise exr:cop-line-circle {level=2}
(a) Find the common points of the circle $x^2 + y^2 = 10$ and the line $y = 2x - 5$.

(b) For which numbers $k$ is the line $y = 2x + k$ a tangent to the circle $x^2 + y^2 = 5$? Check your answer with the distance from the centre to the line.
:::

::: exercise exr:cop-trapezoid-midsegment {level=2}
A trapezoid $ABCD$ has $AB \parallel DC$. Let $M$ and $N$ be the midpoints of $AD$ and $BC$. Prove with coordinates that $MN \parallel AB$ and $MN = \frac12 (AB + DC)$. How many letters does your placement need?
:::

::: exercise exr:cop-shoelace {level=2}
(a) Use @eq:cop-triangle-area to find the area of the triangle with the vertices $(2, 1)$, $(7, 3)$ and $(4, 8)$.

(b) Use the shoelace formula of @sec:cop-choosing to find the area of the quadrilateral with the vertices $(1, 1)$, $(7, 2)$, $(6, 6)$ and $(2, 5)$, in this order. Chapter 10 found this area by cutting a rectangle; compare.
:::

::: exercise exr:cop-thales-converse {level=2}
Prove @cor:cir-semicircle (b) with coordinates. Let $A = (-r, 0)$ and $B = (r, 0)$, and let $P$ be a point with $\angle APB = 90^\circ$. Show that $P$ is on the circle $x^2 + y^2 = r^2$.
:::

::: exercise exr:cop-outside {level=3}
Let $A = (x_1, y_1)$ and $B = (x_2, y_2)$ be different points, and let $t > 1$. Let
$$ P = \bigl( x_1 + t(x_2 - x_1),\ y_1 + t(y_2 - y_1) \bigr) . $$

(a) Show that $P$ is on the line $AB$, that $AP = t \cdot AB$ and $BP = (t - 1) \cdot AB$, and that $B$ is between $A$ and $P$.

(b) Find the point $P$ on the line through $A = (1, 1)$ and $B = (3, 2)$ with $AP = 3\,AB$ and $B$ between $A$ and $P$.
:::

::: exercise exr:cop-varignon-line {level=3}
In @thm:cop-varignon, let $A \ne C$ and $B \ne D$. Show that the midpoints $P$, $Q$, $R$ are on one line exactly when the lines $AC$ and $BD$ are parallel or the same. Give an example of four points $A$, $B$, $C$, $D$, no three on one line, for which this happens.
:::

::: exercise exr:cop-distance-line {level=3}
(a) Let $\ell$ be the line $px + qy = r$, with $p$ and $q$ not both 0. Show that the foot of the perpendicular from the origin $O$ to $\ell$ is
$$ F = \left( \frac{pr}{p^2 + q^2},\ \frac{qr}{p^2 + q^2} \right) , $$
and that the distance from $O$ to $\ell$ is $\frac{|r|}{\sqrt{p^2 + q^2}}$.

(b) Move the origin to show that the distance from the point $(x_0, y_0)$ to $\ell$ is $\frac{|p x_0 + q y_0 - r|}{\sqrt{p^2 + q^2}}$. Check this against @ex:cop-foot.
:::

::: exercise exr:cop-line-points {level=3}
Let $\ell$ be a line through $P = (p, q)$. If $\ell$ has the slope $m$, let $u = \frac{1}{\sqrt{1 + m^2}}$ and $v = \frac{m}{\sqrt{1 + m^2}}$. If $\ell$ is vertical, let $u = 0$ and $v = 1$. For each number $t$ let $X_t = (p + tu, q + tv)$. Show that $u^2 + v^2 = 1$, that each $X_t$ is on $\ell$ with $P X_t = |t|$, and that each point of $\ell$ is $X_t$ for exactly one $t$.
:::

::: exercise exr:cop-euler-isosceles {level=3}
Use the placement $A = (0, a)$, $B = (b, 0)$, $C = (c, 0)$ of @sec:cop-centres. Show that $AB = AC$ exactly when $b + c = 0$, and that then $O$, $G$ and $H$ are all on the $y$-axis. What is the Euler line of an isosceles triangle that is not equilateral?
:::

::: exercise exr:cop-incentre {level=3}
Let $A = (0, 0)$, $B = (4, 0)$ and $C = (0, 3)$.

(a) The incentre $I$ is inside the triangle and equally far from the three sides. Explain why $I = (s, s)$ for a number $s > 0$, and use @exr:cop-distance-line to find $s$.

(b) Check that $I = \frac{a A + b B + c C}{a + b + c}$ coordinate by coordinate, where $a = BC$, $b = CA$ and $c = AB$. This formula holds for every triangle. Why does it make a coordinate proof of @thm:ctr-incentre long?
:::

::: exercise exr:cop-nine-point {level=4}
Use the placement of @sec:cop-centres, and let $N$ be the midpoint of $OH$.

(a) Show that $N = \left( \frac{b + c}{4}, \frac{a^2 - bc}{4a} \right)$.

(b) Show that $N$ is equally far from the midpoint $D$ of $BC$, from the foot $(0, 0)$ of the altitude from $A$, and from the midpoint of $AH$.

(c) Show that this distance is half the circumradius $R = OB$.

(d) Explain why (b) and (c) prove that the nine points of @rem:ctr-nine-point lie on the circle with the centre $N$ and the radius $\frac12 R$.
:::
