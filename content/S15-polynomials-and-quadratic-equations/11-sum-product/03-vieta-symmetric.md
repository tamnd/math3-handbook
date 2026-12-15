---
title: "Expressions in the roots"
---

The roots of $x^2 - 5x + 3 = 0$ are $\frac{5 \pm \sqrt{13}}{2}$. What is the sum of their squares? We can square both roots and add, with some work with surds. Vieta's formulas give the answer faster, and without the roots.

## Symmetric expressions

::: definition def:vieta-symmetric (Symmetric expression)
An expression in two letters $r$ and $s$ is a **symmetric expression** if it does not change when we exchange $r$ and $s$.
:::

The sum $r + s$ and the product $rs$ are symmetric. So are $r^2 + s^2$, $\frac1r + \frac1s$, $(r - s)^2$ and $r^2s + rs^2$. The difference $r - s$ is not symmetric: the exchange gives $s - r$, which is a different number when $r \ne s$. Also $r + 2s$ is not symmetric.

Why are symmetric expressions the right ones for Vieta's formulas? The coefficients of an equation do not say which root is $r$ and which is $s$. The sum $S$ and the product $P$ give the pair, but not its order. In @fig:vieta-swap the line $x + y = 5$ and the curve $xy = 3$ meet at two points, $(r, s)$ and $(s, r)$, one the mirror image of the other in the line $y = x$. A number that we compute from only $S$ and $P$ must be the same for both orders.

::: figure fig:vieta-swap {fig=s15-vieta-swap width=0.8}
The points $(x, y)$ with the sum $x + y = 5$ (a line) and the product $xy = 3$ (a curve with two branches). The two common points are $(r, s)$ and $(s, r)$, mirror images in the dashed line $y = x$.
:::

## The main formulas

Let $S = r + s$ and $P = rs$. The square of a sum (@thm:sp-square-sum) gives $S^2 = r^2 + 2rs + s^2$. So
$$ r^2 + s^2 = S^2 - 2P. $$
@fig:vieta-square-sum shows this with areas, for positive $r$ and $s$.

::: figure fig:vieta-square-sum {fig=s15-vieta-square-sum width=0.6}
The square of side $r + s$ has the area $S^2$. It consists of the squares $r^2$ and $s^2$ and of two rectangles of area $rs$. So $r^2 + s^2 = S^2 - 2P$.
:::

More formulas follow in the same way.

::: proposition prop:vieta-symmetric (Formulas in the sum and the product)
Let $S = r + s$ and $P = rs$. Then
$$ r^2 + s^2 = S^2 - 2P, \qquad (r - s)^2 = S^2 - 4P, \qquad r^3 + s^3 = S^3 - 3PS, $$
and, when $r$ and $s$ are not 0,
$$ \frac1r + \frac1s = \frac{S}{P}, \qquad \frac{r}{s} + \frac{s}{r} = \frac{S^2 - 2P}{P}. $$
:::

::: proof
The first formula is above. For the second, $(r - s)^2 = r^2 + s^2 - 2rs = (S^2 - 2P) - 2P = S^2 - 4P$. For the third, the cube of a sum (@prop:sp-cube-sum) gives $S^3 = r^3 + 3r^2s + 3rs^2 + s^3 = r^3 + s^3 + 3rs(r + s)$, so $r^3 + s^3 = S^3 - 3PS$. For the fourth, $\frac1r + \frac1s = \frac{s + r}{rs} = \frac{S}{P}$. For the last, $\frac{r}{s} + \frac{s}{r} = \frac{r^2 + s^2}{rs} = \frac{S^2 - 2P}{P}$.
:::

::: example ex:vieta-symmetric
Let $r$ and $s$ be the roots of $x^2 - 5x + 3 = 0$. The discriminant is $25 - 12 = 13 > 0$, so the roots exist, and $S = 5$, $P = 3$. Then
$$ r^2 + s^2 = 25 - 6 = 19, \qquad \frac1r + \frac1s = \frac53, \qquad r^3 + s^3 = 125 - 45 = 80. $$
:::

