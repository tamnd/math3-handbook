---
title: Squares with equal sums
---

A square has 8 lines: 3 rows, 3 columns and 2 diagonals. Kim wants the same sum on all 8 lines. What must this sum be?

::: proposition prop:pzr-fifteen (The sum of each line)
When the numbers 1 to 9 fill the square and all its lines have the same sum, each line adds up to 15, and the middle number is 5.
:::

::: proof
The 3 rows hold all 9 numbers once. Their total is $1 + 2 + \dots + 9 = 45$. So the 3 rows share 45 equally, and each row adds up to $45 \div 3 = 15$.

Now take the 4 lines through the middle: the middle row, the middle column and the 2 diagonals. Together they add up to $4 \times 15 = 60$. They hold each number once, but the middle number $m$ four times, so 3 extra times. This gives $45 + 3 \times m = 60$. So $3 \times m = 15$, and $m = 5$.
:::

With 5 in the middle, the two ends of each line through the middle add up to $15 - 5 = 10$. So the pairs are 1 and 9, 2 and 8, 3 and 7, 4 and 6. @fig:pzr-square shows a solved square.

::: figure fig:pzr-square {fig=s8-pzr-square width=0.9}
(a) A solved square: each of the 8 lines adds up to 15. (b) The cells of the same colour are the two ends of a line through the middle. They add up to 10.
:::

::: example ex:pzr-complete (Complete the square)
A square has 2 at the top right and 4 at the top left, and 5 in the middle. Complete it.

The top row needs $15 - 4 - 2 = 9$ in the middle. Each number on the edge and the number opposite it, through the middle, make 10. So 6 goes at the bottom right, 8 at the bottom left, and 1 at the bottom middle. The middle row has 3 and 7: the left column $4 + 3 + 8$ makes 15, so 3 goes on the left. This gives the square of @fig:pzr-square.
:::

::: pitfall pit:pzr-diagonal (Forget the diagonals)
Lan's square has the sum 15 on each row and each column. But one diagonal adds up to 12. Check all 8 lines, and do not forget the 2 diagonals.
:::

::: check chk:pzr-squares
1. In the square of @fig:pzr-square, add 10 to each number. What is the sum of each line now?
2. The numbers 2 to 10 fill a square, and all the lines have the same sum. What is this sum? What is the middle number?
3. Can the number 1 go in the middle of a square of 1 to 9? Say why.
:::
