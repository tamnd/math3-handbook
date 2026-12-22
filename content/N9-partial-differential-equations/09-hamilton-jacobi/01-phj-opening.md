---
title: Wave fronts
---

Let $K \subset \mathbb{R}^n$ be a nonempty closed set. The fire that starts on $K$ and moves with the speed $1$ reaches $x$ after the time
$$ d_K(x) = \min_{y \in K} |x - y| , $$ {#eq:phj-distance}
the distance from $x$ to $K$. The minimum exists, since only the points of $K$ in a closed ball around $x$ matter. What equation does this function satisfy?

::: proposition prop:phj-distance (The equation of the distance)
The function $d_K$ is Lipschitz with the constant $1$. If $x \notin K$ and $d_K$ is differentiable at $x$, then $|\nabla d_K(x)| = 1$. In this case exactly one point $y \in K$ is nearest to $x$, and $\nabla d_K(x) = \frac{x - y}{|x - y|}$.
:::

::: proof
The Lipschitz bound is @prop:ms-distance-to-set-lipschitz. It gives $|\nabla d_K(x)| \le 1$ at each point of differentiability, since each directional derivative along a unit vector is at most $1$ in absolute value.

Let $y$ be a nearest point, let $r = |x - y| = d_K(x) > 0$ and $e = \frac{x - y}{r}$. For $0 < h < r$ the point $x - he$ has the distance $r - h$ from $y$, so $d_K(x - he) \le r - h$. Hence
$$ \frac{d_K(x) - d_K(x - he)}{h} \ge 1 , $$
and as $h \to 0$ we get $\nabla d_K(x) \cdot e \ge 1$. By the inequality of Cauchy and Schwarz, $|\nabla d_K(x)| \ge 1$, so it is $1$, and equality in that inequality gives $\nabla d_K(x) = e$. So the gradient determines $y = x - re$, and no other point can be nearest.
:::

::: definition def:phj-eikonal (Eikonal equation)
Let $c$ be a positive continuous function on an open set $U \subseteq \mathbb{R}^n$. The equation
$$ |\nabla u(x)| = \frac{1}{c(x)} $$ {#eq:phj-eikonal}
is the **eikonal equation** with the speed $c$.
:::

The name comes from the Greek word for image, because the equation governs the fronts of light in optics. A front of light in a medium passes $x$ with the speed $c(x)$ along its normal, and $u(x)$ is the time at which it passes.

The proposition also tells where $d_K$ fails to be smooth: at each $x \notin K$ with two nearest points.

::: example ex:phj-disc (Inside a circle)
Let $K$ be the unit circle. Then $d_K(x) = \big| 1 - |x| \big|$. Outside the closed disc this is $|x| - 1$, which is smooth. Inside it is $1 - |x|$, with a corner at the center, where every point of the circle is nearest. No other choice avoids the corner. Let $u$ be of class $C^1$ in the open disc, continuous on the closed disc and $0$ on the circle. Then $u$ has a maximum or a minimum at a point inside (@thm:extreme-value-rn). There $\nabla u = 0$, so $|\nabla u| = 1$ fails.
:::

So the boundary value problem for $|\nabla u| = 1$ in the disc has no $C^1$ solution. We cannot ask for the equation at every point. If we ask for it only up to finitely many points, or up to a set of measure $0$, there are too many solutions.

::: example ex:phj-zigzag (Too many solutions)
Consider $|u'| = 1$ on $(-1, 1)$ with $u(\pm 1) = 0$. The distance to the boundary is $1 - |x|$. But every zigzag function with the slopes $1$ and $-1$ that starts and ends at $0$ satisfies the equation, except at its corners. For example, let $u_m(x)$ be the distance from $x$ to the nearest point of the form $-1 + \frac{2j}{m}$ with $j = 0, \dots, m$. It is at most $\frac1m$. So as $m \to \infty$ these functions converge uniformly to $0$, which satisfies the equation nowhere.
:::

These two examples set the program of the chapter. Is there a smooth solution, and how far does it go? This is the subject of the Sections 9.2 to 9.5. How can one continue it with corners, and what singles out the right continuation? This is the subject of the Sections 9.6 to 9.8. In the example, $1 - |x|$ has only corners that point up, and every other zigzag has a corner that points down.

::: check chk:phj-opening
1. Let $K = \{(1, 0), (-1, 0)\}$ in the plane. Where is $d_K$ not differentiable?
2. A front moves with the speed $c = 2$ and starts from the line $x_2 = 0$. Find $u$ for $x_2 > 0$, and check @eq:phj-eikonal.
3. Is $u(x) = x_1 + x_2$ a solution of an eikonal equation? With which speed?
:::
