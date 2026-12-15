---
title: "Up and down"
---

A ball is thrown up from the ground. After $t$ seconds its height is $h(t) = 20t - 5t^2$ metres. Now a girl throws the same ball in the same way from a balcony 15 m above the ground. At each time, the ball is 15 m higher than before. Its height is $h(t) + 15$. The graph of the new height is the old graph moved up by 15. In this section we prove this for every function.

## A shape to move

To see what a change of the formula does, we need a function whose graph has a clear shape. We use the function $f$ with the domain $[-3, 3]$ whose graph is the broken line through the four points
$$ (-3, 1), \quad (-1, 3), \quad (1, 0), \quad (3, 2). $$
@fig:tr-shape shows it. Between two of these points the graph is a segment. So $f(-3) = 1$, $f(-2) = 2$, $f(-1) = 3$, $f(0) = 1.5$, $f(1) = 0$ and $f(3) = 2$. The range is $[0, 3]$. The graph has no symmetry, so we can see every move of it. We use this function $f$ all through the chapter.

::: figure fig:tr-shape {fig=s17-tr-shape width=0.8}
The function $f$ of this chapter. Its graph is the broken line through $(-3, 1)$, $(-1, 3)$, $(1, 0)$ and $(3, 2)$. Its domain is $[-3, 3]$ and its range is $[0, 3]$. The dashed copy is the graph of $y = f(x) + 2$, two units higher.
:::

## Adding a number to the output

Let $k$ be a number, and let $g(x) = f(x) + k$ for every $x$ in the domain of $f$. The machine $g$ runs the machine $f$ and then adds $k$ to the output.

::: theorem thm:tr-vertical (Vertical shift)
Let $f$ be a function, $k$ a number, and $g(x) = f(x) + k$ on the domain of $f$. Then a point $(a, b)$ lies on the graph of $f$ exactly when the point $(a, b + k)$ lies on the graph of $g$. So the graph of $g$ is the graph of $f$ moved up by $k$ when $k > 0$, and down by $-k$ when $k < 0$.
:::

::: proof
The functions $f$ and $g$ have the same domain. Let $a$ be in it. The point $(a, b)$ lies on the graph of $f$ exactly when $b = f(a)$. This holds exactly when $b + k = f(a) + k = g(a)$, that is, when $(a, b + k)$ lies on the graph of $g$. A point of the graph of $g$ has a first coordinate $a$ in the domain, so every point of the graph of $g$ arises in this way.
:::

This move is a **vertical shift**. Each point moves along a vertical line, and all points move by the same distance $|k|$. So the shape of the graph does not change. The domain stays the same, and every value grows by $k$. So the range of $g$ is the range of $f$ with $k$ added to each element.

::: example ex:tr-shape-up
In @fig:tr-shape the dashed graph is $y = f(x) + 2$. The point $(-1, 3)$ moves to $(-1, 5)$, and $(1, 0)$ moves to $(1, 2)$. The domain is still $[-3, 3]$, and the range is $[2, 5]$.
:::

::: example ex:tr-up-family
@fig:tr-up shows $y = x^2$, $y = x^2 + 3$ and $y = x^2 - 2$. The vertex $(0, 0)$ moves to $(0, 3)$ and to $(0, -2)$. The range $[0, \infty)$ becomes $[3, \infty)$ and $[-2, \infty)$. The graph of $y = x^2 - 2$ meets the $x$-axis where $x^2 = 2$, at $x = \pm\sqrt2$. The graph of $y = x^2 + 3$ never meets it.
:::

::: figure fig:tr-up {fig=s17-tr-up width=0.8}
The parabola $y = x^2$ (solid) and its copies $y = x^2 + 3$ and $y = x^2 - 2$ (dashed). Each point moves along a vertical line by the same distance, so the copies have the same shape.
:::

## The roots move

A vertical shift does not move the domain, but it moves the roots. The roots of $g(x) = f(x) + k$ are the solutions of $f(x) = -k$. So a vertical shift can create roots and can remove them, as in @ex:tr-up-family.

::: example ex:tr-roots-shift
For which numbers $k$ does $x^2 - 4x + k = 0$ have two roots? Write $x^2 - 4x + k = (x - 2)^2 - 4 + k$. The graph of $y = x^2 - 4x$ has the vertex $(2, -4)$. Adding $k$ moves the vertex to $(2, k - 4)$. The parabola opens upwards, so it meets the $x$-axis twice exactly when the vertex lies below the axis: $k - 4 < 0$, that is, $k < 4$. The discriminant $16 - 4k > 0$ gives the same answer.
:::

::: example ex:tr-reciprocal-up
The graph of $y = \frac1x + 1$ is the graph of $y = \frac1x$ moved up by 1. The function $\frac1x$ never takes the value 0, so $\frac1x + 1$ never takes the value 1. A missing value of this kind appeared in @ex:dom-range-fraction, where $\frac{x + 1}{x - 2}$ missed the value 1. Section 5 shows that its graph is also a moved copy of $y = \frac1x$.
:::

::: pitfall pit:tr-add-output (Add to the output, not to the input)
The formula $f(x) + 3$ adds 3 after the machine $f$ has worked. The formula $f(x + 3)$ adds 3 before. They are different functions. For $f(x) = x^2$ and $x = 1$, we get $f(1) + 3 = 4$ but $f(1 + 3) = 16$. Section 2 shows what $f(x + 3)$ does to the graph.
:::

::: check chk:tr-up-down
1. The graph of $f$ passes through $(2, -1)$. Which point of the graph of $y = f(x) - 4$ lies above or below it?
2. Describe the graph of $y = \sqrt{x} + 2$ as a moved graph. What are its domain and its range?
3. The function $f$ of @fig:tr-shape has the range $[0, 3]$. Find the range of $y = f(x) - 3$, and the number of its roots.
4. For which $k$ does the equation $x^2 + 6x + k = 0$ have no roots? Use a vertical shift.
:::
