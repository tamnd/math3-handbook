---
title: Solutions
---

## Check yourself

::: answer chk:ncvx-stationary
Here $f'(x) = 1/(1 + x^2)$ and $f''(x) = -2x/(1 + x^2)^2$. The derivative of $2x/(1 + x^2)^2$ is $2(1 - 3x^2)/(1 + x^2)^3$, so $\lvert f'' \rvert$ is largest at $x = \pm 1/\sqrt3$, with the value $(2/\sqrt3)(\frac34)^2 = 3\sqrt3/8 \approx 0.650$. So $L = 3\sqrt3/8$, and $t = 1 < 2/L \approx 3.08$. The steps are $x_{k+1} = x_k - 1/(1 + x_k^2) < x_k$, so the iterates decrease: $0$, $-1$, $-1.5$, $-1.808$, $-2.042$, and so on. A decreasing sequence that is bounded below converges, and its limit would be a critical point by @prop:ncvx-limit-points. There is none, so $x_k \to -\infty$ and there is no limit point. With $f(x_0) - f_{\inf} = \pi/2$ and $t(1 - Lt/2) = 1 - 3\sqrt3/16 \approx 0.675$, @eq:ncvx-gd-stationary gives $\min_{j < k} f'(x_j)^2 \le 2.33/k$, so some $\lvert f'(x_j) \rvert \le 1.53/\sqrt{k}$. The gradient does become small, while the iterates run away.
:::

::: answer chk:ncvx-pl
The minimizers are the points of the line $x_1 + x_2 = 2$, where $f = 0$. The Hessian has the rows $(1, 1)$ and $(1, 1)$, with the eigenvalues $2$ and $0$, and $f$ is constant along the direction $(1, -1)$, so $f$ is not strongly convex. Here $f(x) = \frac12 \lVert Ax - b \rVert^2$ with $A = (1 \;\; 1)$ and $b = 2$. The only singular value is $\sigma_1 = \sqrt2$, so $L = \mu = 2$ by @prop:ncvx-least-squares-pl. The gradient at $(3, 0)$ is $(x_1 + x_2 - 2)(1, 1) = (1, 1)$, and the step $\frac12$ gives $x_1 = (2.5, -0.5)$, on the line. The point of the line closest to $(3, 0)$ is $(3, 0) - \frac{3 + 0 - 2}{2} (1, 1) = (2.5, -0.5)$, the same point. The factor $1 - \mu/L$ is $0$, so one step reaches the minimum.
:::

::: answer chk:ncvx-saddles
The gradient is $(2x, 3y^2)$ and the Hessian is $\operatorname{diag}(2, 6y)$. At $0$ the gradient vanishes and the Hessian $\operatorname{diag}(2, 0)$ is positive semidefinite, so $0$ is second-order stationary. Since $f(0, y) = y^3 < 0$ for $y < 0$, it is not a local minimizer. On the strip the eigenvalues of the Hessian lie in $[-1, 2]$, so $L = 2$ and $t = \frac14 < 1/L$. One step maps $(x, y)$ to $(\frac12 x, y - \frac34 y^2)$. For $0 < y \le \frac16$, $y^+ = y(1 - \frac34 y)$ lies in $(0, y)$, so $y_k$ decreases to the only fixed point $0$, and the iterates converge to $0$. So every start with $0 \le y_0 \le \frac16$ converges to $0$, a set of positive area. (A start with $y_0 < 0$ has $y^+ < y$, and the iterates leave the strip downward.) The hypothesis that fails is $\lambda_{\min}(\nabla^2 f(0)) < 0$. The least eigenvalue is $0$, so $0$ is not a strict saddle, and @thm:ncvx-saddle-measure-zero does not apply.
:::

::: answer chk:ncvx-escape
The map is $g(x, y) = (x - \frac18 x, y - \frac18 (y^3 - y))$, with $Dg = I - \frac18 \nabla^2 f = \operatorname{diag}(\frac78, 1 - \frac18 (3y^2 - 1))$. At the saddle $Dg = \operatorname{diag}(\frac78, \frac98)$, with one eigenvalue above $1$. At $(0, 1)$, $Dg = \operatorname{diag}(\frac78, \frac34)$, with both eigenvalues in $(0, 1)$, so the minimizer attracts. Newton's method from $(1, 0.1)$ gives $x = 0$ after one step and $y^+ = 2y^3/(3y^2 - 1)$: first $y_1 = 0.002/(-0.97) = -0.0020618557$, then $y_2 = 1.7531 \times 10^{-8}$. The iterates rush to the saddle, the error cubed at each step. The modified method takes $y^+ = y + (y - y^3)/(1 - 3y^2)$: first $y_1 = 0.1 + 0.099/0.97 = 0.2020618557$, then $y_2 = 0.4229268106$. It moves away from the saddle toward the minimizer $(0, 1)$.
:::

