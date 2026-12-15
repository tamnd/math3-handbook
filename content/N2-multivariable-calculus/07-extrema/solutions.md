---
title: Solutions
---

## Check yourself

::: answer chk:ext-critical
1. $\nabla f = (2x + y, \ x + 2y - 3)$. The first equation gives $y = -2x$, and the second becomes $x - 4x - 3 = 0$. So $x = -1$ and $y = 2$, and $f(-1, 2) = 1 - 2 + 4 - 6 = -3$.
2. The function is differentiable on the open set $\mathbb{R}^2$, and its gradient $(2, -1)$ is never zero. By @thm:fermat-rn it has no local extremum.
:::

::: answer chk:ext-quadratic
1. $D = 10 - 9 = 1 > 0$ and $a = 2 > 0$: positive definite.
2. $D = 4 - 4 = 0$: positive semidefinite and not definite. The form is $h^2 + 4hk + 4k^2 = (h + 2k)^2$, which is 0 at $(2, -1)$.
3. $D = -1 < 0$: indefinite. The form is $2hk$, which is $2$ at $(1, 1)$ and $-2$ at $(1, -1)$.
:::

::: answer chk:ext-second-test
1. The Hessian matrix is $\begin{bmatrix} 2 & 4 \\ 4 & 2 \end{bmatrix}$, with $D = 4 - 16 = -12 < 0$. The origin is a saddle point.
2. $\nabla f = (4x^3, 2y)$ is zero at the origin, and $H_f(\mathbf{0}) = \operatorname{diag}(0, 2)$, so $D = 0$. The test is silent, but $f \ge 0 = f(\mathbf{0})$, with equality only at the origin. So $f$ has a strict minimum there.
:::

::: answer chk:ext-saddle
1. The gradient $(4x^3, -4y^3)$ is zero at the origin. On the $x$-axis $f = x^4 > 0$ for $x \ne 0$, and on the $y$-axis $f = -y^4 < 0$ for $y \ne 0$. So each ball around the origin holds larger and smaller values than $f(\mathbf{0}) = 0$.
2. The gradient $(3x^2, 2y)$ is zero at the origin. On the $x$-axis $f = x^3$, which takes both signs near 0. So the origin is a saddle point. The Hessian matrix there is $\operatorname{diag}(0, 2)$, since $f_{xx} = 6x$, $f_{xy} = 0$ and $f_{yy} = 2$.
:::

::: answer chk:ext-compact
1. The gradient $(1, 1)$ is never zero, so both extrema lie on the circle. There $f = \cos\theta + \sin\theta = \sqrt2 \sin(\theta + \pi/4)$. The largest value is $\sqrt2$, at $(1/\sqrt2, 1/\sqrt2)$, and the smallest is $-\sqrt2$, at $(-1/\sqrt2, -1/\sqrt2)$.
2. No: $f(0, y) = -y^2$ tends to $-\infty$. Yes for the second: $x^2 + y^2 - 10x = \lVert (x, y) - (5, 0) \rVert^2 - 25$, and $\lVert (x, y) - (5, 0) \rVert \ge \lVert (x, y) \rVert - 5$, which tends to $\infty$.
:::

::: answer chk:ext-least-squares
$E'(c) = 2\sum_{i=1}^{m} (c - y_i)$ is zero for $c = \bar y = (y_1 + \dots + y_m)/m$, and $E'' = 2m > 0$. So the mean $\bar y$ makes $E$ least. Here $A$ is the $m \times 1$ matrix of ones and $\mathbf{b} = (y_1, \dots, y_m)$. The normal equation $A^{\mathsf T}A c = A^{\mathsf T}\mathbf{b}$ reads $mc = y_1 + \dots + y_m$.
:::

::: answer chk:ext-convex
1. The Hessian matrix $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ is constant and positive definite, so $f$ is strictly convex by @prop:ext-convex-hessian. By @thm:convex-critical-global, $(-1, 2)$ is the global minimum point, and the only one. The least value is $-3$.
2. Here $A = \operatorname{diag}(1, 4)$, so $\lambda_{\max} = 4$, and the method converges from every start exactly for $0 < t < \tfrac12$.
:::

