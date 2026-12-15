---
title: Powers of negative numbers
---

The [[base-of-power|base]] of a power can be negative. Then $(-2)^{2} = (-2) \times (-2) = 4$ and $(-2)^{3} = (-2) \times (-2) \times (-2) = -8$. Multiply by $-2$ once more and you get $16$, then $-32$. @fig:pwr-negative shows these powers on the number line. Each new factor $-2$ doubles the distance from 0 and sends the number to the other side. So the signs take turns: negative, positive, negative, positive.

::: figure fig:pwr-negative {fig=s10-pwr-negative width=0.95}
The powers $(-2)^{1} = -2$, $(-2)^{2} = 4$, $(-2)^{3} = -8$ and $(-2)^{4} = 16$. Each arc multiplies by $-2$ and crosses 0.
:::

::: proposition prop:pwr-sign (The sign of a power of a negative number)
Let $a$ be a negative number and $n \ge 1$ a whole number. If $n$ is even, then $a^{n}$ is positive. If $n$ is odd, then $a^{n}$ is negative. In both cases $\lvert a^{n} \rvert = \lvert a \rvert^{n}$.
:::

::: proof
The power $a^{n}$ is a product of $n$ factors, and all of them are negative. In Chapter 5 we saw that a product is positive when the count of its negative factors is even, and negative when that count is odd. Here the count is $n$. The absolute value of a product is the product of the absolute values, so $\lvert a^{n} \rvert$ is the product of $n$ factors $\lvert a \rvert$, which is $\lvert a \rvert^{n}$.
:::

The powers of $-1$ are the simplest case. They are $-1, 1, -1, 1, \ldots$, so $(-1)^{n} = 1$ for even $n$, and $(-1)^{n} = -1$ for odd $n$. For example, $(-1)^{100} = 1$ and $(-1)^{101} = -1$.

::: example ex:pwr-negative (Powers of negative numbers and fractions)
1. $(-3)^{2} = 9$: the exponent 2 is even.
2. $(-3)^{3} = -27$: the exponent 3 is odd.
3. $(-10)^{4} = 10{,}000$ and $(-10)^{5} = -100{,}000$.
4. $(-\tfrac{1}{2})^{3} = -\tfrac{1}{8}$, and $(-\tfrac{2}{3})^{2} = \tfrac{4}{9}$.
5. $(-0.1)^{2} = 0.01$ and $(-0.1)^{3} = -0.001$.
:::

For fractions there is a short rule. The product $\tfrac{a}{b} \times \tfrac{a}{b} \times \cdots$ with $n$ factors is $\tfrac{a \times a \times \cdots}{b \times b \times \cdots}$, by the rule for multiplying fractions in Chapter 9. So $(\tfrac{a}{b})^{n} = \tfrac{a^{n}}{b^{n}}$. For example, $(\tfrac{2}{3})^{3} = \tfrac{8}{27}$.

::: example ex:pwr-negative-non (A non-example)
Leo says that $(-2)^{4} = -16$, because "the base is negative, so the power is negative". But the exponent 4 is even. The product $(-2) \times (-2) \times (-2) \times (-2)$ has four negative factors, so it is positive: $(-2)^{4} = 16$. A negative base gives a negative power only when the exponent is odd.
:::

## A method for a power of a negative fraction

::: example ex:pwr-method-negative (A power of a negative fraction)
Find $(-\tfrac{3}{2})^{5}$.

Step 1. Fix the sign. The base is negative and the exponent 5 is odd, so the power is negative.

Step 2. Find the power of the absolute value: $(\tfrac{3}{2})^{5} = \tfrac{3^{5}}{2^{5}}$.

Step 3. Compute: $3^{5} = 243$ and $2^{5} = 32$.

Step 4. So $(-\tfrac{3}{2})^{5} = -\tfrac{243}{32} = -7\tfrac{19}{32}$.
:::

::: pitfall pit:pwr-square-sign (A square is never negative)
The square of a positive number is positive, and the square of a negative number is also positive. The square of 0 is 0. So no rational number has a negative square. If you find $a^{2} = -9$ in your work, look for an error in the signs.
:::

::: check chk:pwr-powers-of-negative-numbers
1. Find $(-5)^{2}$, $(-5)^{3}$ and $(-1)^{7}$.
2. Without computing, decide the sign of $(-7)^{12}$ and of $(-\tfrac{1}{3})^{9}$.
3. Find $(-\tfrac{3}{4})^{2}$ and $(-0.2)^{3}$.
4. Which numbers have the square 49?
:::