::: answer chk:ncvx-hard
The first matrix gives $x^{\mathsf T} D x = (x_1 - x_2)^2 \ge 0$ for all $x$, so it is positive semidefinite and copositive. The second gives $x_1^2 - 6x_1x_2 + x_2^2$, which is $-4$ at $x = (1, 1)$, so it is not copositive. For Piyavskii's algorithm, $f(0) = f(1) = \frac12$, and the sawtooth after two evaluations is $\ell_2(x) = \max(\frac12 - 2x, \frac12 - 2(1 - x))$. By @eq:ncvx-sawtooth-min its least point is $x = \frac12$, with $\ell_2 = \frac12 - 1 = -\frac12$. The third point is $\frac12$, where $f = 0$. Now both gaps have the least value $\frac14 - \frac12 = -\frac14$ by @eq:ncvx-sawtooth-min, and the gap $0 - (-\frac14)$ is above $\varepsilon$ for any small $\varepsilon$. The method goes on, although it has found the minimizer: with $L = 2$, twice the slope of $f$, the cones lie below the graph.
:::

::: answer chk:ncvx-benign
The eigenvalues $3$, $2$ and $1$ are distinct, so by @thm:ncvx-rayleigh-landscape the critical points are $\pm e_1$, $\pm e_2$ and $\pm e_3$, with $R = 3$, $2$ and $1$. Along the great circle $\cos \theta \, e_2 + \sin \theta \, e_1$, $R = 2 + \sin^2 \theta$, with the second derivative $2$ at $0$. Toward $e_3$, $R = 2 - \sin^2 \theta$, with the second derivative $-2$. So $e_2$ is a saddle: $R$ goes up toward $e_1$ and down toward $e_3$. One step of the power method gives $Ax_0 = (3, 2, 1)/\sqrt3$, and after the normalization $x_1 = (3, 2, 1)/\sqrt{14}$. The ratio of the parts along $e_2$ and $e_1$ goes from $1$ to $\frac23$: the factor is $\lambda_2/\lambda_1 = \frac23$.
:::

## Exercises

::: solution exr:ncvx-quartic-critical
Here $f'(x) = 4x^3 - 4x = 4x(x^2 - 1)$, with the zeros $0$ and $\pm 1$, and $f''(x) = 12x^2 - 4$. At $0$, $f = 0$ and $f'' = -4$, a local maximum. At $\pm 1$, $f = -1$ and $f'' = 8$. Since $f(x) = (x^2 - 1)^2 - 1 \ge -1$, the points $\pm 1$ are the global minimizers. For $g$, $g'(x) = 12x^3 - 12x^2 = 12x^2(x - 1)$, with the zeros $0$ and $1$, and $g''(x) = 36x^2 - 24x$. At $1$, $g = -1$ and $g'' = 12$. The sign of $g'$ is negative for $x < 1$ with $x \ne 0$ and positive for $x > 1$, so $g$ decreases on $(-\infty, 1]$ and increases on $[1, \infty)$, and $1$ is the global minimizer. At $0$, $g'' = 0$, and $g$ decreases through $0$: $g(x) = x^3(3x - 4)$ is positive for small $x < 0$ and negative for small $x > 0$. So $0$ is a second-order stationary point that is neither a minimum nor a maximum.
:::

::: solution exr:ncvx-saddle-critical
1. The gradient $(x, y^3 - y)$ vanishes at $(0, 0)$ and $(0, \pm 1)$. The Hessian $\operatorname{diag}(1, 3y^2 - 1)$ is $\operatorname{diag}(1, -1)$ at the origin and $\operatorname{diag}(1, 2)$ at $(0, \pm 1)$. Since $f = \frac12 x^2 + \frac14 (y^2 - 1)^2 - \frac14$, $f \ge -\frac14$, with equality at $(0, \pm 1)$.
2. The Hessian fails to be positive semidefinite where $3y^2 - 1 < 0$, the strip $\lvert y \rvert < 1/\sqrt3$.
3. The midpoint of $(0, 1)$ and $(0, -1)$ is the origin, with $f = 0$. A convex $f$ would have $f(0) \le \frac12 (-\frac14) + \frac12 (-\frac14) = -\frac14$. So $f$ is not convex, and its set of minimizers, two points, is not convex either.
:::

