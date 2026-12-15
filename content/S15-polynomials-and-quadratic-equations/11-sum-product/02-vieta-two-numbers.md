---
title: "Two numbers from their sum and their product"
---

Vieta's formulas go from an equation to the sum and the product of its roots. In this section we go back: from a sum and a product to the numbers. This answers the questions of the chapter opening.

## The converse

::: proposition prop:vieta-converse (Numbers with a given sum and product)
Let $S$ and $P$ be numbers.

1. If two numbers $u$ and $v$ satisfy $u + v = S$ and $uv = P$, then $u$ and $v$ are the roots of the equation
$$ t^2 - St + P = 0. $$
2. Two such numbers exist exactly when $S^2 \ge 4P$. Then they are
$$ \frac{S + \sqrt{S^2 - 4P}}{2} \quad \text{and} \quad \frac{S - \sqrt{S^2 - 4P}}{2}, $$
in some order.
:::

::: proof
1. For every $t$,
$$ (t - u)(t - v) = t^2 - (u + v)t + uv = t^2 - St + P. $$
So $t^2 - St + P = 0$ exactly when $(t - u)(t - v) = 0$, that is, when $t = u$ or $t = v$.

2. The equation $t^2 - St + P = 0$ has the discriminant $S^2 - 4P$. Suppose that $S^2 < 4P$. Then the equation has no root, so by part 1 there are no such numbers $u$ and $v$. Suppose that $S^2 \ge 4P$. Let $u$ and $v$ be the two roots given by the quadratic formula; they are the two numbers above. By @thm:vieta-formulas, $u + v = -\frac{-S}{1} = S$ and $uv = \frac{P}{1} = P$. By part 1, every other pair with this sum and product is also a pair of roots, so it is the same pair in some order.
:::

The formula of the proposition is the Babylonian method of the chapter opening. Write it as
$$ \frac{S}{2} + \sqrt{\left(\frac{S}{2}\right)^2 - P} \quad \text{and} \quad \frac{S}{2} - \sqrt{\left(\frac{S}{2}\right)^2 - P}. $$
Take half of the sum, square it, subtract the product, and take the root. The two numbers are half the sum plus and minus this root.

::: example ex:vieta-two-numbers
(a) Sum 10, product 21. The equation $t^2 - 10t + 21 = 0$ has the roots $5 \pm \sqrt{25 - 21} = 5 \pm 2$. The numbers are 7 and 3.

(b) Sum 10, product 20. The roots are $5 \pm \sqrt{25 - 20} = 5 \pm \sqrt5$. The numbers are $5 + \sqrt5$ and $5 - \sqrt5$. They are not whole numbers, so no tries could find them.

(c) Sum 10, product 26. Here $S^2 = 100 < 104 = 4P$, so no two real numbers have this sum and this product.
:::

Part (c) agrees with Chapter 10. Two numbers with the sum 10 have at most the product 25 (@prop:mm-square-largest). @fig:vieta-rectangles shows rectangles with the half perimeter 10: their areas grow as the shape comes nearer to the square, and no area exceeds 25.

::: figure fig:vieta-rectangles {fig=s15-vieta-rectangles width=1}
Rectangles with the half perimeter 10 (the sum of the sides). The areas are 9, 16, 21, 24 and 25. The square has the largest area, so no rectangle of this kind has the area 26.
:::

## The sum and product plane

Each pair $(S, P)$ is a point of a plane. By @prop:vieta-converse, the pair comes from two real numbers exactly when $P \le \frac{S^2}{4}$, that is, when the point is on or below the parabola $P = \frac{S^2}{4}$ (@fig:vieta-sp-plane). On the parabola the two numbers are equal, $u = v = \frac{S}{2}$.

::: figure fig:vieta-sp-plane {fig=s15-vieta-sp-plane width=0.8}
The plane of the sums $S$ and the products $P$. The pairs on or below the parabola $P = \frac{S^2}{4}$ come from two real numbers. The point $(10, 21)$ comes from 3 and 7, and the point $(10, 25)$ from 5 and 5. The point $(4, 8)$ is above the parabola: no real numbers have the sum 4 and the product 8.
:::

## Mental solving

For an equation $x^2 + px + q = 0$, @prop:vieta-converse says: the roots are the two numbers with the sum $-p$ and the product $q$. When the roots are small whole numbers, you can often find them without writing.

::: example ex:vieta-mental
(a) $x^2 - 9x + 20 = 0$. We want two numbers with the sum 9 and the product 20. These are 4 and 5.

(b) $x^2 + 2x - 35 = 0$. We want the sum $-2$ and the product $-35$. The product is negative, so the numbers have different signs: $5$ and $-7$.

(c) $x^2 - 15x + 26 = 0$. The sum is 15 and the product is 26: the numbers 2 and 13.
:::

This is the rule of the sum and the product of Chapter 5, read as a statement about roots.

::: pitfall pit:vieta-sign-sum (The sign of the sum)
The equation with the roots $u$ and $v$ is $t^2 - (u + v)t + uv = 0$, with a minus sign before the sum. For the roots $2$ and $5$ it is $t^2 - 7t + 10 = 0$, not $t^2 + 7t + 10 = 0$. The second equation has the roots $-2$ and $-5$.
:::

## An equation with given roots

@prop:vieta-converse also writes an equation with given roots. Compute the sum $S$ and the product $P$, and write $t^2 - St + P = 0$. Multiply by a number to clear fractions if you want integer coefficients.

::: example ex:vieta-given-roots
(a) Roots $2 + \sqrt3$ and $2 - \sqrt3$. The sum is 4, and the product is $4 - 3 = 1$. The equation is $x^2 - 4x + 1 = 0$.

(b) Roots $\frac23$ and $-1$. The sum is $-\frac13$ and the product is $-\frac23$. The equation $x^2 + \frac13 x - \frac23 = 0$, times 3, is $3x^2 + x - 2 = 0$.
:::

## The difference and the product

The Babylonian problem in @exr:vieta-babylon gives the difference of two numbers, not their sum. A rectangle has the area 60, and its length is 7 more than its width. @fig:vieta-babylon shows the scribe's method with areas.

::: example ex:vieta-difference
Find the length $l$ and the width $w$ with $l - w = 7$ and $lw = 60$.

The numbers $l$ and $-w$ have the sum $l - w = 7$ and the product $-lw = -60$. By @prop:vieta-converse they are the roots of $t^2 - 7t - 60 = 0$. The discriminant is $49 + 240 = 289 = 17^2$, so the roots are $\frac{7 \pm 17}{2}$, that is, $12$ and $-5$. The length is $l = 12$ and the width is $w = 5$.
:::

::: figure fig:vieta-babylon {fig=s15-vieta-babylon width=1}
(a) A rectangle with the width $w$ and the length $w + 7$. Cut the extra strip of width 7 into two halves of width 3.5. (b) Move one half to the top. The figure is a square of side $w + 3.5$ without a corner of side 3.5. So $(w + 3.5)^2 = 60 + 12.25 = 72.25$, and $w + 3.5 = 8.5$.
:::

::: check chk:vieta-two-numbers
1. Find two numbers with (a) the sum 11 and the product 30 (b) the sum $-3$ and the product $-10$ (c) the sum 6 and the product 10.
2. Solve mentally: (a) $x^2 - 7x + 12 = 0$ (b) $x^2 + x - 20 = 0$ (c) $x^2 + 9x + 14 = 0$.
3. Write an equation with integer coefficients and the roots $\frac12$ and $-\frac13$.
4. A rectangle has the perimeter 26 and the area 40. Find its sides.
:::
