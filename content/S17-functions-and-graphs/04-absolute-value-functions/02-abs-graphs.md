---
title: "The graph of the absolute value"
---

A rule that gives one output for each input is a function, and the absolute value is such a rule. In this section we draw its graph, then move the graph with the tools of Chapter 2, and at the end we fold other graphs with it.

## The V shape

::: definition def:abs-function (Absolute value function)
The **absolute value function** is the function $x \mapsto |x|$ with the domain $\mathbb{R}$.
:::

By @prop:abs-cases, the graph of $y = |x|$ consists of two pieces. For $x \ge 0$ it is the line $y = x$, and for $x < 0$ it is the line $y = -x$. @fig:abs-v shows the two half-lines. They meet at the origin and form a V with a sharp corner.

::: figure fig:abs-v {fig=s17-abs-v width=0.6}
The graph of $y = |x|$ (solid): the half of $y = x$ for $x \ge 0$ and the half of $y = -x$ for $x < 0$. The dotted lines are the other halves of the two lines.
:::

We read three facts from the formula and see them in the figure.

1. The range is $[0, \infty)$. Every output is positive or 0, and each $c \ge 0$ is the output of $x = c$.
2. The function is even, because $|-x| = |x|$ (@def:eo-even). The graph is symmetric in the $y$-axis.
3. The lowest point is the corner $(0, 0)$. The two halves have the slopes 1 and $-1$.

## Moved copies of the V

In Chapter 2 we moved graphs with @thm:tr-combined. The graph of $y = a f(x - h) + k$ comes from the graph of $y = f(x)$ by a stretch by $a$ in the vertical direction and a shift by $h$ to the right and by $k$ up. We use this with $f(x) = |x|$.

::: proposition prop:abs-v-shape (The graph of $a|x - h| + k$)
Let $a \ne 0$, $h$ and $k$ be real numbers. The graph of $y = a|x - h| + k$ consists of two half-lines with the slopes $a$ and $-a$ that meet at the corner $(h, k)$. It is symmetric in the line $x = h$. For $a > 0$ the V opens upward and $k$ is the smallest value. For $a < 0$ the V opens downward and $k$ is the largest value.
:::

::: proof
By @prop:abs-cases, for $x \ge h$ we have $y = a(x - h) + k$, a line with the slope $a$ through $(h, k)$. For $x < h$ we have $y = -a(x - h) + k$, a line with the slope $-a$ through $(h, k)$. So the graph is made of two half-lines that start at $(h, k)$.

The function $g(t) = a|t| + k$ is even, so the graph of $y = g(x - h)$ is symmetric in $x = h$ (@thm:eo-line). Let $a > 0$. Then $a|x - h| \ge 0$, so $y \ge k$, with equality at $x = h$. For $a < 0$ we have $a|x - h| \le 0$, so $y \le k$, with equality at $x = h$.
:::

::: example ex:abs-two-vs (Two moved copies)
The graph of $y = |x - 3| + 1$ has its corner at $(3, 1)$, opens upward and has the slopes 1 and $-1$. It has no root, since $y \ge 1$.

The graph of $y = -2|x + 1| + 4$ has its corner at $(-1, 4)$, because $x + 1 = x - (-1)$ gives $h = -1$. It opens downward and has the slopes $-2$ and 2. Its roots solve $2|x + 1| = 4$, that is, $|x + 1| = 2$. So $x = 1$ or $x = -3$ by @ex:abs-distance-read. @fig:abs-family shows both graphs.
:::

::: figure fig:abs-family {fig=s17-abs-family width=0.7}
The graph of $y = |x|$ (solid), the graph of $y = |x - 3| + 1$ (dashed) with the corner $(3, 1)$, and the graph of $y = -2|x + 1| + 4$ (dotted) with the corner $(-1, 4)$ and the roots $-3$ and 1.
:::

A factor inside the bars comes out by @prop:abs-product. For instance $|2x - 6| = 2|x - 3|$, so the graph of $y = |2x - 6|$ is a V with the corner $(3, 0)$ and the slopes $\pm 2$. The corner is at the root of the expression inside the bars.

## Folding a graph

The absolute value can act after another function or before it. The two orders give two different folds.

::: proposition prop:abs-fold (Two folds)
Let $f$ be a function.

1. The graph of $y = |f(x)|$ agrees with the graph of $f$ where $f(x) \ge 0$. Where $f(x) < 0$, it is the mirror image of the graph of $f$ in the $x$-axis.
2. Let the domain of $f$ contain $-x$ for each $x$ in it. The graph of $y = f(|x|)$ agrees with the graph of $f$ for $x \ge 0$. For $x < 0$ it is the mirror image in the $y$-axis of the part with $x > 0$.
:::

::: proof
1. By @prop:abs-cases, $|f(x)| = f(x)$ where $f(x) \ge 0$, and $|f(x)| = -f(x)$ where $f(x) < 0$. The mirror in the $x$-axis sends $(p, q)$ to $(p, -q)$ (@thm:tr-mirror-x).
2. For $x \ge 0$, $|x| = x$, so $f(|x|) = f(x)$. The function $x \mapsto f(|x|)$ is even, since $f(|-x|) = f(|x|)$. So its graph is symmetric in the $y$-axis (@thm:eo-even-graph), and the part with $x < 0$ is the mirror image of the part with $x > 0$.
:::

In words: $|f(x)|$ folds the parts below the $x$-axis up, and $f(|x|)$ throws the left half away and replaces it with a copy of the right half.

::: example ex:abs-folds (Fold a parabola)
Let $f(x) = x^2 - 4x + 3 = (x - 1)(x - 3)$. It is negative between its roots 1 and 3, with the lowest value $f(2) = -1$.

The graph of $y = |x^2 - 4x + 3|$ folds the arc between 1 and 3 upward. The new graph has a local top at $(2, 1)$ and corners at $(1, 0)$ and $(3, 0)$.

Since $|x|^2 = x^2$, the function $f(|x|)$ is $x^2 - 4|x| + 3$. Its graph keeps the part for $x \ge 0$ and mirrors it into the left half. It has four roots, $\pm 1$ and $\pm 3$, and two lowest points $(\pm 2, -1)$. @fig:abs-fold shows both graphs.
:::

::: figure fig:abs-fold {fig=s17-abs-fold width=1}
(a) The graph of $y = |x^2 - 4x + 3|$ (solid). The dashed arc is the part of the parabola below the $x$-axis before the fold. (b) The graph of $y = x^2 - 4|x| + 3$, symmetric in the $y$-axis.
:::

::: pitfall pit:abs-corner-sign (The corner of $|x + h|$)
The corner of $y = |x + 2|$ lies at $x = -2$, not at $x = 2$. The corner sits where the expression inside the bars is 0. The same error as in Chapter 2 hides here: $x + 2 = x - (-2)$ is a shift to the left.
:::

::: check chk:abs-graphs
1. Give the corner, the direction of opening and the slopes of $y = 3|x + 2| - 6$. Find its roots.
2. Write $y = |4 - 2x| + 1$ in the form $a|x - h| + k$ with $a > 0$.
3. Draw the graphs of $y = |x^2 - 1|$ and $y = x^2 - 2|x|$. Give their roots.
4. A V-shaped graph has the corner $(2, 5)$ and passes through $(4, 1)$. Find its equation.
:::
