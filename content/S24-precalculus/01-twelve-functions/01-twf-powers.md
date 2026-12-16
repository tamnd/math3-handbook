---
title: "Powers, the reciprocal and the square root"
---

This book calls twelve functions the **basic functions**: $x$, $x^2$, $x^3$, $\frac{1}{x}$, $\sqrt{x}$, $e^x$, $\ln x$, $\sin x$, $\cos x$, $|x|$, $\lfloor x \rfloor$ and the logistic function of @sec:twf-exp-log. A basic function is one of these twelve. Chapter 2 builds new functions from them with sums, products, quotients and compositions. This section treats the first five: three powers, the reciprocal and the square root.

## Three powers

The function $x$ is the identity: it gives back each number unchanged. Its graph is the line through the origin with slope 1. The function $x^2$ has the parabola of S15 as its graph, with its vertex at the origin. The function $x^3$ has a graph that rises from the lower left to the upper right, flattens out as it passes the origin, and then rises again. @fig:twf-powers draws the three on one set of axes.

All three are defined for every real number. The range of $x$ and of $x^3$ is all real numbers. The range of $x^2$ is the set of numbers $y \ge 0$, since a square is never negative, and each $y \ge 0$ is the square of $\sqrt{y}$. Each of the three has exactly one zero, at $x = 0$.

Recall from S17 that $f$ is even when $f(-x) = f(x)$ for all $x$ in its domain, and odd when $f(-x) = -f(x)$. The graph of an even function is symmetric in the $y$-axis. The graph of an odd function goes to itself under a half turn about the origin.

::: example ex:twf-parity (Even and odd powers)
Since $(-x)^2 = x^2$, the function $x^2$ is even. Since $(-x)^3 = -x^3$ and $-x = -(x)$, the functions $x^3$ and $x$ are odd. In @fig:twf-powers the points $(1, 1)$ and $(-1, 1)$ of the parabola are mirror images in the $y$-axis, and the points $(1, 1)$ and $(-1, -1)$ of the cubic go to each other under the half turn.
:::

::: figure fig:twf-powers {fig=s24-twf-powers width=0.95}
The graphs of $x$, $x^2$ and $x^3$. All three pass through $(0, 0)$ and $(1, 1)$. On the right, a closer look: between 0 and 1 the cubic is the lowest and the line the highest, and beyond 1 the order turns round.
:::

## Which power is larger?

Is $x^3$ larger than $x^2$? It depends on $x$. For $x = 2$ we get $8 > 4$, but for $x = \frac{1}{2}$ we get $\frac{1}{8} < \frac{1}{4}$. The right part of @fig:twf-powers shows the rule.

::: proposition prop:twf-order (The order of the powers)
If $0 < x < 1$, then $x^3 < x^2 < x$. If $x > 1$, then $x < x^2 < x^3$.
:::

::: proof
Let $0 < x < 1$. Multiply the inequality $x < 1$ by the positive number $x$. This gives $x^2 < x$. Multiply $x < 1$ by the positive number $x^2$. This gives $x^3 < x^2$. So $x^3 < x^2 < x$.

Let $x > 1$. Multiply $x > 1$ by $x > 0$ and by $x^2 > 0$. This gives $x^2 > x$ and $x^3 > x^2$, so $x < x^2 < x^3$.
:::

The same proof shows that the higher powers $x^4$, $x^5$, and so on, continue the pattern. Between 0 and 1 each power is smaller than the one before, and beyond 1 each power is larger. Near 0 the graph of a high power is almost flat, and beyond 1 it is almost vertical.

## The reciprocal

The function $\frac{1}{x}$ is defined for every $x \neq 0$. Its graph, in @fig:twf-reciprocal, has two branches: one in the first quadrant and one in the third. For small positive $x$ the value $\frac{1}{x}$ is large, and for large $x$ it is small. So the graph comes close to the $y$-axis near $x = 0$ and close to the $x$-axis far out. The two axes are the asymptotes of the graph, as in S17.

