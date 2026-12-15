---
title: The order of operations
---

Back to the question of the opening: is $2 + 3 \times 4$ equal to 20 or to 14? Think of a shop. You buy 2 pens at 1 each and 3 boxes at 4 each. The total is $2 + 3 \times 4$, and every shopkeeper finds 14: the 3 boxes cost 12 together, and then the pens add 2. A product is one amount, so we work it out before we add. Mathematics agrees on this, and on a few more rules.

::: definition def:pwr-order (The order of operations) {lean="none: a convention of school notation for reading expressions; in Lean the parser fixes the precedence of + and * and ^, and Mathlib gives each expression a tree"}
To find the value of an expression, work in this order:

1. Work out the inside of each pair of brackets first.
2. Then work out the powers.
3. Then multiply and divide, from left to right.
4. Last, add and subtract, from left to right.
:::

@fig:pwr-levels shows the four steps. The order is a convention, an agreement between all people who write mathematics. With it, each expression has exactly one value, and a reader gets the same number as the writer. Brackets come first so that a writer can always force a different order: $(2 + 3) \times 4 = 20$.

::: figure fig:pwr-levels {fig=s10-pwr-levels width=0.75}
The order of operations, from the top. Within steps 3 and 4, work from left to right.
:::

::: example ex:pwr-order (Using the order)
1. $2 + 3 \times 4 = 2 + 12 = 14$.
2. $20 - 4 \times 3 + 2 = 20 - 12 + 2 = 8 + 2 = 10$.
3. $2 \times 3^{2} = 2 \times 9 = 18$. The power comes first, so this is not $6^{2} = 36$.
4. $12 \div 3 \times 2 = 4 \times 2 = 8$. Multiply and divide from left to right.
5. $(-4) + 6 \div (-2) = (-4) + (-3) = -7$.
:::

::: example ex:pwr-order-non (A non-example)
Leo writes $12 \div 3 \times 2 = 12 \div 6 = 2$. He multiplies first because "multiplication comes before division". But multiplication and division are on the same step, and they go from left to right. So $12 \div 3 = 4$ comes first, and $4 \times 2 = 8$. In the same way, $10 - 4 + 3 = 9$, not $10 - 7 = 3$.
:::

## A minus sign in front of a power

What is $-3^{2}$? A minus sign in front of a number takes its opposite, and the opposite of a number is the number times $-1$, as Chapter 5 showed. So the minus sign is a multiplication in disguise, and the power comes before it.

::: proposition prop:pwr-minus-power (A minus sign in front of a power)
For every number $a$ and every whole number $n \ge 1$, $-a^{n} = (-1) \times a^{n}$, the opposite of $a^{n}$. In particular, $-a^{2}$ is never positive, while $(-a)^{2} = a^{2}$.
:::

::: proof
By Chapter 5, $-b = (-1) \times b$ for every number $b$. In $-a^{n}$ the operations are a power and a multiplication by $-1$. The power comes first, so $-a^{n} = (-1) \times a^{n}$. The square $a^{2}$ is never negative, so its opposite $-a^{2}$ is never positive. In $(-a)^{2}$ the brackets come first, and $(-a) \times (-a) = a \times a = a^{2}$.
:::

So $-3^{2} = -9$, but $(-3)^{2} = 9$. The brackets decide whether the base is $3$ or $-3$.

## A method for a long expression

::: example ex:pwr-method-order (Working in order)
Find $5 + 2 \times (-3)^{2} - 8 \div 4$.

Step 1. Brackets: the bracket holds only $-3$, so there is nothing to work out inside it.

Step 2. Powers: $(-3)^{2} = 9$. The expression is now $5 + 2 \times 9 - 8 \div 4$.

Step 3. Multiply and divide, from left to right: $2 \times 9 = 18$ and $8 \div 4 = 2$. The expression is now $5 + 18 - 2$.

Step 4. Add and subtract, from left to right: $5 + 18 = 23$ and $23 - 2 = 21$. So the value is 21.
:::

::: pitfall pit:pwr-minus-square (Minus three squared)
$-3^{2} = -9$, because the square is taken before the minus sign. To square $-3$, write the brackets: $(-3)^{2} = 9$. Many people, and some calculators, read $-3^{2}$ in different ways, so write the brackets when you mean $(-3)^{2}$.
:::

::: check chk:pwr-order-of-operations
1. Find $18 - 6 \times 2$ and $(18 - 6) \times 2$.
2. Find $3 \times 2^{3}$ and $(3 \times 2)^{3}$.
3. Find $-4^{2}$, $(-4)^{2}$ and $-(-4)^{2}$.
4. Find $24 \div 4 \div 2$ and $24 \div (4 \div 2)$.
:::
