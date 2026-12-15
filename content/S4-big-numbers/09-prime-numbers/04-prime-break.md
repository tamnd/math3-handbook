---
title: Breaking numbers into primes
---

A composite number breaks up into a product of two smaller numbers. Sometimes these numbers break up again. In the end, only primes are left. The primes are like the bricks of a wall: every whole number larger than 1 is built from them by multiplication.

## Small numbers

@fig:prime-break-arrays shows three sets of tiles.

::: figure fig:prime-break-arrays {fig=s4-prime-break-arrays width=1}
Nine tiles make 3 rows of 3, so $9 = 3 \times 3$. Twenty one tiles make 3 rows of 7, so $21 = 3 \times 7$. Seventeen tiles make only one row, so 17 is prime.
:::

Nine tiles make a square of 3 rows of 3. So $9 = 3 \times 3$, and 3 is prime. Twenty one tiles make 3 rows of 7. So $21 = 3 \times 7$, and both 3 and 7 are prime. But 17 tiles make only one row. The number 17 is prime, so it does not break up. It is already a brick.

## Step by step

Now take a larger number, 60. It breaks up in many ways. Start with $60 = 6 \times 10$. Neither 6 nor 10 is prime, so break them up too: $6 = 2 \times 3$ and $10 = 2 \times 5$. Now all the numbers are prime:

$$
60 = 6 \times 10 = 2 \times 3 \times 2 \times 5.
$$

@fig:prime-break-60 shows these steps, and a second way to start.

::: figure fig:prime-break-60 {fig=s4-prime-break-60 width=1}
Two ways to break 60 into primes. (a) $60 = 6 \times 10$, then $6 = 2 \times 3$ and $10 = 2 \times 5$. (b) $60 = 4 \times 15$, then $4 = 2 \times 2$ and $15 = 3 \times 5$. Both end with 2, 2, 3 and 5.
:::

In the second way, $60 = 4 \times 15$, then $4 = 2 \times 2$ and $15 = 3 \times 5$. We usually write the primes from the smallest to the largest:

$$
60 = 2 \times 2 \times 3 \times 5.
$$

Both ways end with the same primes: two 2s, one 3 and one 5. Try a third way, $60 = 2 \times 30$, and you find the same primes again. S10 explains why this always happens.

::: example ex:prime-break-36 (Break up 36)
Break 36 into primes.

*Answer.* $36 = 6 \times 6$. Each 6 is $2 \times 3$. So $36 = 2 \times 3 \times 2 \times 3$, or $2 \times 2 \times 3 \times 3$ with the primes in order. Check: $2 \times 2 = 4$, $3 \times 3 = 9$, and $4 \times 9 = 36$.
:::

::: proposition prop:prime-break (Every number breaks into primes)
Every whole number larger than 1 is a prime, or a product of primes.
:::

::: proof (Why it works)
Take a whole number larger than 1. If it is prime, we are done. If it is composite, it breaks into two smaller numbers, as $60 = 6 \times 10$ in @fig:prime-break-60. Each of them is larger than 1. Now do the same with each smaller number: keep it if it is prime, and break it if it is composite. At each step the numbers get smaller, and no number can be smaller than 2. So the breaking must stop. When it stops, no number can break, so every number that is left is prime.
:::

::: example ex:prime-break-84 (Start with a small prime)
Break 84 into primes.

*Answer.* Divide by the smallest prime that works. 84 is even: $84 = 2 \times 42$. 42 is even: $42 = 2 \times 21$. 21 is odd, but $21 = 3 \times 7$. Now 7 is prime. So $84 = 2 \times 2 \times 3 \times 7$. Check: $4 \times 3 = 12$ and $12 \times 7 = 84$.
:::

::: pitfall pit:prime-not-finished (Break until all are prime)
Ben writes $60 = 2 \times 30$ and stops. But 30 is not prime: $30 = 2 \times 15$, and $15 = 3 \times 5$. Ben must go on until every number is prime. Also, do not write 1 in the product: 1 is not prime, and $\times 1$ changes nothing.
:::

::: check chk:prime-break
1. Break 18 into primes.
2. Break 100 into primes.
3. Lan writes $48 = 6 \times 8$ and says she is done. Is she done? Finish her work.
:::