::: solution exr:ncvx-pl-not-convex
1. $f''(x) = 2 + 6 \cos 2x < 0$ exactly when $\cos 2x < -\frac13$. With $\alpha = \arccos(-\frac13) \approx 1.9106$, this means $2x \in (\alpha, 2\pi - \alpha)$ up to multiples of $2\pi$. So $f'' < 0$ on the intervals $(0.9553 + k\pi, 2.1863 + k\pi)$, $k \in \mathbb{Z}$, one around each point $\pi/2 + k\pi$.
2. For $x \ne 0$, $f(x) \ge x^2 > 0 = f(0)$.
3. If $\nabla f(x) = 0$, the PL inequality gives $0 \ge \mu (f(x) - f_{\inf})$, so $f(x) = f_{\inf}$. The function $x^4 - 2x^2$ has the critical point $0$ with the value $0$, while its infimum is $-1$. So it fails the PL inequality for every $\mu > 0$.
:::

::: solution exr:ncvx-strongly-convex-pl
Fix $x$ and put $g = \nabla f(x)$. The right side of @eq:cvxf-strong-lower, $q(y) = f(x) + \langle g, y - x \rangle + \frac{\mu}{2} \lVert y - x \rVert^2$, has the gradient $g + \mu (y - x)$, which vanishes at $y = x - g/\mu$. There $q = f(x) - \lVert g \rVert^2/\mu + \lVert g \rVert^2/(2\mu) = f(x) - \lVert g \rVert^2/(2\mu)$. So $f(y) \ge q(y) \ge f(x) - \lVert g \rVert^2/(2\mu)$ for every $y$, and the infimum over $y$ gives $f_{\inf} \ge f(x) - \lVert g \rVert^2/(2\mu)$, which is @eq:ncvx-pl. For the bound on $\mu$, @eq:cvxf-sufficient-decrease gives $f_{\inf} \le f(x - \nabla f(x)/L) \le f(x) - \lVert \nabla f(x) \rVert^2/(2L)$. With the PL inequality,
$$ \frac{1}{2L} \lVert \nabla f(x) \rVert^2 \le f(x) - f_{\inf} \le \frac{1}{2\mu} \lVert \nabla f(x) \rVert^2 . $$
A function that is not constant has a point with $\nabla f(x) \ne 0$, and there $\mu \le L$. Two examples that are not strongly convex: $x^2 + 3 \sin^2 x$, which is not convex (@prop:ncvx-pl-example), and $\frac12 (x_1 + x_2 - 2)^2$, which is flat along its line of minimizers (@prop:ncvx-least-squares-pl).
:::

::: solution exr:ncvx-pl-example
Since $\lvert \sin x \rvert \le \lvert x \rvert$, $f(x) \le x^2 + 3x^2 = 4x^2$. The derivative $f'(x) = 2x + 3 \sin 2x$ is odd, so let $x \ge 0$.

1. For $0 \le x \le \pi/2$, $\sin 2x \ge 0$, so $f'(x) \ge 2x \ge x/2$.
2. For $\pi/2 \le x \le 2$, put $u = 2x - \pi \in [0, 4 - \pi]$. Then $\sin 2x = -\sin u \ge -u$, so $f'(x) \ge 2x - 3(2x - \pi) = 3\pi - 4x$. And $3\pi - 4x \ge x/2$ holds for $x \le 2\pi/3 \approx 2.094$, so on the whole range.
3. For $x \ge 2$, $f'(x) \ge 2x - 3 \ge x/2$, since $\frac32 x \ge 3$.

So $\frac12 f'(x)^2 \ge \frac12 (x/2)^2 = x^2/8 \ge f(x)/32$, and $f_{\inf} = f(0) = 0$. This is the PL inequality with $\mu = \frac{1}{32}$.
:::

::: solution exr:ncvx-rayleigh-critical
1. The derivative of $R$ along a tangent vector $d$ is $\langle 2Ax, d \rangle$, and the tangent vectors at $x$ are all $d$ with $\langle d, x \rangle = 0$. The derivative vanishes for all of them exactly when $2Ax$ is orthogonal to the plane $x^\perp$, that is, when $Ax = \lambda x$ for a number $\lambda$. Then $R(x) = x^{\mathsf T} A x = \lambda x^{\mathsf T} x = \lambda$. The constraint $h(x) = x^{\mathsf T} x - 1 = 0$ has the gradient $2x \ne 0$, so @thm:kkt-licq applies at a minimizer and gives $2Ax + \nu \cdot 2x = 0$ for a multiplier $\nu$. This is the same condition with $\lambda = -\nu$. The text's condition covers every critical point, not only the minimizers.
2. $R = 2\cos^2 \theta + 2 \sin \theta \cos \theta + 2 \sin^2 \theta = 2 + \sin 2\theta$. Its derivative $2\cos 2\theta$ vanishes at $\theta = \pi/4 + k\pi/2$. At $\theta = \pi/4$ and $5\pi/4$, $R = 3$, the maxima, at $\pm (1, 1)/\sqrt2$. At $\theta = 3\pi/4$ and $7\pi/4$, $R = 1$, the minima, at $\pm (1, -1)/\sqrt2$. These are the unit eigenvectors: $A(1, 1) = 3(1, 1)$ and $A(1, -1) = (1, -1)$. In two variables there is no room for a saddle.
:::

