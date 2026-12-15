---
title: Make an amount
---

There are many ways to pay the same price. @fig:money-ways shows three ways to make 25.

::: figure fig:money-ways {fig=s2-money-ways width=1}
Three ways to make 25: (a) 10, 10 and 5; (b) 20 and 5; (c) five coins of 5. Way (b) uses the fewest pieces.
:::

All three ways make 25. Way (b) uses only 2 pieces. A shopkeeper likes few pieces, because they are fast to count. How do you find the way with the fewest pieces?

::: proposition prop:money-fewest (The fewest pieces)
To make an amount with the fewest pieces, take the biggest piece that is not more than the amount. Take it away from the amount, and do the same with what is left. Stop when nothing is left.
:::

::: proof (Why it works)
A big piece does the work of two or more small pieces. A coin of 10 does the work of two coins of 5, and a note of 20 does the work of two coins of 10. So each time you take a big piece in place of small pieces, you save pieces. The biggest piece that fits saves the most. For the coins and notes of this book, this way always gives the fewest pieces. An adult can check it for every amount up to 100.
:::

::: example ex:money-make-87 (Make 87)
Make 87 with the fewest pieces. The biggest piece that fits is 50, and $87 - 50 = 37$ is left. Then 20, and 17 is left. Then 10, and 7 is left. Then 5, and 2 is left. Then 2, and nothing is left. So $87 = 50 + 20 + 10 + 5 + 2$: five pieces.
:::

::: pitfall pit:money-too-big (A piece that is too big)
Ben wants to make 40 with the fewest pieces. He starts with a note of 50. But 50 is more than 40: he pays too much. Take the biggest piece that is not more than the amount. For 40, that is 20, and then 20 again: $40 = 20 + 20$.
:::

::: check chk:money-make
1. Make 30 in two different ways.
2. Make 64 with the fewest pieces.
3. Lan says: "I can make 9 with three coins." Which three coins?
:::
