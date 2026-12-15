---
title: What a power is
---

The cells of the opening double every hour. After 5 hours their number is $2 \times 2 \times 2 \times 2 \times 2$, a product of five factors that are all 2. A row of equal factors is long to write and easy to miscount. So we write the factor once, and we write the count of the factors small and high on its right.

::: definition def:pwr-power (Power, base and exponent) {lean="none: the school definition as a repeated product for a whole exponent of at least 1; Mathlib defines Monoid.npow by recursion, with pow_succ"}
Let $a$ be a number and $n$ a whole number with $n \ge 1$. The **power** $a^{n}$ is the product of $n$ factors, each equal to $a$:
$$a^{n} = a \times a \times \cdots \times a \quad (n \text{ factors}).$$
The number $a$ is the **base** of the power, and $n$ is the **exponent**. For $n = 1$ the product has one factor, so $a^{1} = a$.
:::

We read $2^{5}$ as "2 to the power 5" or "2 to the 5". A power with the exponent 2 is a square, and a power with the exponent 3 is a cube. The names come from geometry, as @fig:pwr-square-cube shows. A square of side 4 has $4^{2} = 16$ unit squares, and a cube of edge 2 has $2^{3} = 8$ unit cubes.

::: figure fig:pwr-square-cube {fig=s10-pwr-square-cube width=0.6}
Left: a square of side 4 holds $4 \times 4 = 4^{2} = 16$ unit squares. Right: a cube of edge 2 holds $2 \times 2 \times 2 = 2^{3} = 8$ unit cubes.
:::

::: example ex:pwr-power (Powers)
1. $2^{5} = 2 \times 2 \times 2 \times 2 \times 2 = 32$. The base is 2 and the exponent is 5.
2. $5^{2} = 5 \times 5 = 25$, "5 squared".
3. $3^{4} = 3 \times 3 \times 3 \times 3 = 81$.
4. $1^{7} = 1$: every power of 1 is 1.
5. $0^{3} = 0 \times 0 \times 0 = 0$.
6. $(\tfrac{1}{2})^{3} = \tfrac{1}{2} \times \tfrac{1}{2} \times \tfrac{1}{2} = \tfrac{1}{8}$.
:::

::: example ex:pwr-power-non (A non-example)
Leo writes $2^{5} = 10$. He multiplies the base by the exponent. But $2 \times 5$ is the sum of five 2s, and $2^{5}$ is the product of five 2s. The product is $2 \times 2 \times 2 \times 2 \times 2 = 32$, not 10.
:::

## Powers of 10

The powers of 10 are easy to write: $10^{1} = 10$, $10^{2} = 100$, $10^{3} = 1000$, and $10^{6}$ is one million. We use them for large measures. A kilometre is $10^{3}$ metres, and a square kilometre is $10^{6}$ square metres.

::: proposition prop:pwr-ten (Powers of 10)
For every whole number $n \ge 1$, the number $10^{n}$ is written as the digit 1 followed by $n$ zeros. For whole numbers $m$ and $n$ of at least 1, $10^{m} \times 10^{n} = 10^{m + n}$.
:::

::: proof
To multiply a whole number by 10, write a 0 at its end. The power $10^{n}$ starts with 1 and multiplies by 10 a total of $n$ times, so it writes $n$ zeros after the 1. For the second part, $10^{m} \times 10^{n}$ is a product of $m$ factors 10 and then $n$ more factors 10. That is $m + n$ factors 10 in all, which is $10^{m + n}$.
:::

The same count works for every base: $a^{m} \times a^{n} = a^{m + n}$, because $m$ factors $a$ and $n$ factors $a$ make $m + n$ factors $a$. For example, $2^{3} \times 2^{2} = 2^{5} = 32$. S15 studies this rule and the other rules for exponents.

## A method for computing a power

::: example ex:pwr-method-power (Computing a power step by step)
Find $3^{5}$ without a calculator.

Step 1. Write the product: $3^{5} = 3 \times 3 \times 3 \times 3 \times 3$.

Step 2. Multiply from the left, one factor at a time: $3 \times 3 = 9$, then $9 \times 3 = 27$, then $27 \times 3 = 81$.

Step 3. Multiply by the last factor: $81 \times 3 = 243$.

Step 4. Count the factors to check: you multiplied by 3 four times after the first 3, so there are five factors. So $3^{5} = 243$.
:::

Each power is the one before it times the base: $3^{5} = 3^{4} \times 3$. So a table of powers grows fast. The powers of 2 are 2, 4, 8, 16, 32, 64, 128, 256, 512 and 1024.

::: pitfall pit:pwr-swap (The base and the exponent do not swap)
$2^{3} = 8$ but $3^{2} = 9$. In a power, the base and the exponent have different jobs, so you cannot swap them. The one exception among small numbers is $2^{4} = 16 = 4^{2}$.
:::

::: check chk:pwr-what-a-power-is
1. Write as a power: $7 \times 7 \times 7$, and $\tfrac{2}{3} \times \tfrac{2}{3}$.
2. Find $2^{6}$, $4^{3}$ and $10^{5}$.
3. Name the base and the exponent of $9^{4}$.
4. Which is larger: $2^{10}$ or $10^{3}$?
:::
