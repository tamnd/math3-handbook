---
title: All the ways
---

The number 7 is 5 and 2. It is also 4 and 3, and 6 and 1. A number can break into two parts in more than one way. How can we be sure that we find all the ways?

Start with all the counters dark. Then turn one counter to white at each step. @fig:split-six shows this for 6 counters. The dark part gets one less at each step, and the white part gets one more. The whole stays 6.

::: figure fig:split-six {fig=s1-split-six width=0.48}
Six counters, in each row with one more white counter than in the row above. At the right, the two parts of each row.
:::

The rows go from "6 and 0" to "0 and 6". The dark part takes each number from 6 down to 0, once. So no way is missed, and no way is found twice. There are 7 ways for 6.

Look at the rows "4 and 2" and "2 and 4". The same two numbers make 6, in the other order. When you know that 4 and 2 make 6, you also know that 2 and 4 make 6.

::: example ex:ways-for-four (All the ways for 4)
Start with 4 dark counters, and turn one to white at each step: 4 and 0, 3 and 1, 2 and 2, 1 and 3, 0 and 4. There are 5 ways for 4.
:::

## Game: Shake and spill

A game for one or two players. You need 6 counters that are dark on one side and white on the other, a cup, and paper. Coins work too: heads is dark, and tails is white.

1. Put the counters in the cup. Shake the cup, and spill the counters on the table, as in @fig:shake-spill.
2. Count the dark counters and the white counters. Say the parts: "4 and 2 make 6".
3. Write the two parts on the paper. If you already have that pair, put a mark next to it.
4. Play until you find all 7 ways for 6. Which way came most often?

::: figure fig:shake-spill {fig=s1-shake-spill width=0.74}
(a) Shake the cup. (b) The counters on the table: some are dark, and some are white.
:::

::: check chk:all-the-ways
1. Find a way to break 5 into two parts.
2. How many ways are there to break 6 into two parts, in @fig:split-six?
3. 3 and 5 make 8. What do 5 and 3 make?
:::
