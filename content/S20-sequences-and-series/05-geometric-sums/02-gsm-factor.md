---
title: "A factor rule and negative ratios"
---

Read the formula of @thm:gsm-sum backwards, and it becomes a rule to factor. The rule shows that some large numbers are not prime without a long search for a divisor. It also handles sums whose signs change from term to term.

## Factoring $x^n - 1$

::: proposition prop:gsm-factor (The factors of $x^n - 1$)
For every number $x$ and every whole number $n \ge 1$,
$$ x^n - 1 = (x - 1)\left(x^{n-1} + x^{n-2} + \dots + x + 1\right). $$
:::

::: proof
Multiply out the right side. The factor $x$ turns the bracket into $x^n + x^{n-1} + \dots + x$, and the factor $-1$ gives $-x^{n-1} - \dots - x - 1$. The terms $x^{n-1}, \dots, x$ appear once with $+$ and once with $-$, so they cancel. What stays is $x^n - 1$.
:::

For $n = 2$ this is $x^2 - 1 = (x - 1)(x + 1)$, the [[difference-of-squares]] of S15. For $n = 3$ it is $x^3 - 1 = (x - 1)(x^2 + x + 1)$. The proof is the proof of @thm:gsm-sum again, but it does not divide, so it holds for $x = 1$ too.

::: proposition prop:gsm-difference (The factors of $x^n - y^n$)
For all numbers $x$ and $y$ and every whole number $n \ge 1$,
$$ x^n - y^n = (x - y)\left(x^{n-1} + x^{n-2}y + \dots + xy^{n-2} + y^{n-1}\right). $$
In each term of the bracket the two exponents add up to $n - 1$.
:::

::: proof
If $y = 0$, both sides are $x^n$. If $y \ne 0$, put $t = \frac{x}{y}$ in @prop:gsm-factor:
$$ t^n - 1 = (t - 1)\left(t^{n-1} + \dots + t + 1\right). $$
Multiply both sides by $y^n = y \cdot y^{n-1}$. The left side becomes $x^n - y^n$. On the right, $y(t - 1) = x - y$, and $y^{n-1}t^k = x^k y^{n-1-k}$ for each term of the bracket.
:::

So $x - y$ divides $x^n - y^n$ whenever $x$ and $y$ are whole numbers. For example, $7 - 3 = 4$ divides $7^n - 3^n$ for every $n$: $7^2 - 3^2 = 40$ and $7^3 - 3^3 = 316 = 4 \cdot 79$.

## Numbers that are not prime

The numbers $2^n - 1$ are $1, 3, 7, 15, 31, 63, 127, \dots$, the sums $1 + 2 + \dots + 2^{n-1}$ of @prop:dbl-sum. Some of them are prime, some are not. The factor rule shows where to look.

::: proposition prop:gsm-not-prime (When $2^n - 1$ is not prime)
Let $n = km$ with whole numbers $k \ge 2$ and $m \ge 2$. Then $2^k - 1$ divides $2^n - 1$, and $2^n - 1$ is not a [[prime-number]].
:::

::: proof
Put $x = 2^k$ in @prop:gsm-factor with $m$ in place of $n$:
$$ 2^n - 1 = \left(2^k\right)^m - 1 = \left(2^k - 1\right)\left(2^{k(m-1)} + \dots + 2^k + 1\right). $$
Since $k \ge 2$, the first factor is at least 3. Since $m \ge 2$, the second factor is at least $2^k + 1$, so it is larger than 1 too. So $2^n - 1$ is a product of two whole numbers larger than 1.
:::

For example, $2^6 - 1 = 63$, and both $2^2 - 1 = 3$ and $2^3 - 1 = 7$ divide 63. The converse fails: 11 is prime, but $2^{11} - 1 = 2047 = 23 \cdot 89$. So the proposition shows that some numbers are not prime, but it never shows that a number is prime.

## Ratios that are negative

@thm:gsm-sum holds for every ratio $r \ne 1$, also for a negative one. Then the signs of the terms change from term to term.

::: example ex:gsm-negative (Signs that change)
(a) Find $1 - 3 + 9 - 27 + 81$. Here $a = 1$, $r = -3$ and $n = 5$:
$$ S_5 = \frac{1 - (-3)^5}{1 - (-3)} = \frac{1 + 243}{4} = 61. $$
(b) Find $1 - \frac12 + \frac14 - \frac18 + \dots$ with $n$ terms. Here $r = -\frac12$, so
$$ S_n = \frac{1 - \left(-\frac12\right)^n}{1 + \frac12} = \frac23\left(1 - \left(-\frac12\right)^n\right). $$
:::

In (b) the sums are $1, 0.5, 0.75, 0.625, 0.6875, \dots$. They jump to the right and to the left of $\frac23$, and each jump is half the jump before. So they close in on $\frac23$ from both sides.

## A part of a sequence

Sometimes a sum starts in the middle of a geometric sequence. Then take the first term of the part as $a$, and count the terms of the part.

::: example ex:gsm-part (From $2^{10}$ to $2^{19}$)
The sum $2^{10} + 2^{11} + \dots + 2^{19}$ has $19 - 10 + 1 = 10$ terms, the first term $2^{10}$ and the ratio 2. So it is $2^{10}\left(2^{10} - 1\right) = 1024 \cdot 1023 = 1\,047\,552$.
:::

::: check chk:gsm-factor
1. Factor $x^4 - 1$ with @prop:gsm-factor, and then factor it further.
2. Without a calculator, find a divisor of $2^{15} - 1$ other than 1 and itself.
3. Find $2 - 6 + 18 - 54 + 162 - 486$.
4. Find $3^5 + 3^6 + \dots + 3^{12}$.
:::
