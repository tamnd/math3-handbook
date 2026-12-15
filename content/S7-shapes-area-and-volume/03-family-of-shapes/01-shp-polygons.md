---
title: Polygons
---

A triangle, a square and the kite of Lan all have straight sides. In this section you find what these shapes have in common, and you give a name to each of them by the number of its sides.

## What is a polygon?

A **polygon** is a flat, closed shape made of straight [[line-segment|line segments]], its sides. The point where two sides meet is a corner of the polygon, also called a [[vertex-of-angle|vertex]]. A shape is a polygon when all four of these things are true:

1. it is flat, as a drawing on a page;
2. all its sides are straight;
3. it is closed: you can go round it and come back to the start;
4. its sides meet only at their ends, two at each corner.

Test the six shapes of @fig:shp-polygon-or-not with these four things.

::: figure fig:shp-polygon-or-not {fig=s7-shp-polygon-or-not width=0.8}
Six shapes. Which of them are polygons?
:::

::: example ex:shp-which-polygons (Polygon or not?)
Look at @fig:shp-polygon-or-not. Shape A has five straight sides, and it is closed, so it is a polygon. Shape B is not closed: its two ends do not meet. Shape C looks like an arrow. It has a dent, but its seven sides are straight, they meet only at their ends and the shape is closed. So C is a polygon. Shape D has a curved side, so it is not a polygon. Shape E is a triangle, so it is a polygon. In shape F, two sides cross each other in the middle, so F is not a polygon.
:::

## Names by the number of sides

We give a polygon a name by the number of its sides. A polygon with three sides is a triangle. A polygon with four sides is a quadrilateral. Section 4 is about quadrilaterals. A polygon with five sides is a **pentagon**. A polygon with six sides is a **hexagon**. A polygon with eight sides is an **octagon**. @fig:shp-polygon-names shows one polygon of each kind.

::: figure fig:shp-polygon-names {fig=s7-shp-polygon-names width=0.85}
Polygons with 3, 4, 5, 6 and 8 sides. A dot marks each corner.
:::

The names come from old words for numbers. "Tri" means three, "penta" means five, "hexa" means six and "octa" means eight.

::: proposition prop:shp-sides-corners (Sides and corners)
A polygon has the same number of corners as sides.
:::

::: proof (Why it works)
Walk round the polygon and stop at each corner. Between two corners that come one after the other, you walk along one side. When you come back to the start, you have walked along each side one time and stopped at each corner one time. So for each side there is one corner, the corner at its end. The two numbers are equal.
:::

The name tells you only the number of sides. A hexagon can be long or short, and it can even have a dent.

## Regular polygons

Some polygons are special, because all their parts are the same. A **regular polygon** is a polygon with all its sides equal and all its angles equal. A square is a regular polygon with four sides. A triangle with three equal sides is a regular polygon with three sides.

To show that two sides are equal, we draw the same number of short strokes across them. These strokes are equal marks. To show that two angles are equal, we draw the same number of arcs in them. @fig:shp-regular uses these marks.

::: figure fig:shp-regular {fig=s7-shp-regular width=0.75}
(a) A regular hexagon. (b) A hexagon with equal sides, but its angles are not all equal. (c) A rectangle with equal angles, but its sides are not all equal.
:::

::: pitfall pit:shp-two-things (A regular polygon needs two things)
Ben looks at the hexagon in @fig:shp-regular (b) and says: "All its sides are equal, so it is regular." But two of its angles are smaller than the other four. A regular polygon needs equal sides and also equal angles. The rectangle in (c) has the other fault: its four angles are equal, but its sides are not. Neither shape is a regular polygon.
:::

## The angles of a regular polygon

In Chapter 2 you found that the angles of a triangle add up to $180^\circ$ (@prop:prot-triangle-sum) and the angles of a four sided shape add up to $360^\circ$ (@prop:prot-four-sides). The same idea works for any polygon without a dent. From one corner, draw lines to all the corners that are not next to it. They cut the polygon into triangles. A polygon with 5 sides gives 3 triangles, and a polygon with 6 sides gives 4 triangles. Each time there are two triangles fewer than sides. In a regular polygon all the angles are equal, so we divide the sum by the number of angles.

::: example ex:shp-regular-angles (The angle of a regular pentagon)
A regular pentagon gives 3 triangles, so its angles add up to $3 \times 180 = 540$ degrees. Each of its five angles is $540 \div 5 = 108$ degrees. The table shows the other regular polygons.
:::

| Regular polygon | Sides | Triangles | Sum of the angles | Each angle |
|:--|--:|--:|--:|--:|
| triangle | 3 | 1 | $180^\circ$ | $60^\circ$ |
| square | 4 | 2 | $360^\circ$ | $90^\circ$ |
| pentagon | 5 | 3 | $540^\circ$ | $108^\circ$ |
| hexagon | 6 | 4 | $720^\circ$ | $120^\circ$ |
| octagon | 8 | 6 | $1080^\circ$ | $135^\circ$ |

The more sides a regular polygon has, the larger each angle is. But each angle stays smaller than a straight angle of $180^\circ$.

::: check chk:shp-polygons
1. Is a circle a polygon? Say why.
2. A polygon has 8 corners. How many sides does it have, and what is its name?
3. A shape has four equal sides and four right angles. Is it a regular polygon? What is its usual name?
:::
