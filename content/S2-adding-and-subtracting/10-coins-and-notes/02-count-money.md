---
title: Count money
---

How much money is in a purse? Take out all the pieces. Put the biggest one first, then the next biggest, and so on down to the smallest. Then count on, piece by piece, as in @fig:money-count.

::: figure fig:money-count {fig=s2-money-count width=1}
Count from the biggest piece. Under each piece is the amount so far: 50, 70, 80, 90, 95, 97, 98.
:::

Start with the note of 50. Count on 20: 70. Then count on in tens: 80, 90. Then 5 more: 95. Then 2 more: 97. Then 1 more: 98. The purse holds 98.

::: proposition prop:money-biggest-first (Count from the biggest)
The amount of money is the sum of the values of all the pieces. You can add the values in any order. If you start with the biggest pieces, you count on in big steps first, and then in small steps.
:::

::: proof (Why it works)
The amount is a sum, such as $50 + 20 + 10 + 10 + 5 + 2 + 1$. You can add numbers in any order and get the same sum, as you saw in the first book. So you can choose the order. With the biggest first, the first steps are steps of tens, which are easy, and the last steps are small.
:::

::: example ex:money-skip (Count the same coins)
Lan has six coins of 5. She counts in fives: 5, 10, 15, 20, 25, 30. She has 30. Ben has four coins of 10 and three coins of 2. He counts in tens and then in twos: 10, 20, 30, 40, then 42, 44, 46. He has 46.
:::

::: pitfall pit:money-mixed-order (Do not count in a jumble)
Kim counts her coins as they lie on the table: 2, then 10 more is 12, then 5 more is 17, then 1 more is 18, then 10 more is 28. She is right, but each step is hard, and a slip is easy. Sort the pieces first, from the biggest to the smallest. Then count on.
:::

::: check chk:money-count
1. Count: 10, 10, 10, 5, 2.
2. Count: 50, 20, 20, 5, 1, 1.
3. Ben has a note of 100, a note of 20, and three coins of 10. How much money does he have?
:::
