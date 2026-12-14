---
title: Taking out a factor
---

A rectangle has the area $4x + 12$, and one side is $4$. How long is the other side? @fig:lik-factor-area shows the rectangle in two parts, of areas $4x$ and $12$. The part of area $4x$ has height $4$, so its width is $x$. The part of area $12$ has height $4$, so its width is $3$. The other side is $x + 3$, and $4x + 12 = 4(x + 3)$.

::: figure fig:lik-factor-area {fig=s11-lik-factor-area width=0.75}
An area model read backwards. In (a) we know the height $4$ and the areas $4x$ and $12$. In (b) each width is the area divided by $4$, so the rectangle is $4$ by $x + 3$.
:::

This is the distributive law read from right to left: $ab + ac = a(b + c)$. A factor that is in every term comes out in front of a bracket.

::: definition def:lik-factorize (Factorize) {lean="none: the name of a step of work, not a statement"}
A **common factor** of the terms of a sum is a number or a letter that is a factor of each term. To **factorize** a sum is to write it as a product. Here we factorize by taking out a common factor: $ab + ac = a(b + c)$.
:::

::: example ex:lik-factor (Take out a common factor)
Factorize $6a - 9$.

Step 1. Find a common factor of the terms: $6a = 3 \cdot 2a$ and $9 = 3 \cdot 3$, so $3$ is a common factor.

Step 2. Write each term as $3$ times a part: $6a - 9 = 3 \cdot 2a - 3 \cdot 3$.

Step 3. Use the distributive law from right to left: $3 \cdot 2a - 3 \cdot 3 = 3(2a - 3)$.

Step 4. Check by expanding: $3(2a - 3) = 6a - 9$.
:::

The same steps work when the common factor is a letter:

$$
\begin{aligned} x^2 + 3x &= x \cdot x + x \cdot 3 && \text{each term is } x \text{ times a part} \\ &= x(x + 3) && \text{take out } x \end{aligned}
$$

## The largest common factor

The terms of $12x + 18$ have many common factors: $2$, $3$ and $6$. Each one gives a product:

$$
12x + 18 = 2(6x + 9) = 3(4x + 6) = 6(2x + 3)
$$

All three are right, but in $2(6x + 9)$ the bracket still has the common factor $3$. Take out the largest common factor, here $6$. Then no common factor is left in the bracket, except $1$ and $-1$.

Not every sum has a common factor. The terms of $4x + 7$ have only the common factors $1$ and $-1$, because $7$ is not a multiple of $2$ and $4x$ has no factor $7$. Taking out $1$ gives $1 \cdot (4x + 7)$, which changes nothing. So $4x + 7$ is a sum that we leave as it is.

::: pitfall pit:lik-lost-one (5x + 5 is 5(x + 1), not 5x)
When you take $5$ out of the term $5$, the part $1$ is left, because $5 = 5 \cdot 1$. So $5x + 5 = 5(x + 1)$. If you write $5x$ or $5(x)$, the term $5$ is lost: for $x = 2$, $5x + 5 = 15$, but $5x = 10$. Expand your result to check it.
:::

Taking out a factor also helps with sums of numbers. In $37 \cdot 4 + 37 \cdot 6$ the factor $37$ is common, so the sum is $37(4 + 6) = 37 \cdot 10 = 370$.

::: check chk:lik-factor
1. Factorize $7x + 14$.
2. Factorize $10a - 15$ with the largest common factor.
3. Factorize $y^2 - 4y$.
4. Work out $23 \cdot 8 + 23 \cdot 2$ in your head.
:::
