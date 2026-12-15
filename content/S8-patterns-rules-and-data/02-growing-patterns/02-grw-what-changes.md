---
title: What stays and what grows
---

Lan wants to know how many tiles cross number 10 needs. She could build crosses 4, 5, 6 and so on up to 10. But there is a faster way: look at how each cross is made. In @fig:grw-stays the middle tile is dark, and the arms are light.

::: figure fig:grw-stays {fig=s8-grw-stays width=1}
The same crosses, with the middle tile dark and the arms light. Each cross has 1 middle tile and 4 arms.
:::

The middle tile is in every cross. It stays the same. The arms grow: in step 1 each arm has 1 tile, in step 2 each arm has 2 tiles, and in step 3 each arm has 3 tiles. So in each step, an arm has as many tiles as the step number.

::: example ex:grw-cross-ten (Cross number 10)
Cross number 10 has 1 middle tile and 4 arms of 10 tiles. That is $1 + 4 \times 10 = 1 + 40 = 41$ tiles. Lan has only 30 tiles, so she cannot build it.
:::

This way of seeing works for many growing patterns. Find the part that stays the same. Then find the parts that grow, and say how many things each part has at each step.

::: proposition prop:grw-parts (Stays and grows)
A growing pattern has a part of $s$ things that stays the same, and $g$ parts that grow. At step 1 each growing part has 1 thing, at step 2 it has 2 things, and so on. Then step 10 has $s + g \times 10$ things, and each step has $g$ more things than the step before it.
:::

::: proof (Why it works)
At step 10 each of the $g$ growing parts has 10 things. That is $g \times 10$ things, and the $s$ things that stay make $s + g \times 10$. From one step to the next, each growing part gets one more thing. There are $g$ growing parts, so the step gets $g$ more things.
:::

::: example ex:grw-corner-ten (Kim's corner number 10)
In Kim's corners of @fig:grw-dots, the dot at the corner stays. The 2 arms grow, and at step $n$ each arm has $n$ dots. So step 10 has $1 + 2 \times 10 = 21$ dots.
:::

::: example ex:grw-which-cross (Which cross has 61 tiles?)
A cross has 1 middle tile and 4 arms. If it has 61 tiles, the arms have $61 - 1 = 60$ tiles. Each of the 4 arms has $60 \div 4 = 15$ tiles. So it is cross number 15.
:::

::: pitfall pit:grw-forget-middle (Forget the middle tile)
Ben says: "Cross number 10 has 4 arms of 10 tiles. So it has 40 tiles." He forgot the middle tile. The part that stays is in every step, so always add it: $1 + 40 = 41$.
:::

::: check chk:grw-what-changes
1. How many tiles does cross number 20 have?
2. How many dots does Kim's corner number 50 have?
3. What is the largest cross that Lan can build with her 30 tiles? How many tiles are left over?
:::