The second formula of @prop:vieta-symmetric gives the distance between the roots.

::: proposition prop:vieta-distance (The distance between the roots)
If $ax^2 + bx + c = 0$ has the roots $r$ and $s$ and the discriminant $D \ge 0$, then
$$ (r - s)^2 = \frac{D}{a^2} \quad \text{and} \quad |r - s| = \frac{\sqrt{D}}{|a|}. $$
:::

::: proof
By @thm:vieta-formulas and @prop:vieta-symmetric, $(r - s)^2 = \frac{b^2}{a^2} - \frac{4c}{a} = \frac{b^2 - 4ac}{a^2} = \frac{D}{a^2}$. The number $|r - s|$ is not negative, and its square is $\frac{D}{a^2}$. So $|r - s| = \sqrt{\frac{D}{a^2}} = \frac{\sqrt{D}}{|a|}$.
:::

For $x^2 - 5x + 3 = 0$ the roots are $\sqrt{13}$ apart. This agrees with the formula: the roots $\frac{5 + \sqrt{13}}{2}$ and $\frac{5 - \sqrt{13}}{2}$ differ by $\sqrt{13}$.

::: pitfall pit:vieta-square-of-sum (The sum of the squares)
The sum of the squares is not the square of the sum. For the roots of $x^2 - 5x + 3 = 0$, $r^2 + s^2 = 19$, but $(r + s)^2 = 25$. Do not forget the term $-2P$.
:::

## New equations from old

With these formulas we can write an equation whose roots are built from the roots of another equation, without the roots themselves.

::: example ex:vieta-new-equation
Let $r$ and $s$ be the roots of $x^2 - 5x + 3 = 0$. Find an equation with the roots $r^2$ and $s^2$.

The new roots have the sum $r^2 + s^2 = 19$ and the product $r^2s^2 = (rs)^2 = 9$. By @prop:vieta-converse, they are the roots of $t^2 - 19t + 9 = 0$.
:::

## Powers of the roots

Let $p_n = r^n + s^n$ for $n = 0, 1, 2, \ldots$. So $p_0 = 2$, $p_1 = S$ and $p_2 = S^2 - 2P$. The next result computes all $p_n$ step by step.

::: proposition prop:vieta-power-sums (Sums of powers)
Let $S = r + s$ and $P = rs$, and let $p_n = r^n + s^n$. Then for every $n \ge 2$
$$ p_n = S\,p_{n-1} - P\,p_{n-2}. $$
:::

::: proof
Expand the right side:
$$ (r + s)(r^{n-1} + s^{n-1}) - rs(r^{n-2} + s^{n-2}) = r^n + rs^{n-1} + sr^{n-1} + s^n - r^{n-1}s - rs^{n-1}. $$
The middle terms cancel, and $r^n + s^n = p_n$ is left.
:::

For $x^2 - 5x + 3 = 0$, with $S = 5$ and $P = 3$:
$$ p_3 = 5 \cdot 19 - 3 \cdot 5 = 80, \qquad p_4 = 5 \cdot 80 - 3 \cdot 19 = 343. $$
The value of $p_3$ agrees with @ex:vieta-symmetric. Every $p_n$ is a whole number, although the roots are not. @exr:vieta-power-sums uses this for the equation $x^2 - x - 1 = 0$.

The examples suggest a general fact. Every symmetric polynomial in $r$ and $s$ can be written as a polynomial in $S$ and $P$. We do not prove this here. It is a theorem of higher algebra, and it is true for any count of letters.

::: check chk:vieta-symmetric
1. Which expressions are symmetric? (a) $r^2s + rs^2$ (b) $r^2 - s^2$ (c) $(r + 1)(s + 1)$ (d) $\frac{r}{s}$.
2. Let $r$ and $s$ be the roots of $x^2 - 6x + 4 = 0$. Find $r^2 + s^2$, $\frac1r + \frac1s$ and $|r - s|$.
3. Write $(r + 1)(s + 1)$ with $S$ and $P$.
4. Let $r$ and $s$ be the roots of $x^2 - 3x + 1 = 0$. Find $r^4 + s^4$.
:::