## Exercises

::: solution exr:ext-critical-practice
1. The only critical point is $(-1, 2)$, by @chk:ext-critical. The Hessian matrix $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ has $D = 3 > 0$ and $f_{xx} = 2 > 0$: a strict local minimum, with the value $-3$.
2. $\nabla f = (3x^2 - 3y, \ 3y^2 - 3x)$. So $y = x^2$, and then $x = y^2 = x^4$, which gives $x = 0$ or $x = 1$. The critical points are $(0, 0)$ and $(1, 1)$. The Hessian matrix is $\begin{bmatrix} 6x & -3 \\ -3 & 6y \end{bmatrix}$. At $(0, 0)$, $D = -9 < 0$: a saddle point. At $(1, 1)$, $D = 36 - 9 = 27 > 0$ and $f_{xx} = 6 > 0$: a strict local minimum, with the value $1 + 1 - 3 = -1$.
3. $\nabla f = (3x^2 - 12, \ 2y + 4)$, which is zero at $(2, -2)$ and $(-2, -2)$. The Hessian matrix is $\operatorname{diag}(6x, 2)$. At $(2, -2)$, $D = 24 > 0$ and $f_{xx} = 12 > 0$: a strict local minimum, with the value $8 - 24 + 4 - 8 = -20$. At $(-2, -2)$, $D = -24 < 0$: a saddle point, with the value 12.
:::

::: solution exr:ext-definiteness-practice
1. $D = 6 - 1 = 5 > 0$ and $a = 3 > 0$: positive definite.
2. $D = 5 - 4 = 1 > 0$ and $a = -1 < 0$: negative definite.
3. $D = 4 - 9 = -5 < 0$: indefinite.
4. The leading minors are $2$, $4 - 1 = 3$ and $2(4 - 1) - 1(2 - 1) + 1(1 - 2) = 4$, all positive: positive definite. Indeed the matrix is $I + J$, where $J$ has all entries 1, and its eigenvalues are $4, 1, 1$.
:::

::: solution exr:ext-compact-practice
1. The gradient $(2x - 2, 2y)$ is zero at $(1, 0)$, inside the disc, where $f = -1$. On the circle $x = 2\cos\theta$, $y = 2\sin\theta$ we get $f = 4 - 4\cos\theta$, which runs from 0 at $(2, 0)$ to 8 at $(-2, 0)$. So the minimum is $-1$ at $(1, 0)$, and the maximum is 8 at $(-2, 0)$.
2. The gradient $(1, 2)$ is never zero. On the circle, $f = (1, 2) \cdot (x, y) \le \sqrt5$ by the Cauchy-Schwarz inequality, with equality at $(1, 2)/\sqrt5$. In the same way $f \ge -\sqrt5$, with equality at $-(1, 2)/\sqrt5$. These are the maximum and the minimum.
:::

::: solution exr:ext-convex-practice
1. The Hessian matrix $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ is positive definite: strictly convex.
2. The Hessian matrix $e^{x + y} \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$ is positive semidefinite: convex. It is not strictly convex, since it is constant on each line $x + y = s$.
3. Not convex: on the $y$-axis it is $-y^2$, which is not convex.
4. Convex, by the triangle inequality, as in @sec:ext-convex. It is not strictly convex: on the ray of the points $(s, 0)$ with $s \ge 0$ it equals $s$, so the chord from $(0, 0)$ to $(2, 0)$ meets the graph at $(1, 0)$. It is not differentiable at the origin, so the Hessian test does not apply there.
:::

