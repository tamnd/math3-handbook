---
title: The sign of a quotient
---

What is $(-18) \div (-6)$? Ask the multiplication question: "what times $-6$ gives $-18$?". On the number line, a move of $-6$ goes 6 units to the left. How many such moves take you from 0 to $-18$? Three moves, as in @fig:idv-how-many. And $3 \times (-6) = -18$. So $(-18) \div (-6) = 3$, a positive number.

::: figure fig:idv-how-many {fig=s10-idv-how-many width=0.8}
Three moves of $-6$ take 0 to $-18$. So $3 \times (-6) = -18$ and $(-18) \div (-6) = 3$.
:::

The table shows the four quotients of 12 and 3 with all choices of signs. Each quotient is checked by multiplying back.

| Quotient | Value | Check |
| --- | --- | --- |
| $12 \div 3$ | $4$ | $4 \times 3 = 12$ |
| $(-12) \div 3$ | $-4$ | $(-4) \times 3 = -12$ |
| $12 \div (-3)$ | $-4$ | $(-4) \times (-3) = 12$ |
| $(-12) \div (-3)$ | $4$ | $4 \times (-3) = -12$ |

The size is always 4. Only the sign changes. The next theorem shows that this is true for all numbers.

::: theorem thm:idv-sign-rules (The rules for signs in division)
Let $a$ and $b$ be numbers, with $b$ not 0. Then
$$(-a) \div b = -(a \div b), \qquad a \div (-b) = -(a \div b), \qquad (-a) \div (-b) = a \div b.$$
:::

::: proof
Let $c = a \div b$, so $c \times b = a$. We use the rules for signs of Chapter 5.

For the first rule, $(-c) \times b = -(c \times b) = -a$. So $-c$ times $b$ gives $-a$, and by @prop:idv-one-quotient, $(-a) \div b = -c$.

For the second rule, $(-c) \times (-b) = c \times b = a$. So $-c$ times $-b$ gives $a$, and $a \div (-b) = -c$.

For the third rule, $c \times (-b) = -(c \times b) = -a$. So $c$ times $-b$ gives $-a$, and $(-a) \div (-b) = c$.
:::

In words: to divide two numbers, divide their [[absolute-value-as-distance|absolute values]]. The quotient is positive when the two signs are the same, and negative when they are different. These are the same rules as for products. This is no accident: a quotient is a missing factor, so it must fit the rules for products.

::: example ex:idv-sign-rules (Using the rules)
1. $(-18) \div (-6) = 18 \div 6 = 3$.
2. $(-56) \div 8 = -7$ and $56 \div (-8) = -7$.
3. $(-4.8) \div (-1.2) = 4$.
4. $9 \div (-0.5) = -18$.
5. $(-1) \div (-1) = 1$ and $a \div (-1) = -a$ for every number $a$.
:::

::: example ex:idv-sign-rules-non (A non-example)
Leo writes $(-18) \div (-6) = -3$. He says: "Both numbers are negative, so the answer is negative." He checks: $(-3) \times (-6) = 18$. But he needs $-18$. So $-3$ is wrong. Two numbers with the same sign give a positive quotient: $(-18) \div (-6) = 3$.
:::

The fraction bar also means division. So $\tfrac{-12}{3} = (-12) \div 3 = -4$ and $\tfrac{12}{-3} = 12 \div (-3) = -4$. Chapter 9 uses this to write negative fractions in three ways.

## A method for any quotient

::: example ex:idv-method-signs (Dividing two signed numbers)
Find $(-84) \div (-12)$ and $(-84) \div 12$.

Step 1. Fix the sign. In $(-84) \div (-12)$ the signs are the same, so the quotient is positive. In $(-84) \div 12$ the signs are different, so the quotient is negative.

Step 2. Divide the absolute values: $84 \div 12 = 7$.

Step 3. Put the sign and the size together: $(-84) \div (-12) = 7$ and $(-84) \div 12 = -7$.

Step 4. Check by multiplying back: $7 \times (-12) = -84$ and $(-7) \times 12 = -84$.
:::

When products and quotients come together, the same idea works. In $((-6) \times 4) \div (-3)$, first $(-6) \times 4 = -24$, and then $(-24) \div (-3) = 8$. Two of the numbers are negative, so the result is positive.

::: pitfall pit:idv-smaller (Dividing does not always make a number smaller)
For positive numbers, dividing by 3 makes a number smaller: $12 \div 3 = 4$. For a negative number, it does not. $(-12) \div 3 = -4$, and $-4$ is larger than $-12$, because it is to the right of $-12$ on the number line. Dividing by 3 moves a number closer to 0.
:::

::: check chk:idv-sign-of-a-quotient
1. Find $(-42) \div (-7)$, $(-42) \div 7$ and $42 \div (-7)$.
2. Find $(-2.4) \div 0.6$ and $(-2.4) \div (-0.6)$.
3. Use the proof of @thm:idv-sign-rules to explain why $20 \div (-4) = -5$.
4. Find $((-8) \times (-3)) \div (-6)$.
:::
