---
title: "The graphs of $y = x^2$ and $y = ax^2$"
---

A rule that gives one number $y$ for each number $x$ is a function. The rule $y = 2x + 1$ is a function whose graph is a straight line. In this chapter the rule has a square in it.

::: definition def:par-quadratic-function (Quadratic function)
A **quadratic function** is a rule $f(x) = ax^2 + bx + c$ with numbers $a$, $b$, $c$ and $a \ne 0$. Its graph is the set of all points $(x, y)$ with $y = ax^2 + bx + c$.
:::

The functions $f(x) = x^2$, $f(x) = -3x^2 + 1$ and $f(x) = \frac{1}{2}x^2 - x + 4$ are quadratic. The function $f(x) = 5x - 2$ is not quadratic, because $a = 0$. The function $f(x) = x^3$ is not quadratic either. We write $f(2)$ for the value at $x = 2$: for $f(x) = x^2 - x$, $f(2) = 4 - 2 = 2$.

## The graph of $y = x^2$

We start with the simplest case. A table gives some points.

| $x$ | $-3$ | $-2$ | $-1$ | $-\frac{1}{2}$ | $0$ | $\frac{1}{2}$ | $1$ | $2$ | $3$ |
|---|---|---|---|---|---|---|---|---|---|
| $y = x^2$ | 9 | 4 | 1 | $\frac{1}{4}$ | 0 | $\frac{1}{4}$ | 1 | 4 | 9 |

We plot the points and join them with a smooth curve (@fig:par-table). Near $x = 0$ the values of $x^2$ are small: $0.1^2 = 0.01$ and $0.01^2 = 0.0001$. So the curve is flat at the bottom. It has no sharp corner as the letter V has.

::: figure fig:par-table {fig=s15-par-table width=0.7}
The points of the table and the graph of $y = x^2$ through them. The graph is symmetric about the $y$-axis, and its lowest point is the origin. The dashed segments join the points $(-2, 4)$ and $(2, 4)$, and $(-1, 1)$ and $(1, 1)$.
:::

The table shows three facts. We prove them for all $x$, not only for the points of the table.

::: proposition prop:par-square-graph (The graph of $y = x^2$)
1. For every $x$, $x^2 \ge 0$, and $x^2 = 0$ only for $x = 0$. So $(0, 0)$ is the lowest point of the graph.
2. If $(x, y)$ is on the graph, then $(-x, y)$ is on the graph too. So the graph is its own mirror image in the $y$-axis.
3. If $0 \le u < v$, then $u^2 < v^2$. So to the right of the $y$-axis the graph rises, and to the left it falls.
:::

::: proof
1. A square is never negative, and a product of two numbers different from 0 is not 0.

2. If $y = x^2$, then $(-x)^2 = x^2 = y$. So the point $(-x, y)$ satisfies the equation.

3. We have $v^2 - u^2 = (v - u)(v + u)$ by the difference of two squares (Chapter 4). Here $v - u > 0$ and $v + u > 0$, because $v > u \ge 0$. So the product is positive, and $v^2 > u^2$. By part 2, the values on the left of the $y$-axis are the mirror images of those on the right, so there the graph falls as $x$ grows.
:::

Part 3 also says that the graph never becomes flat again. The values grow faster and faster: from $x = 1$ to $x = 2$ the value grows by 3, from $x = 2$ to $x = 3$ by 5, and from $x = 3$ to $x = 4$ by 7.

## Parabola, vertex and axis

::: definition def:par-parabola (Parabola)
The graph of a quadratic function is a **parabola**.
:::

::: definition def:par-vertex (Vertex and axis)
The lowest or highest point of a parabola is its **vertex**. The vertical line through the vertex is the **axis of symmetry** of the parabola.
:::

For $y = x^2$, the vertex is $(0, 0)$, and the axis of symmetry is the $y$-axis, the line $x = 0$. Section 3 shows that every parabola has a vertex, and that every parabola is its own mirror image in its axis of symmetry.

The word *parabola* is Greek. Greek geometers found the curve as a cut through a cone, and Apollonius of Perga, about 200 BC, gave it the name that we use [@heath1921].