::: solution exr:ext-descent-practice
1. $\nabla f = (2x, 6y)$. The first step gives $(1 - 0.2, \ 1 - 0.6) = (0.8, 0.4)$, and the second gives $(0.8 \cdot 0.8, \ 0.4 \cdot 0.4) = (0.64, 0.16)$.
2. The coordinates are multiplied by $1 - 2t$ and $1 - 6t$. Both factors lie in $(-1, 1)$ exactly when $0 < t < \tfrac13$.
3. Here $f = \tfrac12 \mathbf{x}^{\mathsf T} A \mathbf{x}$ with $A = \operatorname{diag}(2, 6)$. The best step is $t = 2/(2 + 6) = \tfrac14$, and the factor is $(6 - 2)/(6 + 2) = \tfrac12$.
:::

::: solution exr:ext-triangle
*Interior.* $f_x = y(4 - 2x - y)$ and $f_y = x(4 - x - 2y)$. Inside $T$ we have $x, y > 0$, so the critical points solve $2x + y = 4$ and $x + 2y = 4$. This gives $x = y = \tfrac43$, with $f = \tfrac{16}{9} \cdot \tfrac43 = \tfrac{64}{27}$.

*Boundary.* On the sides $x = 0$ and $y = 0$, $f = 0$. On the side $x + y = 6$, $f = xy(-2) = -2x(6 - x)$ for $0 \le x \le 6$. This is 0 at the ends and least at $x = 3$, with the value $-18$.

*Comparison.* The values are $\tfrac{64}{27}$, $0$ and $-18$. So the maximum is $\tfrac{64}{27}$, at $(\tfrac43, \tfrac43)$, and the minimum is $-18$, at $(3, 3)$.
:::

::: solution exr:ext-two-by-two-from-general
1. The eigenvalues are the roots of $\det(H - \lambda I) = (a - \lambda)(c - \lambda) - b^2 = \lambda^2 - (a + c)\lambda + (ac - b^2)$. So their product is $ac - b^2$ and their sum is $a + c$. They are real by the spectral theorem (@thm:spectral-real).
2. If $D > 0$, then $ac > b^2 \ge 0$, so $a$ and $c$ are not zero and have the same sign. Then $\lambda_1 \lambda_2 = D > 0$, so the eigenvalues have the same sign, and their sum $a + c$ has the sign of $a$. So both eigenvalues have the sign of $a$.
3. If $D > 0$ and $a > 0$, both eigenvalues are positive, so $H$ is positive definite, and @thm:second-derivative-test-rn gives a strict local minimum. If $D > 0$ and $a < 0$, both are negative, and we get a strict local maximum. If $D < 0$, then $\lambda_1 \lambda_2 < 0$, so the eigenvalues have opposite signs, $H$ is indefinite, and there is no extremum.
:::

::: solution exr:ext-degenerate
1. $\nabla f = (2xy^2, 2x^2y)$ and $H_f(\mathbf{0}) = 0$. Since $x^2y^2 \ge 0 = f(\mathbf{0})$, the origin is a local minimum. It is not strict, since $f = 0$ on both axes.
2. $\nabla f = (4x^3 - 8x, 4y^3)$ and $H_f(\mathbf{0}) = \operatorname{diag}(-8, 0)$. On the $x$-axis $f = x^2(x^2 - 4) < 0$ for $0 < |x| < 2$, and on the $y$-axis $f = y^4 > 0$ for $y \ne 0$. A saddle point.
3. $H_f(\mathbf{0}) = \begin{bmatrix} 2 & 2 \\ 2 & 2 \end{bmatrix}$. The function is $\ge 0$, and it is 0 only when $y = 0$ and $x + y = 0$, that is at the origin. A strict local minimum.
4. $\nabla f = (3x^2, 3y^2)$ and $H_f(\mathbf{0}) = 0$. On the $x$-axis $f = x^3$, which takes both signs. A saddle point.
:::

