---
title: Count the ways
---

A die can land in 6 ways, and each face is as likely as each other face. We say that the 6 ways are equally likely. The die shows 6 in 1 of the 6 ways, so Kim's chance to win is 1 in 6. The die shows 1, 2, 3, 4 or 5 in 5 of the 6 ways, so Ben's chance is 5 in 6.

::: proposition prop:chc-count (Count the ways)
When all the ways are equally likely, the chance of something is the number of ways in which it happens, out of the number of all the ways.
:::

::: proof (Why it works)
If you roll the die many times, each face comes up about as often as each other face. So each face comes up in about 1 roll in 6. Kim wins with 1 face, so she wins about 1 roll in 6. Ben wins with 5 faces, so he wins about 5 rolls in 6.
:::

We can write a chance as a fraction: 1 in 6 is $\frac{1}{6}$, and 5 in 6 is $\frac{5}{6}$. Impossible is 0 ways, so its chance is 0. Certain is all the ways, so its chance is 1. On the chance line of @fig:chc-line, B is at $\frac{1}{6}$ and D is at $\frac{5}{6}$.

A game is fair when each player has the same chance to win. Kim's game is not fair. A fair game with one die: Kim wins on 1, 2 or 3, and Ben wins on 4, 5 or 6. Each has a chance of 3 in 6, which is $\frac{1}{2}$.

A spinner with equal parts works in the same way. Each part is one way. @fig:chc-spinners shows three spinners.

::: figure fig:chc-spinners {fig=s8-chc-spinners width=0.9}
Three spinners with equal parts. (a) The chance of blue is 1 in 2. (b) It is 1 in 4. (c) It is 2 in 6, which is $\frac{1}{3}$.
:::

::: example ex:chc-even (An even number)
What is the chance that a die shows an even number? The even faces are 2, 4 and 6: 3 ways out of 6. So the chance is 3 in 6, which is $\frac{3}{6} = \frac{1}{2}$, an even chance.
:::

::: pitfall pit:chc-unequal (Parts that are not equal)
The spinner in @fig:chc-unequal has 3 parts, and one of them is blue. Ben says that the chance of blue is 1 in 3. But the parts are not equally likely: the blue part is half of the circle. The chance of blue is 1 in 2. Count the ways only when they are equally likely.
:::

::: figure fig:chc-unequal {fig=s8-chc-unequal width=0.45}
A spinner with parts that are not equal. Blue is half of the circle, and red and orange are a quarter each.
:::

::: check chk:chc-count
1. What is the chance that a die shows a number greater than 4?
2. A spinner has 5 equal parts: 2 are red and 3 are blue. What is the chance of red?
3. Lan wins if a die shows 1 or 2. Tom wins if it shows 5 or 6. Nobody wins on 3 or 4. Is the game fair?
:::
