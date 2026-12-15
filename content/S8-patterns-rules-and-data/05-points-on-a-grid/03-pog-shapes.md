---
title: Shapes on the grid
---

Lan plots four points: $(1, 1)$, $(5, 1)$, $(5, 3)$ and $(1, 3)$. She joins them in this order, and then joins the last point to the first. She gets a rectangle, as @fig:pog-shapes (a) shows.

::: figure fig:pog-shapes {fig=s8-pog-shapes width=1}
(a) The rectangle with corners $(1, 1)$, $(5, 1)$, $(5, 3)$ and $(1, 3)$. Its bottom side is $5 - 1 = 4$ long, and its left side is $3 - 1 = 2$ long. (b) Three corners of a square. Where is the fourth corner?
:::

How long is the bottom side? Its ends $(1, 1)$ and $(5, 1)$ have the same second coordinate, so the side goes straight across. It starts at 1 across and ends at 5 across, so it is $5 - 1 = 4$ squares long. The left side goes from $(1, 1)$ up to $(1, 3)$, so it is $3 - 1 = 2$ squares long.

::: proposition prop:pog-length (Sides across and up)
Two points with the same second coordinate lie on one line going across. The distance between them is the larger first coordinate take away the smaller one. In the same way, two points with the same first coordinate lie on one line going up, and the distance between them is the difference of their second coordinates.
:::

::: proof (Why it works)
The two points are at the same height. So you can walk from one to the other along a line of the grid, one square at a time. The first coordinate goes up by 1 for each square. So the number of squares is the difference of the first coordinates.
:::

::: example ex:pog-area (The area of the rectangle)
Lan's rectangle is 4 squares long and 2 squares high. Its area is $4 \times 2 = 8$ squares, and its perimeter is $4 + 2 + 4 + 2 = 12$ units.
:::

::: example ex:pog-fourth (The fourth corner)
In @fig:pog-shapes (b), a square has the corners $(2, 1)$, $(4, 1)$ and $(4, 3)$. The bottom side is $4 - 2 = 2$ long. So the left side goes 2 up from $(2, 1)$, and the fourth corner is $(2, 3)$.
:::

::: pitfall pit:pog-count-points (Count the squares, not the points)
From $(1, 1)$ to $(5, 1)$, Ben counts the points 1, 2, 3, 4, 5 and says that the side is 5 long. There are 5 points but only 4 squares between them. Count the squares, or take away: $5 - 1 = 4$.
:::

::: check chk:pog-shapes
1. Plot $(2, 2)$, $(7, 2)$, $(7, 5)$ and $(2, 5)$, and join them in order. What shape do you get? Find its area.
2. How far apart are $(3, 6)$ and $(3, 1)$?
3. A rectangle has the corners $(0, 0)$, $(6, 0)$ and $(6, 4)$. Find its fourth corner.
:::
