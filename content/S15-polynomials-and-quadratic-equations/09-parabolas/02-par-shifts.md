---
title: Moving the parabola
---

The graph of $y = x^2 + 3$ is the graph of $y = x^2$ lifted by 3: above each $x$, the value is 3 more. What is the graph of $y = (x - 3)^2$? Its values are those of $x^2$, but 3 places later: the value of $(x - 3)^2$ at $x = 5$ is the value of $x^2$ at $x = 2$.

## Up and down, left and right

| $x$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
|---|---|---|---|---|---|---|---|
| $y = (x - 3)^2$ | 9 | 4 | 1 | 0 | 1 | 4 | 9 |

The table of $y = (x - 3)^2$ is the table of $y = x^2$ moved by 3 to the right. The vertex is at $x = 3$, not at $x = 0$ (@fig:par-shifts).

::: figure fig:par-shifts {fig=s15-par-shifts width=1}
(a) The graph of $y = x^2 + 3$ is the graph of $y = x^2$ moved up by 3. (b) The graph of $y = (x - 3)^2$ is the graph of $y = x^2$ moved to the right by 3. The arrows show where the points $(-1, 1)$, $(0, 0)$ and $(2, 4)$ go.
:::

We prove it by following each point. Take a point $(u, u^2)$ of the graph of $y = x^2$. Move it 3 to the right: it goes to $(u + 3, u^2)$. This point is on the graph of $y = (x - 3)^2$, because $\big((u + 3) - 3\big)^2 = u^2$. Conversely, each point $(x, y)$ of the graph of $y = (x - 3)^2$ comes from the point $(x - 3, y)$ of $y = x^2$. So the moved graph is the whole new graph, and nothing more.

::: pitfall pit:par-shift-direction
The graph of $y = (x - 3)^2$ is moved to the right, and the graph of $y = (x + 3)^2$ to the left. The minus sign goes with a move to the right. Check with the vertex: $(x - 3)^2 = 0$ at $x = 3$, on the right of 0.
:::

## The vertex form

Moves up and to the right together give the general picture.

::: definition def:par-vertex-form (Vertex form)
The **vertex form** of a quadratic function is $f(x) = a(x - h)^2 + k$, with numbers $a \ne 0$, $h$ and $k$.
:::

This is the completed square form of Chapter 7. The name comes from the next proposition.

::: proposition prop:par-vertex-form (The graph of the vertex form)
Let $a \ne 0$. The graph of $y = a(x - h)^2 + k$ is the graph of $y = ax^2$ moved by $h$ to the right and by $k$ up. It is a parabola with the vertex $(h, k)$ and the axis of symmetry $x = h$. It opens upward if $a > 0$ and downward if $a < 0$.
:::

::: proof
Take a point $(u, au^2)$ of the graph of $y = ax^2$. It moves to $(u + h, au^2 + k)$. This point is on the new graph, because $a\big((u + h) - h\big)^2 + k = au^2 + k$. Conversely, a point $(x, y)$ of the new graph comes from the point $(x - h, y - k)$, and $y - k = a(x - h)^2$, so this point is on the graph of $y = ax^2$. So the new graph is the moved graph.

The move takes the vertex $(0, 0)$ of $y = ax^2$ to $(h, k)$, and the axis $x = 0$ to the line $x = h$. In numbers: for every $t$,
$$ f(h + t) = at^2 + k = a(-t)^2 + k = f(h - t), $$
so the points at the same distance $t$ on the two sides of $x = h$ have the same height. If $a > 0$, then $f(x) - k = a(x - h)^2 \ge 0$, with equality only at $x = h$, so $(h, k)$ is the lowest point. If $a < 0$, the same difference is $\le 0$, and $(h, k)$ is the highest point.
:::

::: example ex:par-read-vertex
Read the vertex, the axis and the direction.

(a) $y = 2(x - 1)^2 - 3$: vertex $(1, -3)$, axis $x = 1$, opens upward.

(b) $y = -(x + 2)^2 + 4$: here $x + 2 = x - (-2)$, so $h = -2$. Vertex $(-2, 4)$, axis $x = -2$, opens downward.

(c) $y = \frac{1}{2}x^2 - 5$: here $h = 0$. Vertex $(0, -5)$, axis $x = 0$, opens upward.

(d) $y = 3(x - 4)^2$: here $k = 0$. Vertex $(4, 0)$, axis $x = 4$, opens upward. The vertex is on the $x$-axis.
:::

@fig:par-vertex-form shows the parabola of (a) with its vertex, its axis and two mirror points.

::: figure fig:par-vertex-form {fig=s15-par-vertex-form width=0.75}
The graph of $y = 2(x - 1)^2 - 3$, with the vertex $(1, -3)$ and the dashed axis $x = 1$. The points $(0, -1)$ and $(2, -1)$ lie at the same height on the two sides of the axis. The graph meets the $x$-axis at $1 \pm \sqrt{1.5}$.
:::

The vertex form also gives the intercepts. In (a), at $x = 0$: $y = 2 \cdot 1 - 3 = -1$. For the $x$-intercepts solve $2(x - 1)^2 - 3 = 0$: $(x - 1)^2 = \frac{3}{2}$, so $x = 1 \pm \sqrt{1.5}$, about $-0.22$ and $2.22$. In (b), $-(x + 2)^2 + 4 = 0$ gives $(x + 2)^2 = 4$, so $x = 0$ or $x = -4$.

## From the picture to the equation

If we know the vertex and one more point, we know the parabola.

::: example ex:par-from-vertex
A parabola has the vertex $(3, -2)$ and passes through $(5, 6)$. Find its equation.

By @prop:par-vertex-form, $y = a(x - 3)^2 - 2$ for some $a$. The point $(5, 6)$ gives $6 = a \cdot 4 - 2$, so $a = 2$. The equation is $y = 2(x - 3)^2 - 2$, or, expanded, $y = 2x^2 - 12x + 16$.
:::

::: example ex:par-arch
An arch of a bridge has the shape of a parabola. It is 20 m wide at the water and 5 m high in the middle. How high is it 4 m from one end?

Put the origin at the middle of the water line. The vertex is $(0, 5)$, and the arch meets the water at $(-10, 0)$ and $(10, 0)$. So $y = a x^2 + 5$, and $0 = 100a + 5$ gives $a = -\frac{1}{20}$. At 4 m from the end, $x = 6$: $y = -\frac{36}{20} + 5 = 3.2$. The arch is 3.2 m high there.
:::

The choice of the origin made the work short. With the origin at one end, the vertex would be $(10, 5)$, and the equation $y = -\frac{1}{20}(x - 10)^2 + 5$ gives the same height 3.2 at $x = 4$.

::: check chk:par-shifts
1. Give the vertex, the axis and the direction: (a) $y = (x - 5)^2 + 1$ (b) $y = -3(x + 1)^2$ (c) $y = 4 - x^2$.
2. The graph of $y = x^2$ is moved 2 to the left and 3 down. Write the equation of the new graph.
3. A parabola has the vertex $(-1, 4)$ and passes through $(1, 0)$. Find its equation.
4. Find the $x$-intercepts of $y = (x - 2)^2 - 9$.
:::
