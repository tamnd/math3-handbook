---
title: "Tangent lines"
---

In Section 2 the line $y = 2x - 4$ met the parabola $y = x^2 - 4x + 5$ in exactly one point, and it did not cross the parabola. It touched the parabola. A vertical line also meets the parabola in exactly one point, but it crosses the parabola. In this section we give a name to the first kind of line and find all such lines.

## The definition

The axis of the parabola $y = ax^2 + bx + c$ is a vertical line (@def:par-vertex). The lines parallel to the axis are the vertical lines, and by @prop:sys-vertical each of them meets the parabola in one point. We do not count these lines. @fig:sys-vertical compares such a line with a line of the kind that we want.

::: definition def:sys-tangent (Tangent)
Let $a \ne 0$. A **tangent** of the parabola $y = ax^2 + bx + c$ is a line that is not vertical and has exactly one common point with the parabola. The common point is the point of contact, and we say that the line touches the parabola at this point.
:::

By @thm:sys-line-parabola, the line $y = mx + n$ is a tangent exactly when the combined equation $ax^2 + (b - m)x + (c - n) = 0$ has the discriminant 0. Then the root is a double root (@def:qf-double-root), and it is the $x$-coordinate of the point of contact.

::: figure fig:sys-vertical {fig=s15-sys-vertical width=1}
(a) The vertical line $x = 1$ meets the parabola $y = x^2$ only at $(1, 1)$, but it crosses the parabola: it is not a tangent. (b) The line $y = 2x - 1$ also meets the parabola only at $(1, 1)$. The parabola stays above it. This line is the tangent at $(1, 1)$.
:::

## The tangent of y = x²

::: proposition prop:sys-tangent-slope (The tangent of $y = x^2$)
Let $t$ be a number. The parabola $y = x^2$ has exactly one tangent with the point of contact $(t, t^2)$. It has the slope $2t$, and its equation is
$$ y = 2tx - t^2. $$
:::

::: proof
A line through $(t, t^2)$ that is not vertical has an equation $y = k(x - t) + t^2$ for some slope $k$. Its common points with $y = x^2$ come from the equation $x^2 = k(x - t) + t^2$, that is,
$$ x^2 - t^2 - k(x - t) = 0, \qquad (x - t)(x + t - k) = 0. $$
By the zero-product property (@thm:zp-zero-product), the roots are $x = t$ and $x = k - t$. The line has exactly one common point with the parabola when the two roots are equal, that is, when $k - t = t$, or $k = 2t$. For every other slope $k$ the line has the second common point with $x = k - t$. So the only tangent at $(t, t^2)$ has the slope $2t$, and its equation is $y = 2t(x - t) + t^2 = 2tx - t^2$.
:::

The slope $2t$ grows with $t$. At the vertex $(0, 0)$ the tangent is the horizontal line $y = 0$. Far to the right the tangents are steep, and to the left they fall steeply (@fig:sys-tangents).

::: figure fig:sys-tangents {fig=s15-sys-tangents width=0.8}
The parabola $y = x^2$ with its tangents at the points with $t = -1$, $0$, $1$ and $2$. Their slopes are $-2$, $0$, $2$ and $4$. Each tangent meets the $y$-axis at the height $-t^2$.
:::

The tangent $y = 2tx - t^2$ meets the $y$-axis at the point $(0, -t^2)$. This point is as far below the origin as the point of contact is above the $x$-axis. So we can draw the tangent at $(t, t^2)$ with a ruler: join the point of contact with the point $(0, -t^2)$. For $t = 2$, join $(2, 4)$ with $(0, -4)$.

::: example ex:sys-tangent-at
Find the tangent of $y = x^2$ at the point $(3, 9)$, and check it with the discriminant.

Here $t = 3$, so the tangent is $y = 6x - 9$. Check: the combined equation is $x^2 - 6x + 9 = 0$, with $D = 36 - 36 = 0$. It is $(x - 3)^2 = 0$, so the only common point has $x = 3$.
:::

## Every parabola

The same proof works for every parabola. It also shows on which side of the tangent the parabola lies.

