---
title: Euclid's method
---

Find $\gcd(1071, 462)$. The prime factorizations are not easy to find. Euclid found a method that needs no factorization at all. It rests on one fact about subtraction.

::: proposition prop:gcl-subtract (A common divisor divides the difference)
Let $a$ be larger than $b$. Every common divisor of $a$ and $b$ divides $a - b$. Every common divisor of $a - b$ and $b$ divides $a$. So $\gcd(a, b) = \gcd(a - b, b)$.
:::

::: proof
Let $d$ divide $a$ and $b$, so $a = d \times m$ and $b = d \times n$. Then $a - b = d \times (m - n)$, so $d$ divides $a - b$. Now let $d$ divide $a - b$ and $b$. Then $a = (a - b) + b$ is a sum of two multiples of $d$, so $d$ divides $a$. So the pairs $a, b$ and $a - b, b$ have the same common divisors, and so the same greatest common divisor.
:::

So we can replace the larger number by the difference, again and again. The numbers get smaller, but the greatest common divisor does not change. When the two numbers are equal, the gcd is that number. For 18 and 12: $\gcd(18, 12) = \gcd(6, 12) = \gcd(6, 6) = 6$.

@fig:gcl-squares shows the same steps with a rectangle of 18 by 12. Cut off the largest square, of side 12. A strip of 6 by 12 is left. Cut off squares of side 6 from the strip. The last square has the side $\gcd(18, 12) = 6$, and squares of this size tile the whole rectangle.

::: figure fig:gcl-squares {fig=s10-gcl-squares width=0.6}
Euclid's method on a rectangle of 18 by 12: cut off a square of side 12, then two squares of side 6. The last square has the side $\gcd(18, 12) = 6$.
:::

## Remainders make it faster

When one number is much larger than the other, you subtract the same number many times. Division with remainder does all these subtractions in one step. If $a = q \times b + r$, then subtracting $b$ from $a$ again and again, $q$ times, leaves $r$. So $\gcd(a, b) = \gcd(b, r)$. Repeat until the remainder is 0. The last remainder that is not 0 is the gcd.

::: example ex:gcl-euclid (Euclid's method)
1. $\gcd(84, 126)$: $126 = 1 \times 84 + 42$ and $84 = 2 \times 42 + 0$. So $\gcd(84, 126) = 42$.
2. $\gcd(1071, 462)$: $1071 = 2 \times 462 + 147$, then $462 = 3 \times 147 + 21$, then $147 = 7 \times 21 + 0$. So $\gcd(1071, 462) = 21$.
3. $\gcd(35, 12)$: $35 = 2 \times 12 + 11$, $12 = 1 \times 11 + 1$, $11 = 11 \times 1 + 0$. So the gcd is 1, and 35 and 12 are coprime.
:::

::: example ex:gcl-euclid-non (A non-example)
Leo thinks that $\gcd(a, b)$ is always $a - b$. For 18 and 12 this works by luck: $18 - 12 = 6$. But for 20 and 8, $20 - 8 = 12$, and 12 does not divide 8. The difference is a step of the method, not the answer: $\gcd(20, 8) = \gcd(12, 8) = \gcd(4, 8) = \gcd(4, 4) = 4$.
:::

## A method with remainders

::: example ex:gcl-method-euclid (Simplest form with remainders)
Put $\tfrac{391}{493}$ in simplest form.

Step 1. Divide the larger number by the smaller: $493 = 1 \times 391 + 102$.

Step 2. Divide 391 by the remainder 102: $391 = 3 \times 102 + 85$.

Step 3. Go on: $102 = 1 \times 85 + 17$, and $85 = 5 \times 17 + 0$.

Step 4. The last remainder that is not 0 is 17. So $\gcd(391, 493) = 17$.

Step 5. Divide: $391 \div 17 = 23$ and $493 \div 17 = 29$. So $\tfrac{391}{493} = \tfrac{23}{29}$.
:::

::: pitfall pit:gcl-last-remainder (The answer is not 0)
The method stops when the remainder is 0. But the gcd is the remainder of the step before, the last one that is not 0. In the example above, the gcd is 17, not 0.
:::

::: check chk:gcl-euclids-method
1. Use subtraction to find $\gcd(45, 27)$.
2. Use remainders to find $\gcd(252, 198)$.
3. Use Euclid's method to decide whether 221 and 323 are coprime.
4. Why does the gcd not change when you replace $a$ by $a - b$?
:::