::: solution exr:ext-descent-quadratic
1. Since $A\mathbf{x}^* = \mathbf{b}$, $\nabla f(\mathbf{x}) = A\mathbf{x} - \mathbf{b} = A(\mathbf{x} - \mathbf{x}^*)$. So $\mathbf{x}_{k+1} - \mathbf{x}^* = \mathbf{x}_k - \mathbf{x}^* - tA(\mathbf{x}_k - \mathbf{x}^*) = (I - tA)(\mathbf{x}_k - \mathbf{x}^*)$.
2. Write $\mathbf{x}_k - \mathbf{x}^*$ in an orthonormal basis of eigenvectors of $A$. At each step the coordinate along an eigenvector with the eigenvalue $\lambda$ is multiplied by $1 - t\lambda$. All coordinates tend to 0 from every start exactly when $|1 - t\lambda| < 1$ for each eigenvalue. Since $\lambda > 0$ and $t > 0$, $1 - t\lambda < 1$ always, and $1 - t\lambda > -1$ means $t < 2/\lambda$. The strongest condition is $t < 2/\lambda_{\max}$. If $t \ge 2/\lambda_{\max}$, a start $\mathbf{x}^* + \mathbf{q}$, with $\mathbf{q}$ an eigenvector of $\lambda_{\max}$, has the factor $1 - t\lambda_{\max} \le -1$ at each step, and the error does not tend to 0.
3. The eigenvalues are 2 and 8, so the method converges for $0 < t < \tfrac14$. The best step is $t = 2/10 = \tfrac15$, and the factor is $(8 - 2)/(8 + 2) = \tfrac35$. The error falls by $10^{-6}$ when $(3/5)^k \le 10^{-6}$, that is $k \ge 6\ln 10 / \ln(5/3) \approx 27.05$, so after 28 steps.
:::

::: solution exr:ext-hessian-necessary
1. By @thm:fermat-rn, $\nabla f(\mathbf{a}) = \mathbf{0}$. Let $\mathbf{h} \in \mathbb{R}^n$, and put $\varphi(t) = f(\mathbf{a} + t\mathbf{h})$ for small $|t|$. Then $\varphi$ has a local minimum at 0, with $\varphi'(0) = 0$ and $\varphi''(0) = \mathbf{h}^{\mathsf T} H_f(\mathbf{a}) \mathbf{h}$ by @eq:hder-second-along-segment. If $\varphi''(0) < 0$, the test of N1 (@thm:second-derivative-test) gives a strict local maximum at 0, so $\varphi(t) < \varphi(0)$ for small $t \ne 0$. This contradicts the minimum. So $\mathbf{h}^{\mathsf T} H_f(\mathbf{a}) \mathbf{h} \ge 0$ for each $\mathbf{h}$.
2. For $x^2 + y^3$, $\nabla f = (2x, 3y^2)$ is zero at the origin, and $H_f(\mathbf{0}) = \operatorname{diag}(2, 0)$ is positive semidefinite. But $f(0, y) = y^3 < 0$ for $y < 0$, so the origin is not a local minimum.
:::

::: solution exr:ext-distance-lines
1. The squared distance between $t(1, 1, 0)$ and $(1, s, s)$ is
$$ g(s, t) = (t - 1)^2 + (t - s)^2 + s^2 . $$
Then $g_t = 2(t - 1) + 2(t - s)$ and $g_s = -2(t - s) + 2s$. Setting them to zero gives $2t - s = 1$ and $t = 2s$, so $s = \tfrac13$ and $t = \tfrac23$. The least squared distance is $g = \tfrac19 + \tfrac19 + \tfrac19 = \tfrac13$, and the least distance is $1/\sqrt3$.
2. The nearest points are $P = (\tfrac23, \tfrac23, 0)$ and $Q = (1, \tfrac13, \tfrac13)$, and $Q - P = (\tfrac13, -\tfrac13, \tfrac13)$. Its dot products with $(1, 1, 0)$ and $(0, 1, 1)$ are both 0. This is no accident: $g_t = -2(Q - P) \cdot (1, 1, 0)$ and $g_s = 2(Q - P) \cdot (0, 1, 1)$, so the equations of the critical point say exactly that $Q - P$ is orthogonal to both lines.
3. The function $g$ is a polynomial of degree two with the constant Hessian matrix $\begin{bmatrix} 4 & -2 \\ -2 & 4 \end{bmatrix}$, in the variables $(s, t)$. It is positive definite, so $g$ is strictly convex by @prop:ext-convex-hessian, and its critical point is the global minimum by @thm:convex-critical-global.
:::

