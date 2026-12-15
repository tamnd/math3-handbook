---
title: Distances and shapes
---

On the town map, the park is at $(-3, 2)$ and the school is at $(3, 2)$. Both are 2 signs north of the town hall, on the same east to west street. How far is the walk from the park to the school along that street? The park is 3 signs west of the north to south road, and the school is 3 signs east of it. So the walk is $3 + 3 = 6$ signs, or 600 metres. Chapter 4 gave a rule for such a distance on a number line: the [[distance-between-numbers|distance between two numbers]] $a$ and $c$ is $|a - c|$. The same rule works in the plane, along a horizontal or a vertical line.

::: proposition prop:quad-distance (Distance along a grid line)
1. Two points $(a, b)$ and $(c, b)$ with the same second coordinate are on one horizontal line. The distance between them is $|a - c|$.
2. Two points $(a, b)$ and $(a, d)$ with the same first coordinate are on one vertical line. The distance between them is $|b - d|$.
:::

::: proof
The horizontal line through the two points is at the height $b$. Move this line down by $b$ units, or up if $b$ is negative, so that it lies on the $x$-axis. The two points move to the numbers $a$ and $c$ on the $x$-axis, and the distance between them does not change. On the $x$-axis, which is a number line, the distance between $a$ and $c$ is $|a - c|$ by Chapter 4. For the vertical line, move it across to the $y$-axis in the same way. The points go to $b$ and $d$, so the distance is $|b - d|$.
:::

The order of the two points does not matter, because $|a - c| = |c - a|$. The absolute value makes the distance positive, also when the first point is to the right of the second.

::: example ex:quad-distance (Distances along grid lines)
1. From $(-3, 2)$ to $(3, 2)$: the second coordinates are equal, so the distance is $|-3 - 3| = |-6| = 6$.
2. From $(4, -5)$ to $(4, 1)$: the first coordinates are equal, so the distance is $|-5 - 1| = |-6| = 6$.
3. From $(-7, 0)$ to $(-2, 0)$: the distance is $|-7 - (-2)| = |-5| = 5$.
4. From $(1.5, -2)$ to $(1.5, -4.5)$: the distance is $|-2 - (-4.5)| = |2.5| = 2.5$.
:::

::: example ex:quad-distance-non (A non-example)
Ben finds the distance from $(-3, 2)$ to $(3, 2)$ as $3 - 3 = 0$. He drops the minus sign of $-3$. A distance of 0 would mean that the two points are the same point, but they are on opposite sides of the $y$-axis. The difference of the first coordinates is $-3 - 3 = -6$, and the distance is its absolute value, 6.
:::

The rule is only for two points on one horizontal line or on one vertical line. The points $(0, 0)$ and $(3, 4)$ are on neither, and their distance is not $|0 - 3|$ or $|0 - 4|$. Their distance is 5, but the rule for it comes with the theorem of Pythagoras in S12.

## Rectangles on the plane

A rectangle with its sides along the grid lines has its corners at four points such as $(-3, -2)$, $(4, -2)$, $(4, 1)$ and $(-3, 1)$. @fig:quad-rectangle shows it. Its sides cross from one quadrant to another, but the distance rule gives their lengths all the same.

::: figure fig:quad-rectangle {fig=s10-quad-rectangle width=0.7}
The rectangle with the corners $(-3, -2)$, $(4, -2)$, $(4, 1)$ and $(-3, 1)$. The bottom side has the length $|-3 - 4| = 7$ and the right side has the length $|-2 - 1| = 3$.
:::

::: example ex:quad-method-rectangle (Area and perimeter step by step)
Find the area and the perimeter of the rectangle with the corners $(-3, -2)$, $(4, -2)$, $(4, 1)$ and $(-3, 1)$.

Step 1. Take the bottom side, from $(-3, -2)$ to $(4, -2)$. The second coordinates are equal, so the side is horizontal. Its length is $|-3 - 4| = 7$ units.

Step 2. Take the right side, from $(4, -2)$ to $(4, 1)$. The first coordinates are equal, so the side is vertical. Its length is $|-2 - 1| = 3$ units.

Step 3. The area is $7 \times 3 = 21$ square units. Check by counting: the rectangle covers 7 columns and 3 rows of unit squares.

Step 4. The perimeter is $2 \times (7 + 3) = 20$ units.
:::

## Graphs below zero

The plane also shows how a measure changes. A weather station measures the temperature every 3 hours on a winter day. At 0 hours, which is midnight, it is $-4$ °C. At 3 hours it is $-6$ °C, at 6 hours $-5$ °C and at 9 hours $-1$ °C. At 12 hours it is 3 °C, at 15 hours 4 °C, at 18 hours 1 °C and at 21 hours $-2$ °C. Each measure gives a point: the time across, the temperature up. So the first point is $(0, -4)$ and the second is $(3, -6)$. @fig:quad-temperature shows the eight points, joined by straight lines.

::: figure fig:quad-temperature {fig=s10-quad-temperature width=0.85}
The temperature on a winter day, measured every 3 hours. The time in hours is across and the temperature in °C is up. The points below the time axis are the times when the temperature was below 0.
:::

The graph uses only quadrant I, quadrant IV and the axes, because the time is never negative. The lowest point, $(3, -6)$, shows the coldest measure. Between 9 hours and 12 hours the line crosses the time axis: the temperature rises through 0. The rise from 3 hours to 15 hours is $4 - (-6) = 10$ degrees.

::: pitfall pit:quad-scale (Read the scale of each axis)
On the temperature graph, one unit across is 3 hours, but one unit up is 1 degree. The two axes of a graph can have different scales. Always read the numbers on the axes before you read a point. On the plane of the first three sections both axes have the same unit, so that distances across and up compare.
:::

::: check chk:quad-distances-and-shapes
1. Find the distance from $(-6, 3)$ to $(2, 3)$, and from $(-1, -8)$ to $(-1, -2)$.
2. A rectangle has the corners $(-2, -1)$, $(3, -1)$, $(3, 4)$ and $(-2, 4)$. Find its area and its perimeter.
3. On the temperature graph, at which measured times was it below 0?
4. Can the rule of this section give the distance from $(1, 1)$ to $(2, 3)$? Say why.
:::
