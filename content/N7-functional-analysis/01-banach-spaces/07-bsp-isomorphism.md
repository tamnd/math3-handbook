---
title: Isomorphisms
---

When are two normed spaces the same? Two answers are natural. The spaces can have the same open sets and the same convergent sequences after a linear change of names, or they can have the same distances too.

::: definition def:bsp-isomorphism (Isomorphism of normed spaces)
An **isomorphism of normed spaces** is a linear bijection $T \colon X \to Y$ with constants $0 < a \le b$ such that
$$ a \lVert x \rVert \le \lVert T x \rVert \le b \lVert x \rVert \quad \text{for all } x \in X . $$
If such a $T$ exists, $X$ and $Y$ are isomorphic. If $T$ keeps the norm, $\lVert T x \rVert = \lVert x \rVert$, it is an isometric isomorphism and the spaces are isometric.
:::

::: lean def:bsp-isomorphism
:::

By @thm:nsp-bounded-continuous, the right inequality says that $T$ is continuous, and the left one says that $T^{-1}$ is continuous with $\lVert T^{-1} \rVert \le 1/a$. So an isomorphism is a linear bijection that is continuous both ways. On a space of finite dimension, any two norms are equivalent (@prop:nsp-norms-equivalent), so each linear bijection between two normed spaces of dimension $n$ is an isomorphism (@cor:nsp-finite-dim). An isomorphism keeps completeness, separability and the property of having a Schauder basis. An isometric isomorphism keeps the shape of the unit ball as well, for example strict convexity.

## The spaces $c$ and $c_0$

::: proposition prop:bsp-c-c0 (Convergent and null sequences)
The space $c$ of convergent sequences is isomorphic to $c_0$, through an isomorphism $T$ with $\lVert T \rVert \le 2$ and $\lVert T^{-1} \rVert \le 2$. The two spaces are not isometric.
:::

::: proof
For $x \in c$ with limit $L$, let $T x = (L, x_1 - L, x_2 - L, \ldots)$. It is linear, and $T x \in c_0$. Each term has absolute value at most $2 \lVert x \rVert_\infty$, since $|L| \le \lVert x \rVert_\infty$. For $y \in c_0$, the sequence $S y$ with terms $(S y)_n = y_{n+1} + y_1$ converges to $y_1$, and $T S y = y$, $S T x = x$. Also $\lVert S y \rVert_\infty \le 2 \lVert y \rVert_\infty$. So $T$ is an isomorphism with $T^{-1} = S$.

A point $u$ of a convex set $K$ is an extreme point of $K$ if it is not the midpoint of two different points of $K$; Section 7.7 studies these points. An isometric isomorphism maps the unit ball onto the unit ball and keeps midpoints, so it maps extreme points to extreme points. The point $\mathbf{1} = (1, 1, \ldots)$ is an extreme point of the unit ball of $c$. Indeed, if $\mathbf{1} = \frac12 (y + z)$ with $|y_n|, |z_n| \le 1$, then $y_n = z_n = 1$ for each $n$. The unit ball of $c_0$ has no extreme point. For $x$ in it, $x_n \to 0$, so there is an $N$ with $|x_N| < \frac12$. Then $x \pm \frac12 e_N$ are two different points of the ball with midpoint $x$.
:::

::: lean prop:bsp-c-c0
:::

The decomposition behind $T$ is $x = (x - L \mathbf{1}) + L \mathbf{1}$, which writes $c$ as $c_0$ plus the line through $\mathbf{1}$, as in @sec:bsp-quotient. Then $T$ puts the coordinate along $\mathbf{1}$ in front of the null sequence. In the basis $\mathbf{1}, e_1, e_2, \ldots$ of $c$ (@exr:bsp-basis-c), $T$ lists the coefficients of $x$.

::: example ex:bsp-c-c0-attained (The bounds are attained)
Let $x_n = 1 - \frac2n$, so $x = (-1, 0, \frac13, \frac12, \frac35, \ldots)$. It converges to $L = 1$, and $\lVert x \rVert_\infty = 1$, taken at $n = 1$. Its image has the terms $(T x)_{n+1} = x_n - 1 = -\frac2n$:
$$ T x = (1, -2, -1, -\tfrac23, -\tfrac12, -\tfrac25, \ldots) . $$
So $\lVert T x \rVert_\infty = 2 = 2 \lVert x \rVert_\infty$, and $\lVert T \rVert = 2$, attained at $x$. @fig:bsp-c-c0 shows $x$ and $T x$. For the inverse, $y = (1, 1, 0, 0, \ldots) \in c_0$ has $T^{-1} y = (y_{n+1} + y_1)_n = (2, 1, 1, \ldots)$. So $\lVert T^{-1} y \rVert_\infty = 2 = 2 \lVert y \rVert_\infty$, and $\lVert T^{-1} \rVert = 2$ is attained too.
:::

::: figure fig:bsp-c-c0 {fig=n7-bsp-c-c0 width=0.95}
Left: the first twelve terms of the convergent sequence $x_n = 1 - 2/n$, which rise toward the dashed line at its limit $L = 1$. Right: the first thirteen terms of $T x$, a null sequence. Its first term holds $L$, and its second term $x_1 - L = -2$ gives $\lVert T x \rVert_\infty = 2 \lVert x \rVert_\infty$.
:::

## Banach's question

Banach asked in his book which separable Banach spaces of infinite dimension are isomorphic to each other [@banach1932]. The number
$$ d(X, Y) = \inf \{ \lVert T \rVert \, \lVert T^{-1} \rVert : T \colon X \to Y \text{ an isomorphism} \} $$
measures how far two isomorphic spaces are from being isometric. It is now called the Banach-Mazur distance. By @prop:bsp-c-c0, $d(c, c_0) \le 4$. @exr:bsp-c-c0-norms changes the first term of $T$ to bring this down to $d(c, c_0) \le 3$, and shows that $\lVert S \rVert \, \lVert S^{-1} \rVert > 1$ for each isomorphism $S$ of $c$ onto $c_0$. We only name this distance here.

::: check chk:bsp-isomorphism
1. Compute $T x$ for the sequence $x$ with $x_n = 1 + \frac1n$, with $T$ as in the proof of @prop:bsp-c-c0.
2. Show that $(1, 0, 0, \ldots)$ is not an extreme point of the unit ball of $c$.
3. Why is a Banach space never isomorphic to a normed space that is not complete?
:::