::: solution exr:ext-second-test-full
1. By the Cauchy-Schwarz inequality and @prop:operator-norm-bound, $|\mathbf{h}^{\mathsf T} B \mathbf{h}| = |\mathbf{h} \cdot B\mathbf{h}| \le \lVert \mathbf{h} \rVert \, \lVert B\mathbf{h} \rVert \le \lVert B \rVert_F \lVert \mathbf{h} \rVert^2$.
2. The second partial derivatives of $f$ are continuous at $\mathbf{a}$, so each entry of $H_f(\mathbf{c}) - H$ tends to 0 as $\mathbf{c} \to \mathbf{a}$, and so does $\lVert H_f(\mathbf{c}) - H \rVert_F$. Choose $\delta > 0$ with $B(\mathbf{a}, \delta) \subseteq U$ and $\lVert H_f(\mathbf{c}) - H \rVert_F \le \tfrac{m}{2}$ for $\mathbf{c} \in B(\mathbf{a}, \delta)$. By part 1,
$$ \mathbf{h}^{\mathsf T} H_f(\mathbf{c}) \mathbf{h} = \mathbf{h}^{\mathsf T} H \mathbf{h} + \mathbf{h}^{\mathsf T} \big(H_f(\mathbf{c}) - H\big) \mathbf{h} \ge m \lVert \mathbf{h} \rVert^2 - \tfrac{m}{2} \lVert \mathbf{h} \rVert^2 = \tfrac{m}{2} \lVert \mathbf{h} \rVert^2 . $$
3. Let $\lVert \mathbf{h} \rVert < \delta$. The ball is convex, so the segment $[\mathbf{a}, \mathbf{a} + \mathbf{h}]$ lies in it. By @eq:hder-taylor-lagrange and $\nabla f(\mathbf{a}) = \mathbf{0}$, $f(\mathbf{a} + \mathbf{h}) - f(\mathbf{a}) = \tfrac12 \mathbf{h}^{\mathsf T} H_f(\mathbf{c}) \mathbf{h}$ for a point $\mathbf{c}$ of the segment, and part 2 gives at least $\tfrac{m}{4} \lVert \mathbf{h} \rVert^2$.
4. We may take $\lVert \mathbf{u} \rVert = 1$. Put $q = \mathbf{u}^{\mathsf T} H \mathbf{u} > 0$, and choose $\delta$ with $\lVert H_f(\mathbf{c}) - H \rVert_F \le q/2$ on $B(\mathbf{a}, \delta)$. For $0 < |t| < \delta$, the Lagrange form gives a point $\mathbf{c}$ between $\mathbf{a}$ and $\mathbf{a} + t\mathbf{u}$ with
$$ f(\mathbf{a} + t\mathbf{u}) - f(\mathbf{a}) = \tfrac12 t^2 \, \mathbf{u}^{\mathsf T} H_f(\mathbf{c}) \mathbf{u} \ge \tfrac12 t^2 \big(q - \tfrac{q}{2}\big) = \tfrac14 q t^2 > 0 . $$
5. Part 2 says that $H_f(\mathbf{c})$ is positive definite at each point $\mathbf{c}$ of the ball $B(\mathbf{a}, \delta)$. The ball is open and convex, so $f$ is strictly convex on it by @prop:ext-convex-hessian. Then @thm:convex-critical-global shows again that $\mathbf{a}$ is the only minimum point of $f$ on the ball.
:::

