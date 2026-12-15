---
title: A polynomial through given points
---

Through two points with different first coordinates there is exactly one line. In S14, Chapter 4 we find it from the slope. Now take three points, $(0, 1)$, $(1, 3)$ and $(2, 7)$. They are not on one line: the slope from the first to the second is 2, and from the second to the third it is 4. Is there a parabola $y = ax^2 + bx + c$ through all three? And is there only one? In this section we answer these questions for any number of points.

## The interpolating polynomial

::: definition def:rft-interpolating (Interpolating polynomial)
Let $x_0, x_1, \ldots, x_n$ be $n + 1$ different numbers, and let $y_0, y_1, \ldots, y_n$ be numbers. A polynomial $p$ that is 0 or has a degree at most $n$, with $p(x_i) = y_i$ for $i = 0, 1, \ldots, n$, is an **interpolating polynomial** for the points $(x_0, y_0), \ldots, (x_n, y_n)$. The numbers $x_i$ are the *nodes*.
:::

The graph of an interpolating polynomial goes through all the given points. For two points, the interpolating polynomial has the degree at most 1, and its graph is the line through the two points. For one point $(x_0, y_0)$, it is the number $y_0$.

## Existence and uniqueness

The main idea is to build the polynomial from simple parts. For each node $x_i$ we want a polynomial $L_i$ with the value 1 at $x_i$ and the value 0 at all other nodes. By the factor theorem, $L_i$ must have the factors $x - x_j$ for all $j \ne i$. So we try their product, and we divide by its value at $x_i$:
$$ L_i(x) = \frac{(x - x_0) \cdots (x - x_{i-1})(x - x_{i+1}) \cdots (x - x_n)}{(x_i - x_0) \cdots (x_i - x_{i-1})(x_i - x_{i+1}) \cdots (x_i - x_n)}. $$
The top has $n$ factors, one for each node except $x_i$. The nodes are different, so the bottom is a product of numbers that are not 0, and the fraction is defined.

::: theorem thm:rft-interpolation (Interpolation)
Let $x_0, \ldots, x_n$ be $n + 1$ different numbers, and let $y_0, \ldots, y_n$ be numbers. Then there is exactly one interpolating polynomial $p$ for the points $(x_0, y_0), \ldots, (x_n, y_n)$. It is
$$ p(x) = y_0\,L_0(x) + y_1\,L_1(x) + \cdots + y_n\,L_n(x). $$
:::

::: proof
Existence. Each $L_i$ is a number times a product of $n$ factors of degree 1, so it has the degree $n$. At its own node, the top and the bottom are equal, so $L_i(x_i) = 1$. At another node $x_j$, the top has the factor $x_j - x_j = 0$, so $L_i(x_j) = 0$. Now take $p = y_0L_0 + \cdots + y_nL_n$. By @prop:poly-degree-sum, $p$ is 0 or has a degree at most $n$. At the node $x_j$ all terms are 0 except $y_j\,L_j(x_j) = y_j$. So $p(x_j) = y_j$ for each $j$.

Uniqueness. Let $p$ and $q$ be two interpolating polynomials for the same points. Both are 0 or of a degree at most $n$, and they agree at the $n + 1$ different nodes. By @thm:rft-identity, they have the same coefficients, so $p = q$.
:::

The formula for $p$ is the *form of Lagrange*. @fig:rft-lagrange shows it for the three points of the opening of this section.

::: example ex:rft-lagrange
For the nodes 0, 1, 2 we get
$$ L_0(x) = \frac{(x - 1)(x - 2)}{(0 - 1)(0 - 2)} = \frac{(x - 1)(x - 2)}{2}, \quad L_1(x) = \frac{x(x - 2)}{1 \cdot (-1)} = -x(x - 2), \quad L_2(x) = \frac{x(x - 1)}{2 \cdot 1}. $$
For the values 1, 3 and 7:
$$ p(x) = \frac{(x - 1)(x - 2)}{2} - 3x(x - 2) + \frac{7x(x - 1)}{2} = \frac{8x^2 - 10x + 2}{2} - 3x^2 + 6x = x^2 + x + 1. $$
Check: $p(0) = 1$, $p(1) = 3$ and $p(2) = 7$. By the theorem, $y = x^2 + x + 1$ is the only parabola or line through the three points.
:::

