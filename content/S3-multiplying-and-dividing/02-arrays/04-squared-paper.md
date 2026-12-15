---
title: Arrays on squared paper
---

On squared paper, you can draw an array of squares. Colour 2 rows of 5 squares, as in @fig:arr-grid (a). The squares touch, so the array is a rectangle. It has 2 rows of 5 squares, so it has $2 \times 5 = 10$ squares.

::: figure fig:arr-grid {fig=s3-arr-grid width=1}
Arrays of squares: (a) 2 rows of 5; (b) 4 rows of 3; (c) a bar of chocolate with 3 rows of 6 pieces.
:::

A bar of chocolate is an array of squares, too. The bar in @fig:arr-grid (c) has 3 rows of 6 pieces. Count in sixes: 6, 12, 18. There are 18 pieces.

::: proposition prop:arr-rectangle (A rectangle of squares)
A rectangle of squares with 4 rows of 3 squares has $4 \times 3$ squares. Count the squares along one side to find the number of rows, and along the top to find the number in each row.
:::

::: proof (Why it works)
In the rectangle, the squares are in rows of the same length, so it is an array. The squares down one side show one square from each row, so their count is the number of rows. The squares along the top are one full row.
:::

::: example ex:arr-tiles (Floor tiles)
A floor has square tiles in 5 rows of 4. Count in fours, 5 steps: 4, 8, 12, 16, 20. So there are $5 \times 4 = 20$ tiles. You do not need to count each tile.
:::

::: pitfall pit:arr-side-lines (Count squares, not lines)
To find the rows, Ben counts the lines on the side of the rectangle, and he finds 5 lines for 4 rows. There is always one more line than squares, because a line is on each side of every square. Count the squares.
:::

::: check chk:arr-grid
1. A rectangle of squares has 3 rows of 3. How many squares are there?
2. Draw an array of squares with 2 rows of 7. Write its multiplication.
3. A bar of chocolate has 4 rows of 5 pieces. Ben eats one row. How many pieces are left?
:::