## The graph of $y = ax^2$

Now multiply by a number $a \ne 0$. Each value of $x^2$ is multiplied by $a$:

| $x$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |
|---|---|---|---|---|---|
| $y = x^2$ | 4 | 1 | 0 | 1 | 4 |
| $y = 2x^2$ | 8 | 2 | 0 | 2 | 8 |
| $y = \frac{1}{2}x^2$ | 2 | $\frac{1}{2}$ | 0 | $\frac{1}{2}$ | 2 |
| $y = -x^2$ | $-4$ | $-1$ | 0 | $-1$ | $-4$ |

The graph of $y = 2x^2$ is twice as high as $y = x^2$ above each $x$, so it looks narrower. The graph of $y = \frac{1}{2}x^2$ is half as high, so it looks wider. The graph of $y = -x^2$ is the mirror image of $y = x^2$ in the $x$-axis: it opens downward (@fig:par-family).

::: figure fig:par-family {fig=s15-par-family width=0.8}
The graphs of $y = \frac{1}{2}x^2$, $y = x^2$, $y = 2x^2$ and $y = -x^2$. All have the vertex $(0, 0)$ and the axis $x = 0$. A larger $a$ gives a narrower graph. The graph of $y = -x^2$ is the mirror image of $y = x^2$ in the $x$-axis.
:::

::: proposition prop:par-ax2 (The graph of $y = ax^2$)
Let $a \ne 0$. The graph of $y = ax^2$ has the vertex $(0, 0)$ and the axis of symmetry $x = 0$.

1. If $a > 0$, the parabola opens upward: $(0, 0)$ is its lowest point.
2. If $a < 0$, the parabola opens downward: $(0, 0)$ is its highest point.
3. If $0 < a < a'$, then $ax^2 < a'x^2$ for every $x \ne 0$: the graph of $y = a'x^2$ lies above the graph of $y = ax^2$, except at the vertex.
:::

::: proof
For every $x$, $(-x)^2 = x^2$, so $a(-x)^2 = ax^2$, and the graph is symmetric about $x = 0$.

1. If $a > 0$ and $x \ne 0$, then $ax^2 > 0$, because $x^2 > 0$. At $x = 0$ the value is 0. So 0 is the least value, taken only at $x = 0$.

2. If $a < 0$ and $x \ne 0$, then $ax^2 < 0$. So 0 is the greatest value, taken only at $x = 0$.

3. For $x \ne 0$, $a'x^2 - ax^2 = (a' - a)x^2$. Both factors are positive, so the difference is positive.
:::

So the sign of $a$ tells the direction, and the size of $a$ tells the width. For $a < 0$ the same holds with $\lvert a \rvert$: the graph of $y = -2x^2$ is the mirror image of $y = 2x^2$, and it is narrower than $y = -x^2$.

::: pitfall pit:par-minus-square
The graph of $y = -x^2$ is not the graph of $y = (-x)^2$. The first means $-(x^2)$: at $x = 3$ its value is $-9$. The second is $(-x)^2 = x^2$: at $x = 3$ its value is $9$. The graph of $y = (-x)^2$ is the graph of $y = x^2$.
:::

::: pitfall pit:par-not-semicircle
A parabola is not half of a circle. A half circle has two vertical ends, but a parabola goes up for ever and never becomes vertical. Far from the vertex, the two branches of $y = x^2$ are steep but still curved.
:::

::: check chk:par-basic
1. Which functions are quadratic? Give $a$, $b$ and $c$ for those that are. (a) $f(x) = 3 - x^2$ (b) $f(x) = (x + 1)^2 - x^2$ (c) $f(x) = x(2x - 5)$.
2. Make a table of $y = -\frac{1}{2}x^2$ for $x = -4, -2, 0, 2, 4$. Does the parabola open upward or downward?
3. Put in order from the narrowest to the widest: $y = 3x^2$, $y = \frac{1}{3}x^2$, $y = -x^2$.
4. Is the point $(-5, 50)$ on the graph of $y = 2x^2$? Which other point with the $y$-coordinate 50 is on it?
:::
