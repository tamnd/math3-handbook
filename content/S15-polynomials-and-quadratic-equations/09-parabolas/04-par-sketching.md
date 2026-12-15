---
title: Sketching a parabola
---

A sketch is not a careful plot. It shows the shape and the important points: the vertex, the intercepts, and the direction. With @thm:par-vertex we can find these points without a table of values.

## A method

::: example ex:par-sketch
Sketch $y = x^2 - 2x - 3$ (@fig:par-sketch).

1. Direction: $a = 1 > 0$, so the parabola opens upward.
2. Vertex: $x = -\frac{-2}{2} = 1$, and $y = 1 - 2 - 3 = -4$. The vertex is $(1, -4)$, and the axis is $x = 1$.
3. $y$-intercept: $(0, -3)$.
4. $x$-intercepts: $x^2 - 2x - 3 = (x - 3)(x + 1)$, so the roots are $-1$ and $3$. The points are $(-1, 0)$ and $(3, 0)$.
5. Mirror point: the $y$-intercept $(0, -3)$ is 1 to the left of the axis. Its mirror image $(2, -3)$ is 1 to the right of the axis, and it is also on the graph.
6. Draw a smooth U-shaped curve through these five points, symmetric about $x = 1$.
:::

::: figure fig:par-sketch {fig=s15-par-sketch width=0.7}
The sketch of $y = x^2 - 2x - 3$: the vertex $(1, -4)$, the axis $x = 1$, the intercepts $(-1, 0)$, $(3, 0)$ and $(0, -3)$, and the mirror point $(2, -3)$.
:::

The general method has the same steps.

1. Find the direction from the sign of $a$.
2. Find the vertex: $h = -\frac{b}{2a}$, and its height is the value at $h$. Draw the axis $x = h$ as a dashed line.
3. Mark the $y$-intercept $(0, c)$ and its mirror image $(2h, c)$.
4. Compute $D$. If $D \ge 0$, solve the equation and mark the $x$-intercepts.
5. If you have fewer than five points, add a point from a value table, and its mirror image.
6. Draw a smooth curve. Near the vertex it is flat; far from the vertex it is steep.

The mirror image of $(0, c)$ is $(2h, c)$, because the axis is halfway between $x = 0$ and $x = 2h$.

::: example ex:par-sketch-surd
Sketch $y = -\frac12 x^2 + 2x + 1$.

The parabola opens downward. The vertex has $x = -\frac{2}{2 \cdot (-1/2)} = 2$ and $y = -2 + 4 + 1 = 3$. So the vertex is $(2, 3)$. The $y$-intercept is $(0, 1)$, and its mirror image is $(4, 1)$. For the $x$-intercepts, multiply $-\frac12 x^2 + 2x + 1 = 0$ by $-2$: $x^2 - 4x - 2 = 0$. The reduced formula gives $x = 2 \pm \sqrt{6}$, that is, about $-0.45$ and $4.45$. Mark these five points and draw the arch.
:::

For a sketch the decimal values $-0.45$ and $4.45$ are sufficient. In the answer to a question about the intercepts, give the exact values $2 \pm \sqrt6$.

::: pitfall pit:par-pointed
A parabola has no corner at the vertex. Near the vertex the curve is almost horizontal. A sketch with a sharp V at the vertex is the graph of a different function.
:::

## The axis from the roots

When the polynomial is in factored form, the axis is easier to find.

::: proposition prop:par-factored-axis (The axis from the roots)
Let $a \ne 0$. The axis of symmetry of $y = a(x - r)(x - s)$ is the line $x = \frac{r + s}{2}$, halfway between the roots.
:::

::: proof
Expand: $a(x - r)(x - s) = ax^2 - a(r + s)x + ars$. So $b = -a(r + s)$, and by @thm:par-vertex the axis is
$$ x = -\frac{b}{2a} = \frac{a(r + s)}{2a} = \frac{r + s}{2}. $$
:::

::: example ex:par-factored
Sketch $y = 2(x + 1)(x - 3)$ (@fig:par-factored).

The roots are $-1$ and $3$, so the axis is $x = \frac{-1 + 3}{2} = 1$. The vertex height is $2(1 + 1)(1 - 3) = -8$. The $y$-intercept is $2 \cdot 1 \cdot (-3) = -6$, and its mirror image is $(2, -6)$. The parabola opens upward, because $a = 2 > 0$.
:::

::: figure fig:par-factored {fig=s15-par-factored width=0.7}
The parabola $y = 2(x + 1)(x - 3)$. The axis $x = 1$ is halfway between the roots $-1$ and $3$.
:::

@prop:par-factored-axis has a more general form. Two points of a parabola at the same height are mirror images. So the axis is halfway between them.

::: proposition prop:par-equal-values (Equal values)
Let $f(x) = ax^2 + bx + c$ with $a \ne 0$, and let $p \ne q$. If $f(p) = f(q)$, then the axis of symmetry of the graph is $x = \frac{p + q}{2}$.
:::

::: proof
Subtract: $f(p) - f(q) = a(p^2 - q^2) + b(p - q) = (p - q)\bigl(a(p + q) + b\bigr)$. This is 0, and $p - q \ne 0$, so $a(p + q) + b = 0$ by @thm:zp-zero-product. Thus $p + q = -\frac{b}{a}$, and $\frac{p + q}{2} = -\frac{b}{2a}$. By @thm:par-vertex this is the axis.
:::

::: example ex:par-equal-values
A parabola $y = ax^2 + bx + c$ goes through $(-2, 5)$ and $(6, 5)$. Then its axis is $x = \frac{-2 + 6}{2} = 2$. We do not know $a$, $b$ or $c$, but we know the axis.
:::

::: pitfall pit:par-mid-not-vertex
The midpoint of the roots gives the $x$-coordinate of the vertex. It does not give its height. To find the height, put this $x$ into the polynomial.
:::

::: check chk:par-sketching
1. Sketch $y = x^2 + 4x$ and $y = -x^2 + 4$. Mark the vertex and all intercepts.
2. Find the mirror image of the $y$-intercept for $y = x^2 - 6x + 2$.
3. Find the axis and the vertex of $y = -3(x - 2)(x - 6)$.
4. A parabola goes through $(1, 7)$ and $(9, 7)$. Find its axis.
:::
