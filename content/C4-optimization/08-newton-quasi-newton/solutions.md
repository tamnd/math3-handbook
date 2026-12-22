---
title: Solutions
---

## Check yourself

::: answer chk:qnwt-newton
Here $\nabla f(x, y) = (4x^3, 2y)$ and $\nabla^2 f(x, y) = \operatorname{diag}(12x^2, 2)$. At $(1, 1)$ the gradient is $(4, 2)$ and the Hessian is $\operatorname{diag}(12, 2)$, so the Newton step is $p = (-\frac{4}{12}, -\frac22) = (-\frac13, -1)$ and $x_1 = (\frac23, 0)$. At a point $(x, 0)$ with $x \ne 0$, the step in the first coordinate is $-4x^3 / (12x^2) = -\frac{x}{3}$, and the second coordinate stays $0$. So $x_{k+1} = \frac23 x_k$ and $x_k = ((\frac23)^k, 0)$ for $k \ge 1$. The error $\lVert x_k - 0 \rVert = (\frac23)^k$ falls by the fixed factor $\frac23$ in each step: the convergence is linear, not quadratic. The Hessian is Lipschitz on each ball, so that hypothesis holds. The hypothesis that fails is $\nabla^2 f(x^*) \succeq \mu I$ with $\mu > 0$: here $\nabla^2 f(0) = \operatorname{diag}(0, 2)$ is singular. In the first coordinate the model is fitted to $x^4$, whose curvature goes to zero at the minimizer, and each step goes only one third of the way.
:::

::: answer chk:qnwt-damped
Here $f'(x) = 1 - \frac1x$ and $f''(x) = \frac{1}{x^2}$. At $x_0 = 3$ we get $f'(3) = \frac23$ and $f''(3) = \frac19$, so the Newton step is $p = -f'(3) / f''(3) = -6$, and $\lambda(x_0)^2 = f'(3)^2 / f''(3) = \frac49 \cdot 9 = 4$, so $\lambda(x_0) = 2$. Backtracking starts with $t = 1$, at the point $3 - 6 = -3$, where $f = +\infty$, so the test fails. The step $t = \frac12$ gives the point $0$, where $f = +\infty$ again. The step $t = \frac14$ gives $x_1 = \frac32$. The test asks for $f(\frac32) \le f(3) - \alpha t \lambda^2 = f(3) - \frac14 \cdot \frac14 \cdot 4 = f(3) - \frac14$. Since $f(3) = 3 - \log 3 \approx 1.901388$ and $f(\frac32) = \frac32 - \log \frac32 \approx 1.094535 \le 1.651388$, the line search accepts $t = \frac14$. At $x_1 = \frac32$ we get $f'(x_1) = \frac13$ and $f''(x_1) = \frac49$, so $\lambda(x_1)^2 = \frac19 \cdot \frac94 = \frac14$ and $\frac12 \lambda(x_1)^2 = 0.125$. The minimizer is $x^* = 1$ with $f^* = 1$, so the true gap is $f(x_1) - f^* \approx 0.094535$. The estimate $\frac12 \lambda^2$ is too large by about $30$ percent, but it has the right size. It costs nothing more than the Newton step itself, and it needs no value of $f^*$.
:::

::: answer chk:qnwt-modified
Here $g = (-1.5, -2)$, $\lVert g \rVert = 2.5$ and $B = \operatorname{diag}(1, 4)$. Since $\lVert p^U \rVert = 0.856 \ge 0.5 = \Delta$, the dogleg takes the Cauchy point $p^C = -0.5 \, g / 2.5 = (0.3, 0.4)$. Its model value is $g^{\mathsf T} p^C + \frac12 (p^C)^{\mathsf T} B p^C = -1.25 + 0.365 = -0.885$. The decrease $0.885$ is larger than the bound $\frac12 \cdot 2.5 \cdot \min(0.5, 2.5/4) = 0.625$ of @eq:qnwt-cauchy-decrease.
:::

::: answer chk:qnwt-bfgs
By @eq:qnwt-bfgs-b, $b_{k+1} = 2 - 4/2 + 9/3 = 3 = y_k / s_k$. By @eq:qnwt-bfgs-h with $\sigma_k = \frac13$ and $h_k = \frac12$, $h_{k+1} = (1 - 1)^2 \cdot \frac12 + \frac13 = \frac13 = 1 / b_{k+1}$. If $y_k = -1$, then $b_{k+1} = 2 - 2 - 1 = -1 < 0$: the next step $-f'(x_{k+1}) / b_{k+1}$ goes uphill. The curvature condition @eq:qnwt-curvature gives $s_k y_k > 0$ and prevents it.
:::