::: solution exr:ncvx-factorization
1. $\nabla f = 2(uv - 1)(v, u)$. It vanishes when $uv = 1$, or when $u = v = 0$. The points of the hyperbola have $f = 0$ and are global minimizers. At the origin $f = 1$, while $f(s, s) = (s^2 - 1)^2 < 1$ for small $s \ne 0$, so the origin is not a local minimizer. So every local minimizer is global.
2. The second derivatives are $f_{uu} = 2v^2$, $f_{vv} = 2u^2$ and $f_{uv} = 4uv - 2$. On $uv = 1$ the Hessian has the rows $(2v^2, 2)$ and $(2, 2u^2)$, which is $2 (v, u)(v, u)^{\mathsf T}$, of rank $1$. It is singular because $f$ is constant along the hyperbola: the curve $(u e^s, v e^{-s})$ has the tangent $(u, -v)$, and the Hessian maps it to $2(v, u)(vu - uv) = 0$. At the origin the Hessian has the rows $(0, -2)$ and $(-2, 0)$, as in the text.
3. At $(s, -s)$, $uv - 1 = -(s^2 + 1)$ and $\nabla f = 2(s^2 + 1)(s, -s)$. So the step gives $(s, -s)(1 - 2t(1 + s^2))$, again on the line, with $s^+ = s (1 - 2t(1 + s^2))$. If $0 < t < 1/(1 + s_0^2)$, the factor lies in $(-1, 1)$ at $s_0$. Then $\lvert s_1 \rvert \le \lvert s_0 \rvert$, the condition holds again at $s_1$, and the absolute value of the factor stays at most $c = \max(\lvert 1 - 2t(1 + s_0^2) \rvert, \lvert 1 - 2t \rvert) < 1$. So $s_k \to 0$ geometrically. If $s_0 \ne 0$ and $t = 1/(1 + s_0^2)$, the factor is $-1$, and the iterates alternate between $(s_0, -s_0)$ and $(-s_0, s_0)$. If $s_0 \ne 0$ and $t > 1/(1 + s_0^2)$, the factor is below $-1$, $\lvert s \rvert$ grows, the factor moves further from $0$, and the iterates diverge. If $s_0 = 0$, the iterates stay at the origin for every $t$.
4. $(cu)(v/c) = uv$. With $r = 1$ the matrix $G$ is the number $c$, and $V G^{-\mathsf T} = v/c$.
:::

::: solution exr:ncvx-piyavskii-hand
1. $f(0) = 0.3$ and $f(1) = 0.7$. By @eq:ncvx-sawtooth-min the gap $[0, 1]$ has the least point $0.5 + (0.3 - 0.7)/2 = 0.3$ and the value $0.5 - 0.5 = 0$. The best value $0.3$ is more than $\varepsilon$ above $0$, so the method evaluates $f(0.3) = 0$. Now the gaps $[0, 0.3]$ and $[0.3, 1]$ have the values $0.15 - 0.15 = 0$ and $0.35 - 0.35 = 0$. The best value is $0$, so the method stops after three evaluations with the exact minimizer (`TestPiyavskiiAbs`). With $L$ equal to the slope of $f$, the cones fit the graph.
2. With $L = 2$, the first gap gives $0.5 + (0.3 - 0.7)/4 = 0.4$ at the level $0.5 - 1 = -0.5$, and $f(0.4) = 0.1$. The gaps $[0, 0.4]$ and $[0.4, 1]$ have the values $0.2 - 0.4 = -0.2$ and $0.4 - 0.6 = -0.2$. The left one gives $0.2 + (0.3 - 0.1)/4 = 0.25$, with $f(0.25) = 0.05$. After the four evaluations at $0$, $1$, $0.4$ and $0.25$, the best value is $0.05$ at $0.25$. The gaps $[0, 0.25]$ and $[0.25, 0.4]$ have the values $0.175 - 0.25 = -0.075$ and $0.075 - 0.15 = -0.075$, and $[0.4, 1]$ still has $-0.2$. So the least value of the sawtooth is $-0.2$, and the next point is $0.7 + (0.1 - 0.7)/4 = 0.55$.
:::

