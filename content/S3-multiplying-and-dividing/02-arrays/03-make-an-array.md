---
title: Make an array
---

Kim has 12 counters. Can she put them in an array? @fig:arr-build shows three ways: 2 rows of 6, 3 rows of 4, and 1 row of 12. Each one uses all 12 counters.

::: figure fig:arr-build {fig=s3-arr-build width=1}
Arrays of 12 counters: (a) 2 rows of 6; (b) 3 rows of 4; (c) 1 row of 12.
:::

To make an array, put the counters in rows of the same size. If the last row is full, you have an array. If the last row is not full, try another row size.

::: proposition prop:arr-make (When the rows come out even)
You can put 12 counters in rows of 4, because 3 rows of 4 is 12. You cannot put them in rows of 5: two rows of 5 use 10 counters, and the last 2 do not fill a row.
:::

::: proof (Why it works)
In an array, every row is full. Fill the rows one at a time. If the counters run out at the end of a row, every row is full, and you have an array. If they run out in the middle of a row, that row is not full.
:::

::: example ex:arr-seven (Seven counters)
Lan tries to make an array of 7 counters. Rows of 2: 2, 4, 6, and 1 is left. Rows of 3: 3, 6, and 1 is left. Rows of 4, 5 or 6: one full row, and the rest do not fill a row. Only 1 row of 7 works. Some numbers, like 7, make only one long row.
:::

::: pitfall pit:arr-last-row (A short last row)
Ben puts 10 counters in rows of 3: 3, 3, 3 and 1. He says: "4 rows of 3." But the last row has only 1 counter, so it is not an array. Four full rows of 3 would need 12 counters.
:::

## Game: Array builder

A game for two players. You need a die, squared paper and two pencils. Each player rolls the die twice. The first roll is the number of rows, and the second roll is the number in each row. Draw your array on the paper and write its multiplication. The player with more squares wins the round. @fig:arr-game shows one round: Lan rolls 3 and 4, and Ben rolls 2 and 5.

::: figure fig:arr-game {fig=s3-arr-game width=1}
One round of Array builder: (a) Lan's rolls 3 and 4 give $3 \times 4 = 12$ squares; (b) Ben's rolls 2 and 5 give $2 \times 5 = 10$ squares. Lan wins the round.
:::

::: check chk:arr-make
1. Can you make an array of 10 counters with 2 rows? With 3 rows?
2. Find two arrays of 8 counters.
3. Lan has 6 counters. Write all the arrays she can make.
:::
