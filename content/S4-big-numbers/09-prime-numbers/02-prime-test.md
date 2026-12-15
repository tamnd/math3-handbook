---
title: Is it prime?
---

To test a number, you do not need tiles. A set of tiles makes 2 rows exactly when 2 divides it with no remainder. The same is true for 3 rows, 4 rows and so on. So to test whether a number is prime, try to divide it by 2, by 3, by 4 and so on. If one division has no remainder, the number is composite. If every division leaves a remainder, the number is prime.

## Test 29

Is 29 prime? @fig:prime-try-29 shows three tries with 29 counters.

::: figure fig:prime-try-29 {fig=s4-prime-try-29 width=1}
Twenty nine counters in 2 rows, in 3 rows and in 5 rows. The rings are the counters that are left over: 1, 2 and 4.
:::

::: example ex:prime-29 (Is 29 prime?)
Test 29 by division.

*Answer.* $29 \div 2 = 14$ remainder 1. $29 \div 3 = 9$ remainder 2. $29 \div 4 = 7$ remainder 1. $29 \div 5 = 5$ remainder 4. We can stop now. A factor pair of 29 with a factor of 6 or more would need a second factor less than 5, because $6 \times 5 = 30$ is already more than 29. We tried all those small factors, and none of them worked. So the only factors of 29 are 1 and 29, and 29 is prime.
:::

When can you stop? In a factor pair, one factor is small and one is large, or both are the same. You only need to try the small one. Stop when the number you try, times itself, is larger than your number. For 29, $5 \times 5 = 25$ is less than 29, but $6 \times 6 = 36$ is more, so you stop after 5.

::: example ex:prime-17-21 (17 and 21)
Is 17 prime? Is 21 prime?

*Answer.* For 17: $17 \div 2 = 8$ remainder 1, $17 \div 3 = 5$ remainder 2, and $17 \div 4 = 4$ remainder 1. Next, $5 \times 5 = 25$ is more than 17, so stop. The number 17 is prime. For 21: $21 \div 2 = 10$ remainder 1, but $21 \div 3 = 7$ with no remainder. So $21 = 3 \times 7$, and 21 has the factors 1, 3, 7 and 21. It is composite.
:::

## Even numbers

An even number is a number that makes 2 equal rows. @fig:prime-even shows the even numbers from 4 to 12 in 2 rows.

::: figure fig:prime-even {fig=s4-prime-even width=1}
The even numbers 4, 6, 8, 10 and 12, each in 2 rows. Each one is 2 times a number larger than 1.
:::

::: proposition prop:prime-even (The only even prime)
The number 2 is prime. Every even number larger than 2 is composite. So 2 is the only even prime.
:::

::: proof (Why it works)
The factors of 2 are 1 and 2, so 2 is prime. Now take an even number larger than 2, such as 10. It makes 2 equal rows, as in @fig:prime-even. Each row has more than 1 tile, because the number is larger than 2. So the tiles make a rectangle of 2 rows, and the number also has the factor 2. Its factors are 1, 2 and the number itself, at least, which is more than two. So it is composite.
:::

The same idea works for 5. A number larger than 5 that ends in 0 or 5 is a multiple of 5, so it is composite. For example, $35 = 5 \times 7$.

::: pitfall pit:prime-odd (Odd does not mean prime)
Ben says that 9 is prime, because it is odd. But $9 = 3 \times 3$: 9 tiles make a square of 3 rows of 3. Many odd numbers are composite: 9, 15, 21, 25, 27 and more. To know whether an odd number is prime, you must test it.
:::

::: check chk:prime-test
1. Is 23 prime? Show your test.
2. Is 51 prime? Hint: try 3.
3. Without a test, say why 74 is not prime.
:::
