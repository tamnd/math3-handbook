---
title: Sum times difference
---

Multiply $x + 3$ by $x - 3$ with a grid: $x^2 - 3x + 3x - 9 = x^2 - 9$. The two middle terms cancel, and only two squares stay. This happens for every sum times the matching difference.

::: theorem thm:sp-difference-squares (Difference of two squares)
For all numbers $a$ and $b$,
$$ (a + b)(a - b) = a^2 - b^2. $$
:::

The right side is the **difference of two squares**. Read from left to right, the theorem says: a sum times a difference of the same two numbers is the square of the first minus the square of the second.

::: proof
| Step | Reason |
| --- | --- |
| $(a + b)(a - b) = a \cdot a - a \cdot b + b \cdot a - b \cdot b$ | each term times each term |
| $= a^2 - ab + ab - b^2$ | $b \cdot a = a \cdot b$ |
| $= a^2 - b^2$ | $-ab + ab = 0$ |
:::

@fig:sp-diff-squares shows the theorem for $a > b > 0$. From a square of side $a$ we cut a small square of side $b$. The rest is an L shape of area $a^2 - b^2$. We cut the L into two rectangles and move one of them. Together they make a rectangle with the sides $a + b$ and $a - b$.

::: figure fig:sp-diff-squares {fig=s15-sp-diff-squares width=1}
(a) A square of side $a$ with a square of side $b$ cut from its corner. The rest has the area $a^2 - b^2$ and splits into two rectangles. (b) The upper rectangle, $b$ by $a - b$, turns and moves to the right end of the lower one. Together they form a rectangle $a + b$ by $a - b$.
:::

## Using the formula

::: example ex:sp-difference-squares
(a) $(x + 7)(x - 7) = x^2 - 49$.

(b) $(2x - 5)(2x + 5) = (2x)^2 - 5^2 = 4x^2 - 25$. The order of the factors does not matter.

(c) $\left(3a + b^2\right)\left(3a - b^2\right) = 9a^2 - b^4$.

(d) $\left(\sqrt{5} + \sqrt{3}\right)\left(\sqrt{5} - \sqrt{3}\right) = 5 - 3 = 2$. This is the product of a [[conjugate-surd]] pair from Chapter 2.

(e) $(x + 1)(x - 1)\left(x^2 + 1\right) = \left(x^2 - 1\right)\left(x^2 + 1\right) = x^4 - 1$. We use the theorem twice.
:::

Sometimes we must first find the sum and the difference. In $(x + y + 2)(x + y - 2)$, the sum is $(x + y) + 2$ and the difference is $(x + y) - 2$. So the product is $(x + y)^2 - 4 = x^2 + 2xy + y^2 - 4$.

::: pitfall pit:sp-difference-sign
The square that is subtracted is the square of the term with two signs: the term that is $+b$ in one factor and $-b$ in the other. In $(5 + x)(5 - x)$ that term is $x$, so the product is $25 - x^2$, not $x^2 - 25$. In $(x - 3)(-x - 3) = (-3 + x)(-3 - x)$ the common term is $-3$ and the term with two signs is $x$, so the product is $9 - x^2$.
:::

## Mental arithmetic

The theorem multiplies two numbers that lie the same distance from a round number. The round number is their mean.

::: example ex:sp-mental
(a) $49 \cdot 51 = (50 - 1)(50 + 1) = 2500 - 1 = 2499$.

(b) $103 \cdot 97 = (100 + 3)(100 - 3) = 10000 - 9 = 9991$.

(c) $38 \cdot 42 = (40 - 2)(40 + 2) = 1600 - 4 = 1596$.

(d) $2.1 \cdot 1.9 = (2 + 0.1)(2 - 0.1) = 4 - 0.01 = 3.99$.
:::

@fig:sp-mental shows the idea of (a) with smaller numbers on a grid: $9 \cdot 7 = (8 + 1)(8 - 1) = 8^2 - 1 = 63$.

::: figure fig:sp-mental {fig=s15-sp-mental width=0.8}
(a) A square 8 by 8, with its top row of 8 unit squares shaded. (b) Move 7 of these squares to the right side as a new column. The result is a rectangle 9 by 7, and one unit square is left over. So $9 \cdot 7 = 8^2 - 1$.
:::

## Reading the formula backward

From right to left, the theorem writes a difference of two squares as a product:
$$ a^2 - b^2 = (a + b)(a - b). $$
This is often the fastest way to compute a difference of squares.

::: example ex:sp-difference-backward
(a) $101^2 - 99^2 = (101 + 99)(101 - 99) = 200 \cdot 2 = 400$.

(b) $x^2 - 16 = (x + 4)(x - 4)$, and $9y^2 - 1 = (3y + 1)(3y - 1)$.

(c) $x^4 - 81 = \left(x^2 + 9\right)\left(x^2 - 9\right) = \left(x^2 + 9\right)(x + 3)(x - 3)$.

(d) $x^2 - 5 = \left(x + \sqrt{5}\right)\left(x - \sqrt{5}\right)$. Every number $b > 0$ is a square, namely of $\sqrt{b}$.
:::

A sum of two squares such as $x^2 + 16$ has no such product with real numbers. In Chapter 6 we see why: if $x^2 + 16 = (x - r)(x - s)$, then $r$ would be a root of $x^2 + 16 = 0$, but $x^2 + 16 \ge 16$ for all $x$.

::: example ex:sp-difference-proof
Prove that the product of two odd numbers that differ by 2, plus 1, is a square. For example $3 \cdot 5 + 1 = 16$ and $7 \cdot 9 + 1 = 64$.

Proof. Write the odd numbers as $2n - 1$ and $2n + 1$, where $n$ is a whole number. Then
$$ (2n - 1)(2n + 1) + 1 = 4n^2 - 1 + 1 = 4n^2 = (2n)^2. $$
The square is the square of the even number between them.
:::

::: check chk:sp-difference-squares
1. Expand $(x - 6)(x + 6)$, $(4a + 3b)(4a - 3b)$ and $(1 - x^2)(1 + x^2)$.
2. Compute $63 \cdot 57$ and $1.02 \cdot 0.98$ in your head.
3. Compute $75^2 - 25^2$ without a calculator.
4. Write $49x^2 - 1$ and $x^2 - 7$ as products.
:::
