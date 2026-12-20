---
title: Global extrema on compact sets
---

A local test cannot find a global extremum, and a global extremum need not exist: $x^3 - 3x + y^3 - 3y$ of @ex:ext-four-critical has none. On a compact set the extreme value theorem (@thm:extreme-value-rn) gives a largest and a smallest value of each continuous function. Fermat's rule then says where to look for them.

## Interior and boundary

::: proposition prop:ext-candidates (Where the extrema of a function on a compact set lie)
Let $K \subseteq \mathbb{R}^n$ be compact and not empty, and let $f \colon K \to \mathbb{R}$ be continuous, and differentiable at each interior point of $K$. Then $f$ takes a largest and a smallest value on $K$. Each point where it takes one of them is a critical point of $f$ in the interior of $K$, or a point of the boundary $\partial K$.
:::

::: proof
The values exist by @thm:extreme-value-rn. Let $f(\mathbf{q})$ be the largest value. If $\mathbf{q}$ is an interior point of $K$ (@def:interior), there is a ball $B(\mathbf{q}, r) \subseteq K$. On this open ball, $f$ has a local maximum at $\mathbf{q}$, so $\nabla f(\mathbf{q}) = \mathbf{0}$ by @thm:fermat-rn. If $\mathbf{q}$ is not an interior point, each ball around $\mathbf{q}$ meets the complement of $K$, and it holds $\mathbf{q}$, a point of $K$. So $\mathbf{q} \in \partial K$ (@def:boundary). The same argument works for the smallest value.
:::

::: lean prop:ext-candidates
:::

This gives a method in three steps.

1. Find the critical points of $f$ in the interior of $K$, and the values of $f$ there.
2. Find the largest and the smallest value of $f$ on the boundary $\partial K$. Often you can write the boundary with a parameter, and use the calculus of one variable.
3. Compare all these values. The largest is the maximum of $f$ on $K$, and the smallest is the minimum.

You do not need to classify the critical points in step 1: the comparison in step 3 does the work.

::: example ex:ext-disc (A function on the closed disc)
Let $f(x, y) = x^2 + 2y^2 - x$ on the closed unit disc $K = \{x^2 + y^2 \le 1\}$.

*Interior.* The gradient $(2x - 1, \ 4y)$ is zero only at $(\tfrac12, 0)$, which lies in the open disc. There $f = \tfrac14 - \tfrac12 = -\tfrac14$.

*Boundary.* On the circle, $x = \cos\theta$ and $y = \sin\theta$, so
$$ f = \cos^2\theta + 2\sin^2\theta - \cos\theta = 2 - \cos^2\theta - \cos\theta . $$
With $c = \cos\theta \in [-1, 1]$ this is $p(c) = 2 - c^2 - c$. Its derivative $-2c - 1$ is zero at $c = -\tfrac12$, where $p = \tfrac94$. At the ends, $p(1) = 0$ and $p(-1) = 2$. So on the circle the largest value is $\tfrac94$, at the two points $(-\tfrac12, \pm\tfrac{\sqrt3}{2})$, and the smallest is 0, at $(1, 0)$.

*Comparison.* The values are $-\tfrac14$, $\tfrac94$ and $0$. So the minimum of $f$ on $K$ is $-\tfrac14$, at the interior point $(\tfrac12, 0)$, and the maximum is $\tfrac94$, at two points of the boundary. @fig:ext-compact-extrema shows the graph and the level curves. At the two points of the maximum, the level curve $f = \tfrac94$ touches the circle from outside.
:::

::: figure fig:ext-compact-extrema {fig=n2-compact-extrema width=0.95}
The function $x^2 + 2y^2 - x$ on the closed unit disc. (a) The graph, scaled by $1/2$ in height, with the boundary curve. The minimum $-\tfrac14$ is at an interior point, and the maximum $\tfrac94$ is at two points of the boundary. (b) The level curves are ellipses around $(\tfrac12, 0)$. The dashed ellipse $f = \tfrac94$ touches the circle at the two points of the maximum.
:::

The gradient at a point of the maximum is not zero: at $(-\tfrac12, \tfrac{\sqrt3}{2})$ it is $(-2, 2\sqrt3)$, which points out of the disc, along the radius. The function would grow further outside, but the disc stops it. Chapter 9 turns this observation into the method of Lagrange multipliers.

