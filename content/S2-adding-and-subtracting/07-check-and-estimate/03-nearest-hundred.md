---
title: The nearest hundred
---

A school has 368 children. The head teacher says that the school has "about 400 children". She rounds to the nearest hundred. Look at @fig:est-round-hundred. 368 is between 300 and 400. From 368 to 400 is 32 steps. From 368 back to 300 is 68 steps. So 400 is the nearer hundred.

::: figure fig:est-round-hundred {fig=s2-est-round-hundred width=0.8}
The numbers from 300 to 400. 324 is nearer to 300, and 368 is nearer to 400. The dashed line marks 350, in the middle.
:::

324 is 24 steps from 300 and 76 steps from 400, so it rounds to 300. The middle is 350, and it rounds up to 400, by the same rule as for tens.

::: proposition prop:est-round-hundred (Round to the nearest hundred)
To round a number to the nearest hundred, look at its tens digit. If it is 0, 1, 2, 3 or 4, round down: keep the hundreds, and make the tens and the ones 0. If it is 5, 6, 7, 8 or 9, round up: add one hundred, and make the tens and the ones 0.
:::

::: proof (Why it works)
The tens digit tells you if the number is below the middle or not. If the tens digit is 4 or less, the number is less than the hundred below plus 50, so it is nearer to the hundred below. If the tens digit is 5 or more, the number is at least the hundred below plus 50. Then it is nearer to the hundred above, or in the middle, and the rule says to round up.
:::

::: example ex:est-round-hundreds (Round some numbers)
Round to the nearest hundred. 512 has 1 ten, so it rounds down to 500. 279 has 7 tens, so it rounds up to 300. 951 has 5 tens, so it rounds up to 1000. 48 has 4 tens and no hundreds, so it rounds down to 0.
:::

::: pitfall pit:est-round-twice (Round once, from the number itself)
Kim rounds 349 to the nearest hundred. First she rounds it to the nearest ten: 350. Then she rounds 350 to the nearest hundred: 400. But 349 is 49 steps from 300 and 51 steps from 400. It is nearer to 300. Rounding twice moved it too far. To round to the nearest hundred, look at the tens digit of the number itself: 349 has 4 tens, so it rounds to 300.
:::

::: check chk:est-round-hundred
1. Round to the nearest hundred: 230, 470, 650, 819.
2. Round 449 to the nearest hundred. Round it to the nearest ten.
3. A number rounds to 600 when you round to the nearest hundred. What is the smallest number that it can be? What is the biggest?
:::
