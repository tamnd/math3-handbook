---
title: Turn the array
---

Put 21 counters in 3 rows of 7, as in @fig:trn-turn (a). Now turn the paper a quarter turn. The counters do not move on the paper, but now they make 7 rows of 3, as in (b). No counter is added and no counter is taken away.

::: figure fig:trn-turn {fig=s3-trn-turn width=1}
(a) 3 rows of 7. (b) The same array after a quarter turn: 7 rows of 3.
:::

So the two arrays have the same number of counters: $3 \times 7 = 7 \times 3$. Both are 21.

::: proposition prop:trn-any-order (Multiply in any order)
When you multiply two numbers, you get the same product in either order. For example, $3 \times 7 = 7 \times 3 = 21$. We call this the turn-around rule.
:::

::: proof (Why it works)
Make an array with 3 rows of 7. It has $3 \times 7$ things. Turn it a quarter turn. The rows become columns, and the columns become rows, so now it has 7 rows of 3: $7 \times 3$ things. Turning does not add or take away a thing, so the two products are the same. This works for any array, so it works for any two numbers.
:::

::: example ex:trn-big-small (Count the short way)
What is $2 \times 9$? Count in nines, 2 steps? That is hard. Turn it around: $9 \times 2$ is the double of 9, which is 18. So $2 \times 9 = 18$.
:::

::: pitfall pit:trn-not-for-minus (Only for times and plus)
Ben says: "I can turn every sum around." For $+$ and $\times$, the order does not change the answer. But $7 - 3 = 4$, and $3 - 7$ is not 4: you cannot take 7 from 3 counters. The turn-around rule is for times and for plus.
:::

::: check chk:trn-turn
1. $4 \times 6 = 24$. What is $6 \times 4$?
2. Draw an array of 2 rows of 5. Turn it. How many rows has it now?
3. Which is easier to count: $3 \times 10$ or $10 \times 3$?
:::