::: answer chk:qnwt-lbfgs
Here $\sigma_1 = \frac12$ and $\gamma = 2/5$. The first loop gives $a_1 = \frac12 s_1^{\mathsf T} g = \frac12$ and $q_0 = (1, 1) - \frac12 (2, 1) = (0, \frac12)$. Then $r_0 = (0, 0.2)$, $\sigma_1 y_1^{\mathsf T} r_0 = 0.1$ and $r_1 = (0, 0.2) + 0.4 \, (1, 0) = (0.4, 0.2)$. Explicitly $V = I - \sigma_1 y_1 s_1^{\mathsf T}$ has the rows $(0, 0)$ and $(-\frac12, 1)$, and $H = 0.4 \, V^{\mathsf T} V + \frac12 s_1 s_1^{\mathsf T}$ has the rows $(0.6, -0.2)$ and $(-0.2, 0.4)$. So $H g = (0.4, 0.2) = r_1$, and $H y_1 = (1, 0) = s_1$ as the secant equation requires.
:::

::: answer chk:qnwt-gauss-newton
At $x_0 = 1$, $r = (-3, -1)$ and $J = (2, 1)^{\mathsf T}$, so $J^{\mathsf T} J = 5$ and $J^{\mathsf T} r = -7$. The Gauss-Newton step is $d = 7/5$ and gives $x_1 = 2.4$, with $f = \frac12 (1.76^2 + 0.4^2) = 1.6288$. The Levenberg-Marquardt step is $d = 7/(5 + 5) = 0.7$ and gives $x_1 = 1.7$, with $f = \frac12 (1.11^2 + 0.3^2) = 0.66105$. Both lower $f(1) = 5$, and the shorter step lowers it more here, since the Gauss-Newton step overshoots $x^* = 2$. At $x^* = 2$ the residual is zero, so $\nu = 0$ in @thm:qnwt-gauss-newton, and the convergence is quadratic.
:::

::: answer chk:qnwt-link-systems
Here $f'(x) = x^3 - 1$ and $f''(x) = 3x^2$, with the minimizer $x^* = 1$. The secant of $f'$ through $f'(2) = 7$ and $f'(1.5) = 2.375$ has the slope $9.25$, so $x_2 = 1.5 - 2.375/9.25 \approx 1.2432$. The Newton step from $1.5$ uses $f''(1.5) = 6.75$ and gives $1.5 - 2.375/6.75 \approx 1.1481$, closer to $1$. A dense BFGS matrix for $n = 10^5$ has $n^2 = 10^{10}$ entries, $8 \cdot 10^{10}$ bytes or $80$ GB (half of it with symmetry). L-BFGS with $m = 10$ stores $2mn = 2 \cdot 10^6$ numbers, $16$ MB.
:::

## Exercises

::: solution exr:qnwt-one-step
Here $f'(x) = 4x^3 - 3$ and $f''(x) = 12x^2$, so $x_1 = 1 - 1/12 = 11/12 \approx 0.91667$. The minimizer is $x^* = (3/4)^{1/3} \approx 0.90856$, and the error falls from $0.091$ to $0.0081$. The value falls from $f(1) = -2$ to $f(11/12) = 14641/20736 - 11/4 \approx -2.04393$, close to $f^* \approx -2.04426$. From $x_0 = 0$ we have $f''(0) = 0$: the model is linear, it has no minimizer, and the Newton step is not defined. From $x_0 = -1$ the iterates are $-5/12$, $1.1622$, $0.9599$, $0.91126$, $0.90857$. Near $0$ the curvature $12x^2$ is small, so the second step is long. Then the convergence is quadratic.
:::

::: solution exr:qnwt-quadratic-one-step
Here $\nabla f(x) = Ax - b$ and $\nabla^2 f(x) = A$. So $x_1 = x_0 - A^{-1}(A x_0 - b) = A^{-1} b = x^*$. The lower bounds of Chapter 7 hold for methods of the model @def:nest-first-order-model, whose iterates lie in $x_0$ plus the span of the gradients so far. The Newton step applies $A^{-1}$, which is not in that span in general. It costs a factorization of about $n^3/3$ flops, so a step is not comparable with a gradient step.
:::

::: solution exr:qnwt-decrement-quadratic
By @def:qnwt-decrement, $\lambda(x)^2 = (Ax - b)^{\mathsf T} A^{-1} (Ax - b) = \lVert Ax - b \rVert_{A^{-1}}^2$. Since $Ax - b = A(x - x^*)$, this is $(x - x^*)^{\mathsf T} A (x - x^*)$. Also $f(x) - f^* = \frac12 (x - x^*)^{\mathsf T} A (x - x^*)$, because $f(x) = f^* + \frac12 (x - x^*)^{\mathsf T} A (x - x^*)$ for a quadratic with the minimizer $x^*$. So $\lambda(x)^2/2 = f(x) - f^*$: the model is exact.
:::

::: solution exr:qnwt-sqrt-diverge
We have $f'(x) = x (1 + x^2)^{-1/2}$ and $f''(x) = (1 + x^2)^{-3/2}$, so $x - f'(x)/f''(x) = x - x(1 + x^2) = -x^3$. Thus $\lvert x_k \rvert = \lvert x_0 \rvert^{3^k}$. For $\lvert x_0 \rvert < 1$ the iterates converge to $x^* = 0$ with the order $3$, since $\lvert x_{k+1} \rvert = \lvert x_k \rvert^3$. For $\lvert x_0 \rvert = 1$ they cycle between $1$ and $-1$, and for $\lvert x_0 \rvert > 1$ they diverge.

