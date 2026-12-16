---
title: "Exact areas from sums"
---

The table of @sec:are-rectangles suggests that the area under $x^2$ from 0 to 1 is $\frac13$. A table cannot prove it, as Chapter 8 warned. But the sums $L_n$ and $R_n$ for $x^2$ have a closed form, thanks to the sum of squares of S20, and then the limits of Chapter 8 finish the work.

## The area under a power

The sum of the first $n$ whole numbers, squares and cubes are, by @prop:gau-first-n, @thm:sqc-squares and @thm:sqc-cubes,
$$ \sum_{k=1}^{n} k = \frac{n(n + 1)}{2}, \qquad \sum_{k=1}^{n} k^2 = \frac{n(n + 1)(2n + 1)}{6}, \qquad \sum_{k=1}^{n} k^3 = \left(\frac{n(n + 1)}{2}\right)^2. $$

::: theorem thm:are-powers (The areas under x, x squared and x cubed)
Let $b > 0$. The areas under $x$, $x^2$ and $x^3$ from 0 to $b$ are
$$ \frac{b^2}{2}, \qquad \frac{b^3}{3} \qquad \text{and} \qquad \frac{b^4}{4}. $$
:::

::: proof
We prove the middle one. Let $A$ be the area under $x^2$ from 0 to $b$. With $n$ strips, $\Delta x = \frac{b}{n}$ and $x_k = \frac{kb}{n}$. The right sum is
$$ R_n = \frac{b}{n} \sum_{k=1}^{n} \frac{k^2 b^2}{n^2} = \frac{b^3}{n^3} \cdot \frac{n(n + 1)(2n + 1)}{6} = \frac{b^3}{6}\left(1 + \frac1n\right)\left(2 + \frac1n\right). $$
The left sum has the terms for $k = 0, \dots, n - 1$. Its first term is $f(0)\,\Delta x = 0$, so it is the right sum without its last term $\frac{b}{n} \cdot b^2$:
$$ L_n = R_n - \frac{b^3}{n} = \frac{b^3}{6}\left(1 - \frac1n\right)\left(2 - \frac1n\right). $$
The last step is a short computation: both sides equal $\frac{b^3}{6}\left(2 - \frac3n + \frac{1}{n^2}\right)$. Since $\frac1n \to 0$, the rules of @thm:sql-rules give
$$ L_n \to \frac{b^3}{6} \cdot 1 \cdot 2 = \frac{b^3}{3} \qquad \text{and} \qquad R_n \to \frac{b^3}{3}. $$
By @prop:are-between, $L_n \le A \le R_n$ for every $n$. The constant sequence $A, A, A, \dots$ is squeezed between two sequences with the limit $\frac{b^3}{3}$, so by @thm:sql-squeeze its limit, which is $A$, equals $\frac{b^3}{3}$.

For $x^3$ the same steps give $R_n = \frac{b^4}{n^4} \cdot \frac{n^2(n + 1)^2}{4} = \frac{b^4}{4}\left(1 + \frac1n\right)^2 \to \frac{b^4}{4}$, and $L_n = R_n - \frac{b^4}{n} \to \frac{b^4}{4}$. For $x$ the region is a triangle with base $b$ and height $b$, and the sums give the same answer $\frac{b^2}{2}$ (@exr:are-line).
:::

So the shaded area of @fig:are-opening is exactly $\frac13$: the parabola takes one third of the unit square, and the region above it two thirds. The pattern of the theorem is plain: the area under $x^m$ from 0 to $b$ is $\frac{b^{m+1}}{m + 1}$ for $m = 1, 2, 3$. It holds for every whole $m$, and @exr:are-fourth proves it for $m = 4$.

Areas over other intervals follow from the rule that areas of pieces add up. The region under $x^2$ from 0 to 2 is made of the region from 0 to 1 and the region from 1 to 2. So the area from 1 to 2 is $\frac83 - \frac13 = \frac73$. In the same way, for $0 \le a < b$,
$$ \text{the area under } x^2 \text{ from } a \text{ to } b \text{ is } \frac{b^3 - a^3}{3}. $$
The parabola is symmetric about the $y$-axis, so the area under $x^2$ from $-1$ to $0$ equals the area from 0 to 1, which is $\frac13$. With this, the formula $\frac{b^3 - a^3}{3}$ holds for every $a < b$, also when $a$ is negative (@exr:are-negative).

## The parabolic segment of Archimedes

A line that cuts a parabola twice cuts off a *parabolic segment*: the region between the chord and the arc of the parabola. Archimedes found its area by a long argument with triangles. With the formula for the area under $x^2$ we get it in a few lines.

::: proposition prop:are-archimedes (The theorem of Archimedes)
Let $a < b$, and let the chord from $(a, a^2)$ to $(b, b^2)$ cut off a segment of the parabola $y = x^2$. Then the segment has area $\frac{(b - a)^3}{6}$. The triangle whose corners are the ends of the chord and the point of the parabola at $m = \frac{a + b}{2}$ has area $\frac{(b - a)^3}{8}$. So the segment is $\frac43$ of the triangle.
:::

