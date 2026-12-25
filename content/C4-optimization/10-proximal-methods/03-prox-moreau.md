---
title: Nonexpansive maps and the Moreau envelope
---

The projection onto a closed convex set does not increase distances (@prop:cvxs-nonexpansive). Every proximal operator has this property, in a stronger form. This section proves it and builds from $f$ a smooth function with the same minimizers.

## Firmly nonexpansive maps

::: definition def:prox-firmly-nonexpansive (Nonexpansive and firmly nonexpansive maps)
A map $T \colon \mathbb{R}^n \to \mathbb{R}^n$ is **nonexpansive** when $\lVert Tx - Ty \rVert \le \lVert x - y \rVert$ for all $x, y$. It is **firmly nonexpansive** when
$$ \lVert Tx - Ty \rVert^2 \le \langle Tx - Ty, x - y \rangle \qquad \text{for all } x, y \in \mathbb{R}^n . $$ {#eq:prox-firmly}
:::

::: lean def:prox-firmly-nonexpansive
:::

A nonexpansive map is a [[lipschitz-map|Lipschitz map]] with the constant $1$. A [[contraction]] (@def:cmap-contraction) has a constant below $1$ and so has exactly one fixed point (@thm:cmap-banach). A nonexpansive map can have no fixed point ($x \mapsto x + 1$) or many (the identity), so the theorem of Banach does not apply here.

A firmly nonexpansive map is nonexpansive: by the Cauchy-Schwarz inequality, @eq:prox-firmly gives $\lVert Tx - Ty \rVert^2 \le \lVert Tx - Ty \rVert \lVert x - y \rVert$. Write $u = Tx - Ty$ and $w = x - y$. Since $\lVert w - u \rVert^2 = \lVert w \rVert^2 - 2 \langle u, w \rangle + \lVert u \rVert^2$, the condition @eq:prox-firmly is the same as
$$ \lVert Tx - Ty \rVert^2 + \lVert (x - Tx) - (y - Ty) \rVert^2 \le \lVert x - y \rVert^2 . $$ {#eq:prox-firmly-sum}
So the map $I - T$ is firmly nonexpansive when $T$ is. In one variable a map $T$ is firmly nonexpansive exactly when $0 \le (Tx - Ty)/(x - y) \le 1$ for all $x \ne y$: it does not decrease, and its slopes are at most $1$. The projection $x \mapsto \max(a, \min(b, x))$ onto $[a, b]$ is a case.

::: theorem thm:prox-firmly-nonexpansive (Proximal operators are firmly nonexpansive)
Let $f$ be proper, convex and closed, and let $\lambda > 0$. Then $\operatorname{prox}_{\lambda f}$ is firmly nonexpansive, and so nonexpansive.
:::

::: lean thm:prox-firmly-nonexpansive
:::

The plan of the proof is short, and @exr:prox-firmly-nonexpansive-proof asks for the details. Let $p = \operatorname{prox}_{\lambda f}(x)$ and $q = \operatorname{prox}_{\lambda f}(y)$.

1. By @prop:prox-characterization, $(x - p)/\lambda \in \partial f(p)$ and $(y - q)/\lambda \in \partial f(q)$.
2. Write the subgradient inequality at $p$ against $q$ and at $q$ against $p$, and add them. The values of $f$ cancel, and what remains is $\langle (x - p) - (y - q), p - q \rangle \ge 0$, which is @eq:prox-firmly.

The inequality of step 2, $\langle g_p - g_q, p - q \rangle \ge 0$ for subgradients $g_p \in \partial f(p)$ and $g_q \in \partial f(q)$, says that the subdifferential is a monotone map. For $C$ closed and convex, @prop:prox-indicator-projection turns the theorem into a stronger form of @prop:cvxs-nonexpansive: $P_C$ is firmly nonexpansive. @fig:prox-firmly checks it on a polygon.

::: figure fig:prox-firmly {fig=c4-prox-firmly width=0.8}
The polygon $C$ of @fig:cvxs-projection, with the corners $(0, 0)$, $(3, 0)$, $(4, 2)$, $(2, 3)$ and $(0, 2)$. The point $y = (\frac{18}{5}, \frac{37}{10})$ projects to $P(y) = (3, \frac52)$ on an edge, and $y' = (-\frac45, -\frac{9}{10})$ projects to the corner $P(y') = (0, 0)$. Here $\lVert P(y) - P(y') \rVert^2 = \frac{61}{4}$ and $\langle P(y) - P(y'), y - y' \rangle = \frac{247}{10}$, as @eq:prox-firmly asks. In the form @eq:prox-firmly-sum, the moves $y - P(y)$ and $y' - P(y')$ differ by a vector with the squared length $\frac{637}{100}$, and $\frac{61}{4} + \frac{637}{100} = \frac{1081}{50} \le \lVert y - y' \rVert^2 = \frac{1013}{25}$.
:::

## The Moreau envelope

The minimum value in @eq:prox-operator is itself a useful function of $v$.

::: definition def:prox-moreau-envelope (Moreau envelope)
Let $f$ be proper, convex and closed, and let $\lambda > 0$. The **Moreau envelope** of $f$ with the parameter $\lambda$ is
$$ M_{\lambda f}(v) = \min_{x \in \mathbb{R}^n} \Big( f(x) + \frac{1}{2\lambda} \lVert x - v \rVert^2 \Big) = f(p) + \frac{1}{2\lambda} \lVert p - v \rVert^2 , \qquad p = \operatorname{prox}_{\lambda f}(v) . $$ {#eq:prox-envelope}
:::

::: lean def:prox-moreau-envelope
:::

The choice $x = v$ gives $M_{\lambda f}(v) \le f(v)$. The envelope is finite everywhere, even where $f = +\infty$. For the indicator of a closed convex set $C$ it is $\frac{1}{2\lambda} d(v, C)^2$, where $d(v, C)$ is the distance from $v$ to $C$.

::: theorem thm:prox-moreau-smooth (The Moreau envelope is smooth) {lean="none: the proof of differentiability needs a long two sided estimate that Mathlib does not have"}
Let $f$ be proper, convex and closed, and let $\lambda > 0$. Then $M_{\lambda f}$ is convex and differentiable on $\mathbb{R}^n$, with
$$ \nabla M_{\lambda f}(v) = \frac{1}{\lambda} \big( v - \operatorname{prox}_{\lambda f}(v) \big) , $$ {#eq:prox-envelope-gradient}
and this gradient is $\frac{1}{\lambda}$-Lipschitz, so $M_{\lambda f}$ is $\frac{1}{\lambda}$-smooth. The functions $M_{\lambda f}$ and $f$ have the same minimum value and the same minimizers.
:::

The plan of the proof has three steps, and @exr:prox-moreau-smooth-proof asks for the details. Write $p = \operatorname{prox}_{\lambda f}(v)$ and $g = (v - p)/\lambda$.

1. *Convexity.* The function $(x, v) \mapsto f(x) + \frac{1}{2\lambda} \lVert x - v \rVert^2$ is jointly convex, and $M_{\lambda f}$ is its minimum over $x$. Apply @prop:cvxf-partial-min.
2. *The gradient.* The choice $x = p$ in the definition of $M_{\lambda f}(w)$ gives the bound above, $M_{\lambda f}(w) \le M_{\lambda f}(v) + \langle g, w - v \rangle + \frac{1}{2\lambda} \lVert w - v \rVert^2$. The same bound with $v$ and $w$ exchanged, and the firm nonexpansiveness of $I - \operatorname{prox}_{\lambda f}$ from @eq:prox-firmly-sum, give the same bound below with the opposite sign. So $M_{\lambda f}(w) - M_{\lambda f}(v) - \langle g, w - v \rangle = O(\lVert w - v \rVert^2)$, and $g$ is the gradient.
3. *The constant and the minimizers.* The map $I - \operatorname{prox}_{\lambda f}$ is nonexpansive, so @eq:prox-envelope-gradient is $\frac{1}{\lambda}$-Lipschitz. The gradient vanishes exactly at the fixed points of the operator, which are the minimizers of $f$ by @prop:prox-fixed-points. At such a point $M_{\lambda f}(v) = f(v)$.

So we can replace a nonsmooth $f$ by a smooth function with the same minimizers. A gradient step on the envelope with the step $\lambda$ is $v - \lambda \nabla M_{\lambda f}(v) = \operatorname{prox}_{\lambda f}(v)$, the proximal point method. Statistics uses the envelope of the absolute value to fit data with outliers.

::: proposition prop:prox-huber (The envelope of the absolute value)
For $\lambda > 0$ the Moreau envelope of $f(x) = \lvert x \rvert$ is the Huber function
$$ M_{\lambda f}(v) = \begin{cases} \dfrac{v^2}{2\lambda} , & \lvert v \rvert \le \lambda , \\[1ex] \lvert v \rvert - \dfrac{\lambda}{2} , & \lvert v \rvert > \lambda , \end{cases} $$ {#eq:prox-huber}
whose derivative is $\max(-1, \min(1, v/\lambda))$.
:::

::: proof
Put $p = S_\lambda(v)$ from @prop:prox-soft-thresholding into @eq:prox-envelope. If $\lvert v \rvert \le \lambda$, then $p = 0$ and $M_{\lambda f}(v) = v^2/(2\lambda)$. If $v > \lambda$, then $p = v - \lambda$ and $M_{\lambda f}(v) = v - \lambda + \lambda^2/(2\lambda) = v - \lambda/2$, and $v < -\lambda$ is the same by symmetry. The derivative is $(v - S_\lambda(v))/\lambda$ by @eq:prox-envelope-gradient, which is $v/\lambda$ on $[-\lambda, \lambda]$ and $\pm 1$ outside.
:::

::: lean prop:prox-huber
:::

The Huber function is quadratic near $0$ and grows like $\lvert v \rvert$ far away. It lies below $\lvert v \rvert$ by at most $\lambda/2$, the gap at $\lvert v \rvert \ge \lambda$. @fig:prox-huber draws it for three values of $\lambda$.

::: figure fig:prox-huber {fig=c4-prox-huber width=0.8}
The absolute value $\lvert v \rvert$ (solid) and its Moreau envelopes for $\lambda = \frac12$, $1$ and $2$. Each envelope is the parabola $v^2/(2\lambda)$ on $[-\lambda, \lambda]$ and the line $\lvert v \rvert - \lambda/2$ outside, joined at the dots $(\lambda, \lambda/2)$ with the same slope $1$. A larger $\lambda$ gives a smoother function, with the gradient constant $1/\lambda$, that lies further below $\lvert v \rvert$.
:::

## Moreau's decomposition

The proximal operators of $f$ and of its conjugate $f^*$ (@def:cvxf-conjugate) split each vector into two parts.

::: proposition prop:prox-moreau-decomposition (Moreau's decomposition) {lean="none: the proof needs subdifferentials of the conjugate function, which Mathlib does not have"}
Let $f$ be proper, convex and closed. Then for every $v \in \mathbb{R}^n$
$$ v = \operatorname{prox}_f(v) + \operatorname{prox}_{f^*}(v) . $$ {#eq:prox-moreau-decomposition}
:::

::: proof
The conjugate $f^*$ is convex and closed (@sec:cvxf-conjugate), and it is proper by the first step of the proof of @prop:prox-well-defined. So $\operatorname{prox}_{f^*}$ is defined. Let $p = \operatorname{prox}_f(v)$ and $q = v - p$. By @prop:prox-characterization, $q \in \partial f(p)$. By @eq:cvxf-inverse-subgradient this is $p \in \partial f^*(q)$, that is, $v - q \in \partial f^*(q)$. By @prop:prox-characterization for $f^*$, this says $q = \operatorname{prox}_{f^*}(v)$.
:::

For $f = \lvert x \rvert$ the conjugate is the indicator of $[-1, 1]$, so the decomposition reads $v = S_1(v) + \max(-1, \min(1, v))$: soft thresholding plus the projection onto $[-1, 1]$. For a subspace $V$ the conjugate of $\iota_V$ is $\iota_{V^\perp}$, and the decomposition is $v = P_V v + P_{V^\perp} v$, the orthogonal decomposition of linear algebra. The conjugate of a norm is the indicator of the unit ball of the dual norm, so the proximal operator of a norm is $v$ minus a projection onto a ball.

::: check chk:prox-moreau
For $f(x) = \lvert x \rvert$ and $\lambda = 1$, compute $M_{\lambda f}(3)$, $M_{\lambda f}(0.5)$ and the derivatives there by @eq:prox-envelope-gradient. Check @eq:prox-moreau-decomposition at $v = 3$ and $v = 0.5$. Then decide which of the maps $x \mapsto 2x$, $x \mapsto -x$ and $x \mapsto \frac12 x$ on $\mathbb{R}$ are nonexpansive and which are firmly nonexpansive.
:::