From $x_0 = 2$ the Newton step is $p = -2 - 8 = -10$ and $\lambda^2 = -f'(2) p = 20/\sqrt5 \approx 8.944$, with $f(2) = \sqrt5 \approx 2.236$. The line search rejects $t = 1$ ($f(-8) \approx 8.06$) and $t = \frac12$ ($f(-3) \approx 3.16 > 2.236 - 1.118$). It accepts $t = \frac14$: $f(-0.5) \approx 1.118 \le 2.236 - 0.559$. From $-0.5$ the full step to $0.125$ passes the test, and so do the later full steps. Then the iterates converge with the order $3$. The function is convex but not strongly convex on $\mathbb{R}$, so @thm:qnwt-damped does not apply; the line search works all the same.
:::

::: solution exr:qnwt-bfgs-positive-b
Write $B = B_k$, $s = s_k$, $y = y_k$. For $z \ne 0$, @eq:qnwt-bfgs-b gives
$$ z^{\mathsf T} B_{k+1} z = \Bigl( z^{\mathsf T} B z - \frac{(s^{\mathsf T} B z)^2}{s^{\mathsf T} B s} \Bigr) + \frac{(y^{\mathsf T} z)^2}{y^{\mathsf T} s} . $$
By the Cauchy-Schwarz inequality for $\langle u, v \rangle = u^{\mathsf T} B v$, $(s^{\mathsf T} B z)^2 \le (s^{\mathsf T} B s)(z^{\mathsf T} B z)$. So the bracket is at least $0$, and it is $0$ only if $z = c s$ with $c \ne 0$. In that case the last term is $c^2 (y^{\mathsf T} s)^2 / (y^{\mathsf T} s) = c^2 y^{\mathsf T} s > 0$. In the other case the last term is at least $0$ and the bracket is positive. So $z^{\mathsf T} B_{k+1} z > 0$. Conversely, if $B_{k+1}$ is positive definite and $B_{k+1} s = y$ with $s \ne 0$, then $s^{\mathsf T} y = s^{\mathsf T} B_{k+1} s > 0$.
:::

::: solution exr:qnwt-secant-one-dim
In one variable $B_{k+1}$ is a number $b_{k+1}$, and @eq:qnwt-secant fixes it: $b_{k+1} = (f'(x_{k+1}) - f'(x_k))/(x_{k+1} - x_k)$. The unit step is
$$ x_{k+2} = x_{k+1} - f'(x_{k+1}) \frac{x_{k+1} - x_k}{f'(x_{k+1}) - f'(x_k)} , $$
which is @eq:nle-secant for the function $f'$. Apply @thm:nle-secant-order to $f'$. It needs $f'$ twice continuously differentiable, so $f$ of class $C^3$, near $x^*$. It needs $\lvert f'' \rvert \ge m > 0$ and $\lvert f''' \rvert \le M$ on an interval $I$ about $x^*$, and starting points in $I$ with $\frac{M}{2m} \max(\lvert e_0 \rvert, \lvert e_1 \rvert) < 1$. At a minimizer with $f''(x^*) > 0$ these hold on a small interval, and the order is $(1 + \sqrt5)/2$.
:::

::: solution exr:qnwt-sr1
1. $B_{k+1} s_k = B_k s_k + v (v^{\mathsf T} s_k)/(v^{\mathsf T} s_k) = B_k s_k + v = y_k$.
2. If $(B_k + c u u^{\mathsf T}) s_k = y_k$, then $c (u^{\mathsf T} s_k) u = v$. If $v \ne 0$, then $u = \alpha v$ for some $\alpha \ne 0$, and $c \alpha^2 (v^{\mathsf T} s_k) v = v$ gives $c \alpha^2 = 1/(v^{\mathsf T} s_k)$. So $c u u^{\mathsf T} = v v^{\mathsf T} / (v^{\mathsf T} s_k)$.
3. In one variable $b_{k+1} = b_k + (y_k - b_k s_k)^2 / ((y_k - b_k s_k) s_k) = y_k/s_k$, the secant slope, whenever $y_k \ne b_k s_k$. For example $b_k = 1$, $s_k = 1$ and $y_k = 2$ give $b_{k+1} = 1 + 1/1 = 2$. In two variables take $B_k = I$, $s_k = (1, 0)$ and $y_k = (\frac12, 2)$. Then $s_k^{\mathsf T} y_k = \frac12 > 0$, $v = (-\frac12, 2)$ and $v^{\mathsf T} s_k = -\frac12$, so
$$ B_{k+1} = I - 2 v v^{\mathsf T} = \begin{bmatrix} 1/2 & 2 \\ 2 & -7 \end{bmatrix} , $$
with the determinant $-7.5 < 0$. It is indefinite, though $s_k^{\mathsf T} y_k > 0$. This happens because $v^{\mathsf T} s_k < 0$.
:::

