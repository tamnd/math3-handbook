---
title: "Better sums: midpoints and trapezoids"
---

The left and right sums have errors of the size $\frac1n$. For three correct decimals they need about a thousand strips. Two small changes do far better. Take the height of each rectangle at the middle of its strip, or replace each rectangle by a trapezoid under a chord.

## Two new sums

Keep the notation of @sec:are-rectangles: $n$ strips of width $\Delta x = \frac{b - a}{n}$ and points $x_k = a + k\,\Delta x$. The middle of the $k$-th piece $[x_{k-1}, x_k]$ is $m_k = \frac{x_{k-1} + x_k}{2}$.

::: definition def:are-better-sums (Midpoint and trapezoid sums)
The **midpoint sum** of $f$ on $[a, b]$ with $n$ strips is
$$ M_n = \Delta x \big(f(m_1) + f(m_2) + \dots + f(m_n)\big) = \Delta x \sum_{k=1}^{n} f(m_k). $$
The **trapezoid sum** replaces each strip by the trapezoid under the chord from $(x_{k-1}, f(x_{k-1}))$ to $(x_k, f(x_k))$:
$$ T_n = \sum_{k=1}^{n} \frac{f(x_{k-1}) + f(x_k)}{2}\,\Delta x. $$
:::

@fig:are-midpoint shows the midpoint sum, and @fig:are-trapezoid the trapezoid sum. In the midpoint sum, the piece that sticks out on one side of the middle nearly fills the gap on the other side. In the trapezoid sum, the chords hug the curve much more closely than the flat tops of rectangles do.

::: figure fig:are-midpoint {fig=s24-are-midpoint width=0.42}
The midpoint sum of $x^2$ on $[0, 1]$ with four strips. The height of each rectangle is the height of the curve at the dot in the middle of the strip. On the left of each dot the rectangle sticks out above the curve, and on the right it leaves a gap.
:::

::: figure fig:are-trapezoid {fig=s24-are-trapezoid width=0.42}
The trapezoid sum of $x^2$ on $[0, 1]$ with four strips. Chords join the points of the curve at $0, \frac14, \frac12, \frac34, 1$, and the region under the chords is cut into four trapezoids.
:::

The area of a trapezoid is the mean of its two parallel sides times its width, which gives the terms of $T_n$. Each end value $f(x_k)$ with $0 < k < n$ belongs to two neighbouring trapezoids, while $f(a)$ and $f(b)$ belong to one each. Collecting terms,
$$ T_n = \Delta x\left(\tfrac12 f(x_0) + f(x_1) + f(x_2) + \dots + f(x_{n-1}) + \tfrac12 f(x_n)\right) = \frac{L_n + R_n}{2}. $$
The last form says that the trapezoid sum is the mean of the left and right sums. When we already have $L_n$ and $R_n$, we get $T_n$ for free.

::: pitfall pit:are-trapezoid-ends (The ends count half)
In the trapezoid sum, the two end values $f(a)$ and $f(b)$ have the weight $\frac12$, and all the others the weight 1. With the weight 1 at the ends as well, the sum is too large by $\frac{f(a) + f(b)}{2}\,\Delta x$. Also, $M_n$ is not the mean of $L_n$ and $R_n$: it uses the values at the middles, which neither of them uses.
:::

::: example ex:are-four-sums (All four sums for the parabola)
For $x^2$ on $[0, 1]$ with $n = 4$, the middles are $\frac18, \frac38, \frac58, \frac78$, so
$$ M_4 = \frac14 \cdot \frac{1 + 9 + 25 + 49}{64} = \frac{84}{256} = \frac{21}{64} = 0.328\,125, \qquad T_4 = \frac{L_4 + R_4}{2} = \frac{22}{64} = 0.343\,75. $$
The area is $\frac13 = 0.333\,33\ldots$. The errors are $0.115$ for $L_4$, $0.135$ for $R_4$, $0.0104$ for $T_4$ and $0.0052$ for $M_4$. The new sums use four values of the function, as the old ones do, and they are more than ten times as accurate.
:::

## Exact errors for the parabola

For $x^2$ on $[0, 1]$ we can compute both new sums for every $n$, and see how the errors shrink.

::: proposition prop:are-parabola-errors (The errors for the parabola)
For $f(x) = x^2$ on $[0, 1]$ and every $n$,
$$ T_n = \frac13 + \frac{1}{6n^2} \qquad \text{and} \qquad M_n = \frac13 - \frac{1}{12n^2}. $$
:::

