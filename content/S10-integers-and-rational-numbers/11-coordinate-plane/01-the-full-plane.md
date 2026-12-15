---
title: The full plane
---

A number line gives each number one point, and each point one number. That is enough for a thermometer or a road, where things move in one direction and back. A map, a screen or a chess board needs two directions. To find a place on a sheet of paper, we need two numbers: one for "across" and one for "up". So we take two number lines and cross them.

::: definition def:quad-plane (Coordinate plane) {lean="none: the school picture of the plane as two crossed number lines; Mathlib models the plane as the product type ℚ × ℚ or ℝ × ℝ of pairs"}
Draw a horizontal number line, with the positive numbers to the right of 0. Draw a vertical number line through its 0, with the positive numbers above 0, and use the same unit on both lines. The two lines together, with all the points of the flat sheet around them, make the **coordinate plane**. The horizontal line is the $x$-axis, the vertical line is the $y$-axis, and the point where they cross is the origin.
:::

The two axes are number lines in the sense of Chapter 1. Each has its positive half and its negative half. On the $x$-axis, the negative numbers are to the left of the origin. On the $y$-axis, the negative numbers are below the origin. The names $x$ and $y$ are only names of the two axes here. S11 uses letters for numbers.

## The coordinates of a point

Take a point $A$ of the plane. Draw a vertical line through $A$. It meets the $x$-axis at one number, say $a$. Draw a horizontal line through $A$. It meets the $y$-axis at one number, say $b$. We write $A(a, b)$, or $A = (a, b)$. The number $a$ is the first coordinate of $A$, and $b$ is the second coordinate. The origin is the point $(0, 0)$.

@fig:quad-plot shows the point $A(-2, 3)$. The vertical line through $A$ meets the $x$-axis at $-2$, and the horizontal line through $A$ meets the $y$-axis at 3. The first coordinate tells how far across the point is, to the right or to the left. The second coordinate tells how far up or down it is.

::: figure fig:quad-plot {fig=s10-quad-plot width=0.62}
The point $A(-2, 3)$: start at the origin, move 2 units to the left, then 3 units up. The point $B(3, -1)$: move 3 units to the right, then 1 unit down.
:::

::: proposition prop:quad-one-pair (One point, one pair)
Each point of the coordinate plane has exactly one pair of coordinates $(a, b)$. Each pair of rational numbers $(a, b)$ gives exactly one point.
:::

::: proof
Take a point $A$. There is exactly one vertical line through $A$, and it meets the $x$-axis at exactly one point. That point is the place of exactly one number $a$ on the $x$-axis, because a number line gives each point one number. In the same way, the one horizontal line through $A$ gives exactly one number $b$ on the $y$-axis. So $A$ has exactly one pair $(a, b)$. Now take a pair $(a, b)$. The number $a$ has one place on the $x$-axis, and there is one vertical line through it. The number $b$ has one place on the $y$-axis, and there is one horizontal line through it. A vertical line and a horizontal line cross at exactly one point. That point is the point with the coordinates $(a, b)$.
:::

The proposition says that the plane and the pairs match one to one. So we can talk about the point $(-2, 3)$ as if it were the pair, and we can do calculations with pairs to learn about points.

::: example ex:quad-plane (Points and their coordinates)
1. The origin is $O(0, 0)$.
2. The point $C(4, 0)$ is on the $x$-axis, 4 units to the right of the origin. Every point on the $x$-axis has the second coordinate 0.
3. The point $D(0, -2)$ is on the $y$-axis, 2 units below the origin. Every point on the $y$-axis has the first coordinate 0.
4. The point $E(-1.5, -2.5)$ is 1.5 units to the left and 2.5 units down. Coordinates can be decimals and fractions too.
5. The point $(\tfrac{1}{2}, -\tfrac{3}{4})$ is half a unit to the right and three quarters of a unit down.
:::

::: example ex:quad-plane-non (A non-example)
Mia says that $(2, 3)$ and $(3, 2)$ are the same point, because both use the numbers 2 and 3. They are not. The point $(2, 3)$ is 2 units across and 3 units up. The point $(3, 2)$ is 3 units across and 2 units up. The order of the two numbers is part of the pair. The pairs $(2, 3)$ and $(3, 2)$ are equal only if $2 = 3$ and $3 = 2$, which is false.
:::

Two pairs $(a, b)$ and $(c, d)$ name the same point only when $a = c$ and $b = d$. This follows from the proposition: one point has only one pair.

## A method for plotting a point

::: example ex:quad-method-plot (Plotting a point step by step)
Plot the point $A(-2, 3)$.

Step 1. Start at the origin.

Step 2. Read the first coordinate, $-2$. It is negative, so move 2 units to the left along the $x$-axis. You are now at the number $-2$ on the $x$-axis.

Step 3. Read the second coordinate, 3. It is positive, so move 3 units up, parallel to the $y$-axis.

Step 4. Mark the point and write its name: $A(-2, 3)$.

Step 5. Check: draw a vertical line from $A$ down to the $x$-axis. It meets the axis at $-2$. Draw a horizontal line from $A$ to the $y$-axis. It meets the axis at 3.
:::

To read the coordinates of a point that is already drawn, go the other way. Go straight down or up from the point to the $x$-axis and read the first coordinate. Then go straight across to the $y$-axis and read the second coordinate.

::: pitfall pit:quad-order (Across first, then up)
The first coordinate is always the move across, along the $x$-axis. The second is always the move up or down. A good way to remember it: you walk along the corridor before you go up the stairs. If you go up first, $(-2, 3)$ turns into $(3, -2)$, which is a different point.
:::

::: check chk:quad-the-full-plane
1. Give the coordinates of the origin, and of the point 5 units to the left of it on the $x$-axis.
2. Describe how to reach the point $(4, -3)$ from the origin.
3. Which of these points are on the $y$-axis: $(0, 7)$, $(7, 0)$, $(0, -1)$?
4. Are $(-1, 4)$ and $(4, -1)$ the same point? Say why.
:::