::: solution exr:qnwt-gn-exp
The row $i$ of $J(x)$ is $(e^{x_2 t_i}, \, x_1 t_i e^{x_2 t_i})$. At $(1, 0)$ it is $(1, t_i)$, and $r_i = 1 - y_i$. The linear model of $r_i(x + d)$ is $(1 + d_1) + d_2 t_i - y_i$. So the Gauss-Newton step minimizes $\sum_i (a + b t_i - y_i)^2$ with $a = 1 + d_1$ and $b = d_2$, and $x_1 = (a, b)$ is the regression line of the data. With $\sum t_i = 45$, $\sum t_i^2 = 285$, $\sum y_i \approx 5.07874$ and $\sum t_i y_i \approx 7.39011$,
$$ J^{\mathsf T} J = \begin{bmatrix} 10 & 45 \\ 45 & 285 \end{bmatrix} , \qquad J^{\mathsf T} r \approx \begin{bmatrix} 4.92126 \\ 37.60989 \end{bmatrix} , $$
so $d \approx (0.35138, -0.18745)$ and $x_1 \approx (1.35138, -0.18745)$, with $f$ down from $3.149$ to $0.604$. From $(1, -1)$ the model $e^{-t}$ is near $0$ for $t \ge 2$. The linear model replaces $e^{(x_2 + d_2) t}$ by $e^{x_2 t}(1 + t d_2)$, which is accurate only while $t \lvert d_2 \rvert$ is small. The step asks for $d_2 \approx 1.6$, so for $t = 9$ the model is far off, and the new point is a growing exponential.
:::

::: solution exr:qnwt-affine-decrement
1. With $H = \nabla^2 f(x)$, we have $\nabla g(y) = A^{\mathsf T} \nabla f(x)$ and $\nabla^2 g(y) = A^{\mathsf T} H A$. So $\lambda_g(y)^2 = \nabla f^{\mathsf T} A (A^{\mathsf T} H A)^{-1} A^{\mathsf T} \nabla f = \nabla f^{\mathsf T} H^{-1} \nabla f = \lambda_f(x)^2$.
2. The Newton steps satisfy $q = A^{-1} p$ by the proof of @prop:qnwt-affine-invariance, so $g(y + tq) = f(x + tp)$ for all $t$. The Armijo test $f(x + tp) \le f(x) - \alpha t \lambda^2$ is the same inequality for $g$, since $\lambda$ is the same. So the search accepts the same $t$, the stopping test $\lambda^2/2 \le \varepsilon$ is the same, and by induction $x_k = A y_k + b$.
3. No: $\lVert \nabla g(y) \rVert = \lVert A^{\mathsf T} \nabla f(x) \rVert$, which differs from $\lVert \nabla f(x) \rVert$ in general. Equality for every $f$ needs $\lVert A^{\mathsf T} v \rVert = \lVert v \rVert$ for all $v$, that is $A$ orthogonal.
:::

::: solution exr:qnwt-local-quadratic-proof
Write $e = x_k - x^*$ and $A_k = \nabla^2 f(x_k)$, and assume $x_k \in \bar B$, so $\lVert e \rVert \le \mu / (2L)$. For a symmetric matrix $A$ and a unit vector $v$ we have $\lvert v^{\mathsf T} A v \rvert \le \lVert A \rVert$. Both $x_k$ and $x^*$ lie in $\bar B$, so for each unit vector $v$
$$ v^{\mathsf T} A_k v = v^{\mathsf T} \nabla^2 f(x^*) v + v^{\mathsf T} \big( A_k - \nabla^2 f(x^*) \big) v \ge \mu - L \lVert e \rVert \ge \frac{\mu}{2} . $$
So $A_k \succeq \frac{\mu}{2} I$. Then $A_k$ is invertible, the Newton step at $x_k$ is defined, and $\lVert A_k^{-1} \rVert \le \frac{2}{\mu}$, because the eigenvalues of $A_k^{-1}$ lie in $(0, \frac{2}{\mu}]$.

The ball $\bar B$ is convex, so the segment from $x^*$ to $x_k$ lies in $\bar B$. Since $\nabla f(x^*) = 0$, the fundamental theorem of calculus gives $\nabla f(x_k) = \int_0^1 \nabla^2 f(x^* + s e) \, e \, ds$. Hence
$$ x_{k+1} - x^* = e - A_k^{-1} \nabla f(x_k) = A_k^{-1} \int_0^1 \big( A_k - \nabla^2 f(x^* + s e) \big) e \, ds . $$
The point $x^* + s e$ is at the distance $(1 - s) \lVert e \rVert$ from $x_k$, so the Lipschitz condition bounds the integrand by $L (1 - s) \lVert e \rVert^2$. The integral has the norm at most $L \lVert e \rVert^2 \int_0^1 (1 - s) \, ds = \frac{L}{2} \lVert e \rVert^2$. With $\lVert A_k^{-1} \rVert \le \frac{2}{\mu}$ we get
$$ \lVert x_{k+1} - x^* \rVert \le \frac{2}{\mu} \cdot \frac{L}{2} \lVert e \rVert^2 = \frac{L}{\mu} \lVert x_k - x^* \rVert^2 , $$
which is @eq:qnwt-quadratic.