::: solution exr:ext-least-squares-line
1. $\partial E/\partial c = 2\sum (c + dt_i - y_i)$ and $\partial E/\partial d = 2\sum t_i (c + dt_i - y_i)$. Setting them to zero gives
$$ 4c + 6d = 9, \qquad 6c + 14d = 18 , $$
since $\sum t_i = 6$, $\sum t_i^2 = 14$, $\sum y_i = 9$ and $\sum t_i y_i = 0 + 2 + 4 + 12 = 18$. For the matrix $A$ with the rows $(1, t_i)$, $A^{\mathsf T}A = \begin{bmatrix} 4 & 6 \\ 6 & 14 \end{bmatrix}$ and $A^{\mathsf T}\mathbf{y} = (9, 18)$. These are the same equations.
2. From the first equation $c = (9 - 6d)/4$. The second becomes $13.5 - 9d + 14d = 18$, so $d = 0.9$ and $c = 0.9$. The line is $y = 0.9 + 0.9t$. The errors $y_i - (0.9 + 0.9t_i)$ are $0.1$, $0.2$, $-0.7$ and $0.4$, and the least value is $E = 0.01 + 0.04 + 0.49 + 0.16 = 0.7$.
3. The Hessian matrix of $E$ is $2A^{\mathsf T}A = \begin{bmatrix} 8 & 12 \\ 12 & 28 \end{bmatrix}$, with $D = 224 - 144 = 80 > 0$ and $E_{cc} = 8 > 0$. So the point is a strict local minimum. It is the global minimum by @prop:least-squares-minimum, or because $E$ is convex (@thm:convex-critical-global).
4. Here $\bar t = 1.5$ and $\bar y = 2.25$. Then $\sum (t_i - \bar t)(y_i - \bar y) = \sum t_i y_i - 4\bar t \bar y = 18 - 13.5 = 4.5$ and $\sum (t_i - \bar t)^2 = 14 - 9 = 5$. The formulas of @prop:regression-line give $\hat d = 4.5/5 = 0.9$ and $\hat c = 2.25 - 0.9 \cdot 1.5 = 0.9$, as before.
:::

::: solution exr:ext-one-critical-point
1. $f_x = 2x + 3y^2(1 + x)^2$ and $f_y = 2y(1 + x)^3$. The second is zero when $y = 0$ or $x = -1$. If $y = 0$, then $f_x = 2x = 0$ gives the origin. If $x = -1$, then $f_x = -2 \ne 0$. So the origin is the only critical point. There $f_{xx} = 2 + 6y^2(1 + x) = 2$, $f_{xy} = 6y(1 + x)^2 = 0$ and $f_{yy} = 2(1 + x)^3 = 2$. So $D = 4 > 0$ and $f_{xx} > 0$: a strict local minimum, with the value 0.
2. $f(-2, 3) = 4 + 9 \cdot (-1) = -5 < 0 = f(0, 0)$.
3. Suppose that $g(b) \le g(c)$ for some $b > c$. Since $c$ is a strict local minimum, there is an $s \in (c, b)$ with $g(s) > g(c)$. On $[c, b]$, $g$ takes a largest value (@thm:extreme-value), which is at least $g(s)$. So it is larger than $g(c)$ and than $g(b)$, and it is taken at a point of $(c, b)$. There $g$ has a local maximum, so $g' = 0$ by @thm:fermat-extremum. This is a second critical point, a contradiction. The case $b < c$ is the same. In the plane the argument breaks down, because a point with a smaller value can be reached along a path that goes around the hill, and no single interval has to cross it. Here $f(-1, y) = 1$ for all $y$, so $f$ is not coercive, and @exr:ext-mountain-pass does not apply.
:::

