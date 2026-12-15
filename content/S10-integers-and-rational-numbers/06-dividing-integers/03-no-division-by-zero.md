---
title: No division by zero
---

Type $5 \div 0$ into a calculator. The calculator shows an error, or the letter E. Most people learn at school that "you cannot divide by 0". But why not? The definition of a quotient gives the answer. To find $5 \div 0$, ask "what times 0 gives 5?". By Chapter 5, every number times 0 is 0. So no number times 0 gives 5, as @fig:idv-zero shows.

::: figure fig:idv-zero {fig=s10-idv-zero width=0.8}
Multiplying by 0 sends every number to 0. No arrow reaches 5, so no number $c$ has $c \times 0 = 5$.
:::

::: proposition prop:idv-no-zero (No quotient by zero)
Let $a$ be a number that is not 0. Then no number $c$ has $c \times 0 = a$. So $a \div 0$ has no value.
:::

::: proof
For every number $c$, $c \times 0 = 0$, by Chapter 5. Since $a$ is not 0, $c \times 0$ is never equal to $a$. So no number fits the definition of $a \div 0$.
:::

What about $0 \div 0$? Ask "what times 0 gives 0?". Now the problem is the other way round. Every number fits: $3 \times 0 = 0$, $(-7) \times 0 = 0$, and $1 \times 0 = 0$. A quotient must be one number, but here no single number is better than the others. So $0 \div 0$ has no value either.

::: proposition prop:idv-zero-over-zero (Every number fits 0 times c = 0)
For every number $c$, $c \times 0 = 0$. So the question "what times 0 gives 0?" has no single answer, and $0 \div 0$ has no value.
:::

::: proof
The first sentence is the rule $c \times 0 = 0$ from Chapter 5. So the numbers 1 and 2 both fit the question, and they are different. A quotient is the one number that fits, so there is no quotient.
:::

So we never divide by 0. This is why the definition of $a \div b$ says "with $b$ not 0". But dividing 0 by another number is fine: $0 \div (-6) = 0$, because $0 \times (-6) = 0$.

::: example ex:idv-zero (Quotients with 0)
1. $0 \div 8 = 0$ and $0 \div (-8) = 0$.
2. $(-8) \div 0$ has no value.
3. $0 \div 0$ has no value.
4. $(-8) \div (4 + (-4))$ has no value, because $4 + (-4) = 0$.
:::

::: example ex:idv-zero-non (A non-example)
Mia writes $5 \div 0 = 0$. She checks: $0 \times 0 = 0$, not 5. So 0 is not the quotient. Ben writes $5 \div 0 = 5$. He checks: $5 \times 0 = 0$, not 5. No number passes the check, so $5 \div 0$ has no value.
:::

## Dividing by numbers close to 0

Why not choose a huge number as the value of $1 \div 0$? Look at what happens when the divisor comes close to 0. The table shows 1 divided by small positive and small negative numbers.

| Divisor | $0.1$ | $0.01$ | $0.001$ | $-0.001$ | $-0.01$ | $-0.1$ |
| --- | --- | --- | --- | --- | --- | --- |
| $1 \div$ divisor | $10$ | $100$ | $1{,}000$ | $-1{,}000$ | $-100$ | $-10$ |

From the right side of 0, the quotients grow larger with no limit. From the left side, they are negative and their sizes grow with no limit. No number can be the value of $1 \div 0$. Even the idea "a huge number" does not work, because the sign is different on the two sides.

::: example ex:idv-method-zero (Does the quotient have a value?)
Decide whether $(-6) \div (2 - 2)$ and $(2 - 2) \div (-6)$ have a value.

Step 1. Work out the numbers in the brackets first: $2 - 2 = 0$.

Step 2. Look at the divisor of each quotient. In $(-6) \div (2 - 2)$ the divisor is 0. In $(2 - 2) \div (-6)$ the divisor is $-6$.

Step 3. A divisor of 0 gives no value. So $(-6) \div (2 - 2)$ has no value.

Step 4. The other quotient is $0 \div (-6) = 0$. Check: $0 \times (-6) = 0$.
:::

::: pitfall pit:idv-hidden-zero (A divisor can be 0 in disguise)
The divisor $5 + (-5)$, or $3 - 3$, or $(-2) \times 0$, is 0. Before you divide by an expression, work out its value. If it is 0, the quotient has no value.
:::

::: check chk:idv-no-division-by-zero
1. Which of these have a value: $0 \div (-3)$, $(-3) \div 0$, $0 \div 0$?
2. Explain with a multiplication why $(-4) \div 0$ has no value.
3. Find $1 \div (-0.001)$ and $1 \div 0.001$.
4. Does $10 \div (7 + (-7))$ have a value? Explain.
:::
