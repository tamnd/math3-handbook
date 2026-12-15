---
title: Divisible by 2, 5 and 10
---

For a large number, such as 3475, it takes time to divide. For 2, 5 and 10 there is a faster way: look at the last digit.

## Three ways to say one thing

The number 24 is **divisible** by 6, because $24 \div 6 = 4$ with no remainder. So these three sentences say the same thing:

- 24 is divisible by 6;
- 6 is a factor of 24;
- 24 is a multiple of 6.

But 24 is not divisible by 5, because $24 \div 5 = 4$ remainder 4.

## Look at the last digit

@fig:s4-fmul-hundred shows two hundred squares. In the first, the multiples of 2 are tinted. In the second, the multiples of 5 are tinted.

::: figure fig:s4-fmul-hundred {fig=s4-fmul-hundred width=1}
(a) The multiples of 2 make the columns that end in 0, 2, 4, 6 and 8. (b) The multiples of 5 make the columns that end in 0 and 5.
:::

The tinted numbers make whole columns, and all the numbers in a column have the same last digit. So the last digit tells you if a number is a multiple of 2 or of 5. The last column is tinted in both squares: the multiples of 10 end in 0.

::: proposition prop:fmul-last-digit (The last digit test)
A whole number is divisible by 2 when its last digit is 0, 2, 4, 6 or 8. It is divisible by 5 when its last digit is 0 or 5. It is divisible by 10 when its last digit is 0.
:::

::: proof (Why it works)
Look at @fig:s4-fmul-tens. A ten is 5 pairs, so each ten splits into pairs with nothing left over. A ten is also 2 fives. A number such as 47 is 4 tens and 7 ones. The 4 tens split into pairs, and into fives, with nothing left over. The same holds for the hundreds and the thousands, because they are tens too. So only the ones can leave something over. For 47, the 7 ones make 3 pairs and 1 left over. So 47 is not divisible by 2.
:::

::: figure fig:s4-fmul-tens {fig=s4-fmul-tens width=0.75}
(a) A ten is 5 pairs. (b) A ten is 2 fives. (c) 47 is 4 tens and 7 ones: the tens make pairs, and the 7 ones make 3 pairs and 1 left over.
:::

::: example ex:fmul-big-numbers (Large numbers)
Is 3475 divisible by 2, by 5 or by 10? And 1230?

*Answer.* The last digit of 3475 is 5. So 3475 is divisible by 5. It is not divisible by 2, and it is not divisible by 10. The last digit of 1230 is 0. So 1230 is divisible by 2, by 5 and by 10.
:::

## A test for 3 and for 9

For 3 and 9, the last digit does not tell you. Add the digits instead. If the sum of the digits is divisible by 3, the number is divisible by 3. If the sum is divisible by 9, the number is divisible by 9. For 147, the sum is $1 + 4 + 7 = 12$, and 12 is divisible by 3. So 147 is divisible by 3: $147 = 3 \times 49$. The reason is that $10 = 9 + 1$ and $100 = 99 + 1$. Each ten and each hundred is a multiple of 9 and 1 more.

::: example ex:fmul-digit-sum (Add the digits)
Is 225 divisible by 3? Is it divisible by 9? Is 418 divisible by 3?

*Answer.* For 225, the sum of the digits is $2 + 2 + 5 = 9$. The sum 9 is divisible by 3 and by 9. So 225 is divisible by 3 and by 9: $225 = 9 \times 25$. For 418, the sum is $4 + 1 + 8 = 13$, and 13 is not divisible by 3. So 418 is not divisible by 3: $418 \div 3 = 139$ remainder 1.
:::

::: pitfall pit:fmul-three (The last digit does not work for 3)
Kim says that 13 is divisible by 3, because it ends in 3. But $13 \div 3 = 4$ remainder 1. And 12 ends in 2, but it is divisible by 3. The last digit test works for 2, 5 and 10, because 10 is a multiple of 2 and 5. It does not work for 3.
:::

::: check chk:fmul-divisible
1. Which of 135, 240 and 418 are divisible by 2? By 5? By 10?
2. Write a number with four digits that is divisible by 5 but not by 10.
3. Is 252 divisible by 9? Use the sum of the digits.
:::
