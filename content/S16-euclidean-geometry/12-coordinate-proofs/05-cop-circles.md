---
title: Circles and tangents
---

A circle is the set of the points at a fixed distance from its centre. The distance formula turns this into an equation. This section uses the words tangent, secant and power of a point from Chapter 8. A reader who comes here from Chapter 7 needs only @def:cir-tangent and @def:cir-power.

::: definition def:cop-circle-equation (Equation of a circle)
Let a circle have the centre $C = (a, b)$ and the radius $r > 0$. The **equation of a circle** with this centre and radius is
$$ (x - a)^2 + (y - b)^2 = r^2 . $$ {#eq:cop-circle}
:::

A point $P = (x, y)$ is on the circle when $CP = r$. The numbers $CP$ and $r$ are not negative, so this holds exactly when $CP^2 = r^2$, and by @eq:cop-distance this is @eq:cop-circle. So the points of the circle are exactly the points whose coordinates satisfy the equation. When the centre is the origin, the equation is $x^2 + y^2 = r^2$.

## From the equation to the centre

If we multiply out @eq:cop-circle, we get an equation of the form
$$ x^2 + y^2 + dx + ey + f = 0 . $$
To go back, complete the square in $x$ and in $y$, as in S15.

::: example ex:cop-circle-square (Find the centre and the radius)
Take $x^2 + y^2 - 6x + 4y - 12 = 0$. Complete the squares:
$$ (x^2 - 6x + 9) + (y^2 + 4y + 4) = 12 + 9 + 4 , \qquad (x - 3)^2 + (y + 2)^2 = 25 . $$
So the points form the circle with the centre $(3, -2)$ and the radius 5.

Not every equation of this form gives a circle. The equation $x^2 + y^2 + 2x + 5 = 0$ becomes $(x + 1)^2 + y^2 = -4$. The left side is never negative, so no point satisfies it. In the same way, $(x + 1)^2 + y^2 = 0$ has only the point $(-1, 0)$.
:::

## A line and a circle

To find the common points of a line and a circle, put the equation of the line into the equation of the circle. This gives a quadratic equation in one unknown.

::: example ex:cop-line-circle (The common points of a line and a circle)
Find the common points of the circle $x^2 + y^2 = 25$ and the line $y = x + 1$.

Put $y = x + 1$ into the equation of the circle: $x^2 + (x + 1)^2 = 25$, so $2x^2 + 2x - 24 = 0$, or $x^2 + x - 12 = 0$. This is $(x - 3)(x + 4) = 0$, so $x = 3$ or $x = -4$. The common points are $(3, 4)$ and $(-4, -3)$, and the line is a secant.
:::

A quadratic equation has two, one or no real roots, as its discriminant is positive, zero or negative. Each root gives one common point. So a line meets a circle at two points, at one point or not at all. Chapter 8 found the same three cases from the distance $d$ of the centre to the line (@prop:cir-line-distance). In coordinates the case of a tangent is the case of a discriminant equal to 0. @exr:cop-line-circle uses this to find the tangents in a family of lines.

Two circles lead to the same work. Take the circles $x^2 + y^2 = 25$ and $(x - 6)^2 + y^2 = 25$. If we subtract the second equation from the first, the squares $x^2$ and $y^2$ cancel, and $12x - 36 = 0$ is left. So each common point is on the line $x = 3$, and then $y^2 = 16$: the circles meet at $(3, 4)$ and $(3, -4)$. In general, the difference of two equations of circles with different centres is the equation of a line, so the common points of two circles are the common points of a circle and a line. They come from one quadratic equation, and their coordinates need at most square roots. Chapter 11 uses this fact in its sketch of the lengths that a ruler and a compass can construct.

## The tangent at a point

::: proposition prop:cop-tangent (The tangent at a point of a circle)
Let $P = (p, q)$ be a point of the circle $x^2 + y^2 = r^2$. The tangent to the circle at $P$ is the line
$$ px + qy = r^2 . $$ {#eq:cop-tangent}
:::

::: proof
The numbers $p$ and $q$ are not both 0, because $p^2 + q^2 = r^2 > 0$. So @eq:cop-tangent is the equation of a line $\ell$ (@sec:cop-lines). The point $P$ is on $\ell$, since $p \cdot p + q \cdot q = r^2$.

Let $Q = (x, y)$ be any point of $\ell$, and let $O$ be the origin. By @eq:cop-distance,
$$ PQ^2 = (x - p)^2 + (y - q)^2 = (x^2 + y^2) - 2(px + qy) + (p^2 + q^2) = OQ^2 - 2r^2 + r^2 = OQ^2 - r^2 . $$
So $OQ^2 = r^2 + PQ^2$, as in @fig:cop-circle (a). If $Q \ne P$, then $OQ > r$, and $Q$ is not on the circle. So $\ell$ meets the circle only at $P$, and $\ell$ is a tangent at $P$ (@def:cir-tangent). By @thm:cir-tangent-radius (b), each tangent at $P$ is perpendicular to $OP$, and only one line through $P$ is perpendicular to $OP$ (@thm:prf-perpendicular-unique). So $\ell$ is the tangent at $P$.
:::

::: figure fig:cop-circle {fig=s16-cop-circle width=0.8}
(a) The circle $x^2 + y^2 = 4$ and the tangent at $P$. For each point $Q$ of the tangent, $OQ^2 = r^2 + PQ^2$, so $Q$ is outside the circle when $Q \ne P$. (b) A point $P$ of the circle with the diameter $AB$: the slopes of $PA$ and $PB$ have the product $-1$.
:::

The proof is the theorem of Pythagoras in the triangle $OPQ$, found by algebra. If $p \ne 0$ and $q \ne 0$, the line $OP$ has the slope $\frac{q}{p}$, and the tangent has the slope $-\frac{p}{q}$. The product is $-1$, as @thm:cop-perpendicular says it must be.

::: example ex:cop-tangent (A tangent with numbers)
The point $(3, 4)$ is on the circle $x^2 + y^2 = 25$. The tangent there is $3x + 4y = 25$. For a circle with a centre $(a, b)$ that is not the origin, move the origin to the centre: the tangent at the point $(p, q)$ of @eq:cop-circle is $(p - a)(x - a) + (q - b)(y - b) = r^2$.
:::

## The angle in a semicircle

::: example ex:cop-thales (The angle in a semicircle with slopes)
We prove @cor:cir-semicircle (a) again. Put the centre of the circle at the origin and the diameter $AB$ on the $x$-axis: $A = (-r, 0)$ and $B = (r, 0)$. Let $P = (x, y)$ be a point of the circle other than $A$ and $B$. Then $y \ne 0$, so $x^2 = r^2 - y^2 < r^2$, and $x \ne \pm r$. The lines $PA$ and $PB$ have the slopes $\frac{y}{x + r}$ and $\frac{y}{x - r}$, and
$$ \frac{y}{x + r} \cdot \frac{y}{x - r} = \frac{y^2}{x^2 - r^2} = \frac{y^2}{-y^2} = -1 . $$
By @thm:cop-perpendicular, $PA \perp PB$, so $\angle APB = 90^\circ$. The converse, part (b), is @exr:cop-thales-converse.
:::

## The power of a point

::: remark rem:cop-power (The power of a point as a product of roots)
Chapter 8 proved that $PA \cdot PB = |OP^2 - r^2|$ for each line through $P$ that meets the circle at $A$ and $B$ (@prop:cir-power). Coordinates give a second proof. Put the centre at the origin, let $P = (p, q)$, and write $f = p^2 + q^2 - r^2$ for the power of $P$. A line through $P$ is the set of the points
$$ X_t = (p + t u,\ q + t v) $$
for all numbers $t$, where $u^2 + v^2 = 1$, and $P X_t = |t|$ (@exr:cop-line-points). The point $X_t$ is on the circle when
$$ (p + tu)^2 + (q + tv)^2 = r^2 , \qquad \text{that is} \qquad t^2 + 2(pu + qv)\,t + f = 0 . $$
If the line meets the circle at $A = X_{t_1}$ and $B = X_{t_2}$, then $t_1$ and $t_2$ are the roots of this equation, and their product is $f$ (S15, Chapter 11). So $PA \cdot PB = |t_1| \cdot |t_2| = |f|$, and the product is the same for all lines through $P$. For a tangent from $P$ the two roots are one root $t_0$, and $PT^2 = t_0^2 = f$.
:::

::: check chk:cop-circles
1. Find the centre and the radius of the circle $x^2 + y^2 + 8x - 2y + 8 = 0$.
2. Find the tangent to the circle $x^2 + y^2 = 10$ at the point $(1, -3)$.
3. Does the line $x + y = 4$ meet the circle $x^2 + y^2 = 4$?
:::
