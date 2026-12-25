---
title: "The formula from a telescoping sum"
---

The proofs of @sec:sqc-squares-proof start from the formula. Here we find the formula with no guess at all. The tool is the telescoping sum of Chapter 6, and the idea is the one of @ex:sig-again-gauss, one power higher.

## Cubes that fold up

By the [[cube-of-sum|cube of a sum]], for every whole number $k$,
$$ (k + 1)^3 - k^3 = 3k^2 + 3k + 1. $$
@fig:sqc-cube-shell shows this for $k = 3$. Take a cube of side $k + 1$ made of small cubes. Inside it is a cube of side $k$. The rest is three slabs of $k$ by $k$ by 1, three rods of $k$ by 1 by 1 where two slabs meet, and one small cube at the corner where all three meet.

::: figure fig:sqc-cube-shell {fig=s20-sqc-cube-shell width=0.85}
The cube of side 4 in pieces: a cube of side 3, three slabs of $3 \cdot 3$ small cubes, three rods of 3 small cubes and one small cube. So $4^3 = 3^3 + 3 \cdot 3^2 + 3 \cdot 3 + 1$, that is $64 = 27 + 27 + 9 + 1$.
:::

Now add the equation for $k = 1, 2, \dots, n$. The left side is a telescoping sum, and by @thm:sig-telescope with $b_k = k^3$,
$$ \sum_{k=1}^{n} \left((k + 1)^3 - k^3\right) = (n + 1)^3 - 1. $$
The right side splits by the sum rules @prop:sig-add, @prop:sig-factor and @prop:sig-constant:
$$ \sum_{k=1}^{n} \left(3k^2 + 3k + 1\right) = 3\sum_{k=1}^{n} k^2 + 3\sum_{k=1}^{n} k + n = 3P_n + 3T_n + n. $$
The two sides are equal, so $3P_n = (n + 1)^3 - 1 - n - 3T_n$. Only $P_n$ is unknown, and we solve for it.

::: proposition prop:sqc-derive (The sum of squares, derived)
For every whole number $n \ge 1$, $3P_n = (n + 1)^3 - (n + 1) - 3T_n$, and so $P_n = \frac{n(n + 1)(2n + 1)}{6}$.
:::

::: proof
The first equation is the computation above, with $1 + n = n + 1$. Each part of its right side has the factor $n + 1$:
$$ \begin{aligned} (n + 1)^3 - (n + 1) - \frac{3n(n + 1)}{2} &= (n + 1)\left((n + 1)^2 - 1 - \frac{3n}{2}\right) \\ &= (n + 1)\,\frac{2n^2 + 4n - 3n}{2} = \frac{(n + 1)\,n\,(2n + 1)}{2}. \end{aligned} $$
Divide by 3.
:::

::: example ex:sqc-fold-check (Check the folding with numbers)
For $n = 4$: the left side is $5^3 - 1 = 124$. The right side is $3 \cdot 30 + 3 \cdot 10 + 4 = 90 + 30 + 4 = 124$.
:::

## The same method for every power

The method does not need a guess, so it works for higher powers too. Write $(k + 1)^{m+1} - k^{m+1}$ as a sum of powers of $k$, add over $k = 1$ to $n$, and fold the left side. The right side has $(m + 1)\sum k^m$ and sums of lower powers, which we already know. So we find the sums of powers one after the other.

With $(k + 1)^4 - k^4 = 4k^3 + 6k^2 + 4k + 1$ the method gives the sum of the cubes. We find the same sum in @sec:sqc-cubes in a different way, and @exr:sqc-cubes-fold asks you to find it with this method. With $(k + 1)^5 - k^5$ it gives
$$ \sum_{k=1}^{n} k^4 = \frac{n(n + 1)(2n + 1)(3n^2 + 3n - 1)}{30}, $$
and @exr:sqc-fourth asks for the work. The formulas get longer for each power, but the method stays the same.

## How large is the sum?

The formula gives $P_n = \frac{n^3}{3} + \frac{n^2}{2} + \frac{n}{6}$. For a large $n$, the first part is much larger than the other two. A pyramid with a square base of side $n$ and the height $n$ has the volume $\frac13 n^2 \cdot n = \frac{n^3}{3}$, by the [[volume-of-pyramid|volume of a pyramid]] from S12. So a pile of $n$ layers of balls holds about as many balls as the solid pyramid holds unit cubes.

::: proposition prop:sqc-bounds (The sum lies between two pyramids)
For every whole number $n \ge 1$,
$$ \frac{n^3}{3} < P_n < \frac{(n + 1)^3}{3}. $$
:::

::: proof
By @thm:sqc-squares, $P_n - \frac{n^3}{3} = \frac{n^2}{2} + \frac{n}{6} > 0$. Also $\frac{(n + 1)^3}{3} = \frac{n^3}{3} + n^2 + n + \frac13$, so
$$ \frac{(n + 1)^3}{3} - P_n = \frac{n^2}{2} + \frac{5n}{6} + \frac13 > 0. $$
:::

@fig:sqc-volume shows the two bounds for $n = 6$. The bars of heights $1, 4, \dots, 36$ and width 1 have the total area $P_6 = 91$. In (a) they stand on the intervals from 0 to 6, and each bar reaches over the curve $y = x^2$. In (b) the same bars stand one place to the right, from 1 to 7, and each bar stays under the curve. In N1 Calculus you learn that the area under the curve from 0 to $a$ is $\frac{a^3}{3}$, so the picture gives $72 < 91 < 114\frac13$.

::: figure fig:sqc-volume {fig=s20-sqc-volume width=0.95}
Bars of the heights $1, 4, 9, 16, 25, 36$ and the curve $y = x^2$. In (a) the bars stand on the intervals from 0 to 6 and reach over the curve. In (b) they stand on the intervals from 1 to 7 and stay under it.
:::

Archimedes used the formula for the sum of squares, written with lines, to find the areas of spirals and the volumes of solids [@heath1897, pages 107 to 109 and 162]. His bounds were of the same kind as @prop:sqc-bounds.

::: check chk:sqc-telescoping
1. Check $(k + 1)^3 - k^3 = 3k^2 + 3k + 1$ for $k = 5$.
2. Compute $\sum_{k=1}^{10} \left((k + 1)^3 - k^3\right)$ in two ways.
3. Check @prop:sqc-bounds for $n = 10$.
4. Which is larger, $1^2 + 2^2 + \dots + 100^2$ or $350\,000$? Answer without the formula, with @prop:sqc-bounds.
:::