::: solution exr:ncvx-branch-bound-hand
The relaxation of the root has the vertices $(0, 0)$, $(3, 0)$, $(\frac94, \frac94)$ and $(0, \frac92)$, with the values $0$, $9$, $\frac{45}{4}$ and $9$. So it has the solution $(\frac94, \frac94)$ with the value $\frac{45}{4}$, and the method branches on $x_1$. The tree has seven nodes:

1. $x_1 \le 2$: the solution $(2, \frac52)$ with the value $11$; branch on $x_2$.
2. $x_1 \le 2$, $x_2 \le 2$: the integer point $(2, 2)$ with the value $10$, so $v^* = 10$.
3. $x_1 \le 2$, $x_2 \ge 3$: the solution $(\frac32, 3)$ with the value $\frac{21}{2} > 10$; branch on $x_1$.
4. $x_1 \le 1$, $x_2 \ge 3$: the solution $(1, \frac72)$ with the value $10 \le v^*$; discarded by the bound.
5. $x_1 \ge 2$, $x_1 \le 2$, $x_2 \ge 3$: then $2x_1 + 2x_2 \ge 10 > 9$, infeasible.
6. $x_1 \ge 3$: the only feasible point is $(3, 0)$, with the value $9 \le v^*$; discarded by the bound.

On the edge $2x_1 + 2x_2 = 9$ the objective is $9 + x_1$, which explains the solutions of nodes 3 and 4. The optimum is $(2, 2)$ with the value $10$. Here the rounded solution $(2, 2)$ of the root is the optimum, unlike in @eq:ncvx-integer-program, but only the tree proves it. The function `BranchBound` gives the same seven nodes.
:::

::: solution exr:ncvx-gd-stationary-proof
Put $c = t(1 - Lt/2)$, which is positive for $0 < t < 2/L$. By @eq:gdes-one-step at $x_j$, $f(x_{j+1}) \le f(x_j) - c \lVert \nabla f(x_j) \rVert^2$. Add these for $j = 0, \dots, k - 1$. The values telescope:
$$ c \sum_{j < k} \lVert \nabla f(x_j) \rVert^2 \le f(x_0) - f(x_k) \le f(x_0) - f_{\inf} . $$
The minimum of the $k$ terms is at most their mean, which gives @eq:ncvx-gd-stationary. For $t = 1/L$, $c = 1/(2L)$. If $\lVert \nabla f(x_j) \rVert > \varepsilon$ for all $j < k$, the sum exceeds $k \varepsilon^2$, so $k < 2L(f(x_0) - f_{\inf})/\varepsilon^2$. Take for $k$ the least integer above this bound. Then some $j < k$, so some $j \le 2L(f(x_0) - f_{\inf})/\varepsilon^2$, has $\lVert \nabla f(x_j) \rVert \le \varepsilon$. The partial sums of $\sum_j \lVert \nabla f(x_j) \rVert^2$ are bounded by $(f(x_0) - f_{\inf})/c$ for every $k$, so the series converges, and its terms tend to $0$.
:::

::: solution exr:ncvx-pl-linear-proof
Put $\Delta_k = f(x_k) - f_{\inf}$. By @eq:cvxf-sufficient-decrease and the PL inequality,
$$ \Delta_{k+1} \le \Delta_k - \frac{1}{2L} \lVert \nabla f(x_k) \rVert^2 \le \Delta_k - \frac{\mu}{L} \Delta_k . $$
By @exr:ncvx-strongly-convex-pl, $\mu \le L$, so $1 - \mu/L = q^2 \in [0, 1)$, and $\Delta_k \le q^{2k} \Delta_0$. This is @eq:ncvx-pl-linear. Next, $f_{\inf} \le f(x_{k+1}) \le f(x_k) - \lVert \nabla f(x_k) \rVert^2/(2L)$ gives $\lVert \nabla f(x_k) \rVert^2 \le 2L \Delta_k$. So the step has the length
$$ \lVert x_{k+1} - x_k \rVert = \frac{\lVert \nabla f(x_k) \rVert}{L} \le \sqrt{\frac{2 \Delta_k}{L}} \le \sqrt{\frac{2 \Delta_0}{L}} \, q^k . $$
For $m > k$ the triangle inequality gives $\lVert x_m - x_k \rVert \le \sqrt{2\Delta_0/L} \sum_{j \ge k} q^j = C q^k$ with $C = \sqrt{2\Delta_0/L}/(1 - q)$. So $(x_k)$ is a Cauchy sequence, with a limit $\bar x$. Since $f$ is continuous, $f(\bar x) = \lim f(x_k) = f_{\inf}$, so $\bar x$ is a global minimizer. Let $m \to \infty$: $\lVert x_k - \bar x \rVert \le C q^k$.
:::

