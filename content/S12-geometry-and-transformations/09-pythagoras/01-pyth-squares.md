---
title: Squares on the sides
---

The sides of a right triangle have names. @fig:pyth-names shows two right triangles, the second one in a turned position.

::: figure fig:pyth-names {fig=s12-pyth-names width=0.85}
Two right triangles $ABC$ with the right angle at $C$. (a) The legs are at the bottom and on the left. (b) The triangle is turned, and the hypotenuse is at the bottom. In both, the hypotenuse is opposite the right angle.
:::

::: definition def:pyth-names (Legs and hypotenuse)
In a right triangle, the two sides that make the right angle are the **legs**. The side opposite the right angle is the **hypotenuse**.
:::

The hypotenuse is not always the side at the top or the side that slopes. It is the side that does not touch the right angle. In @fig:pyth-names (b), the hypotenuse is the bottom side $AB$. We use the letters of the figure from now on: the right angle is at $C$, the legs are $a = BC$ and $b = AC$, and the hypotenuse is $c = AB$. Each side has the small letter of the corner opposite it.

## Squares on squared paper

Draw a right triangle with the legs 4 and 3 on squared paper, with its corners on the corners of the cells. Then draw a square on each side, outside the triangle, as in @fig:pyth-grid.

::: figure fig:pyth-grid {fig=s12-pyth-grid width=0.6}
A right triangle with the legs 4 and 3, and a square on each side. The squares on the legs have 16 and 9 cells. The square on the hypotenuse is tilted, and the dashed square of side 7 around it gives its area, 25.
:::

The squares on the legs are easy to count: they have $4^2 = 16$ and $3^2 = 9$ cells. The square on the hypotenuse is tilted, and many of its cells are cut. To find its area, put the dashed square of side 7 around it. The dashed square has the area $7^2 = 49$. Outside the tilted square, it holds four right triangles with the legs 3 and 4, and each of them has the area $\frac{1}{2} \cdot 3 \cdot 4 = 6$. So the tilted square has the area
$$
49 - 4 \cdot 6 = 25 .
$$
Now compare the three areas: $16 + 9 = 25$. The two squares on the legs together have the same area as the square on the hypotenuse.

::: example ex:pyth-tilted (Two more tilted squares)
Find the area of the square on the hypotenuse of a right triangle with the legs 1 and 2, and with the legs 2 and 3.

Solution. @fig:pyth-tilted shows the two tilted squares. For the legs 1 and 2, the square around has the side $1 + 2 = 3$, and the four triangles have the area $\frac{1}{2} \cdot 1 \cdot 2 = 1$ each. So the tilted square has the area $9 - 4 = 5$. For the legs 2 and 3, the square around has the side 5, and the four triangles have the area 3 each. So the tilted square has the area $25 - 12 = 13$.
:::

::: figure fig:pyth-tilted {fig=s12-pyth-tilted width=0.75}
(a) The tilted square in a square of side 3 has the area $9 - 4 = 5$. (b) The tilted square in a square of side 5 has the area $25 - 12 = 13$.
:::

Put the results in a table.

| Legs | Squares on the legs | Square on the hypotenuse |
| --- | --- | --- |
| 1 and 2 | $1 + 4 = 5$ | 5 |
| 2 and 3 | $4 + 9 = 13$ | 13 |
| 3 and 4 | $9 + 16 = 25$ | 25 |

Each row gives the same pattern. But three rows are not a proof. Chapter 8 showed that a search can find many cases and still miss the truth. We need a reason that works for every right triangle, with legs of any length, also lengths that are not whole numbers.

## A triangle with no right angle

Is the pattern true for every triangle? @fig:pyth-not-right shows two triangles with no right angle, and the squares on their sides. The squares are on whole points of the grid, so their areas can be found as in @fig:pyth-grid.

::: figure fig:pyth-not-right {fig=s12-pyth-not-right width=0.95}
(a) The angle at $C$ is acute. The squares on the sides at $C$ have the areas 10 and 16, and the square on the third side has the area 18. (b) The angle at $C$ is obtuse. The areas are 5, 16 and 29.
:::

In (a), $10 + 16 = 26$, and this is more than 18. In (b), $5 + 16 = 21$, and this is less than 29. So the pattern is not true for every triangle. It needs the right angle. @sec:pyth-converse comes back to these two triangles.

::: check chk:pyth-squares
1. A right triangle $PQR$ has its right angle at $Q$. Which side is the hypotenuse? Which sides are the legs?
2. Find the area of the square on the hypotenuse of a right triangle with the legs 1 and 3, with a square around it as in @fig:pyth-tilted.
3. A right triangle has the legs 1 and 1. What is the area of the square on its hypotenuse? Compare with @prop:irr-diagonal.
:::
