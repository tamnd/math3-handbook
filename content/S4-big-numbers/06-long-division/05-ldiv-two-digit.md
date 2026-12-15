---
title: Divide by a number with two digits
---

The four steps stay the same when the divisor has two digits. Only the first step is harder: the tables of 12 or 36 are not in your head. There are two ways to find each digit. You can write a table of the divisor, or you can estimate and then test.

## Write a table of the divisor

A school has 936 chairs and puts 12 chairs in each row. How many rows are there? We need $936 \div 12$. First, Kim writes the table of 12 in @fig:s4-ldiv-936x12 (a). She adds 12 each time: 12, 24, 36, and so on up to 108.

::: figure fig:s4-ldiv-936x12 {fig=s4-ldiv-936x12 width=0.85}
$936 \div 12$. (a) The table of 12 up to $9 \times 12 = 108$. The two products that the division uses are marked. (b) The long division: $936 \div 12 = 78$.
:::

Now she divides, as in @fig:s4-ldiv-936x12 (b).

1. The 9 hundreds are too few for 12, so no digit goes over the 9. Start with 93 tens.
2. In the table, 84 is not more than 93, but 96 is more than 93. So the digit is 7. Write 7 over the 3. Multiply: $7 \times 12 = 84$. Subtract: $93 - 84 = 9$.
3. Bring down the 6: 96 ones. The table says $8 \times 12 = 96$. Write 8 over the 6. Subtract: 0.

So $936 \div 12 = 78$, and the school has 78 rows. Check: $78 \times 12 = 156 + 780 = 936$.

## Estimate, then test

A table takes time to write. Another way is to estimate each digit and then test it. For 93 tens shared by 12, think of 12 as about 10: 93 shared by 10 is about 9. Then test the guess, as in @fig:s4-ldiv-tries.

::: figure fig:s4-ldiv-tries {fig=s4-ldiv-tries width=1}
Three tries for the first digit of $936 \div 12$. 9 and 8 give products bigger than 93. 7 gives 84, and the rest 9 is smaller than 12, so 7 is the digit.
:::

The guess 9 gives $9 \times 12 = 108$, which is more than 93, so 9 is too big. The guess 8 gives 96, still too big. The guess 7 gives 84, and $93 - 84 = 9$. The rest 9 is smaller than 12, so 7 fits.

::: proposition prop:ldiv-digit (The right digit)
A digit of the quotient is right when two things are true. Its product with the divisor is not more than the number that you have. And the rest after the subtraction is smaller than the divisor.
:::

::: proof (Why it works)
The product is the number of blocks that we give out, and we cannot give out more blocks than we have. So the product is not more than the number. The rest is what is left. If the rest were as big as the divisor, each tray could get one more, and the digit would be too small. So only one digit passes both tests, as in @fig:s4-ldiv-tries.
:::

## Four digits divided by two digits

::: example ex:ldiv-9072 (Three rounds with a table)
Find $9072 \div 36$. Look at @fig:s4-ldiv-9072.

- The 9 thousands are too few for 36. Start with 90 hundreds. In the table of 36, 72 fits and 108 is too big, so write 2. $90 - 72 = 18$.
- Bring down the 7: 187 tens. 180 fits and 216 is too big, so write 5. $187 - 180 = 7$.
- Bring down the 2: 72 ones. $72 = 2 \times 36$, so write 2. The rest is 0.

So $9072 \div 36 = 252$. Check: $252 \times 36 = 1512 + 7560 = 9072$.
:::

::: figure fig:s4-ldiv-9072 {fig=s4-ldiv-9072 width=0.85}
$9072 \div 36$. (a) The table of 36 up to $9 \times 36 = 324$, with the products that the division uses marked. (b) The long division: $9072 \div 36 = 252$.
:::

::: pitfall pit:ldiv-guess-low (An estimate can be too small)
Ben divides 187 tens by 36. He thinks of 36 as about 40, and 187 shared by 40 is about 4. He writes 4: $4 \times 36 = 144$, and $187 - 144 = 43$. But 43 is bigger than 36, so another 36 fits. The digit is 5, not 4. After a guess, always look at the rest.
:::

An estimate gives a first guess, and the rest tells you whether to go up or down. If the product is too big, try one less. If the rest is as big as the divisor, try one more.

::: check chk:ldiv-two-digit
1. Find $768 \div 12$. Write the table of 12 first.
2. Find $925 \div 25$. Estimate each digit, then test it.
3. Find $2604 \div 21$, and check your answer by multiplying.
:::
