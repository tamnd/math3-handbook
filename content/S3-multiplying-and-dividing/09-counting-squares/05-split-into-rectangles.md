---
title: Split into rectangles
---

The shape in @fig:csq-split is not a rectangle. It is an L. But you can cut it into two rectangles with one line. The top part has 2 rows of 3 squares, so 6 squares. The bottom part has 2 rows of 6 squares, so 12 squares. The area of the L is $6 + 12 = 18$ squares.

::: figure fig:csq-split {fig=s3-csq-split width=0.8}
An L shape split into two rectangles: (a) the L; (b) a part of 6 squares and a part of 12 squares.
:::

::: proposition prop:csq-split (Add the parts)
If you cut a shape into parts with no overlap, the area of the shape is the sum of the areas of the parts.
:::

::: proof (Why it works)
Each square of the shape is in one part, and only in one part. So when you add the counts of the parts, you count each square of the shape one time.
:::

::: example ex:csq-big (A big rectangle)
A rectangle has 4 rows of 13 squares. Split each row into 10 squares and 3 squares, as in @sec:split-tens-and-ones. The two parts have $4 \times 10 = 40$ and $4 \times 3 = 12$ squares. The area is $40 + 12 = 52$ squares.
:::

::: pitfall pit:csq-overlap (Do not count a part two times)
Ben splits the L of @fig:csq-split into a tall part of 4 rows of 3 and a wide part of 2 rows of 6. He gets $12 + 12 = 24$. But the two parts overlap: the 2 rows of 3 at the bottom left are in both of them. Cut the shape so that each square is in one part only.
:::

## Game: Fill the grid

A game for two players, with two dice, a grid of 10 rows of 10 squares, and a pencil for each player. Roll the two dice. One die gives the rows and the other gives the squares in each row. Draw that rectangle on the grid, where there are no squares in use, and write its area in it. If no rectangle of that size fits, you miss the turn. When no player can draw, each player adds the areas of their rectangles. The bigger total wins. @fig:csq-game shows a game after four turns.

::: figure fig:csq-game {fig=s3-csq-game width=0.6}
Fill the grid after four turns: Lan has drawn 3 by 4 and 2 by 5, and Ben has drawn 6 by 1 and 4 by 4.
:::

::: check chk:csq-split
1. A shape is made of a rectangle of 3 rows of 4 squares and a rectangle of 2 rows of 2 squares. Find its area.
2. Find the area of a rectangle with 3 rows of 12 squares. Split it into tens and ones.
3. In the game, Ben rolls 5 and 6. What area does he write in the rectangle?
:::