Now let $x_0 \in \bar B$ and put $r_k = \frac{L}{\mu} \lVert x_k - x^* \rVert$. We show by induction that $x_k \in \bar B$ for all $k$. If $x_k \in \bar B$, then $r_k \le \frac12$, and @eq:qnwt-quadratic gives $\lVert x_{k+1} - x^* \rVert \le r_k \lVert x_k - x^* \rVert \le \frac12 \lVert x_k - x^* \rVert$, so $x_{k+1} \in \bar B$. Multiply @eq:qnwt-quadratic by $\frac{L}{\mu}$ to get $r_{k+1} \le r_k^2$. By induction $r_k \le r_0^{2^k}$, and $r_0 \le \frac12$ gives $r_k \le 2^{-2^k}$.
:::

::: solution exr:qnwt-damped-proof
Fix a step $k$ and write $x = x_k$, $g = \nabla f(x)$, $H = \nabla^2 f(x)$ and $p = -H^{-1} g$, so that $\lambda^2 = g^{\mathsf T} H^{-1} g = p^{\mathsf T} H p$ and $g^{\mathsf T} p = -\lambda^2$. The eigenvalues of $H^{-1}$ lie in $[\frac1M, \frac1\mu]$, so
$$ \frac{\lVert g \rVert^2}{M} \le \lambda^2 \le \frac{\lVert g \rVert^2}{\mu} , \qquad \lVert p \rVert \le \frac{\lVert g \rVert}{\mu} , \qquad \lVert p \rVert^2 \le \frac{p^{\mathsf T} H p}{\mu} = \frac{\lambda^2}{\mu} . $$
If $g = 0$, then $p = 0$, the test accepts $t = 1$, and both parts hold. So assume $g \ne 0$.

Part 1. The bound $\nabla^2 f \preceq M I$ gives, as in the descent lemma (@thm:cvxf-descent-lemma),
$$ f(x + t p) \le f(x) + t g^{\mathsf T} p + \frac{M}{2} t^2 \lVert p \rVert^2 \le f(x) - t \lambda^2 + \frac{M}{2\mu} t^2 \lambda^2 . $$
The right side is at most $f(x) - \alpha t \lambda^2$ when $t \le 2 (1 - \alpha) \mu / M$. Since $\alpha < \frac12$, this holds for every $t \le \mu / M$. So the line search stops. If it accepts $t = 1$, then $t \ge \beta \mu / M$. If not, the last rejected step $t / \beta$ is larger than $\mu / M$, so again $t > \beta \mu / M$. The accepted step gives
$$ f(x_{k+1}) \le f(x) - \alpha t \lambda^2 \le f(x) - \alpha \beta \frac{\mu}{M} \cdot \frac{\lVert g \rVert^2}{M} \le f(x) - \alpha \beta \eta^2 \frac{\mu}{M^2} = f(x) - \gamma $$
when $\lVert g \rVert \ge \eta$.

Part 2. Let $\lVert g \rVert < \eta$ and put $\varphi(t) = f(x + t p)$. Then $\varphi(0) = f(x)$, $\varphi'(0) = g^{\mathsf T} p = -\lambda^2$, and $\varphi''(t) = p^{\mathsf T} \nabla^2 f(x + t p) \, p$. For $t \ge 0$ the Lipschitz condition gives
$$ \varphi''(t) \le p^{\mathsf T} H p + \lVert \nabla^2 f(x + t p) - H \rVert \, \lVert p \rVert^2 \le \lambda^2 + t L \lVert p \rVert^3 \le \lambda^2 + t \frac{L \lambda^3}{\mu^{3/2}} . $$
Integrate twice from $0$ to get $\varphi'(t) \le -\lambda^2 + t \lambda^2 + t^2 \frac{L \lambda^3}{2 \mu^{3/2}}$ and then
$$ \varphi(1) \le f(x) - \frac{\lambda^2}{2} + \frac{L \lambda^3}{6 \mu^{3/2}} . $$
The test at $t = 1$ asks for $\varphi(1) \le f(x) - \alpha \lambda^2$. By the bound above it holds when $\frac{L \lambda^3}{6 \mu^{3/2}} \le (\frac12 - \alpha) \lambda^2$, that is, when $\lambda \le 3 (1 - 2\alpha) \mu^{3/2} / L$. This is true, because
$$ \lambda \le \frac{\lVert g \rVert}{\sqrt{\mu}} < \frac{\eta}{\sqrt{\mu}} \le 3 (1 - 2\alpha) \frac{\mu^2}{L \sqrt{\mu}} = 3 (1 - 2\alpha) \frac{\mu^{3/2}}{L} . $$
So the line search takes $t = 1$ and $x_{k+1} = x + p$. Since $g + H p = 0$,
$$ \nabla f(x + p) = \nabla f(x + p) - g - H p = \int_0^1 \big( \nabla^2 f(x + s p) - H \big) p \, ds , $$
and the integrand has the norm at most $L s \lVert p \rVert^2$. So $\lVert \nabla f(x_{k+1}) \rVert \le \frac{L}{2} \lVert p \rVert^2 \le \frac{L}{2\mu^2} \lVert g \rVert^2$. Multiply by $\frac{L}{2\mu^2}$ to get the squared bound of part 2. Since $\eta \le \mu^2 / L$, we have $\frac{L}{2\mu^2} \lVert g \rVert < \frac12$, so $\lVert \nabla f(x_{k+1}) \rVert < \frac12 \lVert g \rVert < \eta$.

