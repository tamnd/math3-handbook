---
title: The centres of a triangle
---

This section proves the main facts of Chapter 9 again with coordinates, and it uses the names of that chapter: median, centroid, circumcentre, altitude, orthocentre and Euler line. The proofs use only Chapters 1 to 7 and the sections before this one. A reader who comes here from Chapter 7 needs only @def:ctr-median, @def:ctr-centroid and @def:ctr-altitude, and the fact that the circumcentre is the point equally far from the three vertices (@thm:ctr-circumcentre).

## The centroid is the average of the vertices

::: theorem thm:cop-centroid (The centroid with coordinates)
The three medians of a triangle $ABC$ meet at the point
$$ G = \left( \frac{x_A + x_B + x_C}{3},\ \frac{y_A + y_B + y_C}{3} \right) , $$ {#eq:cop-centroid}
and $G$ divides each median in the ratio $2 : 1$ from the vertex.
:::

::: proof
Let $D$ be the midpoint of $BC$, so that $D = \left( \frac{x_B + x_C}{2}, \frac{y_B + y_C}{2} \right)$ by @cor:cop-midpoint. By the section formula @eq:cop-section with $m = 2$ and $n = 1$, the point of the median $AD$ that divides it in the ratio $2 : 1$ from $A$ has the $x$-coordinate
$$ \frac{1 \cdot x_A + 2 \cdot \frac{x_B + x_C}{2}}{3} = \frac{x_A + x_B + x_C}{3} , $$
and in the same way the $y$-coordinate $\frac{y_A + y_B + y_C}{3}$. So this point is $G$.

The formula for $G$ does not change when we change the names of the vertices. So the same computation for the median from $B$ and for the median from $C$ gives the same point $G$. Thus $G$ is on all three medians and divides each of them in the ratio $2 : 1$.
:::

This proves @thm:ctr-centroid again. The proof in Chapter 9 needed the midpoint theorem and two similar triangles. Here the work is one use of the section formula and one remark on the names.

::: example ex:cop-centroid (A centroid with numbers)
The triangle with the vertices $(1, 2)$, $(7, 0)$ and $(4, 7)$ has the centroid $\left( \frac{1 + 7 + 4}{3}, \frac{2 + 0 + 7}{3} \right) = (4, 3)$.
:::

## The circumcentre of a right triangle

::: example ex:cop-right-circumcentre (The midpoint of the hypotenuse)
Let $ABC$ have a right angle at $C$. We prove @prop:ctr-right-triangle again: the midpoint $M$ of the hypotenuse $AB$ is equally far from $A$, $B$ and $C$.

Put $C$ at the origin, the $x$-axis along $CB$ and the $y$-axis along $CA$. This is possible because $CA \perp CB$. Then $C = (0, 0)$, $B = (2a, 0)$ and $A = (0, 2b)$, with $a, b > 0$. A right triangle needs only two letters, since the right angle is one condition. The midpoint is $M = (a, b)$, and by @eq:cop-distance
$$ MC^2 = a^2 + b^2 , \qquad MB^2 = (a - 2a)^2 + b^2 = a^2 + b^2 , \qquad MA^2 = a^2 + (b - 2b)^2 = a^2 + b^2 . $$
:::

## The orthocentre, the circumcentre and the Euler line

For the next proofs we put the side $BC$ on the $x$-axis and the altitude from $A$ on the $y$-axis. Then
$$ A = (0, a) , \qquad B = (b, 0) , \qquad C = (c, 0) , $$
with $a \ne 0$ and $b \ne c$ (@fig:cop-centres). These are three letters, as a general triangle needs (@pit:cop-special-position). The numbers $b$ and $c$ can have any signs. If $b$ and $c$ have the same sign, the foot $(0, 0)$ of the altitude is outside the side $BC$, and the angle at $B$ or at $C$ is obtuse. If $b = 0$ or $c = 0$, the triangle has a right angle at $B$ or at $C$.

::: figure fig:cop-centres {fig=s16-cop-centres width=0.85}
The placement $A = (0, a)$, $B = (b, 0)$, $C = (c, 0)$ with the circumcentre $O$, the centroid $G$ and the orthocentre $H$. (a) An acute triangle with $a = 4$, $b = -2$, $c = 5$. (b) A triangle with an obtuse angle at $B$, with $a = 3$, $b = 1$, $c = 5$; the points $H$ and $O$ are outside it.
:::

::: theorem thm:cop-orthocentre (The orthocentre with coordinates)
With the placement above, the three altitudes of the triangle $ABC$ meet at the point
$$ H = \left( 0,\ -\frac{bc}{a} \right) . $$
:::

::: proof
The altitude from $A$ is the line through $A$ perpendicular to $BC$. The line $BC$ is the $x$-axis, so this altitude is the $y$-axis, the line $x = 0$.

The altitude from $B$ is the line through $B$ perpendicular to $AC$. If $c \ne 0$, the line $AC$ has the slope $\frac{0 - a}{c - 0} = -\frac{a}{c}$, and by @thm:cop-perpendicular the altitude has the slope $\frac{c}{a}$. Its equation is
$$ y = \frac{c}{a}\,(x - b) . $$
If $c = 0$, the line $AC$ is the $y$-axis, and the altitude from $B$ is the $x$-axis, which is the line $y = 0$. This is the same equation with $c = 0$. So in all cases the altitude from $B$ meets the line $x = 0$ at $y = -\frac{bc}{a}$.

In the same way, with $b$ and $c$ exchanged, the altitude from $C$ is the line $y = \frac{b}{a}(x - c)$, and it meets $x = 0$ at $y = -\frac{cb}{a}$. This is the same point. So all three altitudes pass through $H = \left( 0, -\frac{bc}{a} \right)$.
:::

::: theorem thm:cop-circumcentre (The circumcentre with coordinates)
With the placement above, the point equally far from $A$, $B$ and $C$ is
$$ O = \left( \frac{b + c}{2},\ \frac{a^2 + bc}{2a} \right) . $$
:::

::: proof
Let $O = (p, q)$ be a point with $OB = OC$. By @eq:cop-distance, $(p - b)^2 + q^2 = (p - c)^2 + q^2$, so $-2bp + b^2 = -2cp + c^2$, that is $2(c - b)\,p = c^2 - b^2$. Since $b \ne c$, $p = \frac{b + c}{2}$.

Now add the condition $OA = OB$:
$$ p^2 + (q - a)^2 = (p - b)^2 + q^2 , $$
so $-2aq + a^2 = -2bp + b^2 = -b(b + c) + b^2 = -bc$. Since $a \ne 0$, $q = \frac{a^2 + bc}{2a}$. So exactly one point is equally far from $A$, $B$ and $C$, and it is $O$.
:::

::: theorem thm:cop-euler-line (The Euler line with coordinates)
Let $O$, $G$ and $H$ be the circumcentre, the centroid and the orthocentre of a triangle. If $H \ne O$, then $G$ is between $H$ and $O$ on one line, and $GH = 2\,OG$. If $H = O$, then $G = H = O$.
:::

::: proof
Use the placement above. By @eq:cop-centroid, $G = \left( \frac{b + c}{3}, \frac{a}{3} \right)$. By @thm:cop-orthocentre and @thm:cop-circumcentre,
$$ x_H + 2\,x_O = 0 + (b + c) , \qquad y_H + 2\,y_O = -\frac{bc}{a} + \frac{a^2 + bc}{a} = a . $$
So
$$ x_G = \frac{x_H + 2\,x_O}{3} , \qquad y_G = \frac{y_H + 2\,y_O}{3} . $$
If $H \ne O$, then $G$ is the point that divides the segment $HO$ in the ratio $2 : 1$ from $H$ (@eq:cop-section with $m = 2$ and $n = 1$). By @prop:cop-section, $G$ is between $H$ and $O$ with $HG = \frac23 HO$ and $GO = \frac13 HO$, so $GH = 2\,OG$. If $H = O$, the formulas give $G = H$.
:::

This is @thm:ctr-euler-line again. The proof in Chapter 9 used a pair of similar triangles, and it needed a separate argument when $O$ is on a median. The proof above has no cases: the same formulas hold for acute, right and obtuse triangles.

::: remark rem:cop-equilateral (When the three centres are one point)
When is $H = O$? We need $\frac{b + c}{2} = 0$, so $c = -b$, and then $\frac{b^2}{a} = \frac{a^2 - b^2}{2a}$, so $a^2 = 3b^2$. Then $AB^2 = AC^2 = a^2 + b^2 = 4b^2$ and $BC^2 = 4b^2$, so the triangle is equilateral. Thus $H = O$ only for an equilateral triangle, as Chapter 9 said.
:::

The opening triangle $A = (0, 6)$, $B = (-2, 0)$, $C = (3, 0)$ has $a = 6$, $b = -2$ and $c = 3$. The formulas give $H = (0, 1)$, $O = \left( \frac12, \frac{36 - 6}{12} \right) = \left( \frac12, \frac52 \right)$ and $G = \left( \frac13, 2 \right)$, as we found by hand.

::: check chk:cop-centres
1. Find the centroid of the triangle with the vertices $(-2, 1)$, $(4, -3)$ and $(1, 8)$.
2. With the placement of this section, take $a = 2$, $b = -1$ and $c = 4$. Find $H$, $O$ and $G$, and check that $G = \frac13 (H + 2O)$ coordinate by coordinate.
3. In the proof of @thm:cop-orthocentre, why does the altitude from $A$ need no slope at all?
:::
