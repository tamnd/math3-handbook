---
title: "Odd functions"
---

The graph of $y = x^3$ is not symmetric in the $y$-axis: it lies below the axis on the left and above it on the right. It has another symmetry. The points $(2, 8)$ and $(-2, -8)$ lie on it, and the origin is the midpoint of the segment between them. Turn the graph by half a turn about the origin, and it falls onto itself. The reason is the rule $(-x)^3 = -x^3$.

## The definition

::: definition def:eo-odd (Odd function)
Let $f$ be a function with a symmetric domain $D$. Then $f$ is odd when $f(-x) = -f(x)$ for every $x$ in $D$.
:::

Functions of this kind are **odd functions**. The functions $x$, $x^3$, $x^5$, $\frac1x$ and $\frac{1}{x^3}$ are odd. For example, $\frac{1}{-x} = -\frac1x$ for every $x \ne 0$. The function $mx$ is odd for every number $m$, so every line through the origin is the graph of an odd function, except the vertical line.

## The graph of an odd function

The half turn about the origin sends $(p, q)$ to $(-p, -q)$. A set of points is symmetric about the origin when the half turn sends the set onto itself.

::: theorem thm:eo-odd-graph (Graph of an odd function)
Let $f$ be a function with a symmetric domain. Then $f$ is odd exactly when its graph is symmetric about the origin: for every point $(p, q)$ of the graph, the point $(-p, -q)$ also lies on the graph.
:::

::: proof
Let $f$ be odd, and let $(p, q)$ be on the graph, so $q = f(p)$. The number $-p$ is in the domain, and $f(-p) = -f(p) = -q$. So $(-p, -q)$ is on the graph.

Now let the graph have the property, and let $x$ be in the domain. The point $(x, f(x))$ is on the graph, so $(-x, -f(x))$ is on the graph too. The point of the graph above $-x$ has the height $f(-x)$. So $f(-x) = -f(x)$, and $f$ is odd.
:::

In the language of Chapter 2, $f$ is odd exactly when $-f(-x) = f(x)$, that is, when the half turn of the graph is the graph itself.

::: example ex:eo-cubic
Let $f(x) = x^3 - 3x$. Then $f(-x) = -x^3 + 3x = -(x^3 - 3x) = -f(x)$. So $f$ is odd. @fig:eo-odd shows the graph. The point $(1, -2)$ is on it, so $(-1, 2)$ is on it too. The roots are $0$ and $\pm\sqrt3$, from $x(x^2 - 3) = 0$. The graph has a high point to the left of the axis and a low point to the right, and the half turn exchanges them.
:::

::: figure fig:eo-odd {fig=s17-eo-odd width=0.8}
The odd function $y = x^3 - 3x$. The half turn about the origin sends the graph onto itself. The points $(1, -2)$ and $(-1, 2)$ are a pair, and the origin is the midpoint of the segment between them.
:::

## An odd function defined at 0 passes through the origin

::: proposition prop:eo-odd-zero (Value at zero)
Let $f$ be odd, and let 0 be in its domain. Then $f(0) = 0$.
:::

::: proof
Put $x = 0$ in $f(-x) = -f(x)$. This gives $f(0) = -f(0)$, so $2f(0) = 0$, and $f(0) = 0$.
:::

The proposition gives a quick test. The function $x^3 + 1$ has the value 1 at 0, so it is not odd. The function $\frac1x$ is odd, and its graph misses the origin, but 0 is not in its domain. @fig:eo-reciprocal shows both.

::: figure fig:eo-reciprocal {fig=s17-eo-reciprocal width=1}
(a) The odd function $y = \frac1x$: its two branches are images of each other under the half turn. (b) The function $y = x^3 + 1$ is not odd: it passes through $(0, 1)$, and the half turn of the graph (dashed) is a different curve.
:::

::: example ex:eo-range-odd
An odd function takes the value $-q$ whenever it takes the value $q$. So the range of an odd function is a symmetric set. In Chapter 1 we found that the range of $\frac{x}{x^2 + 1}$ is $\left[-\frac12, \frac12\right]$ (@prop:dom-range-discriminant). The function is odd: $\frac{-x}{(-x)^2 + 1} = -\frac{x}{x^2 + 1}$. So the symmetry of the range is no accident.
:::

## Even, odd or neither

Most functions are neither even nor odd. The function $x^2 + x$ has $f(1) = 2$ and $f(-1) = 0$. Then $f(-1) \ne f(1)$, so it is not even, and $f(-1) \ne -f(1)$, so it is not odd. Only one function is both.

::: proposition prop:eo-both (Even and odd)
Let $f$ have a symmetric domain $D$. If $f$ is both even and odd, then $f(x) = 0$ for every $x$ in $D$.
:::

::: proof
For $x$ in $D$, evenness gives $f(-x) = f(x)$, and oddness gives $f(-x) = -f(x)$. So $f(x) = -f(x)$, and $f(x) = 0$.
:::

::: pitfall pit:eo-not-opposite (Not even does not mean odd)
The words come from numbers, where every integer is even or odd. For functions this fails: $x^2 + x$ is neither. To show that a function is odd, prove $f(-x) = -f(x)$. Do not argue that it is not even.
:::

::: check chk:eo-odd
1. Which of these are odd on their natural domains: $5x^3 - x$, $x^3 + x^2$, $\frac{x}{x^2 - 4}$, $x^3 - 2$, $\frac{1}{x}$?
2. An odd function $f$ has $f(3) = 4$. Find $f(-3)$. If 0 is in the domain, what is $f(0)$?
3. The graph of an odd function passes through $(-2, 5)$. Name another point of the graph.
4. Decide whether $f(x) = x|x|$ is even, odd or neither.
:::
