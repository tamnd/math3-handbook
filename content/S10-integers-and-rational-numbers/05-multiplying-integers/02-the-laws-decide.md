---
title: The laws decide
---

What is $(-4) \times 3$? As a repeated addition, it would be "$3$ added $-4$ times". But you cannot add a number $-4$ times. Repeated addition needs a whole number of terms. So for a negative first factor we need another way to decide what the product is. The laws of arithmetic give that way.

## Keep the laws

In the earlier books, multiplication has these laws for all whole numbers, fractions and decimals:

- the commutative law, $a \times b = b \times a$;
- the associative law, $(a \times b) \times c = a \times (b \times c)$;
- the distributive law, $a \times (b + c) = a \times b + a \times c$;
- the rule of 1, $1 \times a = a$.

These laws are the reason why calculations with brackets, long multiplication and mental tricks work. We want them to hold for negative numbers too. So we make an agreement.

::: remark rem:imu-keep-laws (The agreement)
The products of negative numbers are chosen so that the commutative, associative and distributive laws and the rule of 1 hold for all numbers, positive, negative and 0.
:::

The rest of this chapter shows that this agreement leaves no choice. Each product has only one value that keeps the laws.

## A negative number times a positive number

By the commutative law, $(-4) \times 3 = 3 \times (-4)$. The right side is a repeated addition, and it is $-12$. So $(-4) \times 3 = -12$. In the same way, $(-6) \times 7 = 7 \times (-6) = -42$.

## Zero times any number

The rule $0 \times a = 0$ is true for whole numbers. Is it still true when $a$ is negative? The distributive law says yes.

::: proposition prop:imu-zero (Zero times any number)
For every number $a$,
$$0 \times a = 0.$$
:::

::: proof
Since $0 + 0 = 0$, the distributive law gives $0 \times a = (0 + 0) \times a = 0 \times a + 0 \times a$. Call the number $0 \times a$ by the name $p$. Then $p = p + p$. Add $-p$ to both sides. On the left you get $p + (-p) = 0$. On the right you get $p + p + (-p) = p$. So $0 = p$, which means $0 \times a = 0$.
:::

## Minus one times a number

Multiplying by $-1$ turns a number into its [[opposite-number|opposite]]. On the number line, it takes each number to its mirror image in 0, as in @fig:imu-mirror.

::: figure fig:imu-mirror {fig=s10-imu-mirror width=1}
Multiplying by $-1$ gives the opposite. The arrow above the line takes 3 to $(-1) \times 3 = -3$. The arrow below the line takes $-2$ to $(-1) \times (-2) = 2$.
:::

::: proposition prop:imu-minus-one (Minus one times a number)
For every number $a$,
$$(-1) \times a = -a.$$
:::

::: proof
Look at the sum $a + (-1) \times a$. By the rule of 1, $a = 1 \times a$. By the distributive law, $1 \times a + (-1) \times a = (1 + (-1)) \times a$. This is $0 \times a$, which is 0 by @prop:imu-zero. So $(-1) \times a$ is a number that adds with $a$ to 0. By Chapter 3, only one number does that, and it is $-a$. So $(-1) \times a = -a$.
:::

For a positive number $a$, this agrees with what we know: $(-1) \times 5 = 5 \times (-1) = -5$. For a negative number $a$ it says something new. For example, $(-1) \times (-5) = -(-5) = 5$. The next section looks at this more closely.

::: example ex:imu-laws (Products from the laws)
1. $(-4) \times 3 = 3 \times (-4) = -12$, by the commutative law.
2. $(-9) \times 6 = 6 \times (-9) = -54$.
3. $0 \times (-8) = 0$, by @prop:imu-zero.
4. $(-1) \times 7 = -7$ and $(-1) \times 0.25 = -0.25$, by @prop:imu-minus-one.
5. $(-2.5) \times 4 = 4 \times (-2.5) = -10$.
:::

::: example ex:imu-laws-non (A non-example)
Leo writes $0 \times (-8) = -8$. He thinks that a product with a negative factor must be negative. But zero groups of anything are nothing, and the proof of @prop:imu-zero works for every number. So $0 \times (-8) = 0$. The number 0 is neither positive nor negative, and a product with the factor 0 is 0.
:::

## A method for a negative first factor

::: example ex:imu-method (A negative number times a positive number)
Find $(-15) \times 6$, and check the answer with the distributive law.

Step 1. Use the commutative law: $(-15) \times 6 = 6 \times (-15)$.

Step 2. Use @prop:imu-whole-times-negative: $6 \times (-15) = -(6 \times 15) = -90$.

Step 3. Check. By the distributive law, $(-15) \times 6 + 15 \times 6 = ((-15) + 15) \times 6 = 0 \times 6 = 0$. So $(-15) \times 6$ is the opposite of $15 \times 6 = 90$. That is $-90$, as in Step 2.
:::

::: pitfall pit:imu-repeated (Repeated addition needs a whole number)
Do not read $(-4) \times 3$ as "3 added $-4$ times". Repeated addition works only when the number of terms is a whole number. For a negative first factor, change the order with the commutative law, or use the rules of the next section.
:::

::: check chk:imu-the-laws-decide
1. Find $(-7) \times 8$ and $(-11) \times 3$.
2. Find $0 \times (-15)$, $(-1) \times 13$ and $(-1) \times (-13)$.
3. In the proof of @prop:imu-zero, which law did we use, and where?
4. Use the distributive law to find $(-3) \times 4 + (-3) \times 6$ in two ways.
:::
