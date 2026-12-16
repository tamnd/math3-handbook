---
title: "The parabola from a point and a line"
---

In S15 a parabola was the graph of $y = ax^2$ and its shifts, and in Chapter 4 it was a cut of a cone and the limit of a family of ellipses. Neither description says where the focus of a dish is, or why it should exist. This section gives the parabola a third description, by a point and a line, which is the one the dish needs.

## Distance to a line

The distance from a point $P$ to a line $\ell$ is the shortest distance from $P$ to a point of $\ell$. By S16 it is the length $PD$, where $D$ is the [[foot-of-perpendicular|foot of the perpendicular]] from $P$ to $\ell$. Every other point $E$ of $\ell$ is further away, since $PE$ is the hypotenuse of the right triangle $PDE$. We write $d(P, \ell)$ for this distance.

For a horizontal line it is easy to compute. The distance from $P = (x, y)$ to the line $y = c$ is $|y - c|$, the difference of the heights, since the foot of the perpendicular is $(x, c)$. In the same way the distance from $(x, y)$ to the upright line $x = c$ is $|x - c|$.

::: pitfall pit:fdx-distance-line (Distance at right angles)
The distance from a point to a line is measured along the perpendicular, never along a slanted segment. The point $(3, 4)$ is at the distance 5 from the point $(0, 0)$ of the $x$-axis, but at the distance 4 from the $x$-axis itself.
:::

## Focus and directrix

::: definition def:fdx-parabola (Parabola by focus and directrix)
Let $F$ be a point and $\ell$ a line that does not pass through $F$. The parabola with the focus $F$ and the **directrix** $\ell$ is the set of points $P$ with
$$ PF = d(P, \ell). $$
:::

So a point is on the parabola when it is as far from the focus as from the directrix. @fig:fdx-definition shows one such point $P$, with the foot $D$ of its perpendicular on $\ell$, so that $PF = PD$. The point of the parabola nearest to $\ell$ is the midpoint $V$ of $F$ and its foot on $\ell$, the vertex. The line through $F$ at right angles to $\ell$ is a line of symmetry, since the reflection in it fixes $F$ and $\ell$ and keeps all distances.

::: figure fig:fdx-definition {fig=s24-fdx-definition width=0.7}
The parabola $x^2 = 4y$ with the focus $F = (0, 1)$ and the directrix $\ell$, the line $y = -1$. The point $P = (2.5, 1.5625)$ has $PF = PD = 2.5625$, where $D$ is its foot on $\ell$. The vertex $V$ is halfway between $F$ and $\ell$.
:::

To find the equation, put the vertex at the origin and the focus on the $y$-axis. If the focus is $F = (0, f)$, the directrix is the line $y = -f$ on the other side of $V$, at the same distance.

::: theorem thm:fdx-parabola-equation (Equation of a parabola)
Let $f \neq 0$. The parabola with the focus $(0, f)$ and the directrix $y = -f$ is the curve
$$ x^2 = 4fy, \qquad \text{that is,} \qquad y = \frac{x^2}{4f}. $$
:::

::: proof
For $P = (x, y)$, the [[distance-formula|distance formula]] gives $PF = \sqrt{x^2 + (y - f)^2}$, and $d(P, \ell) = |y + f|$. Both are at least 0, so they are equal exactly when their squares are equal:
$$ x^2 + (y - f)^2 = (y + f)^2. $$
Expand both squares: $x^2 + y^2 - 2fy + f^2 = y^2 + 2fy + f^2$. Cancel $y^2$ and $f^2$ on both sides, and the equation becomes $x^2 = 4fy$. Each step can be reversed, so the points with $PF = d(P, \ell)$ are exactly the points of $x^2 = 4fy$.
:::

For $f > 0$ the parabola opens upward, toward the focus; for $f < 0$ the focus is below the vertex and the parabola opens downward. The number $|f|$ is the distance from the vertex to the focus, and from the vertex to the directrix. We call it the focal distance.

