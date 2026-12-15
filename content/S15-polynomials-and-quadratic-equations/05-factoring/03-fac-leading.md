---
title: When the leading coefficient is not 1
---

Now take two square tiles $x^2$, seven strips $x$ and three unit squares: the polynomial $2x^2 + 7x + 3$. With some tries, they fit into a rectangle with the sides $2x + 1$ and $x + 3$ (@fig:fac-tiles-two). So $2x^2 + 7x + 3 = (2x + 1)(x + 3)$. How can we find this without tiles?

::: figure fig:fac-tiles-two {fig=s15-fac-tiles-two width=0.6}
The tiles of $2x^2 + 7x + 3$ in one rectangle. The two squares $x^2$ stand on top of each other, with one strip lying on top of them. Six strips and three unit squares fill the rest. The sides are $2x + 1$ and $x + 3$.
:::

## A common number factor first

If all the coefficients have a common factor, take it out first. Then the bracket may have the leading coefficient 1:
$$ 3x^2 + 6x - 24 = 3\left(x^2 + 2x - 8\right) = 3(x + 4)(x - 2). $$
In the same way, a negative leading coefficient becomes positive when we take out $-1$:
$$ -x^2 + x + 6 = -\left(x^2 - x - 6\right) = -(x - 3)(x + 2). $$
But $2x^2 + 7x + 3$ has no common factor, and we need a new method.

## Splitting the middle term

Look at the expansion of the answer, and keep the two middle terms apart:
$$ (2x + 1)(x + 3) = 2x^2 + 6x + x + 3. $$
The middle term $7x$ is split into $6x$ and $x$. The coefficients $6$ and $1$ have the sum $b = 7$, and the product $6 = 2 \cdot 3 = ac$. Once the middle term is split, grouping finishes the job:
$$ 2x^2 + 6x + x + 3 = 2x(x + 3) + (x + 3) = (x + 3)(2x + 1). $$

::: definition def:fac-split (Splitting the middle term)
**Splitting the middle term** is the method that factors $ax^2 + bx + c$ in three steps. First find two numbers $m$ and $n$ with $m + n = b$ and $mn = ac$. Then write $bx$ as $mx + nx$. Then factor $ax^2 + mx + nx + c$ by grouping.
:::

When $a = 1$, the method is the rule of Section 2: we need $m + n = b$ and $mn = c$. Many books call it the *ac method*, after the product $ac$. @fig:fac-split-grid shows the split as a grid of four cells, as in Chapter 3.

::: figure fig:fac-split-grid {fig=s15-fac-split-grid width=0.75}
The grid of $6x^2 + 7x - 3$ after the split $7x = 9x - 2x$. The cells $6x^2$, $9x$, $-2x$ and $-3$ fill a grid of two rows and two columns. The common factors of the rows and of the columns, $3x$, $-1$ and $2x$, $3$, give the sides $3x - 1$ and $2x + 3$.
:::

::: example ex:fac-split
Factor $6x^2 + 7x - 3$.

Step 1. $ac = 6 \cdot (-3) = -18$. We need a pair with the product $-18$ and the sum 7. The pairs $(18, -1)$, $(9, -2)$, $(6, -3)$ have the sums 17, 7 and 3. So $m = 9$ and $n = -2$.

Step 2. $6x^2 + 7x - 3 = 6x^2 + 9x - 2x - 3$.

Step 3. $6x^2 + 9x - 2x - 3 = 3x(2x + 3) - (2x + 3) = (2x + 3)(3x - 1)$.

Check: $(2x + 3)(3x - 1) = 6x^2 - 2x + 9x - 3 = 6x^2 + 7x - 3$.
:::

The order of $m$ and $n$ does not matter. With $6x^2 - 2x + 9x - 3$ we get $2x(3x - 1) + 3(3x - 1) = (3x - 1)(2x + 3)$, the same product.

## Why the method works

Two questions remain. Does grouping always succeed after the split? And if a factorization with whole numbers exists, does the search for $m$ and $n$ always find a pair? Both answers are yes.

