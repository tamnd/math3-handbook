---
title: Solutions
---

## Check yourself

::: answer chk:phj-opening
1. On the line $x_1 = 0$, where both points are nearest, and at the two points of $K$. At a point of $K$ the function is $|x - y|$, which has no derivative at $x = y$.
2. $u(x) = \frac{x_2}{2}$. Then $|\nabla u| = \frac12 = \frac1c$.
:::

::: answer chk:phj-characteristics
1. Here $F = p_1 + p_2^2$. So $x_1' = 1$, $x_2' = 2p_2$, $z' = p_1 + 2p_2^2$, and $p_1' = p_2' = 0$. On a strip $z' = p_2^2$.
2. For $u(x, 0) = x$ we need $q_1 = 1$ and $q_1^2 + q_2^2 = 4$, so $q = (1, \sqrt3)$ or $q = (1, -\sqrt3)$. For $u(x, 0) = 3x$ we would need $q_1 = 3$ and $q_2^2 = -5$, so there is no slope and no solution.
:::

::: answer chk:phj-envelopes
1. The condition is $x - \frac{1}{a^2} = 0$, so $a = x^{-1/2}$ and $u = 2\sqrt x$. It solves $u = xu' + \frac{1}{u'}$.
2. The condition is $x - at = 0$, so $a = \frac xt$ and $u = \frac{x^2}{t} - \frac{x^2}{2t} = \frac{x^2}{2t}$.
:::

::: answer chk:phj-eikonal
1. The left normal points to the center, and $\kappa = 1$. All focal points are at the center.
2. We need $\sin \theta_2 = 2 \sin \theta_1 < 1$, so $|\theta_1| < 30^\circ$.
:::

::: answer chk:phj-hamilton
1. $x' = p$ and $p' = -1$. So $p = p_0 - t$ and $x = x_0 + p_0t - \frac{t^2}{2}$, the motion of a falling body.
2. For all times. Here $H' \circ g' = g'$ does not decrease, so the lines @eq:phj-lines spread, and the time $T$ of @thm:pfo-breaking is infinite.
:::

::: answer chk:phj-duality
1. $L(q) = \max_p \big( p \cdot (q - b) - \frac12 |p|^2 \big) = \frac12 |q - b|^2$.
2. For $q > 0$ the maximum is at $p = \log q$, and $L(q) = q \log q - q$. For $q < 0$, $pq - e^p \to \infty$ as $p \to -\infty$. For $q = 0$ the supremum $0$ is not reached. The function $e^p$ is not superlinear as $p \to -\infty$.
:::

::: answer chk:phj-hopf-lax
1. $L(q) - K|q| = |q| \big( \frac12 |q| - K \big) > 0 = L(0)$ for $|q| > 2K$.
2. With $q = \frac{x - y}{t}$ we have $u = \min_q \big( tL(q) + b \cdot x - tb \cdot q \big) = b \cdot x - t \max_q (b \cdot q - L(q)) = b \cdot x - tH(b)$. The characteristics @eq:phj-lines have the slope $b$ for all $\xi$ and give $u = b \cdot \xi + t(b \cdot DH(b) - H(b)) = b \cdot x - tH(b)$.
:::

::: answer chk:phj-uniqueness
1. Both are. A minimum of linear functions has the constant $0$, since the left side of @eq:phj-semiconcave is at most $0$. For $\cos x$ the second derivative is at most $1$, so $C = 1$ works.
2. At the points $(0, t)$ with $t > 0$. There the left side is $2|z|$ for small $z$. At $|x| = \frac t2$ the corner points up.
:::

::: answer chk:phj-computing
1. $U = \frac12 \sqrt2 = 0.7071$. This is the distance to the line through the two neighbors with the value $0$.
2. It begins at $-\infty$, and each crossing is a finite number. So the crossing is always to the right of the place where it begins.
:::

## Solutions

