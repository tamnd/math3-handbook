---
title: What the completed square tells
---

The completed square form does more than solve equations. It shows at once how small or how large a quadratic polynomial can be, and where.

## The smallest value

Take the [[quadratic-polynomial|quadratic polynomial]] $p(x) = x^2 - 6x + 11$. Complete the square:
$$ p(x) = (x - 3)^2 + 2. $$
A square is never negative, so $(x - 3)^2 \ge 0$, and $p(x) \ge 2$ for every $x$. At $x = 3$ the square is 0 and $p(3) = 2$. For every other $x$ the square is positive and $p(x) > 2$. So 2 is the smallest value of $p$, and $p$ takes it only at $x = 3$.

::: figure fig:cs-lowest {fig=s15-cs-lowest width=0.75}
The graph of $y = x^2 - 6x + 11 = (x - 3)^2 + 2$. The lowest point is $(3, 2)$. Points at the same distance from 3 have the same height: $p(2) = p(4) = 3$ and $p(1) = p(5) = 6$.
:::

The form in the original letters, $x^2 - 6x + 11$, does not show this. A table of values hints at it, but a table has only a few values. The completed square proves it for all $x$ at once. @fig:cs-lowest shows the graph, with its lowest point $(3, 2)$.

::: proposition prop:cs-least (Least and greatest values)
Let $a \ne 0$, and let $p(x) = a(x - h)^2 + k$.

1. If $a > 0$, then $p(x) \ge k$ for every $x$, with equality exactly when $x = h$.
2. If $a < 0$, then $p(x) \le k$ for every $x$, with equality exactly when $x = h$.
:::

::: proof
For every $x$, $(x - h)^2 \ge 0$, with equality exactly when $x = h$ (a square is 0 only when its base is 0).

If $a > 0$, multiply by $a$: $a(x - h)^2 \ge 0$, with equality exactly when $x = h$. Add $k$: $p(x) \ge k$, with equality exactly when $x = h$.

If $a < 0$, multiplying by $a$ turns the inequality around: $a(x - h)^2 \le 0$, with equality exactly when $x = h$. Add $k$: $p(x) \le k$, with equality exactly when $x = h$.
:::

With @prop:cs-general-form, every quadratic polynomial $ax^2 + bx + c$ has a completed square form, with $h = -\frac{b}{2a}$ and $k = c - \frac{b^2}{4a}$. So when $a > 0$ the polynomial has a smallest value $k$, taken at $x = h$. When $a < 0$ it has a greatest value $k$, also at $x = h$. Chapter 10 studies these values and their uses in detail. Here we look at a few first examples.

::: example ex:cs-least
(a) $x^2 + 8x + 20 = (x + 4)^2 + 4$. The smallest value is 4, at $x = -4$.

(b) $2x^2 - 4x + 7 = 2(x - 1)^2 + 5$. The smallest value is 5, at $x = 1$.

(c) $-x^2 + 6x - 4 = -(x - 3)^2 + 5$. Here $a = -1 < 0$, so the greatest value is 5, at $x = 3$. There is no smallest value: as $x$ grows, the values fall below any number we name.

(d) $x^2 - 3x + 1 = \left(x - \frac{3}{2}\right)^2 - \frac{5}{4}$. The smallest value is $-\frac{5}{4}$, at $x = \frac{3}{2}$.
:::

::: pitfall pit:cs-sign-h
In $(x - 3)^2 + 2$ the smallest value is taken at $x = 3$, where the bracket is 0. It is not taken at $x = -3$: there $(-6)^2 + 2 = 38$. In $(x + 4)^2 + 4$ the bracket is 0 at $x = -4$. Ask where the bracket is 0, and do not read the sign from the bracket.
:::

## Always positive

A polynomial with a positive smallest value is positive for every $x$. So the completed square proves inequalities.

::: example ex:cs-positive
Show that $x^2 + 4x + 7 > 0$ for every number $x$.

$x^2 + 4x + 7 = (x + 2)^2 + 3 \ge 3 > 0$.
:::

