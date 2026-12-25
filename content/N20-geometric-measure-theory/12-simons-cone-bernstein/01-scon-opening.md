---
title: A cone that is hard to beat
---

Let $k \ge 1$ be an integer. We write the points of $\mathbb{R}^{2k+2} = \mathbb{R}^{k+1} \times \mathbb{R}^{k+1}$ as pairs $z = (x, y)$. The set $\{ \lvert x \rvert = \lvert y \rvert \}$ is a cone. It cuts the unit sphere in the product of two spheres of dimension $k$ and radius $1/\sqrt2$. @fig:scon-cone shows its profile.

::: figure fig:scon-cone {fig=n20-scon-cone width=0.9}
The profile of the cone $\lvert x \rvert = \lvert y \rvert$. Each point $(u, v)$ of the quarter plane stands for the product of two spheres, $\lvert x \rvert = u$ and $\lvert y \rvert = v$. (a) The cone is the diagonal. (b) The two spheres over the point $(1/\sqrt2, 1/\sqrt2)$, for $k = 1$.
:::

Does this cone have the least area among all surfaces that agree with it outside a ball? Its symmetry reduces a first test to curves in the plane. Let $u = \lvert x \rvert$ and $v = \lvert y \rvert$. A curve $\gamma$ in the open quarter plane $\{ u > 0, v > 0 \}$ belongs to the hypersurface

$$ M_\gamma = \{ (x, y) \in \mathbb{R}^{k+1} \times \mathbb{R}^{k+1} : (\lvert x \rvert, \lvert y \rvert) \in \gamma \}. $$ {#eq:scon-rotation}

::: proposition prop:scon-weight (Area as a weighted length) {lean="none: Mathlib has no area of a submanifold"}
Let $\gamma$ be an injective curve $t \mapsto (u(t), v(t))$ of class $C^1$ on an open interval $I$, with values in the open quarter plane. Then

$$ \mathcal{H}^{2k+1}(M_\gamma) = \bigl( (k+1) \, \omega_{k+1} \bigr)^2 \int_I (uv)^k \sqrt{u'^2 + v'^2} \, dt . $$ {#eq:scon-weighted-length}
:::

::: proof
The number $(k+1) \omega_{k+1}$ is the area of the unit sphere $S^k$. The map $\Phi(t, \alpha, \beta) = (u(t) \alpha, v(t) \beta)$ from $I \times S^k \times S^k$ onto $M_\gamma$ is injective. We use the area formula (@thm:arco-area) in local charts of the spheres. The derivative of $\Phi$ sends the direction of $t$ to $(u' \alpha, v' \beta)$, a vector of length $\sqrt{u'^2 + v'^2}$. It multiplies the vectors tangent to the first sphere by $u$ and those tangent to the second sphere by $v$. The three images are orthogonal to each other, because $\alpha$ is orthogonal to the tangent vectors of $S^k$ at $\alpha$. So the Jacobian is $u^k v^k \sqrt{u'^2 + v'^2}$. The integral over the two spheres gives the constant.
:::

We call $\int_\gamma (uv)^k \, ds$ the *cost* of the curve. A surface that agrees with the cone for $\lvert x \rvert \ge 1$, $\lvert y \rvert \ge 1$ is given by a curve from $(1, 1)$ to the vertex or to one of the axes. At a point $(a, 0)$ of an axis the second sphere shrinks to a point, so the surface closes up there.

::: example ex:scon-diagonal (The cost of the diagonal and the density of the cone)
The diagonal from $(1, 1)$ to $0$ is $t \mapsto (t, t)$ with $0 < t < 1$. Its cost is

$$ \int_0^1 t^{2k} \sqrt2 \, dt = \frac{\sqrt2}{2k + 1} . $$ {#eq:scon-diagonal}

This is $0.4714$ for $k = 1$, $0.2828$ for $k = 2$ and $0.2020$ for $k = 3$. The part of the cone in the unit ball belongs to $0 < t < 1/\sqrt2$ and has the cost $\frac{2^{-k}}{2k+1}$. So its area is $\bigl( (k+1) \omega_{k+1} \bigr)^2 \frac{2^{-k}}{2k+1}$. We divide by the area $\omega_{2k+1}$ of the flat disk of the same dimension and get the density of the cone at its vertex:

$$ \frac{\bigl( (k+1) \, \omega_{k+1} \bigr)^2}{2^k \, (2k+1) \, \omega_{2k+1}} = \frac{\pi}{2}, \quad \frac32, \quad \frac{15\pi}{32} \qquad \text{for } k = 1, 2, 3 . $$ {#eq:scon-density}

In decimals these are $1.571$, $1.500$ and $1.473$. A smooth point of a surface has the density $1$, so the vertex is not a smooth point.
:::

Now we look for cheaper curves. The segment from $(1, 1)$ to $(a, 0)$ is $t \mapsto (1 - (1-a) t, 1 - t)$ with $0 < t < 1$, and its cost is $\sqrt{1 + (1-a)^2} \int_0^1 (1 - (1-a)t)^k (1-t)^k \, dt$. For $k = 1$ the integral is $\frac12 - \frac{1-a}{6} = \frac{2+a}{6}$. With $a = \frac12$ the cost is

$$ \frac{5}{12} \cdot \frac{\sqrt5}{2} = 0.4658 , $$

and this is less than $0.4714$. So for $k = 1$ the cone in $\mathbb{R}^4$ does not have the least area. The table shows the cheapest curves that a computer finds. Section 12.9 describes the method.

| $k$ | $n = 2k+2$ | diagonal | segment to $(\frac12, 0)$ | cheapest curve found | its end |
|---|---|---|---|---|---|
| $1$ | $4$ | $0.47140$ | $0.46585$ | $0.46268$ | $(0.636, 0)$ |
| $2$ | $6$ | $0.28284$ | $0.28883$ | $0.28281$ | $(0.314, 0)$ |
| $3$ | $8$ | $0.20203$ | $0.20863$ | $0.20203$ | $(0, 0)$ |

For $k = 2$ the program finds no segment to an axis that is cheaper than the diagonal, but a curve wins by $0.00003$. For $k = 3$ it finds no cheaper curve. A table of numbers is not a proof, since the difference for $k = 2$ is as small as the error of a coarse computation. This leads to three questions.

- In which dimensions can the cone be beaten by a small change? The second variation of area answers this (Section 12.2).
- Can *any* cone with an isolated singular point have the least area in $\mathbb{R}^n$ for small $n$? The answer is no for $n \le 7$ (Sections 12.3 to 12.5).
- Does the cone win for $k = 3$, against all surfaces and not only against curves? The answer is yes (Section 12.6).

The number $8$ then decides a question that looks different: which functions on all of $\mathbb{R}^m$ have a graph of least area (Section 12.7)?

::: check chk:scon-opening
1. Which hypersurface of $\mathbb{R}^4$ belongs to the segment $\{ 1 \} \times (0, 1)$ in the quarter plane, and what is its area?
2. Why does the cost of a curve get multiplied by $\lambda^{2k+1}$ if we scale the curve by $\lambda$?
3. The segment from $(1,1)$ to $(1, 0)$ has which cost for $k = 1$? Compare it with the diagonal.
:::