The count. The function $f$ is strongly convex, so by @eq:cvxf-strong-lower it grows at least like $\frac{\mu}{2} \lVert x \rVert^2$ for large $\lVert x \rVert$, and it has a minimizer, with the value $f^*$. By part 2, once $\lVert \nabla f(x_k) \rVert < \eta$, this stays true for all later steps. So the steps with $\lVert \nabla f(x_k) \rVert \ge \eta$ are $k = 0, \dots, K - 1$ for some $K \ge 0$. By part 1 each of them lowers $f$ by at least $\gamma$, so $K \gamma \le f(x_0) - f(x_K) \le f(x_0) - f^*$, and $K \le (f(x_0) - f^*) / \gamma$.

For $l \ge 0$ put $r_l = \frac{L}{2\mu^2} \lVert \nabla f(x_{K + l}) \rVert$. Then $r_0 < \frac12$ and $r_{l+1} \le r_l^2$ by part 2, so $r_l < 2^{-2^l}$. By @eq:cvxf-pl,
$$ f(x_{K + l}) - f^* \le \frac{1}{2\mu} \lVert \nabla f(x_{K + l}) \rVert^2 = \frac{1}{2\mu} \Big( \frac{2\mu^2}{L} \Big)^2 r_l^2 = \varepsilon_0 \, r_l^2 < \varepsilon_0 \, 2^{-2^{l+1}} . $$
The right side is at most $\varepsilon$ when $2^{l+1} \ge \log_2 (\varepsilon_0 / \varepsilon)$, that is, when $l \ge \log_2 \log_2 (\varepsilon_0 / \varepsilon) - 1$. The condition $\varepsilon \le \varepsilon_0 / 2$ makes $\log_2 \log_2 (\varepsilon_0 / \varepsilon) \ge 0$. Now let $k$ be at least the number @eq:qnwt-count. Then $k \ge K$, and $l = k - K \ge \log_2 \log_2 (\varepsilon_0 / \varepsilon)$, so $f(x_k) - f^* \le \varepsilon$.
:::

::: solution exr:qnwt-wolfe-exists-proof
Let $\varphi(t) = f(x + tp)$. It is continuously differentiable with $\varphi'(t) = \nabla f(x + tp)^{\mathsf T} p$ and $\varphi'(0) < 0$. Let $\ell(t) = \varphi(0) + c_1 t \varphi'(0)$ and $h = \varphi - \ell$.

Step 1. We have $h(0) = 0$ and $h'(0) = (1 - c_1) \varphi'(0) < 0$, so there is $\delta > 0$ with $h < 0$ on $(0, \delta]$. Since $\varphi$ is bounded below and $\ell(t) \to -\infty$, $h(T) > 0$ for some $T > \delta$. By the intermediate value theorem the set $Z = \{ t > 0 : h(t) = 0 \}$ is not empty. It is closed and lies in $(\delta, \infty)$, so it has a smallest element $t'$. On $(0, t')$ the function $h$ has no zero and $h(\delta) < 0$, so $h < 0$ on $(0, t')$.

Step 2. By the mean value theorem there is $t'' \in (0, t')$ with
$$ \varphi'(t'') = \frac{\varphi(t') - \varphi(0)}{t'} = \frac{\ell(t') - \varphi(0)}{t'} = c_1 \varphi'(0) . $$
Since $c_1 < c_2$ and $\varphi'(0) < 0$, we get $c_2 \varphi'(0) < \varphi'(t'') < 0$, so $\lvert \varphi'(t'') \rvert < c_2 \lvert \varphi'(0) \rvert$.

Step 3. At $t''$ both strong Wolfe conditions hold strictly: $h(t'') < 0$ by Step 1, and $\lvert \varphi'(t'') \rvert < c_2 \lvert \varphi'(0) \rvert$ by Step 2. The functions $h$ and $\lvert \varphi' \rvert$ are continuous, so there is $\varepsilon > 0$ such that both strict inequalities hold on $(t'' - \varepsilon, t'' + \varepsilon) \subset (0, t')$. Each such $t$ also satisfies the Wolfe conditions, since $\varphi'(t) \ge -\lvert \varphi'(t) \rvert \ge -c_2 \lvert \varphi'(0) \rvert = c_2 \varphi'(0)$.
:::