The same argument shows that $x^2 + 4x + 7 = 0$ has no solution. In the same way, $x^2 + x + 1 = \left(x + \frac{1}{2}\right)^2 + \frac{3}{4} > 0$ for every $x$. Chapter 5 proved that this polynomial does not factor with whole numbers. The completed square shows more. The polynomial is never 0, so it has no factor $x - r$ for any number $r$: such a factor would make its value 0 at $x = r$.

## Symmetry

Look at the values of $p(x) = (x - 3)^2 + 2$ at two points at the same distance $t$ from 3:
$$ p(3 + t) = t^2 + 2 \quad\text{and}\quad p(3 - t) = (-t)^2 + 2 = t^2 + 2. $$
They are equal. So the values of $p$ repeat in mirror order on the two sides of 3: $p(2) = p(4) = 3$ and $p(1) = p(5) = 6$ (@fig:cs-lowest). In general, if $p(x) = a(x - h)^2 + k$, then $p(h + t) = p(h - t)$ for every $t$. The vertical line $x = h$ is a mirror for the graph. Chapter 9 calls it the axis of symmetry.

The symmetry gives a fast way to find $h$. If two numbers have the same value under $p$, then $h$ is their mean. For example, the roots $6$ and $-2$ of $x^2 - 4x - 12$ both give 0, so $h = \frac{6 + (-2)}{2} = 2$. Indeed $x^2 - 4x - 12 = (x - 2)^2 - 16$.

## Two numbers with a given sum

Which two numbers with the sum 10 have the largest product? Call them $x$ and $10 - x$. Their product is
$$ x(10 - x) = -x^2 + 10x = -\left(x^2 - 10x\right) = -\left[(x - 5)^2 - 25\right] = 25 - (x - 5)^2. $$
So the product is at most 25, and it is 25 exactly when $x = 5$. The best choice is $5$ and $5$.

In terms of rectangles: of all rectangles with the perimeter 20 m, the square of side 5 m has the largest area (@fig:cs-product). The sides $x$ and $10 - x$ have the sum 10, and the area is $25 - (x - 5)^2$. The farther the side $x$ is from 5, the smaller the area.

::: figure fig:cs-product {fig=s15-cs-product width=0.9}
Three rectangles with the perimeter 20 m. (a) $2 \times 8$, area 16. (b) $4 \times 6$, area 24. (c) $5 \times 5$, area 25. The area is $25 - (x - 5)^2$, where $x$ is one side.
:::

Chapter 4 gave a second proof of the same fact: $a^2 + b^2 \ge 2ab$ (@prop:sp-square-nonneg-sum). The two proofs rest on the same fact, that a square is never negative.

## Completing the square in two letters

The method also works with two letters. Complete the square in $x$ and in $y$ separately.

::: example ex:cs-two-letters
Find the smallest value of $q = x^2 + y^2 - 2x + 4y + 7$, and the numbers $x$ and $y$ where $q$ takes it.

Group the terms: $q = \left(x^2 - 2x\right) + \left(y^2 + 4y\right) + 7$. Complete each square:
$$ q = (x - 1)^2 - 1 + (y + 2)^2 - 4 + 7 = (x - 1)^2 + (y + 2)^2 + 2. $$
Both squares are at least 0, so $q \ge 2$. Equality needs both squares to be 0, so $x = 1$ and $y = -2$. The smallest value is 2.
:::

A sum of squares is 0 only when each square is 0. So the equation $x^2 + y^2 - 2x + 4y + 5 = 0$, which is $(x - 1)^2 + (y + 2)^2 = 0$, has exactly one solution: $x = 1$, $y = -2$. One equation in two unknowns usually has many solutions. This one has only one.

::: check chk:cs-least-value
1. Find the smallest value of $x^2 - 10x + 30$, and the $x$ where it is taken.
2. Find the greatest value of $-2x^2 + 8x + 1$.
3. Show that $x^2 - 6x + 10 > 0$ for every $x$.
4. A polynomial $p(x) = x^2 + bx + c$ has $p(1) = p(9)$. Find $b$.
:::
