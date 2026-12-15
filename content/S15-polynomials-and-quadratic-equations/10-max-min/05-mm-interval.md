---
title: On an interval
---

In real problems the variable often has limits. A width lies between two values, or a time between the start and the end of a motion. Then the vertex can be outside the allowed values, and the answer changes. We write $p \le x \le q$ for the interval of the numbers from $p$ to $q$.

## Rising and falling

An upward parabola falls to the left of its vertex and rises to the right of it. We prove this first.

::: proposition prop:mm-monotone (Falling, then rising)
Let $a > 0$, let $f(x) = ax^2 + bx + c$, and let $h = -\frac{b}{2a}$.

1. If $h \le x_1 < x_2$, then $f(x_1) < f(x_2)$: to the right of $h$, the function increases.
2. If $x_1 < x_2 \le h$, then $f(x_1) > f(x_2)$: to the left of $h$, the function decreases.
:::

::: proof
Write $f(x) = a(x - h)^2 + k$. Then
$$ f(x_2) - f(x_1) = a\left((x_2 - h)^2 - (x_1 - h)^2\right) = a(x_2 - x_1)(x_2 + x_1 - 2h). $$
Here $a > 0$ and $x_2 - x_1 > 0$. In part 1, $x_2 > h$ and $x_1 \ge h$, so $x_2 + x_1 - 2h > 0$, and the difference is positive. In part 2, $x_1 < h$ and $x_2 \le h$, so $x_2 + x_1 - 2h < 0$, and the difference is negative.
:::

For $a < 0$ the words change places: the function increases to the left of $h$ and decreases to the right of it. Apply @prop:mm-monotone to $-f$.

## Three cases

::: theorem thm:mm-interval (Extreme values on an interval)
Let $a > 0$, let $f(x) = ax^2 + bx + c$, let $h = -\frac{b}{2a}$, and let $p < q$. On the interval $p \le x \le q$:

1. The minimum value of $f$ is $f(h)$ if $p \le h \le q$, $f(p)$ if $h < p$, and $f(q)$ if $h > q$.
2. The maximum value of $f$ is the larger of the two numbers $f(p)$ and $f(q)$.
:::

::: proof
*Case $h < p$.* The whole interval is to the right of $h$. By @prop:mm-monotone, $f$ increases there, so $f(p) \le f(x) \le f(q)$ for $p \le x \le q$. The minimum is $f(p)$, and the maximum is $f(q)$, which is the larger one.

*Case $h > q$.* The whole interval is to the left of $h$, and $f$ decreases there. The minimum is $f(q)$, and the maximum is $f(p)$, the larger one.

*Case $p \le h \le q$.* By @thm:mm-quadratic-extreme, $f(x) \ge f(h)$ for every $x$, and $h$ is in the interval. So the minimum is $f(h)$. For the maximum, let $x$ be in the interval. If $x \le h$, then $f$ decreases on $p \le x \le h$, so $f(x) \le f(p)$. If $x \ge h$, then $f$ increases on $h \le x \le q$, so $f(x) \le f(q)$. In both cases $f(x)$ is at most the larger of $f(p)$ and $f(q)$, and this number is a value of $f$ on the interval.
:::

For $a < 0$, the maximum is $f(h)$ when the vertex is in the interval, and the minimum is the smaller of $f(p)$ and $f(q)$.

::: example ex:mm-interval
Let $f(x) = x^2 - 4x + 1$, with $h = 2$ and $f(2) = -3$ (@fig:mm-interval).

(a) On $0 \le x \le 5$: the vertex is inside. The minimum is $-3$, at $x = 2$. The ends give $f(0) = 1$ and $f(5) = 6$, so the maximum is $6$, at $x = 5$.

(b) On $3 \le x \le 5$: the vertex is to the left. The function increases, so the minimum is $f(3) = -2$ and the maximum is $f(5) = 6$.

(c) On $-2 \le x \le 1$: the vertex is to the right. The function decreases, so the minimum is $f(1) = -2$ and the maximum is $f(-2) = 13$.
:::

::: figure fig:mm-interval {fig=s15-mm-interval width=1}
The function $y = x^2 - 4x + 1$ on three intervals, drawn solid; the rest of the parabola is dashed. (a) $0 \le x \le 5$: the lowest point is the vertex. (b) $3 \le x \le 5$: the lowest point is the left end. (c) $-2 \le x \le 1$: the lowest point is the right end.
:::

::: pitfall pit:mm-vertex-outside
The vertex gives the minimum on an interval only when it is in the interval. Always check where $h$ is before you use $f(h)$.
:::

## A short wall

::: example ex:mm-wall
The farmer of the chapter opening finds that the wall of the barn is only 16 m long. What is the largest pen now?

The side along the wall must fit: $40 - 2x \le 16$, so $x \ge 12$. Also $x < 20$. The vertex $x = 10$ of $A(x) = -2x^2 + 40x$ is to the left of the allowed values. Since $a < 0$, the function $A$ decreases to the right of the vertex. So the largest area is at the left end: $A(12) = 12 \cdot 16 = 192\ \text{m}^2$ (@fig:mm-wall).
:::

::: figure fig:mm-wall {fig=s15-mm-wall width=0.8}
The area $A(x) = x(40 - 2x)$ of the pen, solid on the allowed values $12 \le x < 20$. The vertex $(10, 200)$ is outside them, and the largest allowed area is $A(12) = 192$.
:::

## The nearest point of a line

::: example ex:mm-distance
Which point of the line $y = 10 - 2x$ is nearest to the origin $O$?

A point of the line is $P = (x, 10 - 2x)$. By the theorem of Pythagoras, the square of its distance to $O$ is
$$ d^2 = x^2 + (10 - 2x)^2 = 5x^2 - 40x + 100 = 5(x - 4)^2 + 20. $$
The least value of $d^2$ is $20$, at $x = 4$. A distance is never negative, so the least $d^2$ gives the least $d$. The nearest point is $(4, 2)$, and its distance to the origin is $\sqrt{20} = 2\sqrt5$ (@fig:mm-distance).
:::

::: figure fig:mm-distance {fig=s15-mm-distance width=0.7}
The line $y = 10 - 2x$, the origin $O$, and three segments from $O$ to points of the line. The shortest one goes to $(4, 2)$ and has the length $2\sqrt5$. It meets the line at a right angle.
:::

The figure shows that the shortest segment meets the line at a right angle. The slope of $OP$ is $\frac{2}{4} = \frac12$, and the slope of the line is $-2$. Their product is $-1$.

::: pitfall pit:mm-distance-square
To find the least distance, minimize the square of the distance. The square has no root sign and is a quadratic function. This works because for $d \ge 0$ a smaller $d^2$ means a smaller $d$.
:::

::: check chk:mm-interval
1. Find the greatest and the least value of $x^2 - 2x - 3$ on (a) $-2 \le x \le 2$ (b) $2 \le x \le 4$.
2. Find the greatest value of $-x^2 + 6x$ on $0 \le x \le 2$.
3. Find the point of the line $y = x + 2$ nearest to the origin.
:::
