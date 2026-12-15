---
title: Cubes
---

A cube with the edge $a + b$ has the volume $(a + b)^3$. Is there a formula for it, as for the square? We multiply the square of the sum by one more factor $a + b$.

## The cube of a sum

::: proposition prop:sp-cube-sum (Cube of a sum and of a difference)
For all numbers $a$ and $b$,
$$ (a + b)^3 = a^3 + 3a^2b + 3ab^2 + b^3, \qquad (a - b)^3 = a^3 - 3a^2b + 3ab^2 - b^3. $$
:::

The first formula is the **cube of a sum**. In the second, the signs change from term to term.

::: proof
By @thm:sp-square-sum, $(a + b)^2 = a^2 + 2ab + b^2$. So
$$ (a + b)^3 = (a + b)^2(a + b) = \left(a^2 + 2ab + b^2\right)(a + b). $$
The six products are $a^3$, $a^2b$, $2a^2b$, $2ab^2$, $ab^2$ and $b^3$. We collect like terms: $a^2b + 2a^2b = 3a^2b$ and $2ab^2 + ab^2 = 3ab^2$. This gives the first formula.

For the second, put $-b$ in the place of $b$. Since $(-b)^2 = b^2$ and $(-b)^3 = -b^3$,
$$ (a - b)^3 = a^3 + 3a^2(-b) + 3a(-b)^2 + (-b)^3 = a^3 - 3a^2b + 3ab^2 - b^3. $$
:::

@fig:sp-cube shows the first formula for positive $a$ and $b$. Cut the cube of edge $a + b$ by three planes, one parallel to each pair of faces, at the distance $a$ from a corner. The cube falls into 8 boxes: one cube $a^3$, one cube $b^3$, three boxes $a$ by $a$ by $b$, and three boxes $a$ by $b$ by $b$.

::: figure fig:sp-cube {fig=s15-sp-cube width=0.9}
(a) A cube of edge $a + b$, cut by three planes into 8 boxes. (b) The 8 boxes pulled apart: the cube $a^3$ (shaded), three boxes $a^2b$, three boxes $ab^2$, and the small cube $b^3$. So $(a + b)^3 = a^3 + 3a^2b + 3ab^2 + b^3$.
:::

::: example ex:sp-cube-sum
(a) $(x + 2)^3 = x^3 + 3 \cdot x^2 \cdot 2 + 3 \cdot x \cdot 2^2 + 2^3 = x^3 + 6x^2 + 12x + 8$.

(b) $(2x - 1)^3 = (2x)^3 - 3(2x)^2 \cdot 1 + 3 \cdot 2x \cdot 1^2 - 1^3 = 8x^3 - 12x^2 + 6x - 1$.

(c) $11^3 = (10 + 1)^3 = 1000 + 300 + 30 + 1 = 1331$.

(d) $\left(1 + \sqrt{2}\right)^3 = 1 + 3\sqrt{2} + 3 \cdot 2 + 2\sqrt{2} = 7 + 5\sqrt{2}$.
:::

::: pitfall pit:sp-cube
As for squares, $(a + b)^3$ is not $a^3 + b^3$. The test $a = b = 1$ gives $8$ and $2$. In @fig:sp-cube the six boxes in the middle are missing.
:::

## The coefficients and the triangle of Pascal

The coefficients of $(a + b)^2$ are $1, 2, 1$, and those of $(a + b)^3$ are $1, 3, 3, 1$. If we multiply $(a + b)^3$ by $a + b$ once more, each coefficient of $(a + b)^4$ is the sum of two neighbours of the row above:
$$ (a + b)^4 = a^4 + 4a^3b + 6a^2b^2 + 4ab^3 + b^4. $$
Indeed, the term $a^2b^2$ of $(a + b)^4$ comes from $3a^2b \cdot b$ and from $3ab^2 \cdot a$, so its coefficient is $3 + 3 = 6$. @fig:sp-pascal shows the rows. This table is called the triangle of Pascal, after Blaise Pascal, who wrote about it in 1654. It was known much earlier in China, India and Persia [@stillwell2010].

