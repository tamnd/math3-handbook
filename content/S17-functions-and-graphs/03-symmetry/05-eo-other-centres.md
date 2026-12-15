---
title: "Other mirrors and other centres"
---

The parabola $y = x^2 - 4x + 1$ is not even, but it has a mirror: its axis, the line $x = 2$. The cubic $y = x^3 - 6x^2 + 9x - 4$ is not odd, but it has a centre: a point about which the half turn sends the graph onto itself. In this section we find such mirrors and centres. The idea is to move the graph with Chapter 2 until the mirror is the $y$-axis or the centre is the origin.

## A vertical mirror

The mirror in the vertical line $x = m$ sends the point $(m + t, q)$ to $(m - t, q)$. A graph is symmetric in the line $x = m$ when this mirror sends it onto itself.

::: theorem thm:eo-line (Symmetry in a vertical line)
Let $f$ be a function and $m$ a number, and suppose that $m - t$ is in the domain of $f$ whenever $m + t$ is. The following three statements are equivalent.

1. The graph of $f$ is symmetric in the line $x = m$.
2. $f(m - t) = f(m + t)$ for every $t$ with $m + t$ in the domain.
3. The function $g(t) = f(t + m)$ is even.
:::

::: proof
Statements 2 and 3 say the same thing, because $g(-t) = f(m - t)$ and $g(t) = f(m + t)$. The graph of $g$ is the graph of $f$ moved $m$ to the left (@thm:tr-horizontal). This move sends the line $x = m$ to the $y$-axis, and it sends a pair of points that are mirror images in $x = m$ to a pair of mirror images in the $y$-axis. So statement 1 holds for $f$ exactly when the graph of $g$ is symmetric in the $y$-axis. By @thm:eo-even-graph, this holds exactly when $g$ is even.
:::

::: example ex:eo-parabola-axis
Let $f(x) = x^2 - 4x + 1$. Then $g(t) = f(t + 2) = (t + 2)^2 - 4(t + 2) + 1 = t^2 - 3$, which is even. So the graph of $f$ is symmetric in the line $x = 2$. @fig:eo-axis shows the pairs $(0, 1)$ and $(4, 1)$, and $(1, -2)$ and $(3, -2)$. This is the axis of symmetry of S15: for $y = ax^2 + bx + c$ it is the line $x = -\frac{b}{2a}$ (@thm:par-vertex).
:::

::: figure fig:eo-axis {fig=s17-eo-axis width=1}
(a) The parabola $y = x^2 - 4x + 1$ is symmetric in the line $x = 2$ (dashed). Pairs of points at the same height lie at the same distance from the line. (b) The graph of $y = |x - 3| + 1$ is symmetric in the line $x = 3$.
:::

::: example ex:eo-abs-axis
The graph of $y = |x - 3| + 1$ is the graph of the even function $|x| + 1$ moved 3 to the right. So it is symmetric in the line $x = 3$. Panel (b) of @fig:eo-axis shows it.
:::

## A centre of symmetry

The half turn about the point $(m, c)$ sends $(m + t, c + s)$ to $(m - t, c - s)$. A graph is symmetric about $(m, c)$ when this half turn sends it onto itself.

::: theorem thm:eo-centre (Symmetry about a point)
Let $f$ be a function and $(m, c)$ a point, and suppose that $m - t$ is in the domain of $f$ whenever $m + t$ is. The following three statements are equivalent.

1. The graph of $f$ is symmetric about the point $(m, c)$.
2. $f(m - t) + f(m + t) = 2c$ for every $t$ with $m + t$ in the domain.
3. The function $g(t) = f(t + m) - c$ is odd.
:::

::: proof
Statement 3 says $f(-t + m) - c = -\big(f(t + m) - c\big)$ for every such $t$, that is, $f(m - t) + f(m + t) = 2c$. This is statement 2. The graph of $g$ is the graph of $f$ moved $m$ to the left and $c$ down (@prop:tr-shifts-commute). This move sends the point $(m, c)$ to the origin, and it sends a pair of points that are symmetric about $(m, c)$ to a pair that is symmetric about the origin. So statement 1 holds for $f$ exactly when the graph of $g$ is symmetric about the origin. By @thm:eo-odd-graph, this holds exactly when $g$ is odd.
:::

Statement 2 has a picture. The point $(m, c)$ is the midpoint of the segment from $(m - t, f(m - t))$ to $(m + t, f(m + t))$. The average of the two heights is $c$.

## Every cubic has a centre

::: proposition prop:eo-cubic-centre (The centre of a cubic)
Let $f(x) = x^3 + px^2 + qx + r$, and put $m = -\frac p3$. Then the graph of $f$ is symmetric about the point $(m, f(m))$.
:::

::: proof
Expand $f(t + m)$:
$$ (t + m)^3 + p(t + m)^2 + q(t + m) + r = t^3 + (3m + p)t^2 + (3m^2 + 2pm + q)t + (m^3 + pm^2 + qm + r). $$
With $m = -\frac p3$ the coefficient $3m + p$ of $t^2$ is 0. The constant term is $f(m)$. So $f(t + m) - f(m) = t^3 + kt$ for the number $k = 3m^2 + 2pm + q$. This is an odd polynomial (@prop:eo-polynomial). By @thm:eo-centre, the graph is symmetric about $(m, f(m))$.
:::

::: example ex:eo-cubic-centre
Let $f(x) = x^3 - 6x^2 + 9x - 4$. Here $p = -6$, so $m = 2$ and $f(2) = 8 - 24 + 18 - 4 = -2$. The centre is $(2, -2)$. Check with a pair: $f(0) = -4$ and $f(4) = 64 - 96 + 36 - 4 = 0$. The average of the heights is $\frac{-4 + 0}{2} = -2$. @fig:eo-centre shows the graph and the pair. The same cubic appeared in Chapter 2, as the graph of $y = x^3 - 3x$ moved 2 to the right and 2 down.
:::

::: figure fig:eo-centre {fig=s17-eo-centre width=0.8}
The cubic $y = x^3 - 6x^2 + 9x - 4$ is symmetric about the point $(2, -2)$. The points $(0, -4)$ and $(4, 0)$ are a pair: the centre is the midpoint of the segment between them.
:::

::: example ex:eo-fraction-centre
In Chapter 2 we wrote $\frac{x + 1}{x - 2} = 1 + \frac{3}{x - 2}$. With $m = 2$ and $c = 1$, the function $g(t) = \frac{3}{t}$ is odd. So the graph of $\frac{x + 1}{x - 2}$ is symmetric about the point $(2, 1)$. This point is not on the graph: it is the meeting point of the two lines $x = 2$ and $y = 1$ that the graph comes close to.
:::

::: pitfall pit:eo-centre-on-graph (The centre need not lie on the graph)
For a function defined at $m$, statement 2 with $t = 0$ gives $2f(m) = 2c$, so the centre is $(m, f(m))$ and lies on the graph. For a function not defined at $m$, as in @ex:eo-fraction-centre, the centre is not a point of the graph.
:::

::: check chk:eo-centres
1. Show that the graph of $y = x^2 + 6x + 2$ is symmetric in the line $x = -3$.
2. Find the centre of symmetry of $y = x^3 + 3x^2$.
3. The graph of $f$ is symmetric in the line $x = 1$, and $f(5) = 7$. Find another value of $f$.
4. The graph of $f$ is symmetric about the point $(1, 2)$, and $f(4) = 0$. Find $f(-2)$ and $f(1)$, if 1 is in the domain.
:::