::: solution exr:qnwt-two-loop-proof
Write $V_i = I - \sigma_i y_i s_i^{\mathsf T}$, $H^{(0)} = \gamma I$ and $H^{(i)} = V_i^{\mathsf T} H^{(i-1)} V_i + \sigma_i s_i s_i^{\mathsf T}$ for $i = 1, \dots, m$, so that $H = H^{(m)}$. Put $W_i = V_{i+1} V_{i+2} \cdots V_m$ for $0 \le i \le m$, with $W_m = I$, so that $V_i W_i = W_{i-1}$.

Unrolling. We show by induction downward on $j$ that
$$ H = W_j^{\mathsf T} H^{(j)} W_j + \sum_{i=j+1}^m \sigma_i W_i^{\mathsf T} s_i s_i^{\mathsf T} W_i . $$
For $j = m$ this is $H = H^{(m)}$. If it holds for $j$, put $H^{(j)} = V_j^{\mathsf T} H^{(j-1)} V_j + \sigma_j s_j s_j^{\mathsf T}$ into it and use $V_j W_j = W_{j-1}$. This gives the claim for $j - 1$. For $j = 0$,
$$ H g = W_0^{\mathsf T} (\gamma W_0 g) + \sum_{i=1}^m \sigma_i (s_i^{\mathsf T} W_i g) \, W_i^{\mathsf T} s_i . $$

The first loop. We show $q_i = W_i g$ and $a_i = \sigma_i s_i^{\mathsf T} W_i g$ for $i = m, \dots, 1$, and $q_0 = W_0 g$. First $q_m = g = W_m g$. If $q_i = W_i g$, then $a_i = \sigma_i s_i^{\mathsf T} q_i = \sigma_i s_i^{\mathsf T} W_i g$, and
$$ q_{i-1} = q_i - \sigma_i y_i (s_i^{\mathsf T} q_i) = V_i q_i = V_i W_i g = W_{i-1} g . $$
Hence $H g = W_0^{\mathsf T} (\gamma q_0) + \sum_{i=1}^m a_i W_i^{\mathsf T} s_i$.

The second loop. Since $V_j^{\mathsf T} r = r - \sigma_j (y_j^{\mathsf T} r) s_j$, the second loop is $r_j = V_j^{\mathsf T} r_{j-1} + a_j s_j$. We show by induction on $j$ that
$$ r_j = V_j^{\mathsf T} \cdots V_1^{\mathsf T} (\gamma q_0) + \sum_{i=1}^j a_i V_j^{\mathsf T} \cdots V_{i+1}^{\mathsf T} s_i . $$
For $j = 0$ this is $r_0 = \gamma q_0$. Applying $V_j^{\mathsf T}$ to the formula for $r_{j-1}$ and adding $a_j s_j$ gives the formula for $r_j$. For $j = m$ we have $V_m^{\mathsf T} \cdots V_1^{\mathsf T} = W_0^{\mathsf T}$ and $V_m^{\mathsf T} \cdots V_{i+1}^{\mathsf T} = W_i^{\mathsf T}$. So $r_m = H g$.

The count. With $\sigma_i$ and $\gamma$ given, a step of the first loop takes $n$ multiplications for $s_i^{\mathsf T} q_i$, one for $a_i$ and $n$ for $a_i y_i$. A step of the second loop takes $n$ for $y_i^{\mathsf T} r_{i-1}$, one for the factor $\sigma_i$ and $n$ for the multiple of $s_i$. The scaling $\gamma q_0$ takes $n$. The total is $2m(2n + 1) + n = 4mn + n + 2m$, which is $O(mn)$.
:::

::: solution exr:qnwt-four-papers
1. The least change problem of [@nocedal2006, Section 6.1] is to minimize $\lVert W^{1/2} (H - H_k) W^{1/2} \rVert_F$ over symmetric $H$ with $H y_k = s_k$, where $W$ is any symmetric positive definite matrix with $W s_k = y_k$. Its solution is @eq:qnwt-bfgs-h. To check the secant equation, note $(I - \sigma_k y_k s_k^{\mathsf T}) y_k = y_k - \sigma_k y_k (s_k^{\mathsf T} y_k) = 0$. So the first term of @eq:qnwt-bfgs-h sends $y_k$ to $0$, and $H_{k+1} y_k = \sigma_k s_k (s_k^{\mathsf T} y_k) = s_k$.
2. In the same way $(I - \sigma_k s_k y_k^{\mathsf T}) s_k = 0$, so $B^{\mathrm{DFP}} s_k = \sigma_k y_k (y_k^{\mathsf T} s_k) = y_k$. From @eq:qnwt-bfgs-b, $B^{\mathrm{BFGS}} s_k = B_k s_k - B_k s_k + y_k = y_k$. The secant equation is linear in the matrix, so every combination $\phi B^{\mathrm{DFP}} + (1 - \phi) B^{\mathrm{BFGS}}$ satisfies it. The value $\phi = 0$ gives BFGS and $\phi = 1$ gives DFP. This is the Broyden class [@nocedal2006, Section 6.3].
3. The step is $p_k = -H_k \nabla f(x_k)$. If $H_k$ is ill conditioned, small errors in the gradient and rounding errors change the step by a large amount, and the steps are short in some directions and long in others. Then the line search must correct them. Shanno compared the members of such a family by the condition of the matrices, and this led him to the same update [@shanno1970].
:::

