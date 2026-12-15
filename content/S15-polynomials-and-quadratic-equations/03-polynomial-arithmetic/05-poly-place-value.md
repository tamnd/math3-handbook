---
title: Polynomials and place value
---

Write the number 3572 with its place values:
$$ 3572 = 3 \cdot 10^3 + 5 \cdot 10^2 + 7 \cdot 10 + 2. $$
This is the value at $x = 10$ of the polynomial $p(x) = 3x^3 + 5x^2 + 7x + 2$. The digits of the number are the coefficients of the polynomial. So every whole number written in base ten is a polynomial with the number 10 in the place of $x$. In this section we use this link in both directions: numbers help us to understand polynomials, and polynomials explain the rules of arithmetic.

## Multiplying numbers is multiplying polynomials

Let us multiply $12 \cdot 13$ as polynomials. The numbers are the values at $x = 10$ of $x + 2$ and $x + 3$, and
$$ (x + 2)(x + 3) = x^2 + 5x + 6. $$
At $x = 10$, this gives $100 + 50 + 6 = 156$, and indeed $12 \cdot 13 = 156$. @fig:poly-blocks shows the same product as an area. With $x = 10$ the area model of Section 4 is a rectangle of 12 by 13 small squares, made of one square of 100, five strips of 10 and six small squares.

::: figure fig:poly-blocks {fig=s15-poly-blocks width=0.7}
The area model for $(x + 2)(x + 3)$ drawn with $x = 10$: a rectangle of 12 by 13 small squares. It splits into one square of $10 \cdot 10 = 100$ (shaded), $3 + 2 = 5$ strips of 10, and $2 \cdot 3 = 6$ small squares. So $12 \cdot 13 = 100 + 50 + 6 = 156$, the value of $x^2 + 5x + 6$ at 10.
:::

Why does this work? The value of a product is the product of the values. This is the base of every check in this section, so we state it and prove it.

::: proposition prop:poly-value-product (The value of a product)
Let $p$ and $q$ be polynomials, and let $r$ be a number. Then the value of $p + q$ at $r$ is $p(r) + q(r)$, and the value of $pq$ at $r$ is $p(r)\,q(r)$.
:::

::: proof
A polynomial and its standard form have the same value at $r$, since we get one from the other with the rules for numbers. So we may compute $p + q$ and $pq$ in any form.

For the sum: put $r$ for $x$ in the sum of all the terms of $p$ and $q$. The terms of $p$ give $p(r)$ and the terms of $q$ give $q(r)$. So the value of $p + q$ at $r$ is $p(r) + q(r)$.

For the product: by the distributive law, $p(r)\,q(r)$ is the sum of the products of each term of $p$ at $r$ with each term of $q$ at $r$. These are the values at $r$ of the cells of the grid for $pq$. The sum of the cells is $pq$. So the value of $pq$ at $r$ is $p(r)\,q(r)$.
:::

## Carrying

The product $23 \cdot 47$ shows a new step. The polynomials are $2x + 3$ and $4x + 7$, and
$$ (2x + 3)(4x + 7) = 8x^2 + 14x + 12x + 21 = 8x^2 + 26x + 21. $$
At $x = 10$ the value is $800 + 260 + 21 = 1081$. But the coefficients 26 and 21 are not digits. To get the digits, we *carry*: $21 = 2 \cdot 10 + 1$, so 2 tens go to the next place. @fig:poly-check shows the steps.

::: figure fig:poly-check {fig=s15-poly-check width=0.9}
From the product of polynomials to the digits of $23 \cdot 47$. Each row lists the coefficients of $x^3$, $x^2$, $x$ and 1. The first row is $8x^2 + 26x + 21$. Each arrow carries the tens of one place to the next place to the left. The last row holds digits only: $1081$.
:::

In symbols, with $x = 10$:
$$ 8x^2 + 26x + 21 = 8x^2 + 28x + 1 = 10x^2 + 8x + 1 = x^3 + 0x^2 + 8x + 1. $$
So $23 \cdot 47 = 1081$. Each step uses $x = 10$, so these equalities hold only at $x = 10$, not for every $x$.

So the long multiplication of school is a multiplication of polynomials, followed by carrying. Polynomials need no carrying, because a coefficient can be any number.