::: figure fig:sp-pascal {fig=s15-sp-pascal width=0.6}
The coefficients of $(a + b)^n$ for $n = 0, 1, \ldots, 5$. Each number is the sum of the two numbers above it. The row of $(a + b)^3$ is shaded.
:::

## Sums and differences of cubes

The difference of two squares has a product, $a^2 - b^2 = (a + b)(a - b)$. Cubes have a similar rule.

::: proposition prop:sp-sum-cubes (Sum and difference of two cubes)
For all numbers $a$ and $b$,
$$ a^3 + b^3 = (a + b)\left(a^2 - ab + b^2\right), \qquad a^3 - b^3 = (a - b)\left(a^2 + ab + b^2\right). $$
:::

The left side of the first formula is the **sum of two cubes**. The second factor $a^2 - ab + b^2$ looks like a square, but its middle term is $-ab$, not $-2ab$.

::: proof
We expand the right sides with a grid.
$$ (a + b)\left(a^2 - ab + b^2\right) = a^3 - a^2b + ab^2 + a^2b - ab^2 + b^3 = a^3 + b^3. $$
The terms $a^2b$ and $ab^2$ appear once with $+$ and once with $-$, so they cancel. For the second formula, put $-b$ in the place of $b$: $a^3 + (-b)^3 = a^3 - b^3$, and $\left(a + (-b)\right)\left(a^2 - a(-b) + (-b)^2\right) = (a - b)\left(a^2 + ab + b^2\right)$.
:::

@fig:sp-cube-diff shows the difference of two cubes for $a > b > 0$. A small cube of edge $b$ is taken from the corner of a cube of edge $a$. What stays splits into three boxes. All three have the height $a - b$ in one direction, and their other sides give $a^2 + ab + b^2$.

::: figure fig:sp-cube-diff {fig=s15-sp-cube-diff width=0.5}
A cube of edge $a$ with a cube of edge $b$ removed from its top front corner. The rest is made of three boxes: $a \cdot a \cdot (a - b)$ at the bottom, $a \cdot b \cdot (a - b)$ at the back, and $b \cdot b \cdot (a - b)$ at the side. Their sum is $(a - b)(a^2 + ab + b^2)$.
:::

::: example ex:sp-sum-cubes
(a) $x^3 + 8 = x^3 + 2^3 = (x + 2)\left(x^2 - 2x + 4\right)$.

(b) $27y^3 - 1 = (3y)^3 - 1^3 = (3y - 1)\left(9y^2 + 3y + 1\right)$.

(c) $1001 = 10^3 + 1 = (10 + 1)(100 - 10 + 1) = 11 \cdot 91$. Since $91 = 7 \cdot 13$, we get $1001 = 7 \cdot 11 \cdot 13$.

(d) $999 = 10^3 - 1 = 9 \cdot 111$, and $x^3 - 1 = (x - 1)\left(x^2 + x + 1\right)$ at $x = 10$ says the same.
:::

::: pitfall pit:sp-sum-cubes-factor
Do not write $a^3 + b^3 = (a + b)^3$, and do not write $a^2 - ab + b^2 = (a - b)^2$. The factor $a^2 - ab + b^2$ has no product of real factors of degree 1 (we see why in Chapter 8). Check the signs with a number: for $a = 2$, $b = 1$, $a^3 + b^3 = 9$ and $(a + b)\left(a^2 - ab + b^2\right) = 3 \cdot 3 = 9$.
:::

::: check chk:sp-cubes
1. Expand $(x + 3)^3$ and $(1 - 2x)^3$.
2. Compute $21^3$ with the cube of a sum.
3. Write $x^3 - 64$ and $8 + y^3$ as products.
4. Use the triangle of Pascal to expand $(x + 1)^5$.
:::