::: solution exr:ncvx-rayleigh-landscape-proof
1. By @exr:ncvx-rayleigh-critical, the critical points are the unit eigenvectors. The eigenvalues are distinct, so each eigenspace is a line $\mathbb{R} v_i$, which meets the sphere at $\pm v_i$. This gives $2n$ points.
2. By @thm:rayleigh, $\lambda_n \le R(x) \le \lambda_1$ on the sphere, with equality at $v_n$ and $v_1$. Since $R(-x) = R(x)$, also $-v_1$ and $-v_n$ reach the bounds. No other point reaches them: a maximizer is critical, so it is some $\pm v_i$, with $R = \lambda_i < \lambda_1$ for $i > 1$.
3. Let $u$ be a unit vector orthogonal to $v_i$. Then $\lVert \gamma(\theta) \rVert^2 = \cos^2 \theta + \sin^2 \theta = 1$, so $\gamma$ lies on the sphere, and $\gamma(0) = v_i$. Since $v_i^{\mathsf T} A u = (A v_i)^{\mathsf T} u = \lambda_i v_i^{\mathsf T} u = 0$, the cross term vanishes, and $R(\gamma(\theta)) = \lambda_i + (u^{\mathsf T} A u - \lambda_i) \sin^2 \theta$. The second derivative of $\sin^2 \theta$ at $0$ is $2$. With $u = v_1$ and $i > 1$, $R(\gamma(\theta)) = \lambda_i + (\lambda_1 - \lambda_i) \sin^2 \theta > R(v_i)$ for small $\theta \ne 0$. So $v_i$ is not a local maximizer, and the same holds for $-v_i$ with the circle through $-v_i$ and $-v_1$.

For the last claim, $\pm v_1$ are global maximizers, so local ones, and part 3 excludes $i > 1$. With $u = v_n$ and $i < n$, $R(\gamma(\theta)) = \lambda_i - (\lambda_i - \lambda_n) \sin^2 \theta < R(v_i)$ for small $\theta \ne 0$. So $\pm v_i$ is not a local minimizer for $i < n$, while $\pm v_n$ are global minimizers.
:::

::: solution exr:ncvx-piyavskii-count-proof
First, the formula @eq:ncvx-sawtooth-min. Let $x_i < x_{i+1}$ be neighbours with the values $f_i$ and $f_{i+1}$. For a point $x_j < x_i$ and $x \ge x_i$, the Lipschitz condition gives $f_j \le f_i + L(x_i - x_j)$, so $f_j - L(x - x_j) \le f_i - L(x - x_i)$. Points to the right are alike, so $\ell_k$ is the larger of the two cones of $x_i$ and $x_{i+1}$ on the gap. The decreasing cone of $x_i$ and the increasing cone of $x_{i+1}$ cross where $f_i - L(x - x_i) = f_{i+1} - L(x_{i+1} - x)$, which is the point of @eq:ncvx-sawtooth-min. It lies in the gap since $\lvert f_i - f_{i+1} \rvert \le L(x_{i+1} - x_i)$. So the least value of $\ell_k$ is the least of the values of the gaps, and it is at most $\min f$ since each cone lies below $f$.

1. Let the method split the gap $[x_i, x_{i+1}]$ at the point $x$ with the level $\ell$. It did not stop, so $\ell < f_{\mathrm{best}} - \varepsilon \le f_i - \varepsilon$. At $x$ the cone of $x_i$ has the value $\ell$, so $L(x - x_i) = f_i - \ell > \varepsilon$, and in the same way $L(x_{i+1} - x) > \varepsilon$. By induction, after each new point all neighbours are more than $\varepsilon/L$ apart. If the method uses $m \ge 3$ points, the $m - 1$ gaps give $(m - 1) \varepsilon/L < b - a$, so $m < L(b - a)/\varepsilon + 1$. If $m = 2$, the bound holds since $\varepsilon < L(b - a)$. The points are finite in number, so the method stops, and then $f_{\mathrm{best}} - \varepsilon \le \ell \le \min f \le f_{\mathrm{best}}$.
2. Run the method on $f = 0$, and let $z_1 < \dots < z_m$ be its points. Suppose $z_{i+1} - z_i > 2\varepsilon/L$. Put $c = (z_i + z_{i+1})/2$, $h = (z_{i+1} - z_i)/2 > \varepsilon/L$, and
$$ g(x) = \min \big( 0, L \lvert x - c \rvert - Lh \big) . $$
The function $L \lvert x - c \rvert - Lh$ is L-Lipschitz, and the minimum of it and $0$ is L-Lipschitz too. It vanishes outside $(z_i, z_{i+1})$, so at every $z_j$. The method chooses its points from the values seen, so on $g$ it uses the same points, sees the same zeros, and returns $0$. But $\min g = -Lh < -\varepsilon$. So all inner gaps are at most $2\varepsilon/L$. For the end gap, if $z_1 - a > \varepsilon/L$, the function $\min(0, L(x - z_1))$ vanishes at every $z_j$ and has the minimum $-L(z_1 - a) < -\varepsilon$, so $z_1 - a \le \varepsilon/L$, and $b - z_m \le \varepsilon/L$ alike. Adding, $b - a \le 2\varepsilon/L + (m - 1) \cdot 2\varepsilon/L = 2m\varepsilon/L$.
:::

