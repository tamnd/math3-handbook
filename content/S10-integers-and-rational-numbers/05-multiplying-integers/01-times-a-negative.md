---
title: Times a negative number
---

Mai owes 4 to each of 3 friends. How much does she owe in all? She owes $4 + 4 + 4 = 12$. As a signed number, each debt is $-4$, and her balance is $(-4) + (-4) + (-4) = -12$. Three debts of 4 make a debt of 12. In the earlier books, $3 \times 4$ meant $4 + 4 + 4$. So it makes sense to write $3 \times (-4) = -12$.

## Repeated addition

For whole numbers, multiplication is repeated addition: $3 \times 4$ is the sum of 3 numbers each equal to 4. The same meaning works when the number added is negative.

::: definition def:imu-repeated (A whole number times a number) {lean="none: the school meaning of n x b as repeated addition; Mathlib has nsmul_eq_mul"}
For a whole number $n$ and any number $b$, the product $n \times b$ is the sum of $n$ numbers, each equal to $b$. For $n = 0$, the product is 0.
:::

So $3 \times (-4) = (-4) + (-4) + (-4)$. On the number line, this is three moves of 4 units to the left, from 0. They end at $-12$, as in @fig:imu-jumps.

::: figure fig:imu-jumps {fig=s10-imu-jumps width=1}
$3 \times (-4)$ as three moves of $-4$ from 0. The moves end at $-12$.
:::

With counters, $-4$ is a group of 4 negative counters. Three such groups make 12 negative counters, as in @fig:imu-counters. There are no positive counters, so there are no [[zero-pair|zero pairs]], and the value is $-12$.

::: figure fig:imu-counters {fig=s10-imu-counters width=0.85}
$3 \times (-4)$ with counters. Three groups of 4 negative counters make 12 negative counters, so $3 \times (-4) = -12$.
:::

::: proposition prop:imu-whole-times-negative (A whole number times a negative number)
For a whole number $n$ and a positive number $b$,
$$n \times (-b) = -(n \times b).$$
:::

::: proof
By the definition, $n \times (-b)$ is the sum of $n$ numbers, each equal to $-b$. These numbers are all negative. By Chapter 3, to add numbers with the same sign, you add their absolute values and keep the sign. The absolute values are $n$ numbers each equal to $b$, and their sum is $n \times b$. The sign is negative, so the sum is $-(n \times b)$. For $n = 0$, both sides are 0.
:::

::: example ex:imu-repeated (Whole numbers times negative numbers)
1. $3 \times (-4) = (-4) + (-4) + (-4) = -12$.
2. $5 \times (-2) = -10$.
3. $4 \times (-2.5) = -10$.
4. $2 \times (-\tfrac{3}{4}) = -\tfrac{6}{4} = -\tfrac{3}{2}$.
5. $1 \times (-7) = -7$ and $0 \times (-7) = 0$.
:::

::: example ex:imu-repeated-non (A non-example)
Leo writes $3 \times (-4) = -1$. He used the rule for adding two numbers with different signs, and found $3 + (-4)$. But $3 \times (-4)$ is not a sum of 3 and $-4$. It is a sum of three numbers, each equal to $-4$. So $3 \times (-4) = -12$.
:::

## Rates of change

Many changes go on at a steady rate. A diver goes down 6 m each minute. The change per minute is $-6$ m. After 5 minutes the change is $5 \times (-6)$.

::: example ex:imu-diver (A diver going down)
A diver is at $-2$ m. She goes down 6 m each minute for 5 minutes. Where is she then?

Step 1. Write the change per minute as a signed number. Down is negative, so it is $-6$ m.

Step 2. The change in 5 minutes is the sum of 5 changes of $-6$: $5 \times (-6) = -30$ m.

Step 3. Add the change to the start: $-2 + (-30) = -32$.

Step 4. She is at $-32$ m, 32 m below the surface.
:::

::: pitfall pit:imu-not-adding (A product is not a sum)
The rules of adding from Chapter 3 do not give products. In $3 + (-4)$, the two numbers partly cancel, and the sum is $-1$. In $3 \times (-4)$, three numbers equal to $-4$ are added, and nothing cancels, so the product is $-12$. Ask first: is this a sum or a product?
:::

::: check chk:imu-times-a-negative
1. Write $4 \times (-3)$ as a sum, and find it. Show it on a number line.
2. Find $6 \times (-5)$, $2 \times (-1.5)$ and $3 \times (-\tfrac{2}{5})$.
3. The temperature falls by 2 degrees each hour for 7 hours. Find the change of the temperature.
4. Find $5 + (-3)$ and $5 \times (-3)$.
:::
