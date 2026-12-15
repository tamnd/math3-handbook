---
title: Area under a graph
---

We know the area of a rectangle: its width times its height. A triangle is half a rectangle, and a polygon is a union of triangles, so polygons have areas too. The region under the graph of $x^2$ over $[0, 1]$ in @fig:ri-area-problem has a curved side, and no finite set of triangles fills it. We do not try to define its area at once. We first find numbers that are too small and numbers that are too large.

Cut $[0, 1]$ into $n$ pieces of width $1/n$, with the points $0, \tfrac1n, \tfrac2n, \dots, 1$. Over the piece $[\tfrac{k-1}{n}, \tfrac{k}{n}]$ the function $x^2$ increases, so its smallest value is $(\tfrac{k-1}{n})^2$ and its largest value is $(\tfrac kn)^2$. A rectangle of the first height lies inside the region, and a rectangle of the second height contains the part of the region over the piece. With $n = 4$ the inner rectangles have the total area
$$ \frac14 \Big( 0 + \frac1{16} + \frac4{16} + \frac9{16} \Big) = \frac{14}{64} = 0.21875 , $$
and the outer rectangles have the total area
$$ \frac14 \Big( \frac1{16} + \frac4{16} + \frac9{16} + \frac{16}{16} \Big) = \frac{30}{64} = 0.46875 . $$
If the region has an area at all, it lies between these two numbers. With $n = 10$ the two numbers are $0.285$ and $0.385$, and the interval is shorter.

::: example ex:ri-squares (Inner and outer areas for $x^2$)
For general $n$ the inner area is
$$ L_n = \frac1n \sum_{k=1}^{n} \Big( \frac{k-1}{n} \Big)^2 = \frac{1}{n^3} \sum_{j=0}^{n-1} j^2 = \frac{(n-1)n(2n-1)}{6n^3} , $$
by the formula $1^2 + 2^2 + \dots + m^2 = m(m+1)(2m+1)/6$, which F1, Chapter 7, proves by induction. In the same way the outer area is
$$ U_n = \frac{1}{n^3} \sum_{k=1}^{n} k^2 = \frac{n(n+1)(2n+1)}{6n^3} . $$
The two sums differ only in the first and the last term, so $U_n - L_n = \frac{1}{n^3}(n^2 - 0) = \frac1n$. Multiply out: $L_n = \frac13 - \frac{1}{2n} + \frac{1}{6n^2}$ and $U_n = \frac13 + \frac{1}{2n} + \frac{1}{6n^2}$. So $L_n < \tfrac13 < U_n$ for each $n$.
:::

The number $\tfrac13$ lies between each inner area and each outer area. It is the only such number. If a number $A$ also lies between $L_n$ and $U_n$ for each $n$, then $|A - \tfrac13| \le U_n - L_n = \frac1n$ for each $n$, and the Archimedean property (@cor:reals-one-over-n) gives $A = \tfrac13$. This is how the chapter defines area: the area under the graph is the unique number between all inner and all outer staircases, when there is exactly one such number. The school value $\tfrac13$ is right, and now we know why.

The example used three facts that each sensible notion of area must have. We list them, since the integral must have them too.

1. A rectangle of width $w$ and height $h$ has the area $wh$.
2. A region that lies inside another region has an area that is no larger.
3. A region cut by a vertical line into two parts has the sum of the areas of the parts as its area.

By fact 1 the staircases have the areas $L_n$ and $U_n$. Fact 2 puts the area of the region between them, and fact 3 lets us add the rectangles piece by piece.

Two changes turn this computation into a general definition. First, the function need not be monotone. On a piece where $f$ goes up and down, the right height for the inner rectangle is the infimum of $f$ on the piece, and for the outer rectangle the supremum. The infimum need not be a value at an end of the piece, and need not be a value at all when $f$ is not continuous. Completeness of $\mathbb{R}$ guarantees that the infimum and the supremum exist when $f$ is bounded. Second, the pieces need not have equal widths. A curve that is steep in one place and flat in another is better served by narrow pieces where it is steep. So we allow all finite cuts of $[a, b]$.

A function can also take negative values, as in @fig:ri-area-problem (b). The rectangles of the staircases then have negative heights, and they count with the sign $-$. The integral of such a function is a signed area: the area above the axis minus the area below it. For the function $g(x) = 0.6(x - 1)(x - 2.6)$ on $[0, 3.4]$ of the figure, the two positive parts and the negative part together give $0.68$, a number that we compute in Chapter 11. Signed area is what the applications ask for. If $v(t)$ is the velocity of a car along a road, the integral of $v$ over a time interval is the change of position. Time spent driving backwards counts with the sign $-$.

::: remark rem:ri-why-define (Why a definition is needed)
At school the integral is defined as "the change of an antiderivative". That definition assumes that an antiderivative exists, and it gives no meaning to the integral of a function that has none, such as a step function with a jump. It also hides why the integral is an area. The definition by staircases works for each bounded function for which the staircases close up, and Chapter 11 then proves the school rule as a theorem: the fundamental theorem of calculus.
:::

::: check chk:ri-area
1. Compute the inner and the outer area for $x^2$ on $[0, 1]$ with $n = 5$ equal pieces, and check that $U_5 - L_5 = \tfrac15$.
2. For $f(x) = 1 - x^2$ on $[0, 1]$, which end of each piece gives the inner rectangle? Express the inner and outer areas through $L_n$ and $U_n$ of @ex:ri-squares.
3. Why does the argument with $|A - \tfrac13| \le \tfrac1n$ show that $A = \tfrac13$, and not only that $A$ is close to $\tfrac13$?
:::
