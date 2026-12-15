---
title: Sketching a graph
---

The results of this chapter give the shape of a graph from the signs of $f'$ and $f''$. Where $f' > 0$ the function rises, and where $f' < 0$ it falls (@prop:derivative-sign-monotone). Where $f'' > 0$ it is convex, and where $f'' < 0$ it is concave (@prop:convex-second-derivative). A few computed values then fix the graph on paper.

::: definition def:mvt-inflection-point (Inflection point)
Let $f$ be differentiable on an open interval that contains $c$. The point $c$ is an **inflection point** of $f$ when there is a $\delta > 0$ such that $f$ is convex on $(c - \delta, c]$ and concave on $[c, c + \delta)$, or concave on the first and convex on the second.
:::

::: lean def:mvt-inflection-point
:::

At an inflection point the graph crosses its tangent line. If $f''$ is continuous and changes its sign at $c$, then $c$ is an inflection point and $f''(c) = 0$ by @thm:intermediate-value. But the condition $f''(c) = 0$ is not enough: $x^4$ has $f''(0) = 0$ and is convex on all of $\mathbb{R}$.

To sketch the graph of $f$, work through these steps.

1. Find the domain, and check whether $f$ is even or odd.
2. Find the zeros of $f$ and its sign.
3. Compute $f'$, find its zeros and its sign, and read off where $f$ rises and falls, and its local extrema.
4. Compute $f''$, find its sign, and read off where $f$ is convex or concave, and its inflection points.
5. Find the limits of $f$ at the ends of the domain and at points where $f$ is not defined.
6. Plot the points found, and join them with a curve of the right direction and bending.

::: example ex:mvt-sketch-cubic (The cubic $x^3 - 3x$)
Let $f(x) = x^3 - 3x$ on $\mathbb{R}$. It is odd, since $f(-x) = -f(x)$, and its zeros are $0$ and $\pm\sqrt3$. Next, $f'(x) = 3x^2 - 3 = 3(x - 1)(x + 1)$ and $f''(x) = 6x$. The table collects the signs.

| $x$ | $(-\infty, -1)$ | $-1$ | $(-1, 0)$ | $0$ | $(0, 1)$ | $1$ | $(1, \infty)$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $f'$ | $+$ | $0$ | $-$ | $-3$ | $-$ | $0$ | $+$ |
| $f''$ | $-$ | $-6$ | $-$ | $0$ | $+$ | $6$ | $+$ |
| $f$ | rises, concave | max $2$ | falls, concave | inflection | falls, convex | min $-2$ | rises, convex |

So $f$ has a local maximum $f(-1) = 2$, a local minimum $f(1) = -2$, and an inflection point at 0, where the tangent line $y = -3x$ crosses the graph. As $x \to \infty$, $f(x) = x^3(1 - 3/x^2) \to \infty$, and as $x \to -\infty$, $f(x) \to -\infty$. So neither local extremum is global. @fig:mvt-curve-sketch shows the result.
:::

::: figure fig:mvt-curve-sketch {fig=n1-curve-sketch width=0.8}
The graph of $f(x) = x^3 - 3x$ with the features of @ex:mvt-sketch-cubic: the zeros $0$ and $\pm\sqrt3$, the local maximum at $(-1, 2)$, the local minimum at $(1, -2)$, and the inflection point at the origin. The tangent line $y = -3x$ at the origin is dashed. The graph is concave left of 0 and convex right of 0; the convex part is drawn in colour.
:::

::: example ex:mvt-sketch-rational (A rational function)
Let $f(x) = x/(1 + x^2)$ on $\mathbb{R}$. It is odd, with the only zero 0, and $f(x) > 0$ for $x > 0$. The quotient rule gives
$$ f'(x) = \frac{1 - x^2}{(1 + x^2)^2} , \qquad f''(x) = \frac{2x(x^2 - 3)}{(1 + x^2)^3} . $$
So $f$ falls on $(-\infty, -1]$, rises on $[-1, 1]$ and falls on $[1, \infty)$, with a local minimum $f(-1) = -\tfrac12$ and a local maximum $f(1) = \tfrac12$. The sign of $f''$ changes at $-\sqrt3$, $0$ and $\sqrt3$, which are the inflection points. As $x \to \pm\infty$, $f(x) = (1/x)/(1/x^2 + 1) \to 0$, so the $x$-axis is a horizontal asymptote. Here the local extrema are global: $|x|/(1 + x^2) \le \tfrac12$ is the same as $(|x| - 1)^2 \ge 0$.
:::

Chapter 9 adds a quick test at a critical point: if $f'(c) = 0$ and $f''(c) > 0$, then $f$ has a local minimum at $c$. It also explains the order of contact between a graph and its tangent line at an inflection point.

::: check chk:mvt-sketch
1. For $f(x) = x^4 - 4x^3$, find where $f$ rises and falls, where it is convex and concave, its local extrema and its inflection points.
2. Is the critical point 0 of $x^4 - 4x^3$ a local extremum?
:::