::: solution exr:ext-strongly-convex
1. Put $\mathbf{h} = \mathbf{y} - \mathbf{x}$. By @eq:hder-taylor-lagrange there is a point $\mathbf{c}$ of the segment with $f(\mathbf{y}) = f(\mathbf{x}) + \nabla f(\mathbf{x}) \cdot \mathbf{h} + \tfrac12 \mathbf{h}^{\mathsf T} H_f(\mathbf{c}) \mathbf{h}$, and the last term is at least $\tfrac{m}{2} \lVert \mathbf{h} \rVert^2$.
2. Part 1 with $\mathbf{x} = \mathbf{0}$ and the Cauchy-Schwarz inequality give $f(\mathbf{y}) \ge f(\mathbf{0}) - \lVert \nabla f(\mathbf{0}) \rVert \, \lVert \mathbf{y} \rVert + \tfrac{m}{2} \lVert \mathbf{y} \rVert^2$, which tends to $\infty$. So $f$ is coercive, and it has a minimum point by @prop:ext-coercive-min. The Hessian matrix is positive definite everywhere, so $f$ is strictly convex (@prop:ext-convex-hessian), and the minimum point is unique by @thm:convex-critical-global.
3. Put $d = \lVert \mathbf{x} - \mathbf{x}^* \rVert$. Part 1 at $\mathbf{x}^*$, where $\nabla f = \mathbf{0}$, gives $f(\mathbf{x}) \ge f(\mathbf{x}^*) + \tfrac{m}{2} d^2$. Part 1 at $\mathbf{x}$ gives $f(\mathbf{x}^*) \ge f(\mathbf{x}) + \nabla f(\mathbf{x}) \cdot (\mathbf{x}^* - \mathbf{x}) + \tfrac{m}{2} d^2$. Add the two inequalities: $0 \ge \nabla f(\mathbf{x}) \cdot (\mathbf{x}^* - \mathbf{x}) + m d^2 \ge -\lVert \nabla f(\mathbf{x}) \rVert d + m d^2$. For $d > 0$, divide by $d$.
4. At the origin the Hessian matrix $\operatorname{diag}(12x^2, 12y^2)$ is zero, so $\mathbf{h}^{\mathsf T} H_f(\mathbf{0}) \mathbf{h} = 0 < m\lVert \mathbf{h} \rVert^2$ for each $m > 0$ and $\mathbf{h} \ne \mathbf{0}$. At $\mathbf{x} = (s, 0)$ we have $\nabla f = (4s^3, 0)$ and $\mathbf{x}^* = \mathbf{0}$. The bound $|s| \le 4|s|^3/m$ fails for $0 < |s| < \sqrt{m}/2$. So near the origin the gradient is much smaller than the distance to the minimum point.
:::

::: solution exr:ext-mountain-pass
1. A strict local minimum gives an $r_0 > 0$ with $f(\mathbf{x}) > f(\mathbf{p})$ for $0 < \lVert \mathbf{x} - \mathbf{p} \rVert \le r_0$; take $r < \min(r_0, \lVert \mathbf{q} - \mathbf{p} \rVert)$. For $\boldsymbol{\gamma} \in \Gamma$, the continuous function $s \mapsto \lVert \boldsymbol{\gamma}(s) - \mathbf{p} \rVert$ is 0 at $s = 0$ and larger than $r$ at $s = 1$. By the intermediate value theorem it equals $r$ somewhere. The sphere $S_r$ of radius $r$ around $\mathbf{p}$ is compact, so $f$ takes a least value $\mu$ on it, and $\mu > f(\mathbf{p})$. So $\max f \circ \boldsymbol{\gamma} \ge \mu$ for each path, and $c \ge \mu > f(\mathbf{p})$. The same argument around $\mathbf{q}$ gives $c > f(\mathbf{q})$. The segment from $\mathbf{p}$ to $\mathbf{q}$ is a path, so $c$ is finite.
2. The set $K$ is closed, as the preimage of $(-\infty, c + 1]$ under a continuous function (@prop:top-preimages). Since $f$ is coercive, there is an $R$ with $f > c + 1$ outside $B(\mathbf{0}, R)$, so $K$ is bounded. By @thm:heine-borel it is compact. A path with $\max f \circ \boldsymbol{\gamma} \le c + 1$ has all its points in $K$, by the definition of $K$.
3. If not, there are points $\mathbf{x}_k$ with $|f(\mathbf{x}_k) - c| \le 1/k$ and $\lVert \nabla f(\mathbf{x}_k) \rVert < 1/k$. They lie in $K$, so by @thm:bolzano-weierstrass-rn a subsequence tends to a point $\bar{\mathbf{x}}$. By continuity, $f(\bar{\mathbf{x}}) = c$ and $\nabla f(\bar{\mathbf{x}}) = \mathbf{0}$, against the assumption. We may also take $\varepsilon \le 1$ and $c - \varepsilon > \max\big(f(\mathbf{p}), f(\mathbf{q})\big)$.
4. Let $G$ bound $\lVert \nabla f \rVert$ on $K$, and let $K'$ be the set of the points at distance at most 1 from $K$. It is compact, so $\nabla f$ is uniformly continuous on it. Choose $\tau > 0$ with $\tau G \le 1$, and with $\lVert \nabla f(\mathbf{z}) - \nabla f(\mathbf{x}) \rVert \le \alpha/2$ whenever $\mathbf{x} \in K$, $\mathbf{z} \in K'$ and $\lVert \mathbf{z} - \mathbf{x} \rVert \le \tau G$. Also take $\tau \alpha^2 / 16 < \varepsilon/2$. Then put $\eta = \min(\varepsilon, \tau\alpha^2/2)$, and take a path $\boldsymbol{\gamma}$ with $\max f \circ \boldsymbol{\gamma} < c + \eta$. It lies in $K$.