::: example ex:poly-carry
Compute $34 \cdot 56$ as polynomials. We have $(3x + 4)(5x + 6) = 15x^2 + 18x + 20x + 24 = 15x^2 + 38x + 24$. Carry from the units: $24 = 2 \cdot 10 + 4$, so we get $15x^2 + 40x + 4$. Carry from the tens: $40 = 4 \cdot 10$, so we get $19x^2 + 0x + 4$. Carry from the hundreds: $19 = 1 \cdot 10 + 9$. The result is $x^3 + 9x^2 + 0x + 4$, and $34 \cdot 56 = 1904$.
:::

## Checking an expansion with values

@prop:poly-value-product gives a fast test of an expansion. If two polynomials are equal, then they have the same value at every number. So we may choose a number, compute both sides, and compare. The number 1 is the easiest choice, because the value at 1 is the sum of the coefficients:
$$ p(1) = a_n + a_{n-1} + \cdots + a_1 + a_0. $$
The number $-1$ is a good second choice: $p(-1) = a_0 - a_1 + a_2 - a_3 + \cdots$, the sum of the coefficients with signs that change.

::: example ex:poly-check-values
Is $(2x - 1)(x^2 + 3x - 2) = 2x^3 + 5x^2 - 7x + 2$?

At $x = 1$: the left side is $1 \cdot 2 = 2$, and the right side is $2 + 5 - 7 + 2 = 2$. The sides agree.

At $x = -1$: the left side is $(-3)(-4) = 12$, and the right side is $-2 + 5 + 7 + 2 = 12$. The sides agree.

At $x = 2$: the left side is $3 \cdot 8 = 24$, and the right side is $16 + 20 - 14 + 2 = 24$. The sides agree again. The expansion is correct, as a grid shows.
:::

::: pitfall pit:poly-one-value
A check with values can show that an expansion is wrong. It cannot prove that an expansion is right. The wrong claim $(x + 1)^2 = x^2 + 1$ passes the test at $x = 0$: both sides are 1. The wrong claim $x^2 = x$ passes the tests at $x = 0$ and at $x = 1$. So a check that passes makes an error less likely, and a proof needs the expansion itself. In Chapter 6 we see that two different quadratic polynomials agree at most at two numbers. So if two polynomials of degree at most 2 agree at three numbers, they are equal.
:::

## Why the test by 9 works

A well known test says: a whole number is divisible by 9 exactly when the sum of its digits is divisible by 9. For example 3572 has the digit sum $3 + 5 + 7 + 2 = 17$, which is not divisible by 9, so 3572 is not divisible by 9. Polynomials give a short proof.

::: proposition prop:poly-nine (A number and its digit sum)
Let $N$ be a whole number with the digit sum $s$. Then $N - s$ is divisible by 9. So $N$ and $s$ leave the same remainder when we divide them by 9.
:::

::: proof
Let the digits of $N$ be $a_n, \ldots, a_1, a_0$, and let $p(x) = a_nx^n + \cdots + a_1x + a_0$. Then $N = p(10)$ and $s = p(1)$. We subtract term by term:
$$ N - s = a_n\left(10^n - 1\right) + \cdots + a_2\left(10^2 - 1\right) + a_1\left(10 - 1\right). $$
Each number $10^k - 1$ is written with $k$ nines, $99\ldots9$, so it is 9 times the number $11\ldots1$ with $k$ ones. So each term is divisible by 9, and their sum $N - s$ is divisible by 9.
:::

For 3572 we get $3572 - 17 = 3555 = 9 \cdot 395$. Since 17 leaves the remainder 8, also 3572 leaves the remainder 8 when we divide it by 9.

The proposition gives an old check of a multiplication, called *casting out nines*. Replace each number by the remainder of its digit sum by 9, and multiply the remainders. For $23 \cdot 47 = 1081$: the remainders are 5 for 23 and 2 for 47, and $5 \cdot 2 = 10$ leaves the remainder 1. The product 1081 has the digit sum 10, which also leaves 1. The check passes. Like every check with values, it can find an error, but it cannot prove a result: the wrong product 1018 has the same digit sum and passes too.

::: check chk:poly-place-value
1. Which polynomial with digit coefficients has the value 4027 at $x = 10$?
2. Compute $(x + 4)(x + 5)$, and use it to find $14 \cdot 15$.
3. Check $(x - 2)(x^2 + 2x + 4) = x^3 - 8$ at $x = 1$ and at $x = -1$.
4. What remainder does 123456 leave when we divide it by 9?
:::
