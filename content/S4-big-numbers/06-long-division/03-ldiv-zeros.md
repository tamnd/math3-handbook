---
title: A digit for every place
---

Sometimes a place is too small to share. Then each tray gets none of that place, and the quotient needs a 0 to say so. This 0 is easy to forget.

## A 0 in the quotient

Find $816 \div 8$. Look at @fig:s4-ldiv-zeros (a).

1. 8 hundreds shared by 8 is 1 hundred each. Write 1 over the 8. Multiply: 8. Subtract: 0.
2. Bring down the 1: we have 1 ten. One ten is too few for 8 trays, so each tray gets 0 tens. Write 0 over the 1.
3. Bring down the 6: we have 16 ones. $16 \div 8 = 2$. Write 2 over the 6. Multiply: 16. Subtract: 0.

The quotient is 102. Each tray gets 1 hundred, no tens and 2 ones.

::: figure fig:s4-ldiv-zeros {fig=s4-ldiv-zeros width=0.85}
Two long divisions with a 0 in the quotient. (a) $816 \div 8 = 102$. (b) $1236 \div 4 = 309$. The 0 holds a place where the share is too small.
:::

In @fig:s4-ldiv-zeros the step with the 0 is short: the 1 ten is too few to share, so we write 0 on top and bring down the next digit at once. In the figure, 16 stands under the 816 as one row.

::: example ex:ldiv-1236 (A 0 in the middle of four digits)
Find $1236 \div 4$, as in @fig:s4-ldiv-zeros (b). The 1 thousand is too few for 4, so start with 12 hundreds. $12 \div 4 = 3$: write 3 over the 2, and nothing is left. Bring down the 3: 3 tens are too few for 4, so write 0 over the 3. Bring down the 6: 36 ones, and $36 \div 4 = 9$. So $1236 \div 4 = 309$.
:::

::: proposition prop:ldiv-zero (A digit for every place)
After the first digit of the quotient, write one digit over every digit of the dividend. When the number that you have is smaller than the divisor, that digit is 0.
:::

::: proof (Why it works)
Each digit of the quotient is the share of one place. When a place has too few blocks for all the trays, each tray gets none of that place, so its digit is 0. The 0 keeps the other digits in their places, as in @fig:s4-ldiv-ben-zero (b): the 1 must stand for 1 hundred, not for 1 ten.
:::

## Ben forgets the 0

::: pitfall pit:ldiv-lost-zero (Do not skip a place)
Ben finds $816 \div 8 = 12$. Look at @fig:s4-ldiv-ben-zero (a). He wrote 1 over the 8. Then the 1 ten was too few, so he skipped it and wrote 2 next to the 1. But each tray gets 1 hundred, 0 tens and 2 ones, which is 102. A quick test shows the error: $12 \times 8 = 96$, and 96 is far from 816.
:::

::: figure fig:s4-ldiv-ben-zero {fig=s4-ldiv-ben-zero width=1}
(a) Ben's work for $816 \div 8$: his quotient 12 has no tens digit. (b) The blocks: each of the 8 trays holds 1 hundred, no tens and 2 ones, which is 102.
:::

A good habit stops this error. Before you start, find the place of the first digit of the quotient. In $816 \div 8$, the first digit stands over the hundreds, so the quotient has three digits: hundreds, tens and ones. In $1236 \div 4$, the first digit stands over the hundreds too, so 309 has three digits.

::: example ex:ldiv-920 (A 0 at the end)
Find $920 \div 4$. $9 \div 4 = 2$, and 1 is left. Bring down the 2: $12 \div 4 = 3$, and nothing is left. Bring down the 0: we have 0 ones, and $0 \div 4 = 0$. Write 0 over the 0. So $920 \div 4 = 230$, not 23. The last 0 counts as a place too.
:::

::: check chk:ldiv-zeros
1. Find $618 \div 6$.
2. Find $2436 \div 4$. How many digits does the quotient have?
3. Ben finds $840 \div 7 = 12$. Find his error, and find the right quotient.
:::