The function never takes the value 0, since $\frac{1}{x} = 0$ has no solution. Each $y \neq 0$ is the value at $x = \frac{1}{y}$. So the range is all $y \neq 0$, and $\frac{1}{x}$ has no zeros.

::: figure fig:twf-reciprocal {fig=s24-twf-reciprocal width=0.6}
The graph of $y = \frac{1}{x}$. The axes are its asymptotes. The points $(2, \frac{1}{2})$ and $(-2, -\frac{1}{2})$ show that the function is odd. The points $(2, \frac{1}{2})$ and $(\frac{1}{2}, 2)$ are mirror images in the dashed line $y = x$.
:::

Since $\frac{1}{-x} = -\frac{1}{x}$, the function is odd. Its graph has a second symmetry. The equation $y = \frac{1}{x}$ says $xy = 1$, and so does $x = \frac{1}{y}$. So a point $(a, b)$ lies on the graph exactly when $(b, a)$ does. The map $(a, b) \mapsto (b, a)$ is the reflection in the line $y = x$, so the graph is its own mirror image in this line. In the language of S17, $\frac{1}{x}$ is its own inverse.

::: pitfall pit:twf-decreasing-pieces (Decreasing on each branch only)
The reciprocal decreases on the interval $x > 0$: if $0 < a < b$, then $\frac{1}{a} > \frac{1}{b}$. It also decreases on the interval $x < 0$. But it does not decrease on its whole domain. For example, $-1 < 1$ and $\frac{1}{-1} = -1 < 1 = \frac{1}{1}$. The jump at $x = 0$ carries the graph from far below to far above. Always name the interval when you say that a function increases or decreases.
:::

## The square root

The square root $\sqrt{x}$ is defined for $x \ge 0$. It is the number $y \ge 0$ with $y^2 = x$. So it undoes the square on the numbers $x \ge 0$: it is the inverse of the function $x^2$ with its domain restricted to $x \ge 0$. By S17, the graph of an inverse function is the mirror image of the graph of the function in the line $y = x$. @fig:twf-root-mirror shows the two graphs.

::: figure fig:twf-root-mirror {fig=s24-twf-root-mirror width=0.5}
The right half of $y = x^2$ and the graph of $y = \sqrt{x}$ are mirror images in the line $y = x$. The segment from $(1.5, 2.25)$ to $(2.25, 1.5)$ is cut in its middle at a right angle by the mirror.
:::

The square root is not even and not odd. Both properties compare the values at $x$ and $-x$, and for $x > 0$ the number $-x$ is not in the domain. The domain of an even or an odd function must be symmetric about 0.

::: example ex:twf-root-larger (The root is larger than the number below 1)
Compare $\sqrt{x}$ and $x$. For $x = 0.25$ we get $\sqrt{0.25} = 0.5 > 0.25$. For $x = 4$ we get $\sqrt{4} = 2 < 4$. In general, let $y = \sqrt{x}$. If $0 < x < 1$, then $0 < y < 1$, and by @prop:twf-order $y^2 < y$, that is, $x < \sqrt{x}$. If $x > 1$, then $y > 1$ and $y^2 > y$, that is, $x > \sqrt{x}$. In @fig:twf-root-mirror the root curve lies above the line $y = x$ between 0 and 1, and below it beyond 1.
:::

The root grows without bound, but slowly. To reach the value 10 it needs $x = 100$, and to reach 1000 it needs $x = 1\,000\,000$.

::: check chk:twf-powers
1. Put $x^4$, $x$ and $x^3$ in order for $x = 0.3$ and for $x = 3$.
2. Find all $x$ with $x^3 = x$. Use @fig:twf-powers to check your answer.
3. Is $\frac{1}{x^2}$ even, odd or neither? Give its domain and its range.
4. For which $x$ is $\sqrt{x} > x$?
:::