::: figure fig:rft-lagrange {fig=s17-rft-lagrange width=1}
(a) The parts $L_0$, $L_1$ and $L_2$ for the nodes 0, 1 and 2. Each one has the value 1 at its own node and crosses the $x$-axis at the two other nodes. (b) The sum $1 \cdot L_0 + 3 \cdot L_1 + 7 \cdot L_2 = x^2 + x + 1$ goes through the points $(0, 1)$, $(1, 3)$ and $(2, 7)$.
:::

## A second way: one point at a time

The form of Lagrange gives the polynomial in one step. Another way adds one point at a time, and it is often shorter by hand. Start with the number 1, which fits the first point $(0, 1)$. To fit the second point too, add a multiple of $x$, which is 0 at the first node: $1 + bx$ with $1 + b = 3$, so $b = 2$. To fit the third point, add a multiple of $x(x - 1)$, which is 0 at the first two nodes: $1 + 2x + c\,x(x - 1)$ with $1 + 4 + 2c = 7$, so $c = 1$. The result is
$$ 1 + 2x + x(x - 1) = x^2 + x + 1, $$
the same polynomial, as the uniqueness part of the theorem promises.

::: example ex:rft-sequence
A sequence starts $1, 3, 7, 13, 21$. The differences of neighbours are $2, 4, 6, 8$, and they grow by 2 each time. This suggests a polynomial of degree 2 in the position $n = 0, 1, 2, 3, 4$. The polynomial through the first three points $(0, 1)$, $(1, 3)$ and $(2, 7)$ is $x^2 + x + 1$, from above. It also gives $3^2 + 3 + 1 = 13$ and $4^2 + 4 + 1 = 21$, so it fits all five terms.
:::

The example finds a polynomial that fits the given terms. It does not prove that the sequence goes on in this way. The sequence is only the five numbers we were given, and many rules fit them.

## Lists that do not fix the next term

::: example ex:rft-same-node
This is a non-example. There is no interpolating polynomial for the points $(1, 2)$ and $(1, 5)$. A polynomial has one value at 1, so its graph cannot go through both points. The theorem needs different nodes. The same nodes with the same values, such as $(1, 2)$ twice, give one point and not two.
:::

::: pitfall pit:rft-next-term
A list of values does not fix the next value. The list 1, 2, 4, 8, 16 looks like the powers of 2, with 32 next. But the interpolating polynomial for the points $(n, 2^n)$ with $n = 0, 1, 2, 3, 4$ is
$$ p(x) = \frac{x^4 - 2x^3 + 11x^2 + 14x + 24}{24}, $$
and $p(5) = 31$ (@fig:rft-powers-of-two). Both rules give 1, 2, 4, 8, 16, and they differ after that. In fact, for each number $c$ there is a polynomial through the five points and $(5, c)$. So a guess for the next term needs a reason, not only a pattern.
:::

::: figure fig:rft-powers-of-two {fig=s17-rft-powers-of-two width=0.8}
The points $(n, 2^n)$ for $n = 0, 1, 2, 3, 4$ and the interpolating polynomial through them. Over 5 the curve has the height 31, while $2^5 = 32$ (the hollow point).
:::

::: check chk:rft-interpolate
1. Find the interpolating polynomial for the points $(1, 4)$ and $(3, 10)$.
2. Find the polynomial of degree at most 2 through $(0, 3)$, $(1, 2)$ and $(2, 3)$.
3. Four points lie on the line $y = 2x - 1$. What is their interpolating polynomial?
4. Why is there no interpolating polynomial for the points $(2, 0)$ and $(2, 1)$?
:::