::: solution exr:qnwt-levenberg
Write $J^{\mathsf T} J = Q \operatorname{diag}(\theta_i) Q^{\mathsf T}$ and $c = Q^{\mathsf T} J^{\mathsf T} r$ as in the proof of @prop:qnwt-levenberg-marquardt, and put $w_i = 1/(\theta_i + \lambda)$ and $a_j = \sum_i c_i^2 w_i^j$.

1. Let $\lambda_1 < \lambda_2$. By part 3 of the proposition, $\lVert d(\lambda_2) \rVert \le \lVert d(\lambda_1) \rVert$. By part 2, $d(\lambda_1)$ minimizes $\lVert J d + r \rVert$ over the ball of radius $\lVert d(\lambda_1) \rVert$, which contains $d(\lambda_2)$. So $\lVert J d(\lambda_1) + r \rVert \le \lVert J d(\lambda_2) + r \rVert$.
2. Here $-\nabla f = -Q c$ and $d(\lambda) = -Q \operatorname{diag}(w_i) c$, so the cosine of the angle is $a_1 / (\lVert c \rVert \sqrt{a_2})$. Since $dw_i/d\lambda = -w_i^2$, we get $a_1' = -a_2$ and $a_2' = -2 a_3$, and
$$ \frac{d}{d\lambda} \frac{a_1}{\sqrt{a_2}} = \frac{a_1 a_3 - a_2^2}{a_2^{3/2}} \ge 0 , $$
by the Cauchy-Schwarz inequality $a_2^2 = \bigl( \sum (c_i w_i^{1/2})(c_i w_i^{3/2}) \bigr)^2 \le a_1 a_3$. So the cosine increases and the angle decreases. As $\lambda \to \infty$, $\lambda w_i \to 1$ and the cosine tends to $\lVert c \rVert^2 / \lVert c \rVert^2 = 1$. As $\lambda \to 0$ with full column rank, $d(\lambda)$ tends to the Gauss-Newton step and the angle to its angle.
3. Let $x = S z$. The Jacobian in $z$ is $J S$, the gradient is $S J^{\mathsf T} r$, and the diagonal of $S J^{\mathsf T} J S$ is $S D S$. So the step in $z$ is
$$ d_z = -(S J^{\mathsf T} J S + \lambda S D S)^{-1} S J^{\mathsf T} r = -S^{-1} (J^{\mathsf T} J + \lambda D)^{-1} J^{\mathsf T} r , $$
and $S d_z$ is the step in $x$. This needs $D$ invertible, that is no zero column of $J$. With $I$ in place of $D$ the factor $S$ does not cancel.
:::

::: solution exr:qnwt-rosenbrock-counts
To $\lVert \nabla f \rVert < 10^{-8}$, gradient descent with backtracking needs $19435$ steps, BFGS $33$, damped Newton $21$ and the dogleg trust region $24$ (`TestRosenbrock`). Damped Newton uses $50$ values of $f$ in its $21$ steps. The logged BFGS run goes on to $10^{-10}$ and uses $99$ values in $34$ steps. These counts include every call of $f$ in the code, also repeated calls at the same point. In two variables a Hessian and a $2 \times 2$ Cholesky factorization cost about as much as a gradient. So the time follows the counts of values, and gradient descent is slowest by far. For large $n$ a Newton step costs about $n^3/3$ flops and a BFGS step $O(n^2)$, and then fewer steps need not mean less time. The times depend on the machine.
:::

::: solution exr:qnwt-lbfgs-memory
With the memory $m = 3$, $10$ and $30$, L-BFGS needs $74$, $59$ and $49$ steps and $151$, $124$ and $103$ values of $f$ and the gradient. Gradient descent with backtracking needs $6988$ steps (`TestLBFGSLogistic`). All reach $f^* \approx 0.3039082522$. A gradient costs about two products with the data matrix, which has $2000 \cdot 20 = 40\,000$ nonzero entries. The two-loop recursion costs about $4mn$ multiplications: $1.2 \cdot 10^5$ for $m = 3$ and $1.2 \cdot 10^6$ for $m = 30$. For $m = 30$ the recursion costs far more than a gradient, so $49$ steps with $m = 30$ can take longer than $74$ steps with $m = 3$. The times depend on the machine.
:::

::: solution exr:qnwt-lean-newton-linear
Clear the denominator, which is nonzero since $a \ne 0$, and then compare the polynomials.

```lean
import Mathlib

theorem qnwt_newton_linear (a b x : ℝ) (ha : a ≠ 0) :
    x - (a * x - b) / a = b / a := by
  field_simp
  ring
```
:::