::: proposition prop:sys-tangent-general (The tangent of a parabola)
Let $a \ne 0$, let $f(x) = ax^2 + bx + c$, and let $t$ be a number. The parabola $y = f(x)$ has exactly one tangent with the point of contact $(t, f(t))$. Its slope is $2at + b$, and its equation is
$$ y = f(t) + (2at + b)(x - t). $$
For every $x$, the height of the parabola above this tangent is
$$ f(x) - \big(f(t) + (2at + b)(x - t)\big) = a(x - t)^2. $$
:::

::: proof
A line through $(t, f(t))$ with the slope $k$ has the equation $y = f(t) + k(x - t)$. The difference between the parabola and the line is
$$ f(x) - f(t) - k(x - t) = a(x^2 - t^2) + b(x - t) - k(x - t) = (x - t)\big(a(x + t) + b - k\big). $$
This is 0 for $x = t$ and for the $x$ with $a(x + t) + b - k = 0$, that is, $x = \frac{k - b}{a} - t$. The two roots are equal exactly when $\frac{k - b}{a} = 2t$, that is, $k = 2at + b$. For this slope the second factor is $a(x + t) + b - 2at - b = a(x - t)$. So the difference is $a(x - t)^2$.
:::

If $a > 0$, then $a(x - t)^2 > 0$ for every $x \ne t$. So a parabola that opens upwards lies above each of its tangents, and it touches the tangent only at the point of contact. If $a < 0$, the parabola lies below each of its tangents. This is the difference between a tangent and a vertical line: the tangent does not cross the parabola.

At the vertex $t = -\frac{b}{2a}$ the slope is $2at + b = 0$. So the tangent at the vertex is horizontal, as we saw for $y = x^2$.

::: example ex:sys-tangent-general
Find the tangent of $y = x^2 - 4x + 5$ at the point with $x = 3$.

Here $a = 1$, $b = -4$ and $f(3) = 9 - 12 + 5 = 2$. The slope is $2 \cdot 1 \cdot 3 - 4 = 2$. The tangent is $y = 2 + 2(x - 3) = 2x - 4$. This is the line of @ex:sys-three-lines that touches the parabola at $(3, 2)$. The height of the parabola above it is $(x - 3)^2$.
:::

## Tangents through a given point

From a point below the parabola $y = x^2$ we can draw two tangents. Which ones?

::: example ex:sys-from-point
Find the tangents of $y = x^2$ that pass through the point $(0, -1)$.

First method. The tangent at $(t, t^2)$ is $y = 2tx - t^2$. It passes through $(0, -1)$ when $-1 = 2t \cdot 0 - t^2$, that is, $t^2 = 1$. So $t = 1$ or $t = -1$. The tangents are $y = 2x - 1$ and $y = -2x - 1$, with the points of contact $(1, 1)$ and $(-1, 1)$.

Second method. A line through $(0, -1)$ that is not vertical is $y = kx - 1$. The combined equation is $x^2 - kx + 1 = 0$. The line is a tangent when $D = k^2 - 4 = 0$, that is, $k = 2$ or $k = -2$. We find the same two lines (@fig:sys-from-point).
:::

::: figure fig:sys-from-point {fig=s15-sys-from-point width=0.8}
From the point $(0, -1)$ two tangents go to the parabola $y = x^2$. They touch it at $(1, 1)$ and $(-1, 1)$, and their slopes are $2$ and $-2$.
:::

::: pitfall pit:sys-vertical-tangent (One common point is not enough)
The line $x = 2$ meets the parabola $y = x^2$ only at $(2, 4)$. It is still not a tangent: it is vertical, and it crosses the parabola. For a parabola, "exactly one common point" defines a tangent only for lines that are not vertical. For other curves these words do not give the tangent. The line $y = 3x - 2$ touches the graph of $y = x^3$ at $(1, 1)$, and it meets the graph again at $(-2, -8)$. Later volumes define the tangent of such curves in another way.
:::

::: check chk:sys-tangent
1. Find the tangent of $y = x^2$ at the point $(-2, 4)$.
2. Is the line $y = 4x - 3$ a tangent of $y = x^2$? Is the line $y = 4x - 4$?
3. Find the tangent of $y = 2x^2 - x$ at the point with $x = 1$.
4. Find the tangents of $y = x^2$ that pass through the point $(1, -8)$.
:::
