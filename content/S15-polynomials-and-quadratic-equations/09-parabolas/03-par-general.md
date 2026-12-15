---
title: The general parabola
---

The graph of $y = x^2 - 4x + 3$ is a parabola, but where is its vertex? The equation is not in vertex form. Chapter 7 tells us how to bring it to this form: complete the square. Then Section 2 does the rest.

## The vertex of $y = ax^2 + bx + c$

Complete the square: $x^2 - 4x + 3 = (x - 2)^2 - 4 + 3 = (x - 2)^2 - 1$. So the graph of $y = x^2 - 4x + 3$ is the graph of $y = x^2$ moved 2 to the right and 1 down. Its vertex is $(2, -1)$, and its axis is $x = 2$. The same steps work for every quadratic function.

::: theorem thm:par-vertex (The general parabola)
Let $a \ne 0$, and let $D = b^2 - 4ac$. The graph of $y = ax^2 + bx + c$ is the graph of $y = ax^2$, moved. It is a parabola with

1. the vertex $\left(-\frac{b}{2a}, -\frac{D}{4a}\right)$ and the axis of symmetry $x = -\frac{b}{2a}$;
2. the opening upward if $a > 0$ and downward if $a < 0$;
3. the $y$-intercept $(0, c)$;
4. two $x$-intercepts if $D > 0$, one if $D = 0$, and none if $D < 0$. The $x$-intercepts are the points $(r, 0)$ for the roots $r$ of $ax^2 + bx + c = 0$.
:::

::: proof
By @prop:cs-general-form,
$$ ax^2 + bx + c = a(x - h)^2 + k \quad\text{with}\quad h = -\frac{b}{2a}, \quad k = c - \frac{b^2}{4a} = \frac{4ac - b^2}{4a} = -\frac{D}{4a}. $$
So parts 1 and 2 follow from @prop:par-vertex-form.

3. At $x = 0$ the value is $a \cdot 0 + b \cdot 0 + c = c$.

4. A point $(r, 0)$ is on the graph exactly when $ar^2 + br + c = 0$, that is, when $r$ is a root. By @thm:qf-discriminant the equation has two roots if $D > 0$, one if $D = 0$, and none if $D < 0$.
:::

So every quadratic function has a parabola as its graph, and all these parabolas are copies of the graphs $y = ax^2$. Two parabolas with the same $a$ are congruent: one is the other, moved.

::: example ex:par-vertex
Find the vertex, the axis and the intercepts of $y = -2x^2 + 4x + 6$.

Here $a = -2$, $b = 4$, $c = 6$. The vertex has $x = -\frac{4}{2 \cdot (-2)} = 1$. Its height is the value at $x = 1$: $-2 + 4 + 6 = 8$. So the vertex is $(1, 8)$, the axis is $x = 1$, and the parabola opens downward. The $y$-intercept is $(0, 6)$. The equation $-2x^2 + 4x + 6 = 0$ is $x^2 - 2x - 3 = 0$, that is, $(x - 3)(x + 1) = 0$. So the $x$-intercepts are $(-1, 0)$ and $(3, 0)$.
:::

In the example we found the height of the vertex as the value $f(1)$, not with $-\frac{D}{4a}$. Both give the same number: $D = 16 + 48 = 64$, and $-\frac{64}{-8} = 8$. The value at $x = -\frac{b}{2a}$ is often the easier computation.

::: pitfall pit:par-vertex-sign
The vertex has $x = -\frac{b}{2a}$, with a minus sign. For $y = x^2 + 6x + 5$ the vertex is at $x = -3$, not at $x = 3$. Check with the completed square: $(x + 3)^2 - 4$.
:::

## Six pictures

The sign of $a$ gives the direction, and the sign of $D$ gives the number of $x$-intercepts. Together they give six pictures (@fig:par-cases-up and @fig:par-cases-down).

::: figure fig:par-cases-up {fig=s15-par-cases-up width=1}
The three cases for $a > 0$: (a) $D > 0$, two $x$-intercepts; (b) $D = 0$, the vertex on the $x$-axis; (c) $D < 0$, the whole parabola above the $x$-axis.
:::

::: figure fig:par-cases-down {fig=s15-par-cases-down width=1}
The three cases for $a < 0$: (a) $D > 0$, two $x$-intercepts; (b) $D = 0$, the vertex on the $x$-axis; (c) $D < 0$, the whole parabola below the $x$-axis.
:::

The pictures (c) say something about the values of the polynomial. If $a > 0$ and $D < 0$, the graph is above the $x$-axis, so the values are all positive. We prove it.

::: proposition prop:par-sign (A polynomial with no root)
Let $a \ne 0$ and $D = b^2 - 4ac < 0$. Then for every $x$, the number $ax^2 + bx + c$ has the same sign as $a$.
:::

::: proof
Write $ax^2 + bx + c = a(x - h)^2 + k$ with $k = -\frac{D}{4a}$, as in the proof of @thm:par-vertex. Then
$$ \frac{ax^2 + bx + c}{a} = (x - h)^2 + \frac{k}{a} = (x - h)^2 - \frac{D}{4a^2}. $$
Here $(x - h)^2 \ge 0$, and $-\frac{D}{4a^2} > 0$, because $D < 0$ and $4a^2 > 0$. So the quotient is positive, and $ax^2 + bx + c$ has the same sign as $a$.
:::

For example, $x^2 - x + 1 > 0$ for every $x$, since $a = 1 > 0$ and $D = 1 - 4 = -3 < 0$. And $-2x^2 + 3x - 5 < 0$ for every $x$, since $a < 0$ and $D = 9 - 40 < 0$.

::: example ex:par-which-picture
Which picture is each graph? Do not draw.

(a) $y = 3x^2 - x - 2$: $a > 0$, $D = 1 + 24 = 25 > 0$. Upward, two $x$-intercepts.

(b) $y = -x^2 + 6x - 9$: $a < 0$, $D = 36 - 36 = 0$. Downward, the vertex on the $x$-axis, at $(3, 0)$.

(c) $y = -x^2 + 2x - 5$: $a < 0$, $D = 4 - 20 < 0$. Downward, below the $x$-axis.
:::

::: pitfall pit:par-c-not-vertex
The number $c$ is the height where the parabola meets the $y$-axis, not the height of the vertex. They are equal only when $b = 0$. For $y = x^2 - 4x + 3$, the $y$-intercept is 3, but the vertex has the height $-1$.
:::

::: check chk:par-general
1. Find the vertex and the axis: (a) $y = x^2 + 8x + 10$ (b) $y = -x^2 + 2x + 3$ (c) $y = 2x^2 - 6x$.
2. Find all intercepts of $y = x^2 - 2x - 8$.
3. Which of the six pictures is $y = 2x^2 + 4x + 5$? What can you say about its values?
4. The vertex of $y = x^2 + bx + 7$ is at $x = 3$. Find $b$ and the height of the vertex.
:::