This matches what we found before. In S15, @exr:par-focus found the point $\left(0, \frac{1}{4}\right)$ and the line $y = -\frac{1}{4}$ for $y = x^2$, and Chapter 4 found the focus $(f, 0)$ of $y^2 = 4fx$ in @ex:con-parabola-family as the end of a family of ellipses. Turned by a quarter turn, @thm:fdx-parabola-equation says the same: the parabola $y^2 = 4fx$ has the focus $(f, 0)$ and the directrix $x = -f$. The focus of Chapter 4 now has a meaning of its own, without any ellipses.

::: example ex:fdx-x-squared (The parabola $y = x^2$)
Here $4f = 1$, so $f = \frac{1}{4}$. The focus is $\left(0, \frac{1}{4}\right)$ and the directrix is $y = -\frac{1}{4}$. Check one point, $P = (1, 1)$: $PF = \sqrt{1 + \frac{9}{16}} = \frac{5}{4}$, and $d(P, \ell) = 1 + \frac{1}{4} = \frac{5}{4}$.
:::

## Any vertex, any opening

A parabola in [[vertex-form|vertex form]] is a shift of $y = ax^2$. Shifting moves the focus and the directrix with the curve.

::: proposition prop:fdx-vertex-form (Focus from the vertex form)
The parabola $y - k = a(x - h)^2$ with $a \neq 0$ has the focus $\left(h, k + \frac{1}{4a}\right)$ and the directrix $y = k - \frac{1}{4a}$. Its focal distance is $\frac{1}{4|a|}$.
:::

::: proof
The equation $y = ax^2$ is $x^2 = \frac{1}{a}y = 4fy$ with $f = \frac{1}{4a}$, so by @thm:fdx-parabola-equation it has the focus $(0, f)$ and the directrix $y = -f$. The shift by $h$ to the right and $k$ upward takes $y = ax^2$ to $y - k = a(x - h)^2$. It takes the focus to $(h, k + f)$ and the directrix to $y = k - f$, and it keeps distances, so the shifted curve has the shifted focus and directrix.
:::

::: example ex:fdx-complete (Completing the square first)
Find the focus and the directrix of $y = 2x^2 - 8x + 5$. Complete the square: $y = 2(x^2 - 4x + 4) - 8 + 5 = 2(x - 2)^2 - 3$. So $h = 2$, $k = -3$ and $a = 2$, with $\frac{1}{4a} = \frac{1}{8}$. The focus is $\left(2, -\frac{23}{8}\right)$ and the directrix is $y = -\frac{25}{8}$. The focus is only $\frac{1}{8}$ above the vertex: a narrow parabola has a focus close to its vertex.
:::

::: example ex:fdx-from-focus (From the focus and the directrix)
Find the parabola with the focus $(1, 2)$ and the directrix $y = -2$. The vertex is halfway between, at $(1, 0)$, and the focus is $f = 2$ above it. So the parabola is $(x - 1)^2 = 8y$. Or directly: $(x - 1)^2 + (y - 2)^2 = (y + 2)^2$ gives $(x - 1)^2 = 8y$ after the squares of $y$ cancel.
:::

The chord through the focus parallel to the directrix has a simple length. On $x^2 = 4fy$ with $f > 0$, put $y = f$: then $x^2 = 4f^2$ and $x = \pm 2f$. So this chord has the length $4f$, twice the distance from the focus to the directrix. It gives two more points for a quick sketch: draw the vertex, the points $(\pm 2f, f)$ level with the focus, and the curve through the three.

::: pitfall pit:fdx-focal-distance (The focal distance is not $a$)
For $y = ax^2$ the focal distance is $\frac{1}{4a}$, not $a$. A large $a$ gives a narrow parabola with the focus near the vertex; a small $a$ gives a wide one with the focus far away. For $y = \frac{x^2}{100}$ the focus is 25 units above the vertex.
:::

::: check chk:fdx-parabola
1. Find the focus and the directrix of $x^2 = 20y$ and of $y^2 = 6x$.
2. Find the parabola with the focus $(0, -2)$ and the directrix $y = 2$.
3. Find the focus and the directrix of $y = -x^2 + 2x$.
4. Check that the point $(6, 9)$ of $x^2 = 4y$ is as far from the focus as from the directrix.
:::
