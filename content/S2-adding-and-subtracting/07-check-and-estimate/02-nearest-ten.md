---
title: The nearest ten
---

Lan has 47 marbles. Her friend asks how many she has, and Lan says "about 50". Why 50, and not 40? Look at the number line in @fig:est-round-ten. 47 is between 40 and 50. From 47 to 50 is 3 steps. From 47 back to 40 is 7 steps. So 50 is the nearer ten.

::: figure fig:est-round-ten {fig=s2-est-round-ten width=0.8}
The numbers from 40 to 50. 43 is nearer to 40, and 47 is nearer to 50. The dashed line marks 45, in the middle.
:::

When you put the nearest ten in place of a number, you **round** the number to the nearest ten. So 47 rounds to 50. And 43 rounds to 40, because 43 is 3 steps from 40 and 7 steps from 50.

What about 45? It is in the middle: 5 steps from 40 and 5 steps from 50. Both tens are equally near. So people agree on a rule: a number in the middle rounds up. 45 rounds to 50.

::: proposition prop:est-round-ten (Round to the nearest ten)
To round a number to the nearest ten, look at its ones digit. If it is 0, 1, 2, 3 or 4, round down: keep the tens, and make the ones 0. If it is 5, 6, 7, 8 or 9, round up: add one ten, and make the ones 0.
:::

::: proof (Why it works)
Say the ones digit is $d$. Then the ten below is $d$ steps back, and the ten above is $10 - d$ steps on. When $d$ is 0, 1, 2, 3 or 4, $d$ is less than $10 - d$, so the ten below is nearer. When $d$ is 6, 7, 8 or 9, the ten above is nearer. When $d$ is 5, both are 5 steps away, and the rule says to round up.
:::

::: example ex:est-round-tens (Round some numbers)
Round to the nearest ten. 62 has 2 ones, so it rounds down to 60. 85 has 5 ones, so it rounds up to 90. 96 has 6 ones, so it rounds up to 100: nine tens and one more ten make ten tens. 368 rounds up to 370, and 203 rounds down to 200. A number that ends in 0, such as 70, is already a ten, so it stays 70.
:::

::: pitfall pit:est-tens-digit-only (Look at the ones, not only the tens)
Ben rounds 38 to 30, because "38 has 3 tens". But 38 is 2 steps from 40 and 8 steps from 30. The nearest ten is 40. Rounding is not cutting off the ones. Look at the ones digit to choose between the ten below and the ten above.
:::

::: check chk:est-round-ten
1. Round to the nearest ten: 23, 58, 71, 95.
2. Which numbers from 30 to 40 round to 40?
3. Round 245 and 504 to the nearest ten.
:::
