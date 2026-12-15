---
title: Rows times squares in a row
---

To find the area of a big rectangle, you do not need to count each square. The squares in a rectangle are in rows, and the rows have the same length. So the rectangle is an array, as you saw in @sec:squared-paper. The rectangle in @fig:csq-rows has 3 rows of 5 squares, so its area is $3 \times 5 = 15$ squares.

::: figure fig:csq-rows {fig=s3-csq-rows width=0.7}
A rectangle with 3 rows of 5 squares: its area is 15 squares.
:::

::: proposition prop:csq-rows (The area of a rectangle)
The area of a rectangle of squares is the number of rows times the number of squares in each row.
:::

::: proof (Why it works)
The rectangle is an array of squares, so it is equal groups: one group for each row. The number of squares is the number of rows times the number in each row (@prop:arr-rectangle). The area is that number of squares.
:::

::: example ex:csq-turn (Turn the rectangle)
Turn the rectangle of @fig:csq-rows on its side. Now it has 5 rows of 3 squares. The area is $5 \times 3 = 15$ squares, the same as before. The turn-around rule tells you that $3 \times 5 = 5 \times 3$.
:::

::: pitfall pit:csq-edge (Count all the squares, not the edge)
Ben counts the squares along the edge of the rectangle: 5 at the top, 5 at the bottom and 1 at each end of the middle row. He gets 12. But the area counts every square, also the squares in the middle. The rectangle has 3 rows of 5, so 15 squares.
:::

::: check chk:csq-rows
1. Find the area of a rectangle with 4 rows of 6 squares.
2. A rectangle has 7 rows of 3 squares. Find its area in two ways.
3. A rectangle has an area of 20 squares and 4 rows. How many squares are in each row?
:::
