---
title: Critical points
---

Let $U \subseteq \mathbb{R}^n$ be open and $f \colon U \to \mathbb{R}$. The words of N1 carry over with the norm in place of the absolute value (@def:local-maximum, @def:local-minimum). The function $f$ has a local maximum at $\mathbf{a} \in U$ when there is a $\delta > 0$ with $f(\mathbf{x}) \le f(\mathbf{a})$ for all $\mathbf{x} \in U$ with $\lVert \mathbf{x} - \mathbf{a} \rVert < \delta$. It has a strict local maximum when $f(\mathbf{x}) < f(\mathbf{a})$ for these $\mathbf{x} \ne \mathbf{a}$. Local minima are the same with the inequalities reversed, and a local extremum is a local maximum or a local minimum. A global maximum is a point $\mathbf{a}$ with $f(\mathbf{x}) \le f(\mathbf{a})$ for all $\mathbf{x}$ in the domain.

## Fermat's rule in several variables

If $f$ has a local maximum at $\mathbf{a}$, then the function of one variable $t \mapsto f(\mathbf{a} + t\mathbf{e}_i)$ has a local maximum at $t = 0$. Fermat's rule of N1 then makes its derivative zero, and this derivative is a partial derivative of $f$.

::: theorem thm:fermat-rn (Fermat's rule in $\mathbb{R}^n$)
Let $U \subseteq \mathbb{R}^n$ be open, let $f \colon U \to \mathbb{R}$, and let $f$ have a local extremum at $\mathbf{a} \in U$.

1. If the partial derivative $\partial_i f(\mathbf{a})$ exists, then $\partial_i f(\mathbf{a}) = 0$.
2. If $f$ is differentiable at $\mathbf{a}$, then $\nabla f(\mathbf{a}) = \mathbf{0}$, and the directional derivative $D_{\mathbf{u}} f(\mathbf{a})$ is zero for each unit vector $\mathbf{u}$.
:::

::: proof
Let $f$ have a local maximum at $\mathbf{a}$, with the number $\delta$. Since $U$ is open, there is an $r > 0$ with $B(\mathbf{a}, r) \subseteq U$, and we may take $r \le \delta$. Put $g(t) = f(\mathbf{a} + t\mathbf{e}_i)$ for $|t| < r$. The point $\mathbf{a} + t\mathbf{e}_i$ has the distance $|t|$ from $\mathbf{a}$, so $g(t) \le g(0)$ for $|t| < r$. So $g$ has a local maximum at the inner point 0 of its interval. The derivative $g'(0)$ is the limit of $\big(f(\mathbf{a} + t\mathbf{e}_i) - f(\mathbf{a})\big)/t$, which is $\partial_i f(\mathbf{a})$ (@def:partial-derivative). By Fermat's rule (@thm:fermat-extremum), $g'(0) = 0$. This is part 1.

If $f$ is differentiable at $\mathbf{a}$, all the partial derivatives exist there, and they are the components of $\nabla f(\mathbf{a})$ (@def:gradient). By part 1 they are all zero. Then $D_{\mathbf{u}} f(\mathbf{a}) = \nabla f(\mathbf{a}) \cdot \mathbf{u} = 0$. At a local minimum, apply the same argument to $-f$.
:::

::: lean thm:fermat-rn
:::

The theorem gives a short list of candidates for the local extrema. We give its points a name, as in N1.

::: definition def:critical-point (Critical point)
Let $U \subseteq \mathbb{R}^n$ be open, and let $f \colon U \to \mathbb{R}$ be differentiable at $\mathbf{a} \in U$. The point $\mathbf{a}$ is a **critical point** of $f$ when $\nabla f(\mathbf{a}) = \mathbf{0}$. The value $f(\mathbf{a})$ is then a critical value of $f$.
:::

So a point where $f$ is differentiable and has a local extremum is a critical point. To find the critical points, you solve the system of $n$ equations $\partial_1 f = 0, \dots, \partial_n f = 0$ in $n$ unknowns. The system is often not linear, and there is no general method. Factor where you can, and use one equation to remove one unknown from the others.

::: example ex:ext-four-critical (Four critical points)
Let $f(x, y) = x^3 - 3x + y^3 - 3y$ on $\mathbb{R}^2$. Then
$$ \nabla f(x, y) = (3x^2 - 3, \ 3y^2 - 3) , $$
which is zero exactly when $x = \pm 1$ and $y = \pm 1$. So $f$ has four critical points, with the values
$$ f(1, 1) = -4, \qquad f(-1, -1) = 4, \qquad f(1, -1) = f(-1, 1) = 0 . $$
Here $f(x, y) = g(x) + g(y)$ with $g(t) = t^3 - 3t$, and $g$ has a local minimum $-2$ at $t = 1$ and a local maximum $2$ at $t = -1$. Near $(1, 1)$ both terms are at least $-2$, so $f$ has a local minimum $-4$ there. In the same way, $f$ has a local maximum $4$ at $(-1, -1)$. At $(1, -1)$ the function $f(x, -1) = g(x) + 2$ has a local minimum at $x = 1$, but $f(1, y) = -2 + g(y)$ has a local maximum at $y = -1$. So near $(1, -1)$ there are larger and smaller values than $f(1, -1)$, and $f$ has no local extremum there. The same holds at $(-1, 1)$. @fig:ext-critical-points shows the graph and the level curves.

None of the four points is a global extremum: $f(x, 0) = x^3 - 3x$ tends to $\infty$ as $x \to \infty$ and to $-\infty$ as $x \to -\infty$.
:::

The level curves tell the kinds of critical points apart. Near a local minimum or maximum they are small closed curves around the point. Near the other two points, the level curve through the point crosses itself, and the four regions between its branches lie alternately above and below the critical value.

::: example ex:ext-box (A box with the least surface)
An open box, without a lid, has the volume 32. Its base is $x$ by $y$, and its height is $z = 32/(xy)$. The area of its base and four sides is
$$ S(x, y) = xy + 2xz + 2yz = xy + \frac{64}{x} + \frac{64}{y} , \qquad x, y > 0 . $$
The critical points solve
$$ \frac{\partial S}{\partial x} = y - \frac{64}{x^2} = 0, \qquad \frac{\partial S}{\partial y} = x - \frac{64}{y^2} = 0 . $$
The first equation gives $y = 64/x^2$. Put this into the second: $x = 64 x^4 / 4096 = x^4/64$, so $x^3 = 64$ and $x = 4$. Then $y = 4$ and $z = 2$, and $S(4, 4) = 16 + 16 + 16 = 48$. So $(4, 4)$ is the only critical point. @sec:ext-second-test shows that it is a local minimum, and @sec:ext-compact shows that it is the global minimum.
:::

::: pitfall pit:ext-critical-not-extremum
Fermat's rule goes one way only. A critical point need not be an extremum: the points $(1, -1)$ and $(-1, 1)$ of @ex:ext-four-critical are critical, and $f$ has no local extremum there. Also, an extremum need not be a critical point, in two cases. First, $f$ may not be differentiable there: $\lVert \mathbf{x} \rVert$ has its minimum at $\mathbf{0}$, where it has no partial derivatives. Second, the point may lie on the boundary of the domain: on the closed unit disc, $f(x, y) = x$ has its maximum at $(1, 0)$, but $\nabla f = (1, 0)$ there. The theorem needs an open set $U$, so that $f$ can be tested on both sides of $\mathbf{a}$ along each axis.
:::

::: check chk:ext-critical
1. Find the critical points of $f(x, y) = x^2 + xy + y^2 - 3y$, and the value of $f$ there.
2. Why has $f(x, y) = 2x - y + 5$ no local extremum on $\mathbb{R}^2$?
:::
