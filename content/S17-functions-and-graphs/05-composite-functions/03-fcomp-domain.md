---
title: "Domain and range of a composite function"
---

A row of machines works only when each machine can take its input. The output of the first machine may be a number that the second machine refuses. In this section we find the domain of a composite function, and then its range.

## The domain

By @def:fcomp-composition, the domain of $g \circ f$ consists of the $x$ in the domain of $f$ with $f(x)$ in the domain of $g$. We find it in two steps. First we write the domain of $f$. Then we add the condition that $f(x)$ is a good input for $g$.

::: example ex:fcomp-domain-root (The root of a quadratic)
Let $f(x) = x^2 - 4$ and $g(u) = \sqrt u$. Find $g \circ f$ and its domain.

The rule is $(g \circ f)(x) = \sqrt{x^2 - 4}$. The domain of $f$ is $\mathbb{R}$, and the domain of $g$ is $[0, \infty)$. So we need $x^2 - 4 \ge 0$, that is, $x^2 \ge 4$, or $|x| \ge 2$. The domain is $(-\infty, -2] \cup [2, \infty)$. @fig:fcomp-domain shows the graph. There is no graph between $-2$ and 2, because there the parabola $y = x^2 - 4$ lies below the $x$-axis.
:::

::: figure fig:fcomp-domain {fig=s17-fcomp-domain width=0.7}
The parabola $y = x^2 - 4$ (dotted) and the graph of $y = \sqrt{x^2 - 4}$ (solid). The composite exists only where the parabola is on or above the $x$-axis, that is, for $|x| \ge 2$.
:::

This domain is the natural domain of the formula $\sqrt{x^2 - 4}$, in the sense of @def:dom-natural. In general, the natural domain of a formula is the domain of the composition that the formula describes. The two-step method finds it.

## A formula can hide the domain

After we simplify a formula for $g \circ f$, the simplified formula can have a larger natural domain. The domain of $g \circ f$ does not change when we simplify. So we must find the domain before we simplify, and keep it.

::: example ex:fcomp-simplify (A line with an end)
Let $f(x) = \sqrt x$ and $g(x) = x^2 - 4$. Find $g \circ f$ and its domain.

The domain of $f$ is $[0, \infty)$, and $g$ takes every real input. So the domain of $g \circ f$ is $[0, \infty)$. For $x \ge 0$ we have $(\sqrt x)^2 = x$, so
$$ (g \circ f)(x) = (\sqrt x)^2 - 4 = x - 4 \quad \text{for } x \ge 0. $$
The graph is not the whole line $y = x - 4$. It is the half line that starts at the point $(0, -4)$, as in @fig:fcomp-simplify. In the other order, $(f \circ g)(x) = \sqrt{x^2 - 4}$, the function of @ex:fcomp-domain-root.
:::

::: figure fig:fcomp-simplify {fig=s17-fcomp-simplify width=0.7}
The graph of $y = (\sqrt x)^2 - 4$ is the half line of $y = x - 4$ for $x \ge 0$ (solid), with the end point $(0, -4)$. The rest of the line (dotted) is not part of the graph.
:::

::: pitfall pit:fcomp-root-square (Two different composites)
The functions $(\sqrt x)^2$ and $\sqrt{x^2}$ are different. The first is the composite "root, then square". Its domain is $[0, \infty)$, and there it equals $x$. The second is "square, then root". Its domain is $\mathbb{R}$, and by @prop:surd-sqrt-square it equals $|x|$. For $x = -3$ the first is not defined, and the second is 3.
:::

## The range

To find the range of $g \circ f$, we first find the outputs of $f$. Then we see which values $g$ gives on these outputs.

::: proposition prop:fcomp-range (The range of a composite function)
Let $R$ be the range of $f$. The range of $g \circ f$ is the set of all values $g(u)$, where $u$ is in $R$ and in the domain of $g$.
:::

::: proof
Let $y$ be in the range of $g \circ f$. Then $y = g(f(x))$ for some $x$ in the domain of $g \circ f$. Put $u = f(x)$. Then $u$ is in $R$, $u$ is in the domain of $g$, and $y = g(u)$.

Conversely, let $u$ be in $R$ and in the domain of $g$. Then $u = f(x)$ for some $x$ in the domain of $f$. This $x$ is in the domain of $g \circ f$, because $f(x) = u$ is in the domain of $g$. So $g(u) = (g \circ f)(x)$ is in the range of $g \circ f$.
:::

So the range of a composite function needs two steps. First find the outputs $u$ of the inner function. Then find the values of the outer function on these $u$ only.

::: example ex:fcomp-range-two (Two ranges)
(a) Find the range of $F(x) = \frac{1}{x^2 + 1}$.

The inner function $u = x^2 + 1$ has the range $[1, \infty)$, by @prop:dom-quadratic-range. For $u \ge 1$ we have $0 < \frac1u \le 1$. Each $y$ with $0 < y \le 1$ is a value: take $u = \frac1y$, then $u \ge 1$ and $\frac1u = y$. So the range of $F$ is $(0, 1]$. @fig:fcomp-range (a) shows the graph. It stays between the lines $y = 0$ and $y = 1$, and it reaches $y = 1$ only at $x = 0$.

(b) Find the range of $G(x) = \sqrt{4 - x^2}$.

The inner function $u = 4 - x^2$ has the range $(-\infty, 4]$. The root takes the inputs $u \ge 0$ only, so the useful outputs are $0 \le u \le 4$. On these, $\sqrt u$ takes all values from 0 to 2. So the range of $G$ is $[0, 2]$. The graph in @fig:fcomp-range (b) is the upper half of the circle with the centre $(0, 0)$ and the radius 2: a point $(x, y)$ with $y = \sqrt{4 - x^2}$ has $y \ge 0$ and $x^2 + y^2 = 4$.
:::

::: figure fig:fcomp-range {fig=s17-fcomp-range width=1}
(a) The graph of $y = \frac{1}{x^2 + 1}$, with the range $(0, 1]$. (b) The graph of $y = \sqrt{4 - x^2}$, the upper half of a circle, with the range $[0, 2]$.
:::

::: pitfall pit:fcomp-range-vertex (The vertex may be out of reach)
Find the range of $H(x) = x^4 + 2x^2$. Here $H = g \circ f$ with $f(x) = x^2$ and $g(u) = u^2 + 2u = (u + 1)^2 - 1$. The range of $g$ on all of $\mathbb{R}$ is $[-1, \infty)$, but this is not the range of $H$. The inner function gives only $u \ge 0$, and the vertex $u = -1$ of $g$ is not among them. For $u \ge 0$, $g(u) = u(u + 2) \ge 0$. Each $y \ge 0$ is a value: the number $u = \sqrt{1 + y} - 1$ is at least 0, and $g(u) = (u + 1)^2 - 1 = y$. So the range of $H$ is $[0, \infty)$.
:::

::: check chk:fcomp-domain
1. Find the domain of $\sqrt{9 - x^2}$ and of $\frac{1}{x^2 - 9}$.
2. Let $f(x) = \sqrt{x - 1}$ and $g(x) = x^2 + 1$. Find $g \circ f$ with its domain, and draw its graph.
3. Find the range of $\sqrt{x^2 + 16}$ and of $x^4 - 2x^2$.
:::
