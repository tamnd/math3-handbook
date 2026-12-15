---
title: Common factors and grouping
---

A rectangle has the area $6x^2 + 9x$ and one side $3x$. How long is the other side? We need a polynomial $q$ with $3x \cdot q = 6x^2 + 9x$. Since $3x \cdot 2x = 6x^2$ and $3x \cdot 3 = 9x$, the distributive law gives
$$ 6x^2 + 9x = 3x(2x + 3). $$
So the other side is $2x + 3$ (@fig:fac-common).

::: figure fig:fac-common {fig=s15-fac-common width=0.75}
A rectangle of area $6x^2 + 9x$ with the side $3x$. It splits into a part $3x \cdot 2x = 6x^2$ and a part $3x \cdot 3 = 9x$. The other side is $2x + 3$.
:::

To *factor* a polynomial is to write it as a product of two or more polynomials. We want factors that are simpler than the polynomial: each factor that is not a number has a lower degree. The word comes from earlier years, where we wrote $12 = 2 \cdot 2 \cdot 3$ and $2a + 2b = 2(a + b)$.

## The greatest common factor

In $6x^2 + 9x$ each term is a multiple of $3x$. A monomial that divides each term of a polynomial is a *common factor* of the terms.

::: definition def:fac-gcf (Greatest common factor)
Let the terms of a polynomial have whole number coefficients. Their *greatest common factor* is the monomial whose coefficient is the greatest common divisor of the coefficients, and whose power of each letter is the smallest exponent of that letter in the terms.
:::

For $6x^2 + 9x$ the greatest common divisor of 6 and 9 is 3, and the smallest power of $x$ is $x^1$. So the greatest common factor is $3x$. To take it out, divide each term by it, and write the quotients in a bracket.

::: example ex:fac-gcf
(a) $10a^3 - 15a^2 = 5a^2(2a - 3)$.

(b) $4x^3y - 6x^2y^2 + 2x^2y = 2x^2y\left(2x - 3y + 1\right)$. The last term $2x^2y$ is the common factor itself, so its quotient is 1.

(c) $-3x^2 + 12x = -3x(x - 4)$. When the leading coefficient is negative, we often take out a negative factor, so that the bracket starts with a positive term.

Check each answer by expansion. For (b): $2x^2y \cdot 2x - 2x^2y \cdot 3y + 2x^2y \cdot 1 = 4x^3y - 6x^2y^2 + 2x^2y$.
:::

::: pitfall pit:fac-lost-one
When a term is equal to the common factor, its place in the bracket is 1, not 0. The equality $2x^2y\left(2x - 3y\right) = 4x^3y - 6x^2y^2 + 2x^2y$ is false: the expansion of the left side has only two terms. A count helps: the bracket must have as many terms as the polynomial.
:::

The same idea works for whole numbers. To compute $17 \cdot 23 + 17 \cdot 77$, take out 17: $17(23 + 77) = 17 \cdot 100 = 1700$.

## A common factor that is a bracket

A common factor can be a polynomial with more than one term. In
$$ x(y + 2) - 3(y + 2) $$
both terms contain the bracket $y + 2$. We treat it as one block, and take it out:
$$ x(y + 2) - 3(y + 2) = (y + 2)(x - 3). $$
This is the distributive law $xB - 3B = B(x - 3)$ with $B = y + 2$.

Sometimes the brackets differ only in their sign. Since $2 - x = -(x - 2)$, we can make them equal:
$$ 5(x - 2) + y(2 - x) = 5(x - 2) - y(x - 2) = (x - 2)(5 - y). $$

::: pitfall pit:fac-sign-bracket
The brackets $a - b$ and $b - a$ are not equal: they are opposite. Before you take out a bracket, check that it is the same in each term, and change a sign with $b - a = -(a - b)$ where it is needed.
:::

## Factoring by grouping