::: proposition prop:fac-split
Let $a \ne 0$, and let $m + n = b$ and $mn = ac$. Then
$$ a\left(ax^2 + bx + c\right) = (ax + m)(ax + n). $$
:::

::: proof
| Step | Reason |
|---|---|
| $a\left(ax^2 + bx + c\right) = a^2x^2 + abx + ac$ | distributive law |
| $= a^2x^2 + (m + n)ax + mn$ | $b = m + n$ and $ac = mn$ |
| $= a^2x^2 + max + nax + mn$ | distributive law |
| $= (ax + m)(ax + n)$ | expansion of the product |
:::

So $ax^2 + bx + c = \frac{1}{a}(ax + m)(ax + n)$. In @ex:fac-split, $6\left(6x^2 + 7x - 3\right) = (6x + 9)(6x - 2) = 3(2x + 3) \cdot 2(3x - 1)$, and the factor $3 \cdot 2 = 6$ cancels. Grouping does the same cancelling step by step.

::: proposition prop:fac-split-converse
Let $ax^2 + bx + c = (px + q)(rx + s)$ with whole numbers $p$, $q$, $r$ and $s$. Then the whole numbers $m = ps$ and $n = qr$ have $m + n = b$ and $mn = ac$.
:::

::: proof
The expansion is $(px + q)(rx + s) = prx^2 + (ps + qr)x + qs$. So $ax^2 + bx + c = prx^2 + (ps + qr)x + qs$ for every $x$. The value at $x = 0$ gives $c = qs$. The values at $x = 1$ and $x = -1$ give $a + b = pr + (ps + qr)$ and $a - b = pr - (ps + qr)$. Add these two equalities and divide by 2: $a = pr$. Then $b = ps + qr$. Then $m + n = ps + qr = b$, and $mn = ps \cdot qr = (pr)(qs) = ac$.
:::

So if $ax^2 + bx + c$ factors with whole numbers, a pair $m$, $n$ exists among the finitely many pairs with the product $ac$. If no pair in the list has the sum $b$, the trinomial does not factor with whole numbers.

::: example ex:fac-split-two
(a) $2x^2 - 5x - 12$. Here $ac = -24$, and the pair $-8$, $3$ has the sum $-5$. So $2x^2 - 8x + 3x - 12 = 2x(x - 4) + 3(x - 4) = (x - 4)(2x + 3)$.

(b) $4x^2 - 4x - 15$. Here $ac = -60$, and the pair $-10$, $6$ has the sum $-4$. So $4x^2 - 10x + 6x - 15 = 2x(2x - 5) + 3(2x - 5) = (2x - 5)(2x + 3)$.

(c) $3x^2 + 4x + 2$. Here $ac = 6$, and the positive pairs $(1, 6)$, $(2, 3)$ have the sums 7 and 5. No pair has the sum 4, so by @prop:fac-split-converse the trinomial does not factor with whole numbers.
:::

::: pitfall pit:fac-split-ac
The pair must have the product $ac$, not $c$. For $2x^2 + 7x + 3$ the pairs with the product $c = 3$ are $1$, $3$ and $-1$, $-3$, and none has the sum 7. The right product is $ac = 6$, with the pair $1$, $6$.
:::

## Guess and check

For small coefficients you may also guess the brackets $(px + q)(rx + s)$ directly. The product $pr$ must be $a$ and the product $qs$ must be $c$. Try the choices one by one, and expand the middle term $(ps + qr)x$ each time. For $3x^2 + 10x + 8$: with $(3x + q)(x + s)$ and $qs = 8$, the choice $q = 4$, $s = 2$ gives the middle term $6x + 4x = 10x$. So $3x^2 + 10x + 8 = (3x + 4)(x + 2)$. This is fast when $a$ and $c$ have few divisors, and splitting the middle term is safer when they have many.

::: check chk:fac-leading
1. Factor $2x^2 + 11x + 5$ and $3x^2 - 10x + 8$ by splitting the middle term.
2. Factor $6x^2 + x - 2$.
3. Factor $-2x^2 + 8x + 10$.
4. Show that $2x^2 + 3x + 4$ does not factor with whole numbers.
:::