Let $\mathbf{x}$ be a point of the path, $\mathbf{g} = \nabla f(\mathbf{x})$ and $\mathbf{y} = \mathbf{x} - \tau\rho(\mathbf{x})\mathbf{g}$. By @prop:chain-mvt-scalar there is a point $\mathbf{z}$ of the segment $[\mathbf{x}, \mathbf{y}]$ with $f(\mathbf{y}) - f(\mathbf{x}) = -\tau\rho(\mathbf{x}) \nabla f(\mathbf{z}) \cdot \mathbf{g}$. Here $\nabla f(\mathbf{z}) \cdot \mathbf{g} \ge \lVert \mathbf{g} \rVert^2 - \tfrac{\alpha}{2} \lVert \mathbf{g} \rVert \ge -\alpha^2/16$, so $f(\mathbf{y}) \le f(\mathbf{x}) + \tau\alpha^2/16$ in all cases. If $f(\mathbf{x}) \le c - \varepsilon/2$, this gives $f(\mathbf{y}) < c$. If $f(\mathbf{x}) > c - \varepsilon/2$, then $\rho(\mathbf{x}) = 1$ and $\lVert \mathbf{g} \rVert \ge \alpha$ by part 3, so $\nabla f(\mathbf{z}) \cdot \mathbf{g} \ge \lVert \mathbf{g} \rVert (\lVert \mathbf{g} \rVert - \alpha/2) \ge \alpha^2/2$. Then $f(\mathbf{y}) \le f(\mathbf{x}) - \tau\alpha^2/2 < c + \eta - \tau\alpha^2/2 \le c$.

The ends $\mathbf{p}$ and $\mathbf{q}$ have $f < c - \varepsilon$, so $\rho = 0$ there, and they stay fixed. The new path is continuous, so it lies in $\Gamma$, and its maximum is less than $c$. This contradicts the definition of $c$. So some critical point has the value $c$, and since $c > f(\mathbf{p}), f(\mathbf{q})$, it is neither $\mathbf{p}$ nor $\mathbf{q}$.
5. $\nabla f = (4x(x^2 - 1), 2y)$ is zero at $(-1, 0)$, $(0, 0)$ and $(1, 0)$. The function is $\ge 0$ and is 0 at $(\pm 1, 0)$, the two minima. It is coercive, since $f \ge y^2$ and $f \ge (x^2 - 1)^2$. Each path from $(-1, 0)$ to $(1, 0)$ crosses the $y$-axis at some $(0, y)$, where $f = 1 + y^2 \ge 1$, and the path along the $x$-axis has the maximum $f(0, 0) = 1$. So $c = 1$, the value at the origin. There $H_f = \operatorname{diag}(-4, 2)$ is indefinite, so the third critical point is a saddle point: the mountain pass.
:::