A polynomial with four terms may have no factor common to all four terms, but its terms may form two groups with a common factor in each. Look at
$$ x^3 + 2x^2 + 3x + 6. $$
The first two terms have the common factor $x^2$, and the last two terms have the common factor 3:
$$ x^3 + 2x^2 + 3x + 6 = x^2(x + 2) + 3(x + 2). $$
Now the bracket $x + 2$ is common to both groups, and we take it out:
$$ x^2(x + 2) + 3(x + 2) = (x + 2)\left(x^2 + 3\right). $$

::: definition def:fac-grouping (Factoring by grouping)
**Factoring by grouping** is the method that splits the terms of a polynomial into groups, and takes out a common factor of each group. Then it takes out a bracket that is common to all the groups.
:::

The method works because it is the expansion of a product read backward. For four terms, the expansion
$$ (a + b)(x + y) = ax + ay + bx + by $$
has two groups, $a(x + y)$ and $b(x + y)$. @fig:fac-grouping shows the two groups as two rectangles with a common side.

::: figure fig:fac-grouping {fig=s15-fac-grouping width=0.85}
(a) Two rectangles $a(x + y)$ and $b(x + y)$, each split into two parts. (b) They have the common side $x + y$, so together they form one rectangle $(a + b)(x + y)$.
:::

::: example ex:fac-grouping
(a) $ax - ay + 2x - 2y = a(x - y) + 2(x - y) = (x - y)(a + 2)$.

(b) $x^3 - 3x^2 + 4x - 12 = x^2(x - 3) + 4(x - 3) = (x - 3)\left(x^2 + 4\right)$.

(c) $xy - 6 + 2x - 3y$. The first two terms have no common factor. Change the order: $xy + 2x - 3y - 6 = x(y + 2) - 3(y + 2) = (x - 3)(y + 2)$.

(d) $2ab - b - 10a + 5$. Group the first two terms and the last two: $b(2a - 1) - 5(2a - 1) = (2a - 1)(b - 5)$. Note the sign: $-10a + 5 = -5(2a - 1)$.
:::

In (c) the first grouping fails, and a new order of the terms helps. If no order of the terms gives a common bracket, grouping does not help.

::: example ex:fac-grouping-fail
The polynomial $x^3 + x^2 + x + 2$ does not factor by grouping. The grouping $x^2(x + 1) + (x + 2)$ gives two brackets that differ. The grouping $\left(x^3 + x\right) + \left(x^2 + 2\right) = x\left(x^2 + 1\right) + \left(x^2 + 2\right)$ fails too, and so does $\left(x^3 + 2\right) + \left(x^2 + x\right)$. In fact it has no factor $x - r$ with a whole number $r$. Such a factor would give $x^3 + x^2 + x + 2 = (x - r)\left(x^2 + sx + t\right)$ with whole numbers $s$ and $t$. The constant terms give $-rt = 2$, so $r$ divides 2. The value at $x = r$ would be 0. But the values at $1$, $-1$, $2$ and $-2$ are $5$, $1$, $16$ and $-4$.
:::

## A proof with factoring

Factoring also proves facts about whole numbers.

::: proposition prop:fac-three-consecutive
For every whole number $n$, the number $n^3 - n$ is divisible by 6.
:::

::: proof
Take out the common factor $n$, then use the difference of two squares:
$$ n^3 - n = n\left(n^2 - 1\right) = (n - 1)n(n + 1). $$
So $n^3 - n$ is the product of three consecutive whole numbers. Of two consecutive numbers one is even, so the product is even. Of three consecutive numbers one is a multiple of 3, so the product is a multiple of 3. A number that is a multiple of 2 and of 3 is a multiple of 6.
:::

For example, $5^3 - 5 = 120 = 4 \cdot 5 \cdot 6$ and $120 = 6 \cdot 20$.

::: check chk:fac-common
1. Take out the greatest common factor: $14x^2 - 21x$, $9a^3b^2 + 6a^2b^3 - 3a^2b^2$.
2. Factor $3x(x - 5) + 7(x - 5)$ and $a(b - 4) - 2(4 - b)$.
3. Factor by grouping: $x^3 + 5x^2 + 2x + 10$ and $ab + 3a - 2b - 6$.
4. Compute $37 \cdot 64 + 37 \cdot 36$ in your head.
:::
