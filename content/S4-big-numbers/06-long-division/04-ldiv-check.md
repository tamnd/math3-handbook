---
title: Check by multiplying
---

Division and multiplication undo each other. In S3 you checked $12 \div 3 = 4$ with $4 \times 3 = 12$. The same check works for a long division, and it uses the long multiplication of Chapter 5.

## Quotient times divisor, plus the remainder

Lan found $757 \div 4 = 189 \text{ r } 1$. She checks it. Four trays hold 189 each, and 1 is left on the table, as in @fig:s4-ldiv-check-bar. So the whole 757 must be $4 \times 189$ and 1 more.

::: figure fig:s4-ldiv-check-bar {fig=s4-ldiv-check-bar width=1}
757 is 4 equal parts of 189 and a remainder of 1. The parts are not drawn to scale.
:::

She multiplies: $189 \times 4 = 756$. Then she adds the remainder: $756 + 1 = 757$. This is the dividend, so the division is right.

::: proposition prop:ldiv-check (Check by multiplying)
In a division with a remainder, the quotient times the divisor, plus the remainder, gives the dividend. The remainder is smaller than the divisor. When both are true, the division is right.
:::

::: proof (Why it works)
Share the dividend among as many trays as the divisor says, and keep the rest on the table, as in @fig:s4-ldiv-check-bar. Each tray holds the quotient, so the trays hold the quotient times the divisor. The table holds the remainder. Together this is all of the dividend. If the remainder were as big as the divisor, each tray could get one more, so the remainder is smaller.
:::

::: example ex:ldiv-check-935 (A check that works)
Ben finds $935 \div 4 = 233 \text{ r } 3$. Check: $233 \times 4 = 932$, and $932 + 3 = 935$. The remainder 3 is smaller than 4. So Ben is right.
:::

::: example ex:ldiv-check-wrong (A check that finds an error)
Kim finds $1236 \div 4 = 39$. Check: $39 \times 4 = 156$, and 156 is not 1236. So the quotient is wrong. Kim does the division again and finds the missing 0: $1236 \div 4 = 309$. Check: $309 \times 4 = 1236$.
:::

## Both parts of the check

::: pitfall pit:ldiv-big-remainder (A remainder that is too big)
Lan finds $757 \div 4 = 188 \text{ r } 5$. She checks: $188 \times 4 = 752$, and $752 + 5 = 757$. The sum is right. But the remainder 5 is bigger than the divisor 4, so each tray can get one more. The right answer is $189 \text{ r } 1$. Always check both parts.
:::

The check also gives a quick test before you start. The quotient times the divisor is close to the dividend. So $816 \div 8$ is a little more than 100, because $100 \times 8 = 800$. An answer of 12 is far too small.

::: check chk:ldiv-check
1. Check $695 \div 4 = 173 \text{ r } 3$ by multiplying.
2. Ben says $852 \div 6 = 141 \text{ r } 6$. Does his check work? Is his answer right?
3. A number divided by 7 gives 48 with a remainder of 5. What is the number?
:::
