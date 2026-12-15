---
title: Many factors
---

What is the sign of $(-1) \times (-1) \times (-1)$? Multiply from the left. The first two factors give 1, and $1 \times (-1) = -1$. With a fourth factor $-1$, the product is 1 again. Each factor $-1$ changes the sign. For products of many factors, counting the negative factors is enough to find the sign.

## Counting the negative factors

@fig:imu-running shows the product $(-2) \times 3 \times (-1) \times (-4)$, worked from left to right. After each negative factor the sign of the product changes. After each positive factor it stays the same.

::: figure fig:imu-running {fig=s10-imu-running width=1}
The product $(-2) \times 3 \times (-1) \times (-4)$ from left to right. The products so far are $-2$, $-6$, 6 and $-24$. The shaded boxes hold negative numbers. The three negative factors make the product negative.
:::

::: proposition prop:imu-count (The sign of a product)
In a product of several numbers:

1. if one of the factors is 0, the product is 0;
2. if no factor is 0, the product is positive when the number of negative factors is even, and negative when it is odd.
:::

::: proof
By the associative law, we can multiply from left to right, one factor at a time. For part 1, the products so far reach the factor 0 at some step. The product at that step is a number times 0, which is 0 by @prop:imu-zero and the commutative law. After that, each step multiplies 0 by a number and gives 0. For part 2, start with the first factor. By @thm:imu-sign-rules, multiplying by a positive factor keeps the sign, and multiplying by a negative factor changes it. The sign starts as positive before any factor, and it changes once for each negative factor. After an even number of changes it is positive, and after an odd number it is negative.
:::

::: example ex:imu-many (Products of many factors)
1. $(-1) \times (-1) \times (-1) = -1$: three negative factors, an odd number.
2. $(-2) \times (-2) \times (-2) \times (-2) = 16$: four negative factors, an even number.
3. $(-5) \times 4 \times (-3) \times 0 \times (-7) = 0$: one factor is 0.
4. $(-0.5) \times (-4) \times (-3) = -6$.
5. $(-1) \times 2 \times (-3) \times 4 \times (-5) = -120$.
:::

::: example ex:imu-many-non (A non-example)
Leo says: "$(-2) \times (-3) \times 5$ has negative numbers in it, so the product is negative." But there are two negative factors, an even number. Their signs cancel, as in $(-2) \times (-3) = 6$. So the product is $6 \times 5 = 30$, a positive number.
:::

## A method for many factors

The associative and commutative laws let you multiply the factors in any order. Choose an order that makes the sizes easy.

::: example ex:imu-method-many (A product of four factors)
Find $(-25) \times (-7) \times 4 \times (-2)$.

Step 1. Look for a factor 0. There is none.

Step 2. Count the negative factors: $-25$, $-7$ and $-2$. That is 3, an odd number, so the product is negative.

Step 3. Multiply the absolute values, in an easy order: $25 \times 4 = 100$ and $7 \times 2 = 14$, so the size is $100 \times 14 = 1{,}400$.

Step 4. Put the sign and the size together. The product is $-1{,}400$.
:::

::: pitfall pit:imu-count-factors (Count factors, not dashes)
Count only the negative factors of a product. A minus sign of a subtraction is not a factor. In $(-2) \times 3 - 4$, there is one negative factor and one subtraction: the value is $-6 - 4 = -10$. Also, a factor like $-(-3)$ is the positive number 3.
:::

::: check chk:imu-many-factors
1. Find the sign, and then the value: $(-2) \times (-3) \times (-4)$ and $(-1) \times (-1) \times (-1) \times (-1) \times (-1) \times (-1)$.
2. Find $(-4) \times 5 \times (-25)$ in an easy order.
3. Find $(-8) \times 13 \times 0 \times (-6)$.
4. A product of 7 numbers, none of them 0, is positive. How many of the factors can be negative?
:::
