---
title: A small push
---

Which pictures survive a small change, and can each picture be changed into one that survives? This section looks at three small cases and fixes the words for the chapter.

## A tangent line

The tangent line of the parabola $y = x^2$ at $p = (1/2, 1/4)$ has the slope $1$, so its angle with the $x$-axis is $45°$. Turn it about $p$ by an angle $\theta$ with $0 < |\theta| < 90°$. The new line has the slope $t = \tan(45° + \theta)$, unless $\theta = 45°$. On this line $y - 1/4 = t (x - 1/2)$, and on the parabola $y - 1/4 = (x - 1/2)(x + 1/2)$. So the common points have $x = 1/2$ or $x = t - 1/2$. For $\theta \neq 0$ we have $t \neq 1$, so the two points are different. For $\theta = 5°$ the slope is about $1.1918$ and the second point has $x \approx 0.6918$. For $\theta = 0.1°$ it has $x \approx 0.5035$. At $p$ the two curves now cross at the angle $|\theta|$. So the line is transverse to the parabola at $p$ for every angle $\theta \neq 0$, however small.

For $\theta = 45°$ the line is vertical and transverse to the parabola, and there is only one common point. When $\theta$ comes near $45°$, the second point runs off to infinity along the parabola. So a count can change between transverse positions, if a point can escape. For a map of a compact manifold and a submanifold $Z$ that is a closed subset, the count stays the same as long as all maps on the way are transverse to $Z$ (@cor:trnv-constant-count).

## A level set and its critical point

Let $f(x, y) = xy$ on $\mathbb{R}^2$. The level $f^{-1}(0)$ is the union of the two coordinate axes, which is not a submanifold. There are two ways to ask for a better function near $f$, and they have different answers.

*Can we make $0$ a regular value?* Yes. The only critical point of $f + \varepsilon$ is $(0, 0)$, with the value $\varepsilon$. For $\varepsilon \neq 0$ the number $0$ is a regular value of $f + \varepsilon$, and the level $xy = -\varepsilon$ is a hyperbola.

*Can we remove the critical point?* No small change with small first derivatives does it. Let $g$ be a smooth function with $|\nabla g - \nabla f| \leq 1$ on the closed unit disc $D^2$. Put
$$ G(x, y) = \Bigl( x - \frac{\partial g}{\partial y}(x, y), \ y - \frac{\partial g}{\partial x}(x, y) \Bigr) . $$
Since $\nabla f = (y, x)$, the vector $G(x, y)$ has the length $|\nabla g - \nabla f| \leq 1$. So $G$ maps $D^2$ to itself, and it has a fixed point by Brouwer's theorem (@thm:fgrp-brouwer). At the fixed point $\nabla g = 0$. So $g$ has a critical point in the disc.

The two questions are two conditions of transversality. The first is about $f \colon \mathbb{R}^2 \to \mathbb{R}$ and the submanifold $\{0\}$. The second is about the pair $(f, df)$ and the set where $df = 0$. @sec:trnv-generic shows that $f$ meets the second condition already.

## Words for the chapter

All manifolds are smooth, Hausdorff and second countable. The letters $M$, $N$ and $P$ stand for manifolds without boundary, and $X$ stands for a manifold that may have a boundary $\partial X$. For $x \in \partial X$ the tangent space $T_xX$ is still a vector space of dimension $\dim X$, and it contains $T_x(\partial X)$ as a subspace of dimension $\dim X - 1$. For a map $f$ on $X$ we write $\partial f$ for its restriction to $\partial X$.

Let $Z \subseteq N$ be an embedded submanifold without boundary. A smooth map $f \colon X \to N$ is transverse to $Z$ at a point $x$ if $f(x) \notin Z$, or if
$$ df_x(T_xX) + T_{f(x)}Z = T_{f(x)}N . $$ {#eq:trnv-transverse-at}
It is transverse to $Z$, written $f \pitchfork Z$, if this holds at each $x \in X$. For a map without boundary this is @def:pou-transverse. A submersion is transverse to every $Z$. If $\dim X < \operatorname{codim} Z$, then $f \pitchfork Z$ means that $f(X)$ misses $Z$.

::: example ex:trnv-planes (Two planes in dimension 4)
Let $P$ be the plane of the points $(x_1, x_2, 0, 0)$ in $\mathbb{R}^4$, and let $Q$ be spanned by $(\mathbf{a}, \mathbf{b})$ and $(\mathbf{c}, \mathbf{d})$ with $\mathbf{a}, \mathbf{b}, \mathbf{c}, \mathbf{d} \in \mathbb{R}^2$. The planes span $\mathbb{R}^4$ exactly if the $2 \times 2$ matrix $D$ with the columns $\mathbf{b}$ and $\mathbf{d}$ is invertible. In this case they are transverse, and they meet in $\mathbf{0}$ only. If $D$ is singular, they meet in a line or are equal, and they are not transverse. Replace $D$ by $D + sI$. Its determinant is a polynomial in $s$ of degree $2$, so it is not $0$ for each small $s \neq 0$.

In $\mathbb{R}^3$ two different planes through $\mathbf{0}$ always meet in a line. The picture of dimension 3 hides that two surfaces in dimension 4 meet in single points in general.
:::

::: pitfall pit:trnv-crossing (Crossing at an angle is not enough)
Two lines in $\mathbb{R}^3$ that meet at a right angle look transverse. But their directions span a plane only, so they are not transverse. In $\mathbb{R}^3$ two curves are transverse exactly if they do not meet. The condition asks that the two tangent spaces fill the space around them, not that they are different.
:::

::: check chk:trnv-opening
1. For which slopes $t$ is the line through $(0, 0)$ with the slope $t$ transverse to the curve $y = x^3$?
2. Let $f(x) = x^2$ on $\mathbb{R}$. Find a function near $f$ with no zero, and explain why no function $g$ with $|g' - f'| < 1$ on $[-1, 1]$ is free of critical points.
3. Let $Z$ be a plane in $\mathbb{R}^5$ and let $f \colon S^2 \to \mathbb{R}^5$ be smooth. What does $f \pitchfork Z$ say?
:::
