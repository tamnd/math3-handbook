---
title: "Rectangles under a curve"
---

We know the areas of rectangles, triangles and trapezoids, and of every shape that can be cut into them. A region with a curved side cannot be cut into such pieces. But it can be cut into thin strips, and a thin strip under a curve looks almost like a rectangle. This section turns that remark into two numbers that enclose the area.

## Strips and sums

Let $f$ be a function with $f(x) \ge 0$ on an interval $[a, b]$. The region under $f$ is the set of points $(x, y)$ with $a \le x \le b$ and $0 \le y \le f(x)$. It is bounded by the graph above, the $x$-axis below and the two vertical lines $x = a$ and $x = b$ at the sides. We take for granted that it has an area $A$, with the two rules of S3. A region inside another has no more area. And when a region is cut into pieces, their areas add up to the area of the whole.

Cut the interval $[a, b]$ into $n$ pieces of equal width
$$ \Delta x = \frac{b - a}{n}. $$
The symbol $\Delta x$, read "delta x", is one name, not a product: it stands for a small change in $x$. The points of the cut are
$$ x_0 = a, \quad x_1 = a + \Delta x, \quad x_2 = a + 2\Delta x, \quad \dots, \quad x_n = a + n\Delta x = b, $$
that is, $x_k = a + k\,\Delta x$. Over each piece $[x_{k-1}, x_k]$ stands a strip of the region. We replace the strip by a rectangle of width $\Delta x$. Its height is the height of the graph at one end of the piece.

::: definition def:are-sums (Left and right sums)
The **left sum** of $f$ on $[a, b]$ with $n$ strips is the sum of the areas of the rectangles whose heights are the values of $f$ at the left ends of the pieces:
$$ L_n = f(x_0)\,\Delta x + f(x_1)\,\Delta x + \dots + f(x_{n-1})\,\Delta x = \Delta x \sum_{k=0}^{n-1} f(x_k). $$
The **right sum** uses the right ends:
$$ R_n = f(x_1)\,\Delta x + f(x_2)\,\Delta x + \dots + f(x_n)\,\Delta x = \Delta x \sum_{k=1}^{n} f(x_k). $$
:::

The two sums share the terms $f(x_1)\,\Delta x, \dots, f(x_{n-1})\,\Delta x$. They differ in one term at each end: the left sum has $f(a)\,\Delta x$, and the right sum has $f(b)\,\Delta x$ instead. So
$$ R_n - L_n = \big(f(b) - f(a)\big)\,\Delta x, $$
a fact that we use below.

::: example ex:are-square-four (Four strips under the parabola)
Take $f(x) = x^2$ on $[0, 1]$ and $n = 4$, so $\Delta x = \frac14$ and the points are $0, \frac14, \frac12, \frac34, 1$. The heights are $0, \frac{1}{16}, \frac{4}{16}, \frac{9}{16}, 1$. So
$$ L_4 = \frac14\left(0 + \frac{1}{16} + \frac{4}{16} + \frac{9}{16}\right) = \frac{14}{64} = 0.21875, \qquad R_4 = \frac14\left(\frac{1}{16} + \frac{4}{16} + \frac{9}{16} + \frac{16}{16}\right) = \frac{30}{64} = 0.46875. $$
:::

@fig:are-left-right shows the two sums of the example. The left rectangles lie under the curve, so they fit inside the region. The right rectangles stick out above it, so together they cover the region.

::: figure fig:are-left-right {fig=s24-are-left-right width=0.8}
The left sum and the right sum of $x^2$ on $[0, 1]$ with four strips. Each left rectangle takes its height at the left end of its strip and lies under the curve. Each right rectangle takes its height at the right end and sticks out above it.
:::

## The area lies between the sums

The picture of the example holds for every increasing function. If $f$ increases on a piece $[x_{k-1}, x_k]$, then its lowest value on the piece is at the left end and its highest at the right end.

::: proposition prop:are-between (The sums enclose the area)
Let $f \ge 0$ be increasing on $[a, b]$, and let $A$ be the area under $f$ from $a$ to $b$. Then for every $n$,
$$ L_n \le A \le R_n. $$
If $f \ge 0$ is decreasing, the inequalities turn round: $R_n \le A \le L_n$.
:::

