---
title: The 10th step without drawing
---

You do not need to draw step 10 to know it. A table helps. @fig:grw-table shows the table of Ben's matchstick squares.

::: figure fig:grw-table {fig=s8-grw-table width=1}
The table of the matchstick squares. Each step has 3 more sticks than the step before it. Step 10 has $1 + 3 \times 10 = 31$ sticks.
:::

There are two ways to fill the column for step 10. You can go on adding 3: 16, 19, 22, 25, 28, 31. Or you can use the way you see the pattern: one stick, and 3 sticks for each of the 10 squares. The second way is faster when the step is far, such as step 50: $1 + 3 \times 50 = 151$.

::: example ex:grw-table-cross (A table for the crosses)
Lan makes a table for her crosses. Step 1, 2, 3, 4, 5 have 5, 9, 13, 17, 21 tiles. For step 10 she uses the middle tile and 4 arms: $1 + 4 \times 10 = 41$. For step 50: $1 + 4 \times 50 = 201$.
:::

Ben has a different idea for step 10. "Step 5 has 16 sticks. Step 10 is two times step 5, so it has $2 \times 16 = 32$ sticks." The table says 31. @fig:grw-double shows where the extra stick comes from.

::: figure fig:grw-double {fig=s8-grw-double width=1}
Two rows of 5 squares have $16 + 16 = 32$ sticks. Put them end to end, and the right stick of the first row is also the left stick of the second row. So a row of 10 squares has 31 sticks.
:::

::: pitfall pit:grw-double (Step 10 is not two times step 5)
In most growing patterns, step 10 is not twice step 5. When you double the 5 squares, you double the stick on the left too. But a row of 10 squares has only one stick on the left. Use the way you see the pattern, not doubling.
:::

::: example ex:grw-double-squares (Doubling the squares)
The 5th square number is 25. The 10th square number is $10 \times 10 = 100$, not $2 \times 25 = 50$. A square of 10 rows has twice as many rows as a square of 5 rows, and each row is twice as long too.
:::

## Game: Build and guess

You need square tiles, or counters, and two players. One player is the builder, and the other is the guesser.

1. The builder thinks of a growing pattern, and builds steps 1, 2 and 3 of it in secret.
2. The builder shows the three steps. In @fig:grw-game Kim builds an L of tiles.
3. The guesser says how she sees the pattern, and how many tiles step 10 has.
4. The builder builds step 10, and both players count the tiles. A right guess scores 1 point. If the guesser says how she sees the pattern, she scores 1 more point.
5. Change places, and play again.

::: figure fig:grw-game {fig=s8-grw-game width=1}
A round of "Build and guess". Kim builds steps 1, 2 and 3 of an L of tiles. How many tiles does step 10 have?
:::

::: check chk:grw-tenth-step
1. In the game of @fig:grw-game, how many tiles does step 10 have? How do you see it?
2. Fill the gaps of this table of Kim's corners: step 1, 2, 3, 10, 30 have 3, 5, $\square$, $\square$, $\square$ dots.
3. Ben says: "Step 3 of the crosses has 13 tiles, so step 6 has 26 tiles." Is he right? Explain.
:::
