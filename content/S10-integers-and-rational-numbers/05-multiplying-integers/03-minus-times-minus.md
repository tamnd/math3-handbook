---
title: Minus times minus
---

Now the main question: what is $(-3) \times (-4)$? Repeated addition cannot answer it, and the commutative law does not help, because both factors are negative. First look at a pattern. In the table, the second factor goes down by 1 in each row, and the product goes up by 3.

| Product | Value |
| --- | --- |
| $(-3) \times 3$ | $-9$ |
| $(-3) \times 2$ | $-6$ |
| $(-3) \times 1$ | $-3$ |
| $(-3) \times 0$ | $0$ |
| $(-3) \times (-1)$ | $?$ |
| $(-3) \times (-2)$ | $?$ |

If the pattern goes on, the next values are 3 and 6. The tank of the opening gives the same kind of answer: $(-3) \times (-4) = 12$. But a pattern is not a proof. Why must the pattern go on? The proof comes from the distributive law.

## The proof

::: theorem thm:imu-minus-one-squared (Minus one times minus one)
$$(-1) \times (-1) = 1.$$
:::

::: proof
By @prop:imu-zero and the commutative law, $(-1) \times 0 = 0$. Write 0 as $1 + (-1)$. Then
$$0 = (-1) \times (1 + (-1)) = (-1) \times 1 + (-1) \times (-1),$$
by the distributive law. By the rule of 1, $(-1) \times 1 = -1$. So $0 = -1 + (-1) \times (-1)$. This says that $(-1) \times (-1)$ is a number that adds with $-1$ to 0. Only one number does that, the opposite of $-1$, which is 1. So $(-1) \times (-1) = 1$.
:::

The proof uses only the laws and the rules of Chapter 3. So if the laws are to hold for negative numbers, there is no choice: $(-1) \times (-1)$ must be 1. With this, all products of signed numbers follow.

::: theorem thm:imu-sign-rules (The rules for signs)
For all numbers $a$ and $b$,
$$(-a) \times b = -(a \times b), \qquad a \times (-b) = -(a \times b), \qquad (-a) \times (-b) = a \times b.$$
:::

::: proof
By @prop:imu-minus-one, $-a = (-1) \times a$ and $-b = (-1) \times b$. For the first rule, $(-a) \times b = ((-1) \times a) \times b = (-1) \times (a \times b)$ by the associative law, and this is $-(a \times b)$ by @prop:imu-minus-one. The second rule follows from the first by the commutative law. For the third rule, the commutative and associative laws let us collect the two factors $-1$:
$$(-a) \times (-b) = ((-1) \times a) \times ((-1) \times b) = ((-1) \times (-1)) \times (a \times b) = 1 \times (a \times b) = a \times b.$$
The last steps use @thm:imu-minus-one-squared and the rule of 1.
:::

In words: to multiply two numbers, multiply their [[absolute-value-as-distance|absolute values]]. The product is positive when the two signs are the same, and negative when they are different. @fig:imu-grid shows the products of the numbers from $-3$ to 3. The negative products fill two corners, where the signs of the factors are different.

::: figure fig:imu-grid {fig=s10-imu-grid width=0.65}
The products $a \times b$ for $a$ and $b$ from $-3$ to 3. The shaded cells have negative products. They are in the two corners where one factor is negative and the other is positive.
:::

::: example ex:imu-sign-rules (Using the rules)
1. $(-2) \times (-5) = 2 \times 5 = 10$.
2. $(-4) \times (-6) = 24$.
3. $(-4) \times 3 = -12$ and $4 \times (-3) = -12$.
4. $(-1.5) \times (-4) = 6$.
5. $(-\tfrac{2}{3}) \times \tfrac{3}{4} = -\tfrac{6}{12} = -\tfrac{1}{2}$.
:::

::: example ex:imu-sign-rules-non (A non-example)
Leo writes $(-2) \times (-5) = -10$. He says: "Same signs, keep the sign." But that is the rule for adding: $-2 + (-5) = -7$. For multiplying, two factors with the same sign give a positive product. So $(-2) \times (-5) = 10$.
:::

## A method for any product of two numbers

::: example ex:imu-method-two (Multiplying two signed numbers)
Find $(-12) \times (-15)$ and $(-12) \times 15$.

Step 1. Fix the sign. In $(-12) \times (-15)$ the signs are the same, so the product is positive. In $(-12) \times 15$ the signs are different, so the product is negative.

Step 2. Multiply the absolute values: $12 \times 15 = 180$.

Step 3. Put the sign and the size together: $(-12) \times (-15) = 180$ and $(-12) \times 15 = -180$.

Step 4. Check with the distributive law: $(-12) \times (-15) + (-12) \times 15 = (-12) \times 0 = 0$. The two products are opposites, as they must be.
:::

::: pitfall pit:imu-addition-rule (Rules for adding are not rules for multiplying)
For adding, $-2 + (-5)$ keeps the sign and is $-7$. For multiplying, $(-2) \times (-5)$ is positive and is 10. Before you use a rule, say aloud which operation it is for.
:::

::: check chk:imu-minus-times-minus
1. Find $(-6) \times (-7)$, $(-6) \times 7$ and $6 \times (-7)$.
2. Find $(-0.5) \times (-12)$ and $(-\tfrac{1}{2}) \times (-\tfrac{2}{5})$.
3. Complete the table at the start of this section, and check it with the rules.
4. In the proof of @thm:imu-minus-one-squared, why can we write 0 as $1 + (-1)$?
:::
