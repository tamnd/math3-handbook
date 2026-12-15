---
title: Common multiples
---

Go back to the buses of the opening. Bus A leaves every 4 minutes, and bus B every 6 minutes. The times of bus A are the multiples of 4, and the times of bus B are the multiples of 6. @fig:gcl-buses shows both on a line of minutes. The times in both lists are 12, 24, 36, and so on. These are the common multiples of 4 and 6, and the smallest is 12.

::: figure fig:gcl-buses {fig=s10-gcl-buses width=0.85}
Jumps of 4 above the line and jumps of 6 under it. They meet at 12, 24 and 36, the common multiples of 4 and 6.
:::

::: definition def:gcl-lcm (Least common multiple) {lean="none: the school definition as the smallest common multiple; Mathlib defines Nat.lcm a b as a * b / Nat.gcd a b and proves Nat.lcm_dvd"}
A common multiple of two numbers is a number that both divide. The **least common multiple** of two numbers $a$ and $b$ is the smallest of their common multiples that is larger than 0. We write it $\operatorname{lcm}(a, b)$.
:::

So $\operatorname{lcm}(4, 6) = 12$. The product $a \times b$ is always a common multiple, so the least common multiple is never larger than $a \times b$. But it can be smaller: $4 \times 6 = 24$, and $\operatorname{lcm}(4, 6) = 12$.

In @fig:gcl-buses, all the common multiples 12, 24 and 36 are multiples of 12. This is no accident.

::: proposition prop:gcl-multiples-of-lcm (Every common multiple is a multiple of the lcm)
Let $L = \operatorname{lcm}(a, b)$. Every common multiple of $a$ and $b$ is a multiple of $L$.
:::

::: proof
Let $m$ be a common multiple of $a$ and $b$. Divide $m$ by $L$ with remainder: $m = q \times L + r$, where the remainder $r$ is smaller than $L$. Both $m$ and $q \times L$ are multiples of $a$, so their difference $r$ is a multiple of $a$ too. In the same way, $r$ is a multiple of $b$. If $r$ were larger than 0, it would be a common multiple smaller than $L$. This is not possible. So $r = 0$, and $m = q \times L$ is a multiple of $L$.
:::

::: example ex:gcl-lcm (Least common multiples)
1. $\operatorname{lcm}(4, 6) = 12$.
2. $\operatorname{lcm}(12, 18) = 36$: the multiples of 18 are 18, 36, 54, ..., and 36 is the first that 12 divides.
3. $\operatorname{lcm}(5, 7) = 35$. For coprime numbers, the least common multiple is the product.
4. $\operatorname{lcm}(6, 18) = 18$, because 6 divides 18.
5. $\operatorname{lcm}(8, 12) = 24$.
:::

::: example ex:gcl-lcm-non (A non-example)
Mia says that the least common multiple of 12 and 18 is $12 \times 18 = 216$. It is true that 216 is a common multiple. But 36 is a smaller one, so 216 is not the least. The product is the least common multiple only when the two numbers are coprime.
:::

## Common denominators

To add $\tfrac{1}{4} + \tfrac{1}{6}$, write both fractions with one denominator. Any common multiple of 4 and 6 will do, but the least, 12, keeps the numbers small: $\tfrac{1}{4} + \tfrac{1}{6} = \tfrac{3}{12} + \tfrac{2}{12} = \tfrac{5}{12}$.

::: example ex:gcl-method-denominator (Adding with the least common denominator)
Find $\tfrac{5}{12} + \tfrac{7}{18}$.

Step 1. Find $\operatorname{lcm}(12, 18)$. The multiples of 18 are 18, 36, ..., and 12 divides 36. So the common denominator is 36.

Step 2. Write each fraction with the denominator 36: $\tfrac{5}{12} = \tfrac{15}{36}$, because $36 \div 12 = 3$. And $\tfrac{7}{18} = \tfrac{14}{36}$, because $36 \div 18 = 2$.

Step 3. Add the numerators: $\tfrac{15}{36} + \tfrac{14}{36} = \tfrac{29}{36}$.

Step 4. Check the simplest form: 29 is prime and does not divide 36, so $\tfrac{29}{36}$ is in simplest form.
:::

::: pitfall pit:gcl-mix-up (Divisor or multiple?)
The greatest common divisor is never larger than the smaller number. The least common multiple is never smaller than the larger number. For 12 and 18, $\gcd = 6$ and $\operatorname{lcm} = 36$. If your answer breaks these rules, you have mixed up the two ideas. Tiles that fit both sides need a divisor. Times that come together need a multiple.
:::

::: check chk:gcl-common-multiples
1. List the first three common multiples of 6 and 8, and find $\operatorname{lcm}(6, 8)$.
2. Find $\operatorname{lcm}(9, 12)$ and $\operatorname{lcm}(7, 9)$.
3. Find $\tfrac{3}{8} + \tfrac{5}{12}$ with the least common denominator.
4. One light flashes every 10 seconds and another every 15 seconds. They flash together now. When do they next flash together?
:::
