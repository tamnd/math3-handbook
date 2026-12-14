---
title: Make ten to add
---

What is $8 + 5$? You can count on from 8: nine, ten, eleven, twelve, thirteen. But there is a faster way that uses the ten pairs.

Look at @fig:make-ten-add (a). The first frame has 8 counters, so 2 places are empty. Move 2 of the 5 counters into those places, as in (b). Now the first frame is full: it is ten. The other frame keeps 3 counters. Ten and 3 is 13. So $8 + 5 = 13$.

::: figure fig:make-ten-add {fig=s1-make-ten-add width=0.71}
(a) 8 counters and 5 counters. (b) 2 counters move into the empty places. Now there are ten and 3.
:::

This way is called **make ten**. You break the second number into two parts: one part fills the ten, and the other part is left over. For $8 + 5$, the ten pair of 8 is 2, and $5 = 2 + 3$.

::: proposition prop:make-ten (Make ten)
When a sum is more than ten, first add the part of the second number that makes ten with the first number. Then add the part that is left. For example, $8 + 5 = 8 + 2 + 3 = 10 + 3 = 13$.
:::

::: proof (Why it works)
Breaking 5 into 2 and 3 does not change the counters: they are the same 5 counters in two groups. Moving the 2 counters into the first frame does not change the number of counters either. So the sum is the same, and now it is easy to read: a full ten and 3 more.
:::

@fig:make-ten-line shows the same sum on the number line. Jump 2 from 8 to reach 10. Then jump the other 3 to reach 13.

::: figure fig:make-ten-line {fig=s1-make-ten-line width=0.97}
$8 + 5$ on the number line: jump 2 to reach 10, then jump 3 more.
:::

::: example ex:nine-plus-six (Nine and six)
What is $9 + 6$? The ten pair of 9 is 1, so break 6 into 1 and 5. Then $9 + 1 = 10$, and $10 + 5 = 15$. So $9 + 6 = 15$.
:::

## Game: Teen bingo

You need the number cards from 1 to 9, two of each, and some counters. Each player makes a board of six squares and writes six different numbers from 11 to 18 in them, as in @fig:teen-bingo. Mix the cards and put them face down. On your turn, turn over two cards and add them. Make ten to find the sum, and say how you did it: "7 and 3 make ten, and 3 more is 13." If the sum is on your board, put a counter on it. If it is not, your turn ends. The first player with counters on all six squares wins.

::: figure fig:teen-bingo {fig=s1-teen-bingo width=0.63}
Two bingo boards. Lan turned over 7 and 6. The sum is 13, so she covers 13.
:::

::: check chk:make-ten-to-add
1. What is the ten pair of 7?
2. Find $7 + 5$ by making ten.
3. Find $9 + 4$ by making ten.
:::