::: proof
Let $f$ be increasing. On the piece $[x_{k-1}, x_k]$, every height $f(x)$ lies between $f(x_{k-1})$ and $f(x_k)$. So the rectangle of height $f(x_{k-1})$ over the piece lies inside the strip of the region, and the rectangle of height $f(x_k)$ contains the strip. By the first rule of area, the area of the strip lies between $f(x_{k-1})\,\Delta x$ and $f(x_k)\,\Delta x$. By the second rule, $A$ is the sum of the areas of the $n$ strips. Adding the $n$ inequalities gives $L_n \le A \le R_n$. For a decreasing $f$ the left end gives the highest value, and the same argument gives $R_n \le A \le L_n$.
:::

For $x^2$ on $[0, 1]$ the example gives $0.21875 \le A \le 0.46875$. That is not yet much, but more strips help. The table lists the two sums for more strips. The values come from formulas that we prove in @sec:are-sums.

| $n$ | $L_n$ | $R_n$ | $R_n - L_n$ |
|---:|---:|---:|---:|
| 4 | 0.21875 | 0.46875 | 0.25 |
| 10 | 0.285 | 0.385 | 0.1 |
| 100 | 0.32835 | 0.33835 | 0.01 |
| 1000 | 0.332\,833\,5 | 0.333\,833\,5 | 0.001 |

The sums close in from both sides on a number near $0.333$. The gap in the last column is $\frac1n$, and the next proposition explains it.

## The gap between the sums

::: proposition prop:are-gap (The gap between the left and the right sum)
Let $f$ be increasing on $[a, b]$. Then
$$ R_n - L_n = \frac{\big(f(b) - f(a)\big)(b - a)}{n}. $$
So each of the sums $L_n$ and $R_n$ differs from the area $A$ by at most this amount.
:::

::: proof
We saw above that $R_n - L_n = \big(f(b) - f(a)\big)\Delta x$, since all the other terms cancel. With $\Delta x = \frac{b - a}{n}$, this is the formula. By @prop:are-between, $A$ lies between $L_n$ and $R_n$. So the distance from $A$ to either sum is at most the distance between the two sums.
:::

@fig:are-slivers shows the cancellation. The difference $R_n - L_n$ is made of thin slivers, one on top of each left rectangle. Slide them all to the right, into the last strip. They stack without gaps into one column of width $\Delta x$, from the height $f(a)$ to the height $f(b)$.

::: figure fig:are-slivers {fig=s24-are-slivers width=0.75}
On the left, the slivers by which the right sum of $x^2$ on $[0, 1]$ with six strips exceeds the left sum. On the right, the same slivers slid into the last strip. They fill one column of width $\frac16$ and height $f(1) - f(0) = 1$.
:::

The gap shrinks like $\frac1n$: ten times as many strips give a gap ten times as small. For $x^2$ on $[0, 1]$, the gap is $\frac1n$, as the table showed. If we use only this gap, we need $n \ge 1000$ to be sure of the area within $0.001$. A spreadsheet adds a thousand numbers in no time, but by hand this is slow. @sec:are-midpoint-trapezoid finds sums that do much better.

::: pitfall pit:are-left-lower (The left sum is not always the lower one)
For an increasing function, the left sum is too small and the right sum too large. For a decreasing function it is the other way round: the left rectangles stick out above the curve. And for a function that goes up and down, such as $\sin x$ on $[0, \pi]$, neither sum is a bound in general. Then cut the interval at the top or the bottom of the graph, and treat each part on its own, where the function is increasing or decreasing.
:::

::: check chk:are-rectangles
1. Compute $L_4$ and $R_4$ for $f(x) = x$ on $[0, 2]$. Compare them with the area of the triangle under the line.
2. Compute $L_2$ and $R_2$ for $f(x) = 1 + x^3$ on $[0, 2]$. Which one is larger than the area?
3. How many strips make the gap between $L_n$ and $R_n$ for $f(x) = x^3$ on $[0, 2]$ at most $0.01$?
4. For $f(x) = \frac{1}{x}$ on $[1, 3]$ with $n = 2$, which sum is larger? Compute both.
:::
