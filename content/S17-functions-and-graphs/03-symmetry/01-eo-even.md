---
title: "Even functions"
---

Fold a sheet of paper along the $y$-axis of the graph of $y = x^2$. The left half of the parabola falls exactly onto the right half. The point $(-2, 4)$ meets the point $(2, 4)$, and $(-3, 9)$ meets $(3, 9)$. The reason is the rule $(-x)^2 = x^2$: the inputs $x$ and $-x$ give the same output. In this section we name the functions with this property and prove what it means for the graph.

## The definition

First we need a condition on the domain. If $f$ accepts 2 but not $-2$, we cannot compare $f(2)$ with $f(-2)$.

::: definition def:eo-symmetric-domain (Symmetric set)
A set $D$ of real numbers is symmetric when $-x$ lies in $D$ for every $x$ in $D$.
:::

The sets $\mathbb{R}$, $[-3, 3]$, $(-1, 1)$ and "all $x \ne 0$" are symmetric. The sets $[0, \infty)$ and $[-1, 2]$ are not.

::: definition def:eo-even (Even function)
Let $f$ be a function with a symmetric domain $D$. Then $f$ is even when $f(-x) = f(x)$ for every $x$ in $D$.
:::

Functions of this kind are **even functions**. The functions $x^2$, $x^4$, $x^6$, a constant function, $\frac{1}{x^2 + 1}$ and $\frac{1}{x^2}$ are even. For example, $\frac{1}{(-x)^2 + 1} = \frac{1}{x^2 + 1}$ for every $x$. The absolute value $|x|$ of S10 is also even, because $|-x| = |x|$. Chapter 4 studies it.

## The graph of an even function

The mirror in the $y$-axis sends the point $(p, q)$ to $(-p, q)$. We say that a set of points is symmetric in the $y$-axis when this mirror sends the set onto itself.

::: theorem thm:eo-even-graph (Graph of an even function)
Let $f$ be a function with a symmetric domain. Then $f$ is even exactly when its graph is symmetric in the $y$-axis: for every point $(p, q)$ of the graph, the point $(-p, q)$ also lies on the graph.
:::

::: proof
Let $f$ be even, and let $(p, q)$ be on the graph. Then $q = f(p)$. The number $-p$ is in the domain, and $f(-p) = f(p) = q$. So $(-p, q)$ is on the graph.

Now let the graph have the property, and let $x$ be in the domain. The point $(x, f(x))$ is on the graph, so $(-x, f(x))$ is on the graph too. A point of the graph above $-x$ has the height $f(-x)$, so $f(-x) = f(x)$. Thus $f$ is even.
:::

In the language of Chapter 2, $f$ is even exactly when $f(-x) = f(x)$, that is, when the mirror image $y = f(-x)$ of the graph is the graph itself (@thm:tr-mirror-y).

::: example ex:eo-quartic
Let $f(x) = x^4 - 4x^2 + 3$. Then $f(-x) = (-x)^4 - 4(-x)^2 + 3 = x^4 - 4x^2 + 3 = f(x)$, because an even power of $-x$ equals the same power of $x$. So $f$ is even. @fig:eo-even shows the graph. We find the roots with the substitution $u = x^2$: $u^2 - 4u + 3 = (u - 1)(u - 3)$, so $x^2 = 1$ or $x^2 = 3$. The roots are $\pm 1$ and $\pm\sqrt3$. They come in pairs, as the theorem predicts.
:::

::: figure fig:eo-even {fig=s17-eo-even width=0.8}
The even function $y = x^4 - 4x^2 + 3$. The mirror in the $y$-axis sends the graph onto itself. The roots $\pm1$ and $\pm\sqrt3$ come in pairs, and so do the two lowest points.
:::

## Half the work

The theorem saves work. To draw an even function, draw the graph for $x \ge 0$ and reflect it in the $y$-axis. To find the values of an even function, find them for $x \ge 0$. The range of $f$ is the range of $f$ on the part of the domain with $x \ge 0$, because $f(-x)$ repeats the value $f(x)$.

::: example ex:eo-bump
Let $f(x) = \frac{1}{x^2 + 1}$. It is even, so we study $x \ge 0$. There, as $x$ grows, $x^2 + 1$ grows, so the fraction falls. At $x = 0$ it is 1, and it stays positive. For $0 < y \le 1$, the input $x = \sqrt{\frac1y - 1}$ gives $f(x) = y$. So the range is $(0, 1]$. The graph is a bump with its top at $(0, 1)$, and it is the same on both sides.
:::

## Not even

To prove that a function is even, we must show $f(-x) = f(x)$ for every $x$ in the domain. To prove that it is not even, one $x$ with $f(-x) \ne f(x)$ is enough.

::: example ex:eo-not-even
(a) Let $f(x) = x^2 + 2x$ on $\mathbb{R}$. Then $f(1) = 3$ and $f(-1) = -1$. So $f$ is not even. Its graph is a parabola with the axis $x = -1$, and not $x = 0$.

(b) Let $g(x) = x^2$ on the domain $[-1, 2]$. The domain is not symmetric: $g$ accepts 2 but not $-2$. So $g$ is not even, although its rule is the rule of an even function. @fig:eo-not-even shows both cases.
:::

::: figure fig:eo-not-even {fig=s17-eo-not-even width=1}
Two functions that are not even. (a) $y = x^2 + 2x$: the points above $1$ and $-1$ have different heights. (b) $y = x^2$ on $[-1, 2]$: the domain is not symmetric, and the part of the graph over $(1, 2]$ has no mirror image.
:::

::: pitfall pit:eo-one-pair (One pair is not a proof)
The function $f(x) = x^2 + x^3 - x$ has $f(1) = 1$ and $f(-1) = 1$. This does not make it even: $f(2) = 10$ but $f(-2) = -2$. Equal values at one pair of inputs prove nothing. A proof of evenness must use an arbitrary $x$.
:::

::: check chk:eo-even
1. Which of these are even on their natural domains: $3x^2 - 5$, $x^2 - x$, $\frac{2}{x^4 + 1}$, $\sqrt{x}$, $\sqrt{9 - x^2}$?
2. An even function $f$ has $f(4) = -7$ and $f(-1) = 2$. Find $f(-4)$ and $f(1)$.
3. The graph of an even function passes through $(3, 5)$ and $(-2, 0)$. Name two more points of the graph.
4. Is the constant function $f(x) = 6$ on $\mathbb{R}$ even? Is it even on the domain $[0, 1]$?
:::