::: proof
From the proof of @thm:are-powers with $b = 1$, $L_n = \frac{(n - 1)(2n - 1)}{6n^2}$ and $R_n = \frac{(n + 1)(2n + 1)}{6n^2}$. So
$$ T_n = \frac{L_n + R_n}{2} = \frac{(2n^2 - 3n + 1) + (2n^2 + 3n + 1)}{12n^2} = \frac{4n^2 + 2}{12n^2} = \frac13 + \frac{1}{6n^2}. $$
The middles are $m_k = \frac{2k - 1}{2n}$, so $M_n = \frac{1}{n} \sum_{k=1}^{n} \frac{(2k - 1)^2}{4n^2}$. The sum of the first $n$ odd squares is the sum of all squares up to $(2n)^2$ minus the even squares $4 \cdot 1^2, 4 \cdot 2^2, \dots, 4n^2$. By @thm:sqc-squares,
$$ \sum_{k=1}^{n} (2k - 1)^2 = \frac{2n(2n + 1)(4n + 1)}{6} - 4 \cdot \frac{n(n + 1)(2n + 1)}{6} = \frac{2n(2n + 1)(2n - 1)}{6} = \frac{4n^3 - n}{3}. $$
So $M_n = \frac{4n^3 - n}{12n^3} = \frac13 - \frac{1}{12n^2}$.
:::

The errors of the new sums shrink like $\frac{1}{n^2}$, not like $\frac1n$. Double the number of strips, and the error falls to a quarter. Multiply it by ten, and the error falls a hundredfold. For an error below $0.001$, the trapezoid sum needs $\frac{1}{6n^2} < 0.001$, so $n \ge 13$, and the midpoint sum needs $n \ge 10$. The left sum has the error $\frac{1}{2n} - \frac{1}{6n^2}$, so it needs $n \ge 500$.

There is more in the formulas. The trapezoid error is twice the midpoint error, with the other sign. So the mixture $\frac{2M_n + T_n}{3}$ has the error $\frac{2}{3}\left(-\frac{1}{12n^2}\right) + \frac13 \cdot \frac{1}{6n^2} = 0$: it gives $\frac13$ exactly, for every $n$. This mixture is called *Simpson's rule*, and @exr:are-simpson shows that it is exact for every cubic polynomial.

## Straight lines and bent curves

Why are the new sums so good? On a straight piece of graph they make no error at all.

::: proposition prop:are-lines (No error for a straight line)
Let $f(x) = px + q$, with $f \ge 0$ on $[a, b]$. Then $M_n = T_n = A$ for every $n$.
:::

::: proof
Under a straight line, each strip is a trapezoid, so its area is the term $\frac{f(x_{k-1}) + f(x_k)}{2}\,\Delta x$ of $T_n$. Adding gives $T_n = A$. For a straight line, the height at the middle is the mean of the heights at the ends: $f(m_k) = p \cdot \frac{x_{k-1} + x_k}{2} + q = \frac{f(x_{k-1}) + f(x_k)}{2}$. So each term of $M_n$ equals the term of $T_n$, and $M_n = T_n$.
:::

A smooth graph looks almost straight on a short piece, so the new sums make only a small error on each strip. The left and right sums make an error even for a straight line. On each strip their error is a triangle with base $\Delta x$ and height $f(x_k) - f(x_{k-1})$, and these heights add up to $f(b) - f(a)$. So the total error is about $\frac12\big(f(b) - f(a)\big)\Delta x$, which shrinks like $\frac1n$. The errors of $M_n$ and $T_n$ come only from the bending of the graph, and they are smaller by another factor $\Delta x$.

The bending also decides the sign. The graphs of $x^2$ and $\frac1x$ bend upwards, like a bowl. Then the chords lie above the graph, and $T_n$ is too large. And $M_n$ is too small: the midpoint rectangle has the same area as the trapezoid under the line that touches the graph at the middle, and this line lies under a bowl. So for such graphs $M_n \le A \le T_n$. For a graph that bends downwards, like $\sqrt x$, the order turns round.

::: example ex:are-ln-errors (Better sums for ln 2)
For $\frac1x$ on $[1, 2]$ with $n = 4$, the errors are $0.066$ for the left sum, $0.0039$ for the trapezoid sum and $0.0019$ for the midpoint sum. With $n = 8$ they are $0.032$, $0.000\,98$ and $0.000\,49$. The left error halves, while the other two fall to a quarter. The sum $M_{10} = 0.692\,835$ gives $\ln 2$ to three decimals, which the left sum does not reach before $n = 500$.
:::

@fig:are-errors draws the three errors for $n = 1, \dots, 12$. The left sums crawl down towards the axis, while the other two reach it in a few steps.

::: figure fig:are-errors {fig=s24-are-errors width=0.8}
The errors of the left, trapezoid and midpoint sums for the area $\ln 2$ under $\frac1x$ from 1 to 2, against the number $n$ of strips. The left errors shrink like $\frac{1}{4n}$, and the other two like $\frac{1}{16n^2}$ and $\frac{1}{32n^2}$.
:::

::: check chk:are-midpoint-trapezoid
1. Compute $M_2$ and $T_2$ for $f(x) = x^3$ on $[0, 2]$, and compare with the area 4.
2. A table gives $f(0) = 3$, $f(1) = 5$, $f(2) = 6$, $f(3) = 6$, $f(4) = 4$. Compute $T_4$ on $[0, 4]$.
3. Use @prop:are-parabola-errors to find the smallest $n$ for which $M_n$ for $x^2$ on $[0, 1]$ is within $10^{-6}$ of $\frac13$.
4. Why is the midpoint sum of $f(x) = 2x + 1$ on $[0, 5]$ with one strip already the exact area? Compute it.
:::
