---
title: "Two parabolas"
---

Two parabolas $y = f(x)$ and $y = g(x)$ meet where $f(x) = g(x)$. We subtract the equations and get one equation in $x$. Its degree can be 2, 1 or 0, and each case can occur.

## Subtract the equations

::: example ex:sys-parabolas-two
Find the common points of $y = x^2 - 2x$ and $y = -x^2 + 4x - 4$.

At a common point $x^2 - 2x = -x^2 + 4x - 4$, that is, $2x^2 - 6x + 4 = 0$, or $x^2 - 3x + 2 = 0$. So $(x - 1)(x - 2) = 0$, and $x = 1$ or $x = 2$. The first equation gives $y = -1$ and $y = 0$. The common points are $(1, -1)$ and $(2, 0)$ (@fig:sys-two-parabolas).

Check in the second equation: $-1 + 4 - 4 = -1$ and $-4 + 8 - 4 = 0$.
:::

::: example ex:sys-parabolas-one
Find the common points of $y = x^2 + 2x$ and $y = x^2 - 4x + 6$.

The equation $x^2 + 2x = x^2 - 4x + 6$ becomes $6x = 6$, because the terms $x^2$ cancel. So $x = 1$ and $y = 1 + 2 = 3$. The parabolas have exactly one common point, $(1, 3)$.
:::

In @ex:sys-parabolas-one the parabolas have the same leading coefficient 1. By @prop:par-vertex-form, both parabolas are the parabola $y = x^2$ moved, so they have the same shape. They cross and do not touch: at $(1, 3)$ the first parabola has the tangent slope $2 + 2 = 4$ and the second has $2 - 4 = -2$.

::: figure fig:sys-two-parabolas {fig=s15-sys-two-parabolas width=1}
(a) The parabolas $y = x^2 - 2x$ and $y = -x^2 + 4x - 4$ open in opposite directions and meet at $(1, -1)$ and $(2, 0)$. (b) The parabolas $y = x^2 + 2x$ and $y = x^2 - 4x + 6$ have the same shape and meet once, at $(1, 3)$.
:::

::: example ex:sys-parabolas-symmetric
Find the common points of $y = x^2$ and $y = 4 - x^2$.

Here $x^2 = 4 - x^2$, so $x^2 = 2$ and $x = \sqrt2$ or $x = -\sqrt2$. In both cases $y = 2$. The common points are $\left(\sqrt2, 2\right)$ and $\left(-\sqrt2, 2\right)$. Both parabolas have the $y$-axis as their axis, so the common points are symmetric about it.
:::

## At most two common points

::: proposition prop:sys-two-parabolas (Two parabolas)
Let $y = a_1 x^2 + b_1 x + c_1$ and $y = a_2 x^2 + b_2 x + c_2$ be two parabolas with $(a_1, b_1, c_1) \ne (a_2, b_2, c_2)$. Then they have at most two common points.
:::

::: proof
The common points have the $x$-coordinates that solve
$$ (a_1 - a_2)x^2 + (b_1 - b_2)x + (c_1 - c_2) = 0, $$
and each such $x$ gives exactly one point. Let $A = a_1 - a_2$, $B = b_1 - b_2$ and $C = c_1 - c_2$. Not all three numbers are 0. If $A \ne 0$, the equation is quadratic and has at most two roots (@prop:zp-at-most-two). If $A = 0$ and $B \ne 0$, the equation $Bx + C = 0$ has exactly one root. If $A = B = 0$, then $C \ne 0$, and the equation $C = 0$ has no root. In each case there are at most two roots.
:::

The proof gives more. If the parabolas have the same leading coefficient and different coefficients of $x$, then they meet in exactly one point. If they differ only in the constant term, then one is the other moved up or down, and they do not meet.

In Chapter 9, three points with different $x$-coordinates fixed exactly one function $ax^2 + bx + c$ (@prop:par-three-points). The proposition gives a part of that result again: two parabolas with three common points are the same parabola.

## Where do two graphs touch?

Two parabolas can also touch, like a parabola and a tangent. Then the equation of their common points has a double root.

::: example ex:sys-parabolas-touch
For which numbers $n$ do the parabolas $y = x^2$ and $y = -x^2 + 4x + n$ have exactly one common point?

The equation is $x^2 = -x^2 + 4x + n$, that is, $2x^2 - 4x - n = 0$. Its reduced discriminant is $D' = 4 + 2n$. There is exactly one common point when $D' = 0$, that is, $n = -2$. Then the double root is $x = 1$, and the common point is $(1, 1)$.

At this point both parabolas have the same tangent. The tangent of $y = x^2$ at $(1, 1)$ is $y = 2x - 1$. The tangent of $y = -x^2 + 4x - 2$ has the slope $-2 + 4 = 2$, and it passes through $(1, 1)$, so it is also $y = 2x - 1$. The first parabola lies above this line, and the second lies below it.
:::

## A problem with two curves

::: example ex:sys-bridge
In the drawing of a bridge, a cable hangs along $y = 0.02x^2 + 2$, and an arch follows $y = -0.03x^2 + 12$. Here $x$ and $y$ are in metres, and $x = 0$ is the middle of the bridge. In the middle the arch is 12 m high and the cable is 2 m high. Where does the arch meet the cable?

The equation $0.02x^2 + 2 = -0.03x^2 + 12$ gives $0.05x^2 = 10$, so $x^2 = 200$ and $x = \pm 10\sqrt2 \approx \pm 14.1$. The height there is $0.02 \cdot 200 + 2 = 6$. So the arch meets the cable at the two points $\left(\pm 10\sqrt2, 6\right)$, about 14.1 m on each side of the middle.
:::

::: check chk:sys-two-parabolas
1. Find the common points of $y = x^2 - 3$ and $y = 2x^2 - 7$.
2. Find the common points of $y = x^2 + 4x$ and $y = x^2 + 2x + 6$.
3. Show that the parabolas $y = x^2 + 1$ and $y = x^2 - 1$ have no common point.
4. For which numbers $n$ do the parabolas $y = x^2$ and $y = -x^2 + n$ have two common points?
:::
