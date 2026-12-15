---
title: Walking round a polygon
---

Mai walks once round a park in the shape of a convex pentagon. At each corner she turns left and walks along the next side. When she is back at the start, she faces the same way as at the start. How far has she turned in all?

## The exterior angles of a polygon

At each vertex of a convex polygon, extend one side beyond the vertex. The angle between the extension and the next side is an exterior angle of the polygon at that vertex, as for a triangle in @def:asum-exterior. When you walk round the polygon, the exterior angle at a vertex is the angle through which you turn there.

At each vertex, the interior angle and the exterior angle lie side by side on a line, so they are supplementary.

::: theorem thm:asum-exterior-sum (The exterior angles of a polygon)
Take one exterior angle at each vertex of a convex polygon. These exterior angles add up to $360^\circ$.
:::

::: proof
Let the polygon have $n$ sides. At each of the $n$ vertices, the interior angle and the exterior angle add up to $180^\circ$. So all the interior and exterior angles together add up to $n \times 180^\circ$. The interior angles add up to $(n - 2) \times 180^\circ$ by @thm:asum-polygon-sum. So the exterior angles add up to
$$n \times 180^\circ - (n - 2) \times 180^\circ = 2 \times 180^\circ = 360^\circ.$$
:::

The answer does not depend on $n$. This is the turn of Mai's walk, as in @fig:asum-walk. At each corner she turns through the exterior angle. At the end she faces the first direction again, after one full turn. In (b) the five exterior angles are moved to one point, and they fill the full turn.

::: figure fig:asum-walk {fig=s12-asum-walk width=0.9}
(a) A walk round a pentagon, with a left turn through the exterior angle at each corner. (b) The five turns, moved to one point, make one full turn of $360^\circ$.
:::

## Regular polygons again

The $n$ exterior angles of a regular polygon are equal, because the interior angles are equal. So each exterior angle is $360^\circ \div n$, and each interior angle is $180^\circ - 360^\circ \div n$. This is often the fastest way to the interior angle.

::: example ex:asum-twenty (A regular polygon with 20 sides)
Each exterior angle is $360^\circ \div 20 = 18^\circ$. So each interior angle is $180^\circ - 18^\circ = 162^\circ$. With @cor:asum-regular-angle, the same angle is $18 \times 180^\circ \div 20 = 162^\circ$.
:::

::: example ex:asum-robot (A robot draws a hexagon)
A small robot with a pen moves forward and turns left. To draw a regular hexagon with sides of $10$ cm, it repeats six times: "go forward $10$ cm, turn left $60^\circ$". The turn is the exterior angle, $360^\circ \div 6 = 60^\circ$, not the interior angle $120^\circ$. With turns of $120^\circ$ the robot draws an equilateral triangle, and it goes round the triangle twice.
:::

## Tiles on a floor

A floor is covered with tiles of one regular polygon, with no gaps and no overlaps. Where corners of tiles meet at a point, their angles fill the full turn. So $k$ equal angles $\alpha$ make $k\alpha = 360^\circ$.

::: proposition prop:asum-three-tilings (Three regular tiles)
Copies of one regular polygon can fill the space round a point, with no gap and no overlap, only for the equilateral triangle, the square and the regular hexagon.
:::

::: proof
Let $k$ copies of a regular polygon with $n$ sides meet at a point, each with the interior angle $\alpha$. Then $k\alpha = 360^\circ$. Each interior angle of a regular polygon is at least $60^\circ$ and less than $180^\circ$. So $k$ is at most 6 and at least 3. We try the four numbers.

- $k = 3$: $\alpha = 120^\circ$. The exterior angle is $60^\circ = 360^\circ \div 6$, so $n = 6$, the hexagon.
- $k = 4$: $\alpha = 90^\circ$, the exterior angle is $90^\circ$, and $n = 4$, the square.
- $k = 5$: $\alpha = 72^\circ$. The exterior angle is $108^\circ$, and $360 \div 108$ is not a whole number. No regular polygon has this angle.
- $k = 6$: $\alpha = 60^\circ$, the exterior angle is $120^\circ$, and $n = 3$, the triangle.
:::

@fig:asum-tiles shows the three floors. Bees build their combs from cells with the shape of a hexagon.

::: figure fig:asum-tiles {fig=s12-asum-tiles width=0.95}
The three floors with one regular tile: 6 triangles, 4 squares or 3 hexagons at each point.
:::

Three regular pentagons at a point give $3 \times 108^\circ = 324^\circ$, and they leave a gap of $36^\circ$. A fourth pentagon does not fit in the gap, because $4 \times 108^\circ = 432^\circ$ is more than a full turn. @fig:asum-pentagons shows the gap.

::: figure fig:asum-pentagons {fig=s12-asum-pentagons width=0.85}
(a) Three regular pentagons at a point leave a gap of $36^\circ$. (b) Two regular octagons and a square fill the space round a point: $135^\circ + 135^\circ + 90^\circ = 360^\circ$.
:::

With two kinds of tiles, more floors are possible. Two regular octagons and a square fill a point, as in @fig:asum-pentagons (b). Many old floors in kitchens and halls have this pattern.

::: check chk:asum-walk
1. Find each exterior angle and each interior angle of a regular polygon with 12 sides.
2. Each exterior angle of a regular polygon is $24^\circ$. How many sides has it?
3. A robot repeats "go forward $5$ cm, turn left $45^\circ$". Which shape does it draw?
4. Do a regular hexagon, two squares and an equilateral triangle fill the space round a point?
:::