::: solution exr:ncvx-lojasiewicz
1. Write $p(x) = x^m q(x)$ with a polynomial $q$ and $q(0) = a \ne 0$. Then $p'(x) = x^{m-1}(m q(x) + x q'(x))$. For $\lvert x \rvert \le \delta$, with $\delta$ small, $\lvert q(x) \rvert \le 2\lvert a \rvert$ and $\lvert m q(x) + x q'(x) \rvert \ge m \lvert a \rvert/2$. With $\theta = 1 - 1/m$,
$$ \lvert p(x) \rvert^\theta \le (2 \lvert a \rvert)^\theta \lvert x \rvert^{m-1} \le (2\lvert a \rvert)^\theta \frac{2}{m \lvert a \rvert} \lvert p'(x) \rvert . $$
Since $m \ge 2$, $\theta \in [\frac12, 1)$. A zero of a higher order needs an exponent closer to $1$.
2. For $x \ne 0$, $f'(x) = 2x^{-3} e^{-1/x^2}$. So
$$ \frac{\lvert f(x) \rvert^\theta}{\lvert f'(x) \rvert} = \frac{\lvert x \rvert^3}{2} e^{(1 - \theta)/x^2} , $$
which tends to $\infty$ as $x \to 0$ for every $\theta < 1$. No constant $C$ works on any neighbourhood of $0$. The function is flatter at $0$ than every power, and an analytic function cannot be.
3. The step is $x^+ = x(1 - s)$ with $s = 4t x^2$. If $8t x_0^2 \le 1$, then $s \le \frac12$, and the iterates stay positive and decrease, so this holds at every step. On $[0, \frac12]$, $1 + 2s \le (1 - s)^{-2} \le 1 + 6s$: the left side is the tangent line at $0$ of a convex function, and the right side is the chord from $0$ to $\frac12$. Multiply by $x^{-2}$: $x^{-2} + 8t \le (x^+)^{-2} \le x^{-2} + 24t$. So $x_0^{-2} + 8tk \le x_k^{-2} \le x_0^{-2} + 24tk$, and $x_k$ is of the order $k^{-1/2}$. The values $x_k^4$ fall like $k^{-2}$, slower than any geometric rate. The exponent $\theta = \frac12$ of the PL inequality gives the linear rate. For an exponent $\theta \in (\frac12, 1)$ one can show that the values fall like $k^{-1/(2\theta - 1)}$, which is $k^{-2}$ for $\theta = \frac34$.
:::

::: solution exr:ncvx-murty-kabadi
1. Let $x \ge 0$ with $x \ne 0$, and $s = x_1 + \dots + x_n > 0$. Then $x/s$ lies in the simplex and $x^{\mathsf T} D x = s^2 (x/s)^{\mathsf T} D (x/s)$, with the same sign. At $x = 0$ the form is $0$. The simplex is compact, so the least value exists, and $D$ is copositive exactly when it is at least $0$.
2. The vectors $(1, 0)$ and $(0, 1)$ give $a \ge 0$ and $c \ge 0$. If $b \ge 0$, every term of $a x_1^2 + 2b x_1 x_2 + c x_2^2$ is nonnegative for $x \ge 0$. If $-\sqrt{ac} \le b < 0$, the form is $(\sqrt a \, x_1 - \sqrt c \, x_2)^2 + 2(b + \sqrt{ac}) x_1 x_2 \ge 0$. Conversely, let $b < -\sqrt{ac}$. If $a, c > 0$, the point $x = (\sqrt c, \sqrt a)$ gives $2\sqrt{ac}(\sqrt{ac} + b) < 0$. If $a = 0$, the point $(s, 1)$ gives $2bs + c < 0$ for large $s$, and $c = 0$ is alike.
3. The form is continuous. If $x^{\mathsf T} D x < 0$ with $x \ge 0$, every $y \ge 0$ close enough to $x$ has $y^{\mathsf T} D y < 0$, and some such $y$ has rational entries. For a rational $y$, the number $y^{\mathsf T} D y$ is computed exactly with rational arithmetic, in a time polynomial in the sizes of $D$ and $y$. So a single vector proves that $D$ is not copositive. Murty and Kabadi show that deciding whether such a vector exists is NP-hard. From an instance of subset sum, they build an integer matrix that fails to be copositive exactly when the instance has a solution. The certificate is easy to check, and hard to find.
:::

::: solution exr:ncvx-random-starts-compute
With $t = \frac14$, $504$ starts end at $(0, 1)$, $496$ at $(0, -1)$, and none changes sides. With $t = \frac12$, $518$ end at $(0, 1)$, $482$ at $(0, -1)$, and $122$ change sides (`TestRandomStartsSteps`). The iterates within $\frac12$ of the saddle number $0.70$ on average and at most $27$ for $t = \frac14$, and $0.88$ and $19$ for $t = \frac12$. Near the saddle a step multiplies $y$ by about $1 + t$, so a longer step leaves it sooner. The first coordinate is multiplied by $1 - t$, and the second follows $\varphi(y) = y(1 + t - t y^2)$. For $t = \frac14$, $\varphi(y) = y(5 - y^2)/4$, which has the sign of $y$ for $\lvert y \rvert < \sqrt5$, and $\varphi(2) = \frac12$. So the sign of $y$ never changes. For $t = \frac12$, $\varphi(y) = y(3 - y^2)/2$, which maps $(\sqrt3, 2]$ onto $[-1, 0)$, with $\varphi(2) = -1$. So exactly the starts with $\lvert y_0 \rvert > \sqrt3$ change sides, an expected share of $(2 - \sqrt3)/2 \approx 0.134$, against $0.122$ in the sample. On the square the Hessian has the eigenvalue $3y^2 - 1$ up to $11$, so $L = 11$, and both steps exceed $1/L$. The hypothesis of @thm:ncvx-saddle-measure-zero fails, but its conclusion holds here. For $t = \frac12$ the starts that reach the saddle are the lines $y = 0$ and $y = \pm\sqrt3$, still a set of measure zero. The condition $t < 1/L$ is sufficient, not necessary. Note also that $\varphi'(1) = 0$ for $t = \frac12$, so the convergence at the minimizer is quadratic.
:::

::: solution exr:ncvx-piyavskii-compute
With $L = 65$ the method uses $483$ evaluations, and with $L = 130$ it uses $963$ (`TestPiyavskiiDoubleL`). The bound $L(b - a)/\varepsilon + 1$ of @prop:ncvx-piyavskii-count is $650001$ and $1300001$, more than a thousand times larger. By @eq:ncvx-sawtooth-min, the tooth over a gap of length $h$ lies about $Lh/2$ below the values at its ends. The method stops splitting a gap only when this depth is at most about $\varepsilon$ plus the excess of $f$ over the best value. With twice the constant, each gap near the low minima must be half as long, so the count nearly doubles. A larger constant is still valid and the answer is still certified, but the bound on $f$ is less sharp, and the method pays for it in evaluations.
:::

::: solution exr:ncvx-lean-cubic
The derivative of $x^3$ at $0$ is $3 \cdot 0^2 = 0$, and `simp` proves it. For the second part, suppose that $0$ is a local minimizer. `Metric.eventually_nhds_iff` gives an $\varepsilon > 0$ such that $0^3 \le y^3$ for every $y$ with $\lvert y \rvert < \varepsilon$. The point $y = -\varepsilon/2$ has $y^3 = -(\varepsilon/2)^3 < 0$, and `linarith` finds the contradiction.

```lean
import Mathlib

theorem ncvx_cube_critical :
    deriv (fun x : ℝ => x ^ 3) 0 = 0 ∧ ¬ IsLocalMin (fun x : ℝ => x ^ 3) 0 := by
  refine ⟨by simp, ?_⟩
  intro h
  obtain ⟨ε, hε, hball⟩ := Metric.eventually_nhds_iff.mp h
  have hy : dist (-(ε / 2)) (0 : ℝ) < ε := by
    rw [Real.dist_eq, sub_zero, abs_neg, abs_of_pos (half_pos hε)]
    linarith
  have h1 : (0 : ℝ) ^ 3 ≤ (-(ε / 2)) ^ 3 := hball hy
  have h2 : (-(ε / 2)) ^ 3 = -((ε / 2) ^ 3) := by ring
  have h3 : 0 < (ε / 2) ^ 3 := pow_pos (half_pos hε) 3
  rw [h2] at h1
  linarith
```
:::
