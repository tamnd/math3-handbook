---
title: "The graph of the inverse"
---

The inverse swaps inputs and outputs. On the graph, it swaps the two coordinates of each point. In this section we see that this swap is a mirror in the line $y = x$, and we use it to draw the graph of $f^{-1}$ without a formula.

## Swapping the coordinates

::: proposition prop:finv-swap (The points of the inverse)
Let $f$ be one-to-one. A point $(a, b)$ lies on the graph of $f$ exactly when the point $(b, a)$ lies on the graph of $f^{-1}$.
:::

::: proof
The point $(a, b)$ lies on the graph of $f$ exactly when $a$ is in the domain of $f$ and $f(a) = b$. By @def:finv-inverse, this holds exactly when $b$ is in the domain of $f^{-1}$ and $f^{-1}(b) = a$, that is, when $(b, a)$ lies on the graph of $f^{-1}$.
:::

For example, $f(x) = 2x + 3$ has $f(1) = 5$, so $(1, 5)$ is on its graph. Then $(5, 1)$ is on the graph of $f^{-1}(x) = \frac{x - 3}{2}$, and indeed $\frac{5 - 3}{2} = 1$.

The mirror image of a point $P$ in a line $\ell$ is the point $P'$ such that $\ell$ is the perpendicular bisector of the segment $PP'$. If $P$ lies on $\ell$, then $P' = P$. Chapter 2 used the mirrors in the axes, where $(a, b)$ goes to $(a, -b)$ or $(-a, b)$. Now we need the mirror in the diagonal line $y = x$.

::: theorem thm:finv-mirror (The mirror in the line y = x)
The mirror image of the point $(a, b)$ in the line $y = x$ is the point $(b, a)$. So the graph of $f^{-1}$ is the mirror image of the graph of $f$ in the line $y = x$.
:::

::: proof
If $a = b$, the point lies on the line, and $(b, a) = (a, b)$ is its own mirror image. Let $a \ne b$. The midpoint of the segment from $(a, b)$ to $(b, a)$ is $\left(\frac{a + b}{2}, \frac{a + b}{2}\right)$, and it lies on the line $y = x$. The slope of the segment is $\frac{a - b}{b - a} = -1$, and the slope of the line $y = x$ is 1. The product of the slopes is $-1$, so the segment is perpendicular to the line, by S14, Chapter 5. So the line $y = x$ is the perpendicular bisector of the segment, and $(b, a)$ is the mirror image of $(a, b)$. The second sentence of the theorem follows from @prop:finv-swap.
:::

@fig:finv-mirror shows the lines $y = 2x + 3$ and $y = \frac{x - 3}{2}$. The points $(1, 5)$ and $(5, 1)$ are mirror images, and so are $(-1, 1)$ and $(1, -1)$. The two lines meet at $(-3, -3)$, on the mirror line.

::: figure fig:finv-mirror {fig=s17-finv-mirror width=0.7}
The graphs of $f(x) = 2x + 3$ (solid) and $f^{-1}(x) = \frac{x - 3}{2}$ (dashed) are mirror images in the line $y = x$ (dotted). The point $(1, 5)$ goes to $(5, 1)$, and the common point $(-3, -3)$ lies on the mirror line.
:::

To draw the graph of $f^{-1}$, mark a few points $(a, b)$ of the graph of $f$, swap their coordinates, and join the new points in the same order. A steep part of the graph of $f$ becomes a flat part of the graph of $f^{-1}$. A line with the slope $m \ne 0$ becomes a line with the slope $\frac1m$: in @fig:finv-mirror the slopes are 2 and $\frac12$.

::: example ex:finv-cube-graph (The cube root)
The graph of $y = \sqrt[3]{x}$ is the mirror image of the graph of $y = x^3$, as in @fig:finv-cube. The points $(2, 8)$ and $\left(\frac12, \frac18\right)$ of the cube give the points $(8, 2)$ and $\left(\frac18, \frac12\right)$ of the cube root. Near the origin the cube is flat, so the cube root is steep there. The graphs meet at $(-1, -1)$, $(0, 0)$ and $(1, 1)$, where $x^3 = x$.
:::