## Coercive functions

On a set that is not bounded, there may be no minimum: $e^x$ has none on $\mathbb{R}$. A growth condition at infinity restores it.

::: definition def:coercive (Coercive function)
A function $f \colon \mathbb{R}^n \to \mathbb{R}$ is **coercive** when $f(\mathbf{x}) \to \infty$ as $\lVert \mathbf{x} \rVert \to \infty$. That is, for each $M$ there is an $R$ with $f(\mathbf{x}) > M$ for all $\mathbf{x}$ with $\lVert \mathbf{x} \rVert > R$.
:::

::: proposition prop:ext-coercive-min (A coercive function has a minimum)
Let $f \colon \mathbb{R}^n \to \mathbb{R}$ be continuous and coercive. Then $f$ has a global minimum. If $f$ is differentiable, each point of the minimum is a critical point.
:::

::: proof
Take any point $\mathbf{p}$, and put $M = f(\mathbf{p})$. Choose $R$ with $f(\mathbf{x}) > M$ for $\lVert \mathbf{x} \rVert > R$. Then $\lVert \mathbf{p} \rVert \le R$. The closed ball $\overline{B}(\mathbf{0}, R)$ is compact, so $f$ takes a least value on it at some $\mathbf{q}$ (@thm:extreme-value-rn). Then $f(\mathbf{q}) \le f(\mathbf{p}) = M$, and outside the ball $f > M \ge f(\mathbf{q})$. So $f(\mathbf{q})$ is the least value of $f$ on $\mathbb{R}^n$. A global minimum is a local minimum on the open set $\mathbb{R}^n$, so it is a critical point by @thm:fermat-rn.
:::

So for a coercive differentiable function the global minimum is the critical point with the least value. You find all the critical points and compare their values, with no boundary to check.

::: example ex:ext-coercive (A coercive function with two minima)
Let $f(x, y) = x^4 + y^4 - 4xy$. Put $r = \lVert (x, y) \rVert$. Since $(a + b)^2 \le 2(a^2 + b^2)$, we get $r^4 = (x^2 + y^2)^2 \le 2(x^4 + y^4)$. Also $|4xy| \le 2(x^2 + y^2) = 2r^2$. So $f \ge \tfrac12 r^4 - 2r^2$, which tends to $\infty$, and $f$ is coercive.

The critical points solve $4x^3 - 4y = 0$ and $4y^3 - 4x = 0$. So $y = x^3$ and $x = y^3 = x^9$, which gives $x = 0$ or $x^8 = 1$, that is $x \in \{0, 1, -1\}$. The critical points are $(0, 0)$, $(1, 1)$ and $(-1, -1)$, with the values $0$, $-2$ and $-2$. By @prop:ext-coercive-min the global minimum is $-2$, at $(1, 1)$ and at $(-1, -1)$. At the origin the Hessian matrix is $\begin{bmatrix} 0 & -4 \\ -4 & 0 \end{bmatrix}$, with $D = -16 < 0$, so the origin is a saddle point between the two minima.
:::

The same idea works on an open set when $f$ grows near its boundary.

::: example ex:ext-box-global (The box, once more)
The surface $S(x, y) = xy + 64/x + 64/y$ of @ex:ext-box lives on the open quadrant $x, y > 0$. Let $K = [1, 48]^2$. Outside $K$, $S > 48$. Indeed, if $x < 1$ then $64/x > 64$, and the same holds for $y$. If $x, y \ge 1$ and $x > 48$, then $xy > 48$, and the same holds for $y$. On the boundary of $K$, where $x$ or $y$ is 1 or 48, the same estimates give $S > 48$ too. The square $K$ is compact, so $S$ takes a least value on $K$, and it is at most $S(4, 4) = 48$. So the least value is not on $\partial K$, and by @prop:ext-candidates it is at a critical point. The only one is $(4, 4)$. So $S(4, 4) = 48$ is the least value on $K$, and since $S > 48$ outside $K$, it is the global minimum.
:::

::: check chk:ext-compact
1. Find the largest and the smallest value of $f(x, y) = x + y$ on the closed unit disc.
2. Is $f(x, y) = x^2 - y^2$ coercive? Is $x^2 + y^2 - 10x$?
:::