::: solution exr:phj-square-hamiltonian
Here $H(p) = p^2$ and $H'(p) = 2p$. By @eq:phj-lines the characteristic from $\xi$ is $x = \xi + 2pt$ with $p = g'(\xi)$, and $u = g(\xi) + t(2p^2 - p^2) = g(\xi) + p^2t$. For $g = x^2$ we have $p = 2\xi$ and $x = \xi(1 + 4t)$, so
$$ u = \xi^2 + 4\xi^2t = \xi^2(1 + 4t) = \frac{x^2}{1 + 4t} . $$
Check: $u_t = -\frac{4x^2}{(1 + 4t)^2}$ and $(u_x)^2 = \frac{4x^2}{(1 + 4t)^2}$.
:::

::: solution exr:phj-quartic
The function $pq - \frac{p^4}{4}$ is largest at $p^3 = q$. So $L(q) = q^{4/3} - \frac14 q^{4/3} = \frac34 |q|^{4/3}$. This is @ex:phj-powers with $a = 4$ and $b = \frac43$. For the second maximum, $pq - \frac34 |q|^{4/3}$ is concave in $q$ with the derivative $p - q^{1/3}$, where the root has the sign of $q$. It is $0$ at $q = p^3$, and the value is $p^4 - \frac34 p^4 = \frac{p^4}{4} = H(p)$.
:::

::: solution exr:phj-outside-disc
The slope on the circle is normal to it and has the length $1$, so at the point $y$ it is $y$ or $-y$. The characteristics are the lines $x = (1 + s)y$ or $x = (1 - s)y$ with $u = s$. This gives $u = |x| - 1$ or $u = 1 - |x|$. There are exactly two solutions of class $C^2$ on $|x| \ge 1$. In fact $\nabla u(y) \cdot y$ is continuous on the circle with the values $1$ and $-1$ only, so it has one sign. Then @prop:phj-characteristics determines $u$ on each ray, because the characteristic with the slope $\pm y$ is this ray, for positive or for negative $s$, and it stays in the region.
:::

::: solution exr:phj-parabola-data
We minimize $\frac{(x - y)^2}{2t} + y^2$ over $y$. The derivative is $\frac{y - x}{t} + 2y$, which is $0$ at $y = \frac{x}{1 + 2t}$. Then $x - y = \frac{2tx}{1 + 2t}$ and
$$ u = \frac{2tx^2}{(1 + 2t)^2} + \frac{x^2}{(1 + 2t)^2} = \frac{x^2}{1 + 2t} . $$
Check: $u_t = -\frac{2x^2}{(1 + 2t)^2}$ and $\frac12 (u_x)^2 = \frac12 \cdot \frac{4x^2}{(1 + 2t)^2}$. The minimum exists since the function tends to $\infty$ with $|y|$. The Lipschitz condition was used only to bound the region of the minimum points.
:::

::: solution exr:phj-exponential
On the axis $u = 1$ and $u_x = 0$, so $u_y = 1$ or $u_y = -1$. By @thm:phj-local each choice gives one solution near a point of the axis. The function $v = \log u$ is defined near the axis, since $u > 0$ there, and $\nabla v = \frac{\nabla u}{u}$. So $|\nabla v| = 1$ and $v = 0$ on the axis. The solutions are $v = \pm y$, and $u = e^y$ or $u = e^{-y}$. There are two.
:::

::: solution exr:phj-clairaut-plane
1. The gradient of the plane is $(a, b)$, and $xa + yb + f(a, b)$ is $u$.
2. The condition @eq:phj-envelope is $(x, y) = -\nabla f(a, b)$. For the first $f$ it gives $(a, b) = (x, y)$ and $u = x^2 + y^2 - \frac12 (x^2 + y^2) = \frac12 (x^2 + y^2)$. For the second $f$ let $w = \sqrt{1 + a^2 + b^2}$. Then $(x, y) = -\frac{(a, b)}{w}$, so $1 - x^2 - y^2 = \frac{1}{w^2}$, and
$$ u = -\frac{a^2 + b^2}{w} + w = \frac1w = \sqrt{1 - x^2 - y^2} . $$
The planes are the tangent planes of the upper half of the unit sphere.
:::