::: figure fig:finv-cube {fig=s17-finv-cube width=0.6}
The graphs of $y = x^3$ (solid) and $y = \sqrt[3]{x}$ (dashed), mirror images in the line $y = x$ (dotted). They meet at $(-1, -1)$, $(0, 0)$ and $(1, 1)$.
:::

## Properties that the mirror keeps

The mirror carries over some properties from $f$ to $f^{-1}$.

::: proposition prop:finv-increasing (The inverse of an increasing function)
If $f$ is increasing, then $f^{-1}$ is increasing. If $f$ is decreasing, then $f^{-1}$ is decreasing.
:::

::: proof
Let $f$ be increasing, and let $y_1 < y_2$ be in the domain of $f^{-1}$. Put $x_1 = f^{-1}(y_1)$ and $x_2 = f^{-1}(y_2)$, so $f(x_1) = y_1$ and $f(x_2) = y_2$. If $x_1 \ge x_2$, then $f(x_1) \ge f(x_2)$: for $x_1 = x_2$ the values are equal, and for $x_1 > x_2$ the function increases. This gives $y_1 \ge y_2$, which is false. So $x_1 < x_2$. The proof for decreasing functions is the same with the inequalities between the values reversed.
:::

The graphs of $f$ and $f^{-1}$ in @fig:finv-mirror and @fig:finv-cube meet only on the line $y = x$. For increasing functions this is always so.

::: proposition prop:finv-meet (Where the graphs meet)
Let $f$ be increasing. Then $f(a) = f^{-1}(a)$ exactly when $f(a) = a$. So the graphs of $f$ and $f^{-1}$ meet only at points of the line $y = x$.
:::

::: proof
If $f(a) = a$, then $f^{-1}(a) = a$ by @def:finv-inverse, so $f(a) = f^{-1}(a)$. Conversely, let $f(a) = f^{-1}(a) = b$. Then $f(b) = a$. If $a < b$, then $f(a) < f(b)$ since $f$ increases, that is, $b < a$, which is false. If $b < a$, then $f(b) < f(a)$, that is, $a < b$, which is also false. So $a = b$, and $f(a) = a$.
:::

So for an increasing $f$, the equation $f(x) = f^{-1}(x)$ is the same as the easier equation $f(x) = x$. These are the fixed points of Chapter 5.

::: pitfall pit:finv-meet-off (Decreasing functions can meet off the line)
@prop:finv-meet needs an increasing function. Let $f(x) = -x^3$. It is decreasing, and $f^{-1}(x) = -\sqrt[3]{x}$. Here $f(1) = -1$ and $f^{-1}(1) = -1$, so the graphs meet at $(1, -1)$, which is not on the line $y = x$. In the same way they meet at $(-1, 1)$, and also at $(0, 0)$ on the line. @fig:finv-meet shows the three common points.
:::

::: figure fig:finv-meet {fig=s17-finv-meet width=0.6}
The graphs of $y = -x^3$ (solid) and $y = -\sqrt[3]{x}$ (dashed) meet at $(-1, 1)$, $(0, 0)$ and $(1, -1)$. Two of these points are off the line $y = x$ (dotted).
:::

::: check chk:finv-mirror
1. The points $(0, 2)$, $(1, 3)$ and $(3, 11)$ lie on the graph of a one-to-one function $f$. Give three points of the graph of $f^{-1}$.
2. The graph of $f$ is the line through $(0, -2)$ with the slope 4. Find the slope and a point of the graph of $f^{-1}$, and a formula for $f^{-1}$.
3. Let $f(x) = x^3 + x - 8$. Without a formula for $f^{-1}$, find the point where the graphs of $f$ and $f^{-1}$ meet.
:::
