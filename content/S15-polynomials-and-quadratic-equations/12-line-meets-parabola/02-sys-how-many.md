---
title: "Two, one or no points"
---

Two different lines meet in at most one point. A line and a parabola can meet in two points, as in Section 1. Can they also meet in one point, or in no point? The discriminant answers this question without a drawing.

## The number of common points

::: theorem thm:sys-line-parabola (A line and a parabola)
Let $a \ne 0$. The line $y = mx + n$ and the parabola $y = ax^2 + bx + c$ have as many common points as the equation
$$ ax^2 + (b - m)x + (c - n) = 0 $$
has roots. Let $D = (b - m)^2 - 4a(c - n)$ be its discriminant. If $D > 0$, they have two common points. If $D = 0$, they have one common point. If $D < 0$, they have no common point.
:::

::: proof
A point $(x, y)$ is a common point exactly when it solves the system $y = mx + n$, $y = ax^2 + bx + c$. By the method of Section 1, the solutions are the pairs $(x, mx + n)$, where $x$ is a root of $ax^2 + bx + c = mx + n$. This equation is $ax^2 + (b - m)x + (c - n) = 0$. Different roots give different points, because the points have different $x$-coordinates. So the number of common points is the number of roots. Since $a \ne 0$, the equation is quadratic, and @thm:qf-discriminant gives the number of roots from the sign of $D$.
:::

The leading coefficient of the combined equation is $a$, the leading coefficient of the parabola. The line has no term in $x^2$. So the combined equation is always quadratic, and it has at most two roots. A line and a parabola never have three common points.

::: example ex:sys-three-lines
Take the parabola $y = x^2 - 4x + 5$ and the three parallel lines $y = 2x - 3$, $y = 2x - 4$ and $y = 2x - 5$ (@fig:sys-three-lines).

For $y = 2x - 3$ the combined equation is $x^2 - 6x + 8 = 0$. Here $D = 36 - 32 = 4 > 0$, and the roots are 2 and 4. The common points are $(2, 1)$ and $(4, 5)$.

For $y = 2x - 4$ the combined equation is $x^2 - 6x + 9 = 0$, that is, $(x - 3)^2 = 0$. Here $D = 0$, and the one common point is $(3, 2)$.

For $y = 2x - 5$ the combined equation is $x^2 - 6x + 10 = 0$. Here $D = 36 - 40 < 0$, so the line and the parabola have no common point.
:::

::: figure fig:sys-three-lines {fig=s15-sys-three-lines width=0.8}
The parabola $y = x^2 - 4x + 5$ and three parallel lines of slope 2. The line $y = 2x - 3$ cuts the parabola at $(2, 1)$ and $(4, 5)$. The line $y = 2x - 4$ touches it at $(3, 2)$. The line $y = 2x - 5$ passes below it.
:::

We can treat all the lines of slope 2 at once. For the line $y = 2x + n$ the combined equation is $x^2 - 6x + (5 - n) = 0$. Its reduced discriminant is $D' = 9 - (5 - n) = n + 4$. So the line meets the parabola in two points when $n > -4$, in one point when $n = -4$, and in no point when $n < -4$. When we move the line up, the number of common points grows from 0 to 1 to 2.

::: example ex:sys-lines-origin
Which lines through the origin meet the parabola $y = x^2 + 1$?

A line through the origin that is not vertical has the equation $y = kx$. The combined equation is $x^2 - kx + 1 = 0$, with $D = k^2 - 4$. So the line $y = kx$ meets the parabola in two points when $k^2 > 4$, that is, when $k > 2$ or $k < -2$. It meets the parabola in one point when $k = 2$ or $k = -2$. For $-2 < k < 2$ there is no common point. The vertical line $x = 0$ meets the parabola at $(0, 1)$ (@fig:sys-lines-origin).
:::

::: figure fig:sys-lines-origin {fig=s15-sys-lines-origin width=0.8}
The parabola $y = x^2 + 1$ and three lines through the origin. The line $y = x$ misses the parabola. The line $y = 2x$ touches it at $(1, 2)$. The line $y = 3x$ cuts it in two points.
:::

For $k = 2$ the combined equation is $x^2 - 2x + 1 = (x - 1)^2 = 0$. The one common point is $(1, 2)$. For $k = -2$ it is $(-1, 2)$.

## Vertical lines

The theorem treats the lines $y = mx + n$. A vertical line $x = p$ has no such equation, and we treat it apart. The parabola $y = ax^2 + bx + c$ has exactly one point with $x = p$, the point $(p, ap^2 + bp + c)$. So every vertical line meets the parabola in exactly one point.

::: proposition prop:sys-vertical (Vertical lines)
Every vertical line $x = p$ meets the parabola $y = ax^2 + bx + c$ in exactly one point, the point $(p, ap^2 + bp + c)$.
:::

In a drawing, a vertical line through the parabola $y = x^2$ goes from below the parabola to above it. It crosses the parabola. The line $y = 0$ meets $y = x^2$ also in one point, at the vertex, but it does not cross: the parabola stays on one side of it. Section 3 separates these two kinds of single points.

::: pitfall pit:sys-which-discriminant (The discriminant of the wrong equation)
To decide whether the line $y = 2x - 5$ meets the parabola $y = x^2 - 4x + 5$, a student computes the discriminant of $x^2 - 4x + 5$: $16 - 20 < 0$. The student concludes that there is no common point. The conclusion happens to be true, but the reason is wrong. That discriminant says only that the parabola does not meet the $x$-axis. With the same reason, the student would say that the line $y = 2x - 3$ misses the parabola too. But it meets the parabola in two points. Use the discriminant of the combined equation $ax^2 + (b - m)x + (c - n) = 0$.
:::

::: check chk:sys-how-many
1. How many common points have the parabola $y = x^2 - 3x + 4$ and the line: (a) $y = x$ (b) $y = 2x - 2$ (c) $y = -x + 2$?
2. For which numbers $n$ does the line $y = n$ meet the parabola $y = x^2 - 6x + 11$ in two points?
3. Show that the line $y = -2x$ and the parabola $y = x^2 + 1$ have one common point, and find it.
4. Can a line and a parabola have exactly three common points? Explain.
:::