::: solution exr:phj-smooth-duality
For fixed $q$ the function $p \cdot q - H(p)$ is continuous and tends to $-\infty$ as $|p| \to \infty$, so it has a maximum point $p$. There $DH(p) = q$. So $DH$ is onto. It is one to one, because for $p \ne r$
$$ (DH(p) - DH(r)) \cdot (p - r) = \int_0^1 (p - r) \cdot D^2H(r + s(p - r))(p - r) \, ds > 0 . $$
The matrix $D^2H$ is invertible, so the inverse $P$ is of class $C^1$ (@thm:inverse-function). Now $L(q) = P(q) \cdot q - H(P(q))$. We differentiate:
$$ L_{q_i} = P_i + \sum_k \big( q_k - H_{p_k}(P) \big) \frac{\partial P_k}{\partial q_i} = P_i , $$
since $DH(P(q)) = q$. So $DL = P$, $L$ is of class $C^2$, and $D^2L(q) = D^2H(P(q))^{-1}$, which is positive definite again. So $L$ is convex. It is superlinear, since $L(q) \ge M|q| - \max_{|p| = M} H(p)$ for each $M > 0$. Therefore $p \cdot q - L(q)$ has a maximum in $q$ for fixed $p$. There $p = DL(q) = P(q)$, so $q = DH(p)$, and the value is $p \cdot q - (p \cdot q - H(p)) = H(p)$. Part 2 holds with $q = DH(p)$ (@prop:ext-convex-tangent), since $H$ is convex.
:::

::: solution exr:phj-ellipse
Let $\gamma = (a\cos\theta, b\sin\theta)$ and $w = \sqrt{a^2\sin^2\theta + b^2\cos^2\theta}$, the length of $\gamma'$. The inward unit normal is $-\frac1w (b\cos\theta, a\sin\theta)$, and the curvature is $\frac{ab}{w^3}$. So the focal point is
$$ \gamma - \frac{w^2}{ab}(b\cos\theta, a\sin\theta) = \Big( \frac{a^2 - w^2}{a}\cos\theta , \; \frac{b^2 - w^2}{b}\sin\theta \Big) = \Big( \frac{a^2 - b^2}{a}\cos^3\theta , \; -\frac{a^2 - b^2}{b}\sin^3\theta \Big) . $$
It satisfies $(aX)^{2/3} + (bY)^{2/3} = (a^2 - b^2)^{2/3}$. The distance to the curve along the normal is $\frac{w^3}{ab}$. It is smallest where $\sin\theta = 0$, with the value $\frac{b^2}{a}$. So the first focal points are $\big( {\pm\frac{a^2 - b^2}{a}}, 0 \big)$. For $a = 2$ and $b = 1$ the distance is $\frac12$, and the points are $(\pm\frac32, 0)$, the ends of the thick segment.
:::