::: proof
The region under the chord from $a$ to $b$ is a trapezoid with parallel sides $a^2$ and $b^2$ and width $b - a$. The segment is this trapezoid minus the region under the parabola. So its area is
$$ \frac{(b - a)(a^2 + b^2)}{2} - \frac{b^3 - a^3}{3} = (b - a)\left(\frac{a^2 + b^2}{2} - \frac{a^2 + ab + b^2}{3}\right) = (b - a) \cdot \frac{a^2 - 2ab + b^2}{6} = \frac{(b - a)^3}{6}, $$
where we used $b^3 - a^3 = (b - a)(a^2 + ab + b^2)$. For the triangle, the vertical line $x = m$ meets the chord at the height $\frac{a^2 + b^2}{2}$, the mean of the two end heights, and meets the parabola at the height $m^2 = \frac{(a + b)^2}{4}$. The vertical segment between them has length
$$ \frac{a^2 + b^2}{2} - \frac{(a + b)^2}{4} = \frac{2a^2 + 2b^2 - a^2 - 2ab - b^2}{4} = \frac{(b - a)^2}{4}. $$
It cuts the triangle into two triangles with this common side. Their heights, measured across, are $m - a$ and $b - m$, which add up to $b - a$. So the triangle has area $\frac12 \cdot \frac{(b - a)^2}{4} \cdot (b - a) = \frac{(b - a)^3}{8}$. Finally $\frac{(b - a)^3}{6} = \frac43 \cdot \frac{(b - a)^3}{8}$.
:::

@fig:are-parabola shows the case $a = -1$ and $b = 2$. The trapezoid under the chord has area $\frac{3(1 + 4)}{2} = \frac{15}{2}$, the region under the parabola has area $\frac{8 - (-1)}{3} = 3$, and the segment has area $\frac{15}{2} - 3 = \frac92 = \frac{3^3}{6}$. The area of the segment depends on the width $b - a$ and on nothing else. A chord of width 3 cuts off the area $\frac92$ wherever it lies on the parabola.

::: figure fig:are-parabola {fig=s24-are-parabola width=0.45}
The parabolic segment cut off from $y = x^2$ by the chord from $(-1, 1)$ to $(2, 4)$. The dashed triangle has its third corner on the parabola at $x = \frac12$. The segment has area $\frac92$, the triangle $\frac{27}{8}$, and $\frac92 = \frac43 \cdot \frac{27}{8}$.
:::

## The area under 1/x

The sums of powers gave exact formulas. For $f(x) = \frac1x$ on $[1, 2]$ there is no such formula for $\sum \frac{1}{1 + k/n}$, but the sums still pin down the area. The function decreases, so by @prop:are-between, $R_n \le A \le L_n$, and by the same argument as @prop:are-gap, the gap is $\frac{(1 - \frac12) \cdot 1}{n} = \frac{1}{2n}$. @fig:are-one-over-x shows the sums for $n = 5$.

::: figure fig:are-one-over-x {fig=s24-are-one-over-x width=0.5}
The region under $y = \frac1x$ from 1 to 2 with five strips. The shaded rectangles form the right sum $R_5 = 0.6456$, and the outlined ones the left sum $L_5 = 0.7456$.
:::

A spreadsheet gives more:

| $n$ | $R_n$ | $L_n$ |
|---:|---:|---:|
| 5 | 0.645\,635 | 0.745\,635 |
| 10 | 0.668\,771 | 0.718\,771 |
| 100 | 0.690\,653 | 0.695\,653 |
| 1000 | 0.692\,897 | 0.693\,397 |

So the area lies between $0.6928$ and $0.6934$. The calculator gives $\ln 2 = 0.693\,147\ldots$, the natural logarithm of S18. This is no accident.

::: proposition prop:are-stretch (Stretching the region under 1/x)
Let $c > 0$ and $t > 1$. The area under $\frac1x$ from $c$ to $ct$ equals the area under $\frac1x$ from 1 to $t$.
:::

::: proof
Take the right sums of both regions with $n$ strips. For the region from 1 to $t$, the width is $\Delta x = \frac{t - 1}{n}$ and the points are $x_k = 1 + k\,\Delta x$. For the region from $c$ to $ct$, the width is $c\,\Delta x$ and the points are $c x_k$. The $k$-th rectangle of the second sum has area
$$ \frac{1}{c x_k} \cdot c\,\Delta x = \frac{1}{x_k}\,\Delta x, $$
the same as the $k$-th rectangle of the first sum. So the two right sums are equal for every $n$, and so are the two left sums. Both areas lie between the same two numbers, whose gap $\frac{(1 - 1/t)(t - 1)}{n}$ tends to 0. So the two areas are equal.
:::

The stretch is clear in a picture: multiply all widths by $c$ and all heights by $\frac1c$, and no area changes. Now write $F(t)$ for the area under $\frac1x$ from 1 to $t$. The region from 1 to $st$ is made of the region from 1 to $s$ and the region from $s$ to $st$, and by @prop:are-stretch the second one has the area $F(t)$. So
$$ F(st) = F(s) + F(t). $$
This is the law of the product @thm:logl-product of a logarithm. For example $F(4) = 2F(2) = 1.386$, and indeed $\ln 4 = 1.386\,29\ldots$. In N1 we prove that $F(t) = \ln t$ for every $t > 1$: the area under $\frac1x$ from 1 to $e$ is exactly 1. Here we accept it on the evidence of the tables, and we use it in @sec:are-area-function.

::: check chk:are-sums
1. Find the area under $x^2$ from 0 to 3, and from 2 to 3.
2. Find the area under $x^3$ from 1 to 2.
3. Find the area of the segment cut off from $y = x^2$ by the line $y = 2x + 3$. (First find where the line meets the parabola.)
4. Use @prop:are-stretch to show that the area under $\frac1x$ from 3 to 6 equals the area from 1 to 2.
:::
