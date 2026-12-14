---
title: Circles and regions
---

An equation or an inequality in $z$ describes a set of points of the complex plane. Since $|z - c|$ is the distance from $z$ to $c$, many of these sets are easy to see.

## Circles

::: proposition prop:plane-circle (Circle)
Let $c = p + qi$ be a complex number and $r > 0$ a real number. The points $z$ with
$$ |z - c| = r $$ {#eq:plane-circle}
form the circle with centre $c$ and radius $r$. For $z = x + yi$ the equation is $(x - p)^2 + (y - q)^2 = r^2$.
:::

::: proof
By @eq:plane-distance, $|z - c|$ is the distance between $z$ and $c$. So @eq:plane-circle holds exactly for the points at the distance $r$ from $c$, which are the points of the circle. Both $|z - c|$ and $r$ are not negative, so @eq:plane-circle holds exactly when $|z - c|^2 = r^2$, that is $(x - p)^2 + (y - q)^2 = r^2$.
:::

::: lean prop:plane-circle
:::

So the equation $|z - (2 + i)| = 2$ gives the circle with centre $2 + i$ and radius 2 (@fig:plane-circle (a)). In coordinates it is $(x - 2)^2 + (y - 1)^2 = 4$. The complex form is shorter, and it shows the centre and the radius at once.

::: pitfall pit:plane-centre-sign (The sign of the centre)
The circle $|z + 1 - 2i| = 1$ does not have the centre $1 - 2i$. First write the equation in the form @eq:plane-circle: $z + 1 - 2i = z - (-1 + 2i)$. So the centre is $-1 + 2i$ (@fig:plane-circle (b)). In the same way, $|z + 3| = 2$ is the circle with centre $-3$.
:::

::: figure fig:plane-circle {fig=s23-plane-circle width=0.8}
(a) The circle $|z - (2 + i)| = 2$: each point $z$ on it has the distance 2 from the centre $2 + i$. (b) The circle $|z + 1 - 2i| = 1$ has the centre $-1 + 2i$. The point $1 - 2i$ is the opposite point, a frequent wrong answer.
:::

Some equations need a step first. The equation $|2z - 6i| = 4$ is $2|z - 3i| = 4$ by @prop:plane-modulus-rules (c), so it is the circle $|z - 3i| = 2$.

## Regions

If the equal sign becomes an inequality, we get a region:

- $|z - c| < r$ is the inside of the circle, a [disc]{.idx};
- $|z - c| \le r$ is the disc together with its edge circle;
- $|z - c| > r$ is the outside of the circle.

Conditions on the parts give half-planes and strips. For example $\operatorname{Re} z > 1$ is the half-plane to the right of the vertical line $x = 1$, and $-1 \le \operatorname{Im} z \le 1$ is a horizontal strip. In a figure we draw an edge as a solid line when it belongs to the region and as a dashed line when it does not (@fig:plane-regions).

::: figure fig:plane-regions {fig=s23-plane-regions width=0.9}
Three regions. (a) The disc $|z - 1 - i| \le 1$, with its edge. (b) The ring $1 \le |z| \le 2$ between two circles with centre 0. (c) The half-plane $\operatorname{Re} z > 1$; its edge is dashed because the points with $\operatorname{Re} z = 1$ do not belong to it.
:::

## Equal distances

::: example ex:plane-bisector
Find the points $z$ with $|z - 2| = |z - 2i|$.

These are the points at the same distance from $2$ and from $2i$. In geometry they form the [perpendicular bisector]{.idx} of the segment from $2$ to $2i$. We check this with coordinates. For $z = x + yi$, square both sides:
$$ (x - 2)^2 + y^2 = x^2 + (y - 2)^2. $$
Expand and cancel $x^2$ and $y^2$: $-4x + 4 = -4y + 4$, so $y = x$. The set is the line $y = x$ (@fig:plane-loci (a)). It passes through the midpoint $1 + i$ of the segment, at a right angle to it.
:::

If the two distances have a ratio other than 1, the set is a circle.

::: example ex:plane-apollonius
Find the points $z$ with $|z - 3| = 2|z|$.

For $z = x + yi$, square both sides: $(x - 3)^2 + y^2 = 4(x^2 + y^2)$. Expand: $x^2 - 6x + 9 + y^2 = 4x^2 + 4y^2$, so $3x^2 + 6x + 3y^2 = 9$ and $x^2 + 2x + y^2 = 3$. Complete the square:
$$ (x + 1)^2 + y^2 = 4. $$
So the set is the circle $|z + 1| = 2$, with centre $-1$ and radius 2 (@fig:plane-loci (b)). Check two points: for $z = 1$ we get $|1 - 3| = 2 = 2|1|$, and for $z = -3$ we get $|-6| = 6 = 2|-3|$.
:::

A circle of this kind is a [circle of Apollonius]{.idx}. For the points 0 and 1, @exr:plane-apollonius-general shows that each ratio other than 1 gives a circle.

::: figure fig:plane-loci {fig=s23-plane-loci width=0.9}
(a) The points with $|z - 2| = |z - 2i|$ form the line $y = x$, the perpendicular bisector of the segment from 2 to $2i$. (b) The points with $|z - 3| = 2|z|$ form the circle with centre $-1$ and radius 2. For the marked point $z = -1 + 2i$ the distances are $\sqrt{20}$ and $\sqrt{5}$.
:::

::: check chk:plane-circles
1. Give the centre and the radius of $|z - 3 + i| = 4$ and of $|2z - 4| = 6$.
2. Is the point $1 + 2i$ inside, on, or outside the circle $|z - 4 - 6i| = 5$?
3. Which points $z$ have $|z + i| = |z - i|$?
:::
