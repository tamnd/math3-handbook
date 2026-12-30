---
title: "Density curves"
---

In Chapter 2 we drew a histogram on a density scale. The height of a bar is the proportion of the data in its interval, divided by the width of the interval. Then the area of each bar is the proportion of the data in it, and the areas of all the bars add up to 1. With more data and narrower bars, the outline of such a histogram often looks like a smooth curve. In this section we use the curve in place of the bars.

## Area is proportion

::: definition def:nor-density (Density curve)
A **density curve** is the graph of a function $f$ with $f(x) \ge 0$ for every $x$, such that the total area between the graph and the $x$-axis is 1. For numbers $a < b$, the area under the curve over the interval from $a$ to $b$ is the proportion of the curve in this interval.
:::

A density curve describes a list of data, or the values of a random quantity, when the area over each interval is close to the proportion of the values in the interval. The curve is a model. It does not describe any single value, and it smooths out the small bumps of a histogram.

::: example ex:nor-bus (Waiting for a bus)
A bus comes every 10 minutes, and you arrive at a random time. Your waiting time is a number from 0 to 10 minutes, and no part of this interval is more likely than another part of the same length. The density curve is the segment at the height $0.1$ over the interval $[0, 10]$ (@fig:nor-density (a)). The area under it is a rectangle of the area $10 \times 0.1 = 1$. The proportion of waits from 2 to 5 minutes is the area $3 \times 0.1 = 0.3$. So you wait from 2 to 5 minutes about 30% of the time.
:::

::: figure fig:nor-density {fig=s22-nor-density width=0.95}
(a) The density curve of a waiting time from 0 to 10 minutes. The area over $[2, 5]$ is 0.3. (b) The density curve $y = \frac{x}{2}$ on $[0, 2]$. The area to the left of $\sqrt{2}$ is $\frac12$, so $\sqrt{2}$ is its median.
:::

::: example ex:nor-triangle (A curve that slopes)
Let $f(x) = \frac{x}{2}$ for $0 \le x \le 2$, and $f(x) = 0$ for all other $x$. The region under the graph is a triangle with the base 2 and the height 1, so its area is $\frac12 \times 2 \times 1 = 1$. This is a density curve (@fig:nor-density (b)). For $0 \le t \le 2$, the area to the left of $t$ is a triangle with the base $t$ and the height $\frac{t}{2}$, so it is $\frac{t^2}{4}$. The proportion from 0 to 1 is $\frac14$, and the proportion from 1 to 2 is $1 - \frac14 = \frac34$. Large values are more common than small values here, because the curve is higher on the right.
:::

::: pitfall pit:nor-height (The height is not a proportion)
The height of a density curve is not a proportion and can be larger than 1. In @ex:nor-triangle the height at $x = 2$ is 1, and the curve $y = x$ on $[0, \sqrt{2}]$ is a density curve with the height $\sqrt{2} > 1$ at the right end. Only areas are proportions. A tall curve over a short interval can still have a small area.
:::

## Single values

How much of a density curve lies over one single number $c$? The answer is none.

::: proposition prop:nor-point (One value has the proportion 0)
Let $f$ be a density curve with $f(x) \le M$ for every $x$. Then the area under the curve over a single number $c$ is 0. So for $a < b$, the proportions over $a \le x \le b$, over $a < x < b$ and over $a \le x < b$ are all equal.
:::

::: proof
The region under the curve over the number $c$ is a vertical segment from $(c, 0)$ to $(c, f(c))$. Let $h > 0$. The segment lies inside the rectangle with the corners $(c, 0)$ and $(c + h, M)$, which has the area $Mh$. So the area of the segment is a number $A \ge 0$ with $A \le Mh$ for every $h > 0$. If $A > 0$ and $M > 0$, the choice $h = \frac{A}{2M}$ gives $A \le \frac{A}{2}$, which is false. If $M = 0$, then $A \le 0$. So $A = 0$. The intervals in the second statement differ from $[a, b]$ by one or two single numbers, so their areas are equal.
:::

For data, this means that a density curve does not care whether we write "less than" or "at most". For counts, such as the number of heads, it matters, and we come back to this in @sec:nor-data.

## The median of a density curve

For a list of data, the median has half of the values on each side. For a density curve, we use areas.

::: definition def:nor-median (Median of a density curve)
A **median of a density curve** is a number $m$ such that the area under the curve to the left of $m$ is $\frac12$.
:::

Then the area to the right of $m$ is $1 - \frac12 = \frac12$ too. In @ex:nor-triangle the area to the left of $m$ is $\frac{m^2}{4}$. It is $\frac12$ when $m^2 = 2$, so the median is $\sqrt{2} \approx 1.41$. It lies to the right of 1, the middle of the interval, because the curve is higher on the right.

::: proposition prop:nor-symmetric-median (The centre of a symmetric curve)
Let $f$ be a density curve that is symmetric about the line $x = c$, that is, $f(c - t) = f(c + t)$ for every $t$. Then $c$ is a median of the curve.
:::

::: proof
The mirror in the line $x = c$ sends the point $(c - t, y)$ to the point $(c + t, y)$. Since $f(c - t) = f(c + t)$, it sends the region under the curve to the left of $c$ onto the region under the curve to the right of $c$. A mirror does not change areas, so the two regions have the same area $A$. The line $x = c$ has the area 0 by @prop:nor-point, so $A + A = 1$ and $A = \frac12$.
:::

::: remark rem:nor-mean
Each density curve of this book also has a mean: the point on the $x$-axis where the region under the curve would balance, if it were cut out of a flat sheet of metal. Its exact definition needs calculus, which you meet in N1. For a list of data whose histogram follows the curve closely, the mean of the list is close to the mean of the curve. For a symmetric curve, the balance point is the centre, so the mean and the median are equal. On a curve with a long tail to the right, the mean lies to the right of the median, as for data in Chapter 2.
:::

::: check chk:nor-density
1. The function $f(x) = 0.25$ on $[0, 4]$, and 0 elsewhere, gives a density curve. Check that the total area is 1, and find the proportion from 1 to 2.5.
2. Is the graph of $f(x) = 0.5$ on $[0, 3]$, and 0 elsewhere, a density curve? Give a reason.
3. Find the median of the density curve of the waiting time in @ex:nor-bus.
:::