::: solution exr:phj-lipschitz-slope
1. For each $y$ the value $tL(\frac{x - y}{t}) + g(y)$ is at most the one with $g_1$. So the minima have the same order.
2. Let $r = |x - y| > 0$ and $y' = y + \lambda(x - y)$ with $0 < \lambda < 1$. Then $|x - y'| = (1 - \lambda)r$ and $g(y') \le g(y) + K\lambda r$. Since $y$ is a minimum point,
$$ \frac{r^2}{2t} + g(y) \le \frac{(1 - \lambda)^2r^2}{2t} + g(y) + K\lambda r . $$
So $(2\lambda - \lambda^2)\frac{r^2}{2t} \le K\lambda r$. We divide by $\lambda r$ and let $\lambda \to 0$. This gives $\frac rt \le K$.
:::

::: solution exr:phj-steps
1. For $m = 1$ this is the definition. Assume it for $m - 1$ steps. By @eq:phj-steps with $s = t - \frac tm$ we get $u(x, t) = \min_{y_{m-1}} \big\{ \frac tm L\big( \frac mt (x - y_{m-1}) \big) + u(y_{m-1}, s) \big\}$. For $u(y_{m-1}, s)$ we insert the formula with $m - 1$ steps, whose length is $\frac{s}{m - 1} = \frac tm$.
2. In one step $u(0, 1) = \min_y \{ (y^2 - 1)^2 + 2|y| \}$. For $r = |y| \le 1$ the value is $1 + 2r(1 - r) + r^4 \ge 1$, and for $r \ge 1$ it is at least $2$. So $u(0, 1) = 1$, at $y = 0$. With two steps we go from $y_0 = 0$ to $y_1 = \frac12$ and back to $0$. The velocities are $1$ and $-1$, with $L = 0$, and $g(0) = 0$. So the value is $0$, and it cannot be less, since $L$ and $g$ are not negative. The mean velocity of this path is $0$, and $L(0) = 1 > \frac12 L(1) + \frac12 L(-1)$. For a convex $L$ a turn never helps.
:::

::: solution exr:phj-stability
Let $c = \sup |g - g_1|$, and assume that it is finite. Then $g \le g_1 + c$. The formula with $g_1 + c$ gives $v + c$. By part 1 of @exr:phj-lipschitz-slope, whose proof works for every $H$ here, $u \le v + c$. We exchange $g$ and $g_1$ and get $|u - v| \le c$.

Let $H$ be of class $C^2$ and uniformly convex. The data are the bounded Lipschitz functions $g$ with the distance $\sup |g - g_1|$. The solutions are the Lipschitz functions that are bounded at $t = 0$ and have the properties 2 and 3 of @thm:phj-unique. Their distance is $\sup |u - v|$ over $\mathbb{R}^n \times [0, \infty)$, which is finite by the bound. For each $g$ there is exactly one solution, and it depends continuously on $g$ by the bound.
:::

::: solution exr:phj-semiconcave-data
Let $y$ be a minimum point for $u(x, t)$. For $x + z$ we use $y + z$, and for $x - z$ we use $y - z$. All three velocities are $\frac{x - y}{t}$, so the terms with $L$ cancel:
$$ u(x + z, t) - 2u(x, t) + u(x - z, t) \le g(y + z) - 2g(y) + g(y - z) \le C|z|^2 . $$
No upper bound for $L$ is needed, so $H$ need not be uniformly convex. In @prop:phj-semiconcave all three paths start at the same $y$, and the convexity of $H$ gives the bound.
:::

::: solution exr:phj-oscillator
The equations are $x' = p$ and $p' = -x$. With $x(0) = \xi$ and $p(0) = g'(\xi) = 0$ we get $x = \xi\cos t$ and $p = -\xi\sin t$. The value satisfies $z' = p^2 - H = \frac12 (p^2 - x^2) = -\frac12 \xi^2\cos 2t$, so $z = -\frac14 \xi^2\sin 2t = -\frac12 \xi^2\sin t\cos t$. With $\xi = \frac{x}{\cos t}$ this is
$$ u(x, t) = -\tfrac12 x^2\tan t . $$
Check: $u_t = -\frac{x^2}{2\cos^2 t}$ and $\frac12 (u_x^2 + x^2) = \frac12 x^2(\tan^2 t + 1) = \frac{x^2}{2\cos^2 t}$. At $t = \frac\pi2$ all characteristics meet at $x = 0$, and $u(x, t) \to -\infty$ for each $x \ne 0$. The smooth solution ends for all $x$ at the same time.
:::

::: solution exr:phj-many-solutions
1. $u_m(x, t) = \min(0, m|x| - m^2t)$. Where it is negative and $x \ne 0$, we have $u_t = -m^2$ and $u_x = \pm m$. Where $|x| > mt$ it is $0$. The other points lie on three half-lines. It is Lipschitz with $u_m(x, 0) = 0$.
2. Almost everywhere $u_t = -(u_x)^2 \le 0$. By Fubini's theorem, for almost every $x$ this holds for almost every $t$. For such an $x$ the Lipschitz function $u(x, \cdot)$ is the integral of its derivative (@thm:ldiff-ftc), so $u(x, t) \le u(x, 0) = 0$. These $x$ are dense and $u$ is continuous, so $u \le 0$ everywhere.
:::

::: solution exr:phj-hamilton1828
1. If $\nu = \nabla V$ with $V \in C^2$, then $D\nu = D^2V$ is symmetric. If $D\nu$ is symmetric, then $\nu$ is a closed field on a ball, and @thm:poincare-lemma gives a potential $V$. It is of class $C^2$, since its gradient is of class $C^1$. Then $|\nabla V| = |\nu| = 1$. By @prop:phj-characteristics with $F = \frac12 (|p|^2 - 1)$ the characteristics satisfy $x' = p$ and $p' = 0$. So they are the lines in the direction $\nu(x)$, and $\nu$ is constant along each of them.
2. Let $w(x) \in S$ be the point of reflection of the ray that reaches $x$. We assume that $w$ is of class $C^1$. Then $V(x) = |w - O| + |x - w|$, with $e = \frac{w - O}{|w - O|}$ and $e' = \frac{x - w}{|x - w|}$. For a vector $h$ let $\dot w = Dw(x)h$, which is tangent to $S$. The derivative of $V$ in the direction $h$ is
$$ e \cdot \dot w + e' \cdot (h - \dot w) = e' \cdot h + (e - e') \cdot \dot w = e' \cdot h , $$
because $e - e'$ is normal to $S$. So $\nabla V = e'$.
3. The statement to look for is that the reflected rays cut the surfaces $V = \text{constant}$ at right angles. Compare the way in which Hamilton derives it with part 2.
:::

::: solution exr:phj-hopf1965
1. The gradient in $x$ is $p$ and the derivative in $t$ is $-H(p)$.
2. For all $y$ and $p$ we have $tL(\frac{x - y}{t}) \ge p \cdot (x - y) - tH(p)$ and $g(y) \ge p \cdot y - G(p)$. The sum is $\ge p \cdot x - G(p) - tH(p)$. So the Hopf-Lax value is at least the right side for each $p$. Now let $y$ be a minimum point, $q = \frac{x - y}{t}$ and $p = \nabla g(y)$. Since $g$ is convex, $g(r) \ge g(y) + p \cdot (r - y)$ for all $r$, so $G(p) = p \cdot y - g(y)$. We claim that $L(q) + H(p) = p \cdot q$. Let $q'$ be a vector and let $0 < \lambda < 1$. For the point $y - \lambda t(q' - q)$ the velocity is $q + \lambda(q' - q)$. The minimum at $y$ and the convexity of $L$ give
$$ \lambda t \big( L(q') - L(q) \big) \ge tL(q + \lambda(q' - q)) - tL(q) \ge g(y) - g\big( y - \lambda t(q' - q) \big) . $$
We divide by $\lambda t$ and let $\lambda \to 0$: $L(q') - L(q) \ge p \cdot (q' - q)$. So $p \cdot q - L(q)$ is the maximum of $p \cdot q' - L(q')$, which is $H(p)$. With this $p$ both inequalities are equalities.
3. The point to look for is that the formula gives a solution at almost every point, although $H$ is not convex. The main step is short. Let $u$ be differentiable at $(x, t)$, and let $p$ be a maximum point there. The function $p \cdot x' - G(p) - t'H(p)$ is at most $u(x', t')$, with equality at $(x, t)$. So both have the same derivatives there, that is $\nabla u = p$ and $u_t = -H(p)$.
:::

::: solution exr:phj-points
The program `Distance` in `examples/N9/hopflax/hopflax.go` gives these numbers.

| $h$ | largest error | error divided by $h \lvert\log h\rvert$ | rounds |
| --- | --- | --- | --- |
| $\frac{1}{20}$ | $0.0341$ | $0.228$ | $3$ |
| $\frac{1}{40}$ | $0.0221$ | $0.239$ | $3$ |
| $\frac{1}{80}$ | $0.0136$ | $0.249$ | $3$ |
| $\frac{1}{160}$ | $0.0082$ | $0.258$ | $3$ |

The error is a little larger than a multiple of $h$, as for one source. The number of rounds does not grow, and the last round only confirms that nothing changes. The error is largest on the lower edge near $x_1 = 0.54$, far from the sources and close to the line on which two of them are at the same distance.
:::

::: solution exr:phj-lean
The square of the norm of $p - q$ is not negative, and `norm_sub_sq_real` expands it.

```lean
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith

theorem young_half {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (p q : E) : inner ℝ p q ≤ ‖p‖ ^ 2 / 2 + ‖q‖ ^ 2 / 2 := by
  have h := norm_sub_sq_real p q
  linarith [sq_nonneg ‖p - q‖]
```
:::
