---
title: Square numbers and triangle numbers
---

Kim puts dots in squares: 1 row of 1 dot, 2 rows of 2 dots, 3 rows of 3 dots, and so on. @fig:grw-squares shows the first four squares. When the dots make a square in this way, their count is a **square number**. The square numbers are $1 \times 1 = 1$, $2 \times 2 = 4$, $3 \times 3 = 9$, $4 \times 4 = 16$, and so on.

::: figure fig:grw-squares {fig=s8-grw-squares width=1}
The square numbers 1, 4, 9 and 16. The white dots are the dots that each step adds to the step before it.
:::

The gaps between square numbers are 3, 5, 7. They are not equal, so the square numbers do not follow a step rule. But the gaps have a pattern too: they are the odd numbers. The white dots in @fig:grw-squares show why.

::: proposition prop:grw-square-gaps (The gaps of the square numbers)
To go from the square of $n$ rows to the square of $n + 1$ rows, you add $n + n + 1$ dots. This is always an odd number: 3, 5, 7, 9 and so on.
:::

::: proof (Why it works)
Take the square of $n$ rows of $n$ dots. Put a new row of $n$ dots on top and a new column of $n$ dots on the right. One corner is still empty, so add 1 more dot. You added $n + n + 1$ dots. The part $n + n$ is an even number, so one more makes an odd number.
:::

::: example ex:grw-odd-sums (Adding odd numbers)
Start with 1 dot and add the gaps: $1 + 3 = 4$, $1 + 3 + 5 = 9$, $1 + 3 + 5 + 7 = 16$. The first 10 odd numbers add up to the 10th square number, $10 \times 10 = 100$.
:::

Ben puts dots in a staircase: a row of 1 dot, then 2 dots, then 3 dots, and so on. When the dots make a staircase in this way, their count is a **triangle number**. @fig:grw-triangles (a) shows 1, 3, 6 and 10. Each step adds a new row with one more dot than the row before it.

::: figure fig:grw-triangles {fig=s8-grw-triangles width=1}
(a) The triangle numbers 1, 3, 6 and 10; the white dots are the new row. (b) Two staircases of 4 rows fill a rectangle of 5 dots by 4 dots.
:::

To find the 10th triangle number, you can add $1 + 2 + 3 + \dots + 10$. There is a faster way. @fig:grw-triangles (b) puts two staircases of 4 rows together. They fill a rectangle of 4 rows of 5 dots: $4 \times 5 = 20$ dots. One staircase is half of it: $20 \div 2 = 10$.

::: proposition prop:grw-triangle (The triangle numbers)
The triangle number with $n$ rows is $n \times (n + 1) \div 2$.
:::

::: proof (Why it works)
Take two staircases of $n$ rows. Turn the second one round and put it beside the first. Each row now has $n + 1$ dots, and there are $n$ rows. So the two staircases have $n \times (n + 1)$ dots, and one staircase has half of them.
:::

::: example ex:grw-tenth-triangle (The 10th triangle number)
The triangle number with 10 rows is $10 \times 11 \div 2 = 110 \div 2 = 55$. So $1 + 2 + 3 + \dots + 10 = 55$.
:::

::: example ex:grw-cans (A stack of cans)
A shop stacks cans in a staircase, with 1 can on top and one more can in each row below it. A stack of 12 rows has $12 \times 13 \div 2 = 78$ cans.
:::

::: pitfall pit:grw-square-step (The squares go up by different gaps)
Ben says: "The square numbers start 1, 4, so they go up by 3. The next one is 7." The gaps of the square numbers grow: 3, then 5, then 7. Always check more than one gap before you use a step rule.
:::

::: check chk:grw-square-triangle
1. Write the square numbers from 1 to 100.
2. What is the 20th triangle number?
3. Is 50 a triangle number? Is 36 a triangle number? Is 36 a square number?
:::
