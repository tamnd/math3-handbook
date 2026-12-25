---
title: The Hopf-Lax formula
---

A path from the point $y$ at the time $0$ to the point $x$ at the time $t$ with constant velocity has the velocity $q = \frac{x - y}{t}$. Along it the value grows at the rate $L(q)$ from $g(y)$. The fire takes the best of all paths, so we take the minimum over $y$.

In this section $H$ is convex and superlinear, $L$ is its Lagrangian @eq:phj-lagrangian, and $g$ is Lipschitz with the constant $K$. The **Hopf-Lax formula** is
$$ u(x, t) = \min_{y \in \mathbb{R}^n} \Big\{ tL\Big( \frac{x - y}{t} \Big) + g(y) \Big\} \quad (t > 0) , \qquad u(x, 0) = g(x) . $$ {#eq:phj-hopf-lax}

::: theorem thm:phj-hopf-lax (The Hopf-Lax formula) {lean="none: Mathlib has no Hopf-Lax formula and no Legendre transform"}
Let $H \colon \mathbb{R}^n \to \mathbb{R}$ be convex and superlinear, let $g$ be Lipschitz with the constant $K$, and let $u$ be defined by @eq:phj-hopf-lax.

1. There is a number $R$ that depends only on $H$ and $K$ such that the minimum exists and every minimum point $y$ satisfies $|x - y| \le Rt$.
2. For $0 \le s < t$ and $x \in \mathbb{R}^n$
$$ u(x, t) = \min_{y \in \mathbb{R}^n} \Big\{ (t - s)L\Big( \frac{x - y}{t - s} \Big) + u(y, s) \Big\} . $$ {#eq:phj-steps}
3. For $x, x' \in \mathbb{R}^n$ and $s, t \ge 0$ we have $|u(x, t) - u(x', t)| \le K|x - x'|$ and $|u(x, t) - u(x, s)| \le C|t - s|$ with $C = \max\big( |L(0)|, \max_{|p| \le K} |H(p)| \big)$.
4. If $u$ is differentiable at $(x, t)$ with $t > 0$, then $u_t + H(\nabla u) = 0$ at this point.
:::

Part 2 is the property of the steps in time: we may stop at the time $s$, take $u(\cdot, s)$ as new data, and go on. By part 1 the value at $(x, t)$ depends only on the data in the base of a cone, as in @fig:phj-cone.

::: figure fig:phj-cone {fig=n9-phj-cone width=0.7}
The Hopf-Lax formula for $n = 1$, $H(p) = \frac12 p^2$ and $K = 1$, so that $R = 2$. Here $g(y) = |y - 1|$, $x = 0$, $t = 1$, $s = \frac25$, and the best point is $y = 1$. The value at $(x, t)$ is a minimum over the straight paths from the points $y$ of the base $|x - y| \le Rt$. The thick path is the best one. Where it crosses the time $s$, it is also the best path from the data $u(\cdot, s)$.
:::

::: proof
Part 1. Let $q = \frac{x - y}{t}$. Since $g(y) \ge g(x) - Kt|q|$, the value for $y$ is at least $g(x) + t(L(q) - K|q|)$. The value for $y = x$ is $g(x) + tL(0)$. As $L$ is superlinear (@prop:phj-duality), there is an $R$ with $L(q) - K|q| > L(0)$ for $|q| > R$. So only the ball $|x - y| \le Rt$ matters. $L$ is continuous, as a convex function on $\mathbb{R}^n$, and the minimum over this ball exists.

Part 2. For $s = 0$ this is the definition. Let $s > 0$. First let $y$ be any point and let $w$ be a minimum point for $u(y, s)$. Since
$$ \frac{x - w}{t} = \Big( 1 - \frac st \Big) \frac{x - y}{t - s} + \frac st \cdot \frac{y - w}{s} $$
and $L$ is convex, $tL\big( \frac{x - w}{t} \big) \le (t - s)L\big( \frac{x - y}{t - s} \big) + sL\big( \frac{y - w}{s} \big)$. We add $g(w)$ and get
$$ u(x, t) \le (t - s)L\Big( \frac{x - y}{t - s} \Big) + u(y, s) . $$ {#eq:phj-below}
Now let $w$ be a minimum point for $u(x, t)$, let $q = \frac{x - w}{t}$, and take the point $y = w + sq$ on the path. Then $\frac{x - y}{t - s} = \frac{y - w}{s} = q$. So the right side of @eq:phj-below is at most $(t - s)L(q) + sL(q) + g(w) = u(x, t)$. Hence the minimum exists and equality holds.

Part 3. Let $t > 0$ and let $y$ be a minimum point for $u(x', t)$. We move the whole path by $x - x'$, that is, we use $y + x - x'$ for $u(x, t)$. Then $u(x, t) \le tL\big( \frac{x' - y}{t} \big) + g(y + x - x') \le u(x', t) + K|x - x'|$. We exchange $x$ and $x'$ and get the first bound.

Let $0 \le s < t$. With $y = x$ in @eq:phj-steps, $u(x, t) \le u(x, s) + (t - s)L(0)$. For the other direction we use $u(y, s) \ge u(x, s) - K|x - y|$ in @eq:phj-steps. This gives $u(x, t) \ge u(x, s) + (t - s) \min_q (L(q) - K|q|)$. Here $K|q| = \max_{|p| \le K} p \cdot q$, so $L(q) - K|q| \ge -\max_{|p| \le K} H(p)$ by @eq:phj-young. Both bounds together give the constant $C$.

Part 4. Let $q \in \mathbb{R}^n$ and $h > 0$. By @eq:phj-below for the times $t$ and $t + h$, $u(x + hq, t + h) \le hL(q) + u(x, t)$. We divide by $h$ and let $h \to 0$. Since $u$ is differentiable at $(x, t)$,
$$ u_t + q \cdot \nabla u \le L(q) \qquad \text{for all } q . $$
The maximum of $q \cdot \nabla u - L(q)$ over $q$ is $H(\nabla u)$ by @prop:phj-duality. So $u_t + H(\nabla u) \le 0$.

Now let $w$ be a minimum point for $u(x, t)$ and $q = \frac{x - w}{t}$. We go back along the path. For $0 < h < t$ the point $x - hq$ satisfies $\frac{(x - hq) - w}{t - h} = q$, so $u(x - hq, t - h) \le (t - h)L(q) + g(w) = u(x, t) - hL(q)$. We divide by $h$ again, and $h \to 0$ gives $u_t + q \cdot \nabla u \ge L(q)$. By @eq:phj-young, $H(\nabla u) \ge q \cdot \nabla u - L(q) \ge -u_t$. So $u_t + H(\nabla u) \ge 0$.
:::

::: example ex:phj-abs (The two corners again)
Let $n = 1$ and $H(p) = \frac12 p^2$, so $L(q) = \frac12 q^2$ and $u(x, t) = \min_y \big\{ \frac{(x - y)^2}{2t} + g(y) \big\}$.

For $g(y) = |y|$ the function in the braces is convex in $y$. For $x > t$ its derivative $\frac{y - x}{t} + 1$ is $0$ at $y = x - t > 0$, with the value $\frac t2 + x - t = x - \frac t2$. The case $x < -t$ is the same by symmetry. For $|x| \le t$ the minimum is at the corner $y = 0$, with the value $\frac{x^2}{2t}$. This is @eq:phj-ramp.

For $g(y) = -|y| = \min(y, -y)$ we may take the minima for the data $y$ and $-y$ one by one. They are $x - \frac t2$ and $-x - \frac t2$, and the smaller one is $-|x| - \frac t2$. This is @eq:phj-corner. At $x = 0$ there are two minimum points, $y = t$ and $y = -t$.
:::

## Almost every point

How many points are there where $u$ is differentiable? The answer is Rademacher's theorem [@rademacher1919].

::: proposition prop:phj-rademacher (Rademacher's theorem)
Let $f \colon \mathbb{R}^m \to \mathbb{R}$ be Lipschitz. Then $f$ is differentiable at almost every point of $\mathbb{R}^m$.
:::

::: proof
Let $K$ be a Lipschitz constant.

Step 1: one direction. Fix a unit vector $v$. The set of all $x$ for which $D_vf(x) = \lim_{h \to 0} \frac{f(x + hv) - f(x)}{h}$ does not exist is a Borel set, since $f$ is continuous and rational $h$ are enough to compute the upper and the lower limit. On each line in the direction $v$, $f$ is a Lipschitz function of one variable. So it is absolutely continuous and differentiable almost everywhere (@thm:ldiff-ftc). After a rotation (@prop:cvar-rotation), Tonelli's theorem (@thm:fub-tonelli) shows that the set has the measure $0$. In particular $\nabla f = (f_{x_1}, \dots, f_{x_m})$ exists almost everywhere, with components of absolute value at most $K$.

Step 2: linearity. We show that $D_vf = v \cdot \nabla f$ almost everywhere. Let $\varphi$ be a smooth function with compact support. A change of variables gives
$$ \int \frac{f(x + hv) - f(x)}{h} \varphi(x) \, dx = -\int f(x) \frac{\varphi(x) - \varphi(x - hv)}{h} \, dx . $$
As $h \to 0$ the integrands converge almost everywhere. For $|h| \le 1$ they vanish outside a fixed bounded set and are bounded by a constant there. By dominated convergence (@thm:mct-dominated) $\int D_vf \, \varphi = -\int f \, v \cdot \nabla \varphi$. The right side is linear in $v$. We use the same formula for the unit vectors $e_i$ and get
$$ \int D_vf \, \varphi \, dx = -\sum_i v_i \int f \varphi_{x_i} \, dx = \int v \cdot \nabla f \, \varphi \, dx . $$
So $w = D_vf - v \cdot \nabla f$ is bounded and $\int w\varphi = 0$ for every such $\varphi$. With $\varphi$ a mollifier around $x$ this says $w * \varphi_\varepsilon = 0$. Since $w$ is locally integrable, $w * \varphi_\varepsilon \to w$ almost everywhere (@prop:ldiff-approximate-identity), so $w = 0$ almost everywhere.

Step 3: all directions at once. Let $v_1, v_2, \dots$ be a dense sequence on the unit sphere. For almost every $x$ the gradient exists and $D_{v_k}f(x) = v_k \cdot \nabla f(x)$ for all $k$. We show that $f$ is differentiable at such an $x$. Let $Q(v, h) = \frac1h (f(x + hv) - f(x)) - v \cdot \nabla f(x)$. Then $|Q(v, h) - Q(v', h)| \le (K + |\nabla f(x)|)|v - v'|$. Let $\varepsilon > 0$. Since the sphere is compact, finitely many of the $v_k$ are such that each unit vector $v$ has one of them within the distance $\varepsilon$. For these finitely many $k$ we have $|Q(v_k, h)| < \varepsilon$ if $0 < |h| < \delta$. Hence $|Q(v, h)| \le (1 + K + |\nabla f(x)|)\varepsilon$ for all unit vectors $v$ and $0 < |h| < \delta$. This is differentiability at $x$.
:::

::: lean prop:phj-rademacher
:::

We extend the function $u$ of @thm:phj-hopf-lax to $t < 0$ by $u(x, -t) = u(x, t)$. By part 3 it is Lipschitz on $\mathbb{R}^{n+1}$. So $u$ is differentiable at almost every point of $\mathbb{R}^n \times (0, \infty)$, and the equation holds there.

::: check chk:phj-hopf-lax
1. Let $H(p) = \frac12 |p|^2$. Show that $R = 2K$ is allowed in part 1 of the theorem.
2. Compute $u$ for $g(x) = b \cdot x$ with a general $H$, and compare with the solution by characteristics.
:::
