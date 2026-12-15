---
title: "Trinomials $x^2 + bx + c$"
---

In the opening we found $x^2 + 5x + 6 = (x + 2)(x + 3)$ with tiles. Tiles are slow, and they do not work well with negative numbers. Let us find the rule behind them. Expand a product of two brackets of the form $x + p$:
$$ (x + p)(x + q) = x^2 + qx + px + pq = x^2 + (p + q)x + pq. $$
The coefficient of $x$ is the sum $p + q$, and the constant term is the product $pq$. In the opening, $2 + 3 = 5$ and $2 \cdot 3 = 6$.

::: definition def:fac-quadratic-trinomial (Quadratic trinomial)
A **quadratic trinomial** is a quadratic polynomial $ax^2 + bx + c$ with $a \ne 0$, seen as an expression in its three coefficients $a$, $b$ and $c$. In this section the leading coefficient is $a = 1$.
:::

The name trinomial means three terms. We use it also when $b$ or $c$ is 0, but the interesting case has three terms.

## The rule of the sum and the product

::: proposition prop:fac-monic
Let $b$, $c$, $p$ and $q$ be numbers. Then $x^2 + bx + c = (x + p)(x + q)$ for all numbers $x$ if and only if $p + q = b$ and $pq = c$.
:::

::: proof
First let $p + q = b$ and $pq = c$. The expansion above gives $(x + p)(x + q) = x^2 + (p + q)x + pq = x^2 + bx + c$ for every $x$.

Now let $x^2 + bx + c = (x + p)(x + q)$ for every $x$. By the expansion, $x^2 + bx + c = x^2 + (p + q)x + pq$ for every $x$. Put $x = 0$: this gives $c = pq$. Then subtract $x^2 + c$ from both sides, which leaves $bx = (p + q)x$ for every $x$. Put $x = 1$: this gives $b = p + q$.
:::

So to factor $x^2 + bx + c$ we look for two numbers with the product $c$ and the sum $b$. With whole numbers, there are only a few pairs with a given product, so we can list them all.

::: example ex:fac-list
Factor $x^2 + 7x + 12$.

We need $pq = 12$ and $p + q = 7$. Both numbers are positive, since their product and their sum are positive. List the pairs with the product 12, and their sums:

| $p$ | $q$ | $p + q$ |
|---|---|---|
| 1 | 12 | 13 |
| 2 | 6 | 8 |
| 3 | 4 | 7 |

The pair 3 and 4 has the sum 7. So $x^2 + 7x + 12 = (x + 3)(x + 4)$. Check: $(x + 3)(x + 4) = x^2 + 4x + 3x + 12 = x^2 + 7x + 12$.
:::

@fig:fac-pairs shows the pairs as rectangles of 12 unit squares. Each rectangle gives one pair, and the half perimeter of the rectangle is the sum. The sum is largest for the long thin rectangle and smallest for the rectangle closest to a square.

::: figure fig:fac-pairs {fig=s15-fac-pairs width=0.9}
The three rectangles of area 12 with whole number sides: 1 by 12, 2 by 6 and 3 by 4. The sums of the sides are 13, 8 and 7. Only the last one fits $x^2 + 7x + 12$.
:::

## The signs of $p$ and $q$

When $b$ or $c$ is negative, the signs tell us where to look.

1. If $c > 0$, then $p$ and $q$ have the same sign, since their product is positive. Their common sign is the sign of $b = p + q$.
2. If $c < 0$, then $p$ and $q$ have opposite signs. The number with the larger absolute value has the sign of $b$.

@fig:fac-signs puts the four cases in a table.

::: figure fig:fac-signs {fig=s15-fac-signs width=0.75}
The signs of $p$ and $q$ in $x^2 + bx + c = (x + p)(x + q)$, read from the signs of $b$ and $c$. When $c > 0$, both numbers have the sign of $b$. When $c < 0$, the signs differ, and the larger number in absolute value has the sign of $b$.
:::

::: example ex:fac-signs
(a) $x^2 - 9x + 20$. Here $c = 20 > 0$ and $b = -9 < 0$, so both numbers are negative. The pairs $(-1, -20)$, $(-2, -10)$, $(-4, -5)$ have the sums $-21$, $-12$, $-9$. So $x^2 - 9x + 20 = (x - 4)(x - 5)$.

(b) $x^2 + 2x - 15$. Here $c < 0$, so the signs differ, and the larger number is positive. The pair $5$ and $-3$ has the sum 2. So $x^2 + 2x - 15 = (x + 5)(x - 3)$.

(c) $x^2 - x - 12$. The signs differ, and the larger number is negative. The pair $-4$ and $3$ has the sum $-1$. So $x^2 - x - 12 = (x - 4)(x + 3)$.

(d) $a^2 - 5ab + 6b^2$. Treat it as a trinomial in $a$ with the coefficients $-5b$ and $6b^2$. We need the product $6b^2$ and the sum $-5b$: the pair $-2b$ and $-3b$. So $a^2 - 5ab + 6b^2 = (a - 2b)(a - 3b)$.
:::

::: pitfall pit:fac-sum-only
A pair with the right product and the wrong sum gives a wrong answer. For $x^2 + x - 12$ the pair $4$ and $-3$ has the sum $1$, but the pair $-4$ and $3$ has the sum $-1$. Both have the product $-12$. So $x^2 + x - 12 = (x + 4)(x - 3)$, and $(x - 4)(x + 3)$ is wrong. Always check the sum and the product.
:::

## A trinomial in disguise

Some polynomials are trinomials in a new letter. In $x^4 - 5x^2 + 4$ only even powers of $x$ appear. Write $t = x^2$: then the polynomial is $t^2 - 5t + 4 = (t - 1)(t - 4)$. Put $x^2$ back:
$$ x^4 - 5x^2 + 4 = \left(x^2 - 1\right)\left(x^2 - 4\right) = (x - 1)(x + 1)(x - 2)(x + 2). $$
The last step uses the difference of two squares twice. The same idea factors $(x + 1)^2 + 3(x + 1) + 2$: with $t = x + 1$ it is $t^2 + 3t + 2 = (t + 1)(t + 2) = (x + 2)(x + 3)$.

## When no pair exists

Not every trinomial factors with whole numbers. For $x^2 + 3x + 5$ the pairs with the product 5 are $(1, 5)$ and $(-1, -5)$, with the sums 6 and $-6$. Neither sum is 3, so there are no whole numbers $p$ and $q$. The list is finite, so this is a proof. In Section 5 we prove the same for $x^2 + x + 1$, and Chapter 8 gives a test for every trinomial.

::: check chk:fac-trinomials
1. Factor $x^2 + 8x + 15$, $x^2 - 10x + 21$ and $x^2 + 4x - 21$.
2. Factor $y^2 - y - 30$ and $x^2 - 7xy + 12y^2$.
3. Factor $x^4 - 10x^2 + 9$ completely.
4. For which whole numbers $b$ does $x^2 + bx + 6$ factor with whole numbers?
:::
