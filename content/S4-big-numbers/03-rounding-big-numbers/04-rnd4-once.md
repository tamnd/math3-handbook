---
title: Round once, and round over the 9s
---

Two things can go wrong when you round: rounding twice, and the 9s.

## Round only once

Ben has to round 4349 to the nearest hundred. He thinks: "To the nearest ten, 4349 is 4350. And 4350 rounds up to 4400." Look at @fig:s4-rnd4-twice to see what went wrong.

::: figure fig:s4-rnd4-twice {fig=s4-rnd4-twice width=1}
4349 is 49 from 4300 and 51 from 4400. It is before the middle, so it rounds to 4300. The dashed path above the line rounds twice, first to 4350 and then to 4400, and ends at the wrong hundred.
:::

4349 is 49 from 4300 and 51 from 4400. So 4300 is nearer, and 4349 rounds to 4300. When Ben rounded to 4350 first, he moved the number to the middle. Then the rule for the middle moved it up. The second step started from 4350, not from 4349.

::: pitfall pit:rnd4-twice (Do not round twice)
To round to a place, round the number itself, only once. Look only at the digit right after the rounding place. In 4349 that digit is the tens digit, 4, so round down: 4300. The 9 in the ones place does not matter.
:::

::: example ex:rnd4-once (Only the next digit)
Round $27\,489$ to the nearest thousand.

*Answer.* The thousands digit is 7, and the next digit is 4. So round down: $27\,000$. The 8 and the 9 on the right do not matter. If you round step by step from the right, you get $27\,490$, then $27\,500$, then $28\,000$, which is wrong.
:::

## Rounding over the 9s

Round 9960 to the nearest hundred. The hundreds digit is 9, and the next digit, the tens digit, is 6. So round up: add one hundred. But the hundreds digit is already 9. @fig:s4-rnd4-nine shows what happens.

::: figure fig:s4-rnd4-nine {fig=s4-rnd4-nine width=1}
Top: 9960 is 60 from 9900 and 40 from $10\,000$, so it rounds up to $10\,000$. Bottom: 99 hundreds and one more hundred make 100 hundreds, so the 9s become 0s, and a 1 comes in a new place on the left.
:::

9960 is 99 hundreds and 60 more. One more hundred makes 100 hundreds, and 100 hundreds are $10\,000$. On the number line, 9960 is between 9900 and $10\,000$, and it is nearer to $10\,000$. So 9960 rounds to $10\,000$. The rounded number has five digits, one more than 9960.

This is the same as when you add one and the 9s carry: $99 + 1 = 100$. Each 9 becomes 0, and the 1 moves on to the next place on the left.

::: example ex:rnd4-nines (Round over the 9s)
Round $39\,700$ to the nearest thousand, and $996\,000$ to the nearest ten thousand.

*Answer.* In $39\,700$ the thousands digit is 9 and the next digit is 7, so round up. 39 thousands and one more make 40 thousands: $40\,000$. In $996\,000$ the ten thousands digit is 9 and the next digit is 6, so round up. 99 ten thousands and one more make 100 ten thousands: $1\,000\,000$.
:::

::: check chk:rnd4-once
1. Round 2449 to the nearest hundred.
2. Round 6951 to the nearest hundred and to the nearest ten.
3. Round $199\,800$ to the nearest thousand.
:::
