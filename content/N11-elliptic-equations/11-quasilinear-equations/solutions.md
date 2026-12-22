---
title: Solutions
---

## Answers to the checks

::: answer chk:eql-opening
1. We divide all lengths by $2$ cm. Then the radii are $1$ and $3$, and the largest height is $2 \operatorname{arcosh} 3 = 3.525$ cm.
2. A film with $c < 0$ hangs down: it is $-u$ for a film with $c > 0$. We asked for $h > 0$.
3. $|u'(1)| = \frac{c}{\sqrt{1 - c^2}} = 1$ gives $c = \frac{1}{\sqrt2}$.
4. For $u = xy$ the left side is $-2xy$, so it is no solution. For $u = \arctan \frac yx$ and $r^2 = x^2 + y^2$ we have $u_x = - \frac{y}{r^2}$, $u_y = \frac{x}{r^2}$, $u_{xx} = -u_{yy} = \frac{2xy}{r^4}$ and $u_{xy} = \frac{y^2 - x^2}{r^4}$. The left side is $\frac{2xy}{r^8} \big( x^2 - y^2 + y^2 - x^2 \big) = 0$. This is a solution. Its graph is a spiral staircase, a part of a *helicoid*.
:::

::: answer chk:eql-comparison
1. We write the equation as $|\nabla u|^2 \Delta u - \sum \partial_i u \, \partial_j u \, \partial_{ij} u = - \Delta u$. For $tu$ the left side of the film equation, multiplied by $W^2$, is then $t \, (1 - t^2) \, \Delta u$. So $t = 0$ and $t = \pm 1$ are always allowed, and the other $t$ only if $u$ is harmonic too. The function $\arctan \frac yx$ and the affine functions are such cases.
2. $L = - \Delta$, because the derivatives of $a_{ij}$ are $0$.
3. The numbers $b_k$ contain the second derivatives of $v$, and these can be unbounded near $\partial U$. If the gradients are unbounded there, then $L$ is also not uniformly elliptic in $U$.
4. No, by part 2 of @thm:eql-comparison.
:::

::: answer chk:eql-leray-schauder
1. The bound. The equation $x = t(x + 1)$ has the solution $\frac{t}{1 - t}$, which is unbounded for $t \to 1$. The map is continuous, and on the line bounded sets are relatively compact.
2. If $x = tT(x)$, then $\lVert x \rVert \le \sup \lVert T \rVert$. This is the bound.
3. In the second case the proof finds a solution with $\lVert x \rVert = R$. For $R = M$ this is no contradiction.
4. In the theorems for the linear problem, @thm:esc-solvability and @thm:esc-higher, and in the embedding theorem.
:::

::: answer chk:eql-boundary-gradient
1. $K = |\nabla g|$, with $l^+ = l^- = g$.
2. No. At the midpoint of a straight side a ball that contains the set and has this point on its boundary would have to be tangent to the side. But then it does not contain the rest of the side. For the half-disc this happens at the diameter.
3. The first part is the definition at any point $x_0$. Let $\nu$ be the outer normal of the ball of radius $R$ at $x_0$. For $R' > R$ the ball with center $x_0 - R' \nu$ and radius $R'$ contains it and has $x_0$ on its boundary.
4. No. At $x_0 = (0, 1)$ the function has a corner, and no affine function with the same value at $x_0$ lies above it on the circle (@exr:eql-slope-circle).
:::

::: answer chk:eql-interior-gradient
1. $x \in V$, because $x + \tau = y \in U$.
2. The translate $u_\tau$ solves an equation with the coefficients $a_{ij}(z + \tau, \nabla u_\tau)$, so it cannot be compared with $u$.
3. $\nabla g = x + e_1$ and $D^2 g = I$, so $K = 2 + 1 = 3$. On the sphere $g = \frac12 + x_1$. This affine function is the solution, and its slope is $1$. The function $g$ inside $U$ matters for $K$, and we may choose it.
4. Yes. The translates of a solution are solutions. For $m \ge 0$ the function $u + m$ satisfies $Q(u + m) + (u + m) = m \ge 0$, and the linear operator in @eq:eql-linearized gets the additional term $w$, for which the maximum principle still holds. So $u_\tau \le u + K |\tau|$ on $\partial V$ again implies the same in $V$.
:::

::: answer chk:eql-gradient-holder
1. They need the Hölder norm of the coefficients $D^2 G(\nabla u)$. This is a bound for the Hölder norm of $\nabla u$, and we look for it.
2. For the numbers $a_0$ and $a_1$, for the bound of $v$ in @thm:edg-holder, for the bounds of $P$, $F_k$ and $z$, and for points with a large distance.
3. $\partial_n w$ is not $0$ on the flat part. The function with the odd reflection would have a jump there.
4. Let $v = \partial_k u$. It solves @eq:eql-derivative in each ball $B_R$, and $|v| \le K$. By @eq:edg-holder $|v(x) - v(y)| \le CK \big( \frac{|x - y|}{R} \big)^\gamma$ with $C$ and $\gamma$ that do not depend on $R$. For $R \to \infty$ we get $v(x) = v(y)$. So $\nabla u$ is constant.
:::

::: answer chk:eql-existence
1. Step 2, the bound for the slope at the inner circle.
2. In general no. A solution that depends on $x_1$ only is affine, so this happens only if $g$ is affine on the circle.
3. The vector field has length $1$, and its divergence is $0$ by @eq:eql-minimal-surface. On the graph of $u$ it is the unit normal vector, so its flux through the graph is $\mathcal{A}(u)$. By the divergence theorem the flux through another surface in $U \times \mathbb{R}$ with the same boundary curve is the same number, and it is at most the area of that surface. If the surface leaves $U \times \mathbb{R}$, project it to the nearest points of the convex set $\bar U \times \mathbb{R}$. This makes no area larger.
4. No. Near the side $x = \frac\pi2$ we have $\tan^2 x \approx (\frac\pi2 - x)^{-2}$, and the integral of this function is infinite.
:::

::: answer chk:eql-nonconvex
1. No. The height $1.8$ occurs, and it is larger than $\operatorname{arcosh} 3 = 1.763$.
2. At the point $x_1$ we need the derivative of $u$. So $x_1$ must lie inside $U$, and $u$ need not have a derivative for $|x| = 1$.
3. $u = \frac{1}{|x|} - \frac1R$.
4. The principal curvatures at these points are $\frac1{\varrho_2}$, and $- \frac{1}{\varrho_1 - \varrho_2}$ for the circle around the axis. The sum is $\ge 0$ exactly for $\varrho_1 - \varrho_2 \ge \varrho_2$. At the other points the second curvature is larger.
:::

::: answer chk:eql-computing
1. The affine function is in $V_g$ and is discrete harmonic. So $u_0$ is the solution, the first change is $0$, and both algorithms stop.
2. The factor is at most $\frac{100}{101}$, and $\big( \frac{100}{101} \big)^k = \frac1{10}$ for $k = 231.4$. So up to $232$ steps.
3. By @eq:eql-area-falls it can never increase, on each mesh and for all boundary values. An error in the matrix or in the right side usually violates this. Wrong boundary values do not, so they need another test.
4. For $h \le \operatorname{arcosh} 2 = 1.317$. The film exists and is continuous on $\bar U$, also at the critical height.
:::

## Solutions to the exercises

::: solution exr:eql-constants
Let $r = |p|$. The matrix $D^2 G(p)$ has the eigenvalues $(1 + r^2)^{-3/2}$ and $(1 + r^2)^{-1/2}$ (@ex:edg-area). For $r \le M$ the best constants are $a_0 = (1 + M^2)^{-3/2}$ and $a_1 = 1$. The matrix in @eq:eql-minimal-surface-open has the eigenvalues $\frac{1}{1 + r^2}$ and $1$, so $a_0 = \frac{1}{1 + M^2}$ and $a_1 = 1$. The ratios are $2.83$ and $2$ for $M = 1$, and $31.6$ and $10$ for $M = 3$.

The second matrix is $W \, D^2 G(\nabla u)$. The factor $W$ is different at different points. In a nondivergence equation we may multiply by such a factor, but in $\operatorname{div}(A \nabla v) = 0$ we may not.
:::

::: solution exr:eql-linear
1. The second derivatives of an affine function are $0$.
2. $\sum a_{ij} \, \partial_{ij} u = 0$ holds for each positive definite matrix $(a_{ij})$. We take $I + s B$ with a symmetric matrix $B$ and a small $s$, and subtract the equation for $I$. So $\sum b_{ij} \, \partial_{ij} u = 0$ for each symmetric $B$, and $D^2 u = 0$. Since $U$ is connected, $u$ is affine.
3. The equation is $-a(u') \, u'' = 0$ with $a > 0$. So $u'' = 0$, and $u$ is affine on each interval.
:::

::: solution exr:eql-height
1. $10 \operatorname{arcosh} 1.5 = 9.62$ cm.
2. $\operatorname{arcosh} R \ge 2$ means $R \ge \cosh 2 = 3.762$. The ring needs a radius of at least $37.63$ cm.
3. $h = \frac12 (\operatorname{arcosh} 4 - \operatorname{arcosh} 2) = 0.373$.
:::

::: solution exr:eql-shift
1. No bound, since $x = \frac{t}{1 - t}$ is unbounded. No fixed point.
2. Let $x = t (1 - x^3)$. If $x < 0$, the right side is $\ge 0$, a contradiction. So $x \ge 0$ and $x \le t \le 1$. There is a bound, and the fixed point is the root $0.682$ of $x + x^3 = 1$.
3. For $0 < t \le \frac12$ the solutions of $tx^2 - x + t = 0$ are $\frac{1 \pm \sqrt{1 - 4t^2}}{2t}$. One of them tends to infinity for $t \to 0$. There is no bound. There is no fixed point, because $x^2 - x + 1 > 0$.
4. For $t = \frac12$ each $x$ is a solution. There is no bound, but $x = 0$ is a fixed point. So the bound is sufficient and not necessary.
:::

::: solution exr:eql-annulus
For $0 < h \le \operatorname{arcosh} R$ take the number $c$ with $h(c) = h$ in @eq:eql-height. Then @eq:eql-catenoid is a film. It is smooth in $U$ and continuous on $\bar U$, also for $c = 1$. For $h < 0$ take $-u$, and for $h = 0$ take $u = 0$.

Let $h > \operatorname{arcosh} R$ and let $u$ be a film. By @prop:eql-annulus $u(x) \le \operatorname{arcosh} R - \operatorname{arcosh} |x|$ in $U$. For $|x| \to 1$ this gives $h \le \operatorname{arcosh} R$, a contradiction. For $h < - \operatorname{arcosh} R$ we use $-u$.

By @cor:eql-unique there is only one film, so it is the radial one. If the outer wire has the height $h$ and the inner one $0$, then $u - h$ is a film with the heights $0$ and $-h$. The condition is the same.
:::

::: solution exr:eql-no-comparison
1. $\Delta u = - \frac n2$ and $|\nabla u|^2 = \frac{|x|^2}{4}$, so $u + |\nabla u|^2 = \frac n2 = - \Delta u$. On the boundary $|x|^2 = 2n$ and $u = 0$. Another solution is $u = 0$.
2. For two solutions $w = u - v$ satisfies $-\Delta w - (\nabla u + \nabla v) \cdot \nabla w - w = 0$. The coefficient of $w$ is $-1$, and for a negative coefficient the maximum principle can fail. The operator $Q$ in @def:eql-quasilinear does not contain $u$ itself.
3. Now the coefficient of $w$ is $+1$. Let $-\Delta u + u - |\nabla u|^2 \le -\Delta v + v - |\nabla v|^2$ and $u \le v$ on $\partial U$. If $w$ had a positive maximum, it would be at a point $x_1$ inside, with $\nabla w(x_1) = 0$ and $\Delta w(x_1) \le 0$. But there $\Delta w \ge w > 0$.
:::

::: solution exr:eql-slope-circle
1. Let $x, y \in \partial U$. The function $l^+$ for the point $y$ gives $g(x) - g(y) \le l^+(x) - l^+(y) \le K |x - y|$. We exchange $x$ and $y$.
2. $\big| |x_1| - |y_1| \big| \le |x - y|$. Let $x_0 = (0, 1)$ and $l^+(x) = \beta_1 x_1 + \beta_2 (x_2 - 1)$. At the point $x = (\sin s, \cos s)$ the condition says $|\sin s| \le \beta_1 \sin s - \beta_2 (1 - \cos s)$. We divide by $|s|$ and let $s \to 0$ from both sides. This gives $1 \le \beta_1$ and $1 \le - \beta_1$, which is impossible.
3. Let $x_0$ be a point inside the segment. On the segment $l^+ - l^-$ is affine, $\ge 0$, and $0$ at $x_0$. So it is $0$ on the segment, and $g = l^+$ there. Over a square the condition holds only for functions that are affine on each side. So @prop:eql-boundary-gradient does not help for most smooth data over a square.
:::

::: solution exr:eql-scherk
Here $u_{xy} = 0$, and the equation is $\frac{f''}{1 + (f')^2} = - \frac{g''}{1 + (g')^2}$. The left side depends on $x$ and the right side on $y$, so both are equal to a constant $a$. For $a = 0$ the function $u$ is affine. For $a \ne 0$ we have $(\arctan f')' = a$, so $f' = \tan(ax + b)$ and $g' = - \tan(ay + b')$. Hence
$$ u(x, y) = \frac1a \log \frac{\cos(ay + b')}{\cos(ax + b)} + b'' . $$
It exists on the open square of side $\frac{\pi}{|a|}$ where both cosines are positive.

For the disc with center $0$ and radius $\varrho$ let $b = b' = b'' = 0$ and $a = \frac1\varrho \arctan s$. Then $a \varrho < \frac\pi2$, and the disc lies in the square. The function $k(\tau) = \tan^2 (a \sqrt\tau)$ is a power series in $\tau$ with coefficients $\ge 0$ and $k(0) = 0$. So it is convex, and $|\nabla u|^2 = k(x^2) + k(y^2) \le k(x^2 + y^2) \le k(\varrho^2) = s^2$. Equality holds at $(\varrho, 0)$. For another disc we shift the center to $0$ with the constants $b$ and $b'$.
:::

::: solution exr:eql-first-variation
Let $p = \nabla u + s \nabla \varphi$ and $W = \sqrt{1 + |p|^2}$. The integrand is smooth in $s$, with derivatives that are bounded on bounded intervals. So we may differentiate under the integral.

1. $a'(s) = \int_U \frac{p \cdot \nabla \varphi}{W} \, dx$, so $a'(0) = \int_U \frac{\nabla u \cdot \nabla \varphi}{\sqrt{1 + |\nabla u|^2}} \, dx$. For $u \in C^2(U)$ this is $- \int_U \varphi \, \operatorname{div} \frac{\nabla u}{\sqrt{1 + |\nabla u|^2}} \, dx$. If it is $0$ for all $\varphi$, then @eq:eql-minimal-surface holds.
2. $a''(s) = \int_U \frac{W^2 |\nabla \varphi|^2 - (p \cdot \nabla \varphi)^2}{W^3} \, dx$. Since $(p \cdot \nabla \varphi)^2 \le |p|^2 |\nabla \varphi|^2$ and $W^2 - |p|^2 = 1$, this is at least $\int_U \frac{|\nabla \varphi|^2}{W^3} \, dx$.
3. By Taylor's formula $a(1) - a(0) = a'(0) + \frac12 a''(s)$ for some $s \in (0, 1)$, and $a'(0) = 0$. There $|p| \le M + 1$, so $W^{-3} \ge (1 + (M + 1)^2)^{-3/2}$.
:::

::: solution exr:eql-bounded-right
Fix $\gamma \in (0, 1)$ and $X = C^{1,\gamma}(\bar U)$. For $v \in X$ let $Tv = u$ be the solution of $-\Delta u = f(\nabla v)$ with $u = 0$ on $\partial U$. Since $f$ is smooth, $f(\nabla v) \in C^{0,\gamma}(\bar U)$ with a norm that has a bound on bounded sets of $X$. By @thm:esc-solvability $u$ exists, and $T$ maps bounded sets of $X$ to bounded sets of $C^{2,\gamma}(\bar U)$. As in the proof of @thm:eql-reduction, $T$ is continuous and takes bounded sets to relatively compact sets.

1. Let $u = tTu$ with $t \in [0, 1]$. Then $-\Delta u = t f(\nabla u)$ and $|t f(\nabla u)| \le 1$. Let $p = \frac{n}{1 - \gamma}$. @thm:ecz-solvability gives $\lVert u \rVert_{W^{2,p}(U)} \le C$, and @thm:esm-embedding gives $\lVert u \rVert_X \le M$. So $T$ has a fixed point.
2. Let $u$ and $v$ be solutions and $w = u - v$. Then $-\Delta w = f(\nabla u) - f(\nabla v) = b \cdot \nabla w$ with $b = \int_0^1 \nabla f(\nabla v + s \nabla w) \, ds$. The function $b$ is bounded. By @thm:emx-weak for $w$ and $-w$ we get $w = 0$.
3. Let $u = tTu$ and $m = \max |\nabla u|$. Then $|t f(\nabla u)| \le C_0 (1 + m)^\beta$. As in part 1 $m \le \lVert u \rVert_X \le C (1 + m)^\beta$. For $\beta < 1$ this bounds $m$, and then $\lVert u \rVert_X$.

For $\beta = 1$ the argument needs $C < 1$. The growth $|p|^2$ in @ex:eql-one-dimension is far outside of its range.
:::

::: solution exr:eql-one-plus
1. $\Delta w = e^u (\Delta u + |\nabla u|^2) = - w$. So $-\Delta w = w$ in $U$ and $w = 1$ on $\partial U$, with $w > 0$.
2. Let $u \in C^2(\bar U)$ be a solution, and let $\varphi_1 > 0$ be the principal eigenfunction. By Green's formula
$$ \int_U w \varphi_1 \, dx = - \int_U \varphi_1 \Delta w \, dx = \lambda_1 \int_U w \varphi_1 \, dx + \int_{\partial U} \partial_\nu \varphi_1 \, dS . $$
By @lem:emx-hopf $\partial_\nu \varphi_1 < 0$, so $(\lambda_1 - 1) \int w \varphi_1 \, dx > 0$ and $\lambda_1 > 1$. Now let $\lambda_1 > 1$. We look for $w = 1 + z$, so $-\Delta z - z = 1$ in $U$ and $z = 0$ on $\partial U$. Since $1$ is smaller than all eigenvalues, @thm:ewk-fredholm gives a solution $z \in H_0^1(U)$, and it is smooth on $\bar U$ by @cor:edq-smooth. We test with $z_- = \max(-z, 0)$ and get $-\int |\nabla z_-|^2 + \int z_-^2 = \int z_- \ge 0$. But $\int |\nabla z_-|^2 \ge \lambda_1 \int z_-^2$. So $z_- = 0$ and $w \ge 1$. The function $u = \log w$ is a solution.
3. $\lambda_1 = \frac{\pi^2}{R^2}$ in $\mathbb{R}^3$, so the condition is $R < \pi$. The function $\frac{\sin r}{r}$ satisfies $-\Delta w = w$. Hence $u = \log \frac{R \sin r}{r \sin R}$.
4. For the disc $\lambda_1 = \frac{j_{0,1}^2}{R^2}$ with $j_{0,1} = 2.405$, so $R < 2.405$. For an interval of length $\ell$ we have $\lambda_1 = \frac{\pi^2}{\ell^2}$ and $\ell < \pi$, as in the example.
:::

::: solution exr:eql-curvature
1. Let $\tau(s) = (- \sin s, \cos s)$. Then $x(\theta) - x(0) = \int_0^\theta \varrho(s) \, \tau(s) \, ds$, and $\tau(s) \cdot e(\theta) = \sin(\theta - s)$. So $(x(\theta) - x(0)) \cdot e(\theta) = \int_0^\theta \varrho(s) \sin(\theta - s) \, ds$.
2. We turn the plane such that the given boundary point is $x(0)$, with $\nu = e(0)$. Let $z = x(0) - R e(0)$. We show $|x - z| \le R$ for $x \in U$. This means $(x - z) \cdot e(\theta) \le R$ for all $\theta \in [-\pi, \pi]$. For fixed $\theta$ the largest value of $x \cdot e(\theta)$ on the convex set $\bar U$ is taken at $x(\theta)$. For $0 \le \theta \le \pi$ we have $\sin(\theta - s) \ge 0$ and $\varrho \le R$, so
$$ (x(\theta) - z) \cdot e(\theta) = R \cos \theta + \int_0^\theta \varrho(s) \sin(\theta - s) \, ds \le R \cos \theta + R (1 - \cos \theta) = R . $$
For $\theta < 0$ the reflection $\theta \to -\theta$ gives the same.
3. $K = \sup |\nabla g| + \frac{1}{\kappa_{\min}} \sup |D^2 g|$.
4. The curvature of the ellipse is smallest at $(0, \pm b)$, with the value $\frac{b}{a^2}$. So $R = \frac{a^2}{b}$. This is the smallest radius, because a ball that contains $U$ and touches it at $(0, b)$ cannot have a larger curvature there. For $a = 2$ and $b = 1$ we have $R = 4$, $\sup |\nabla g| = 4$ and $|D^2 g| = 2$. So $K = 12$. For the unit disc the bound is $4$.
:::

::: solution exr:eql-interior-bound
We write $u_i$, $u_{ij}$ for derivatives, and sum over all indices that occur twice.

1. We take the derivative $\partial_k$ of $a_{ij} u_{ij} = 0$, multiply by $u_k$ and sum: $a_{ij} u_k u_{ijk} = - u_k (\partial_k a_{ij}) u_{ij}$. From $W W_i = u_k u_{ki}$ and $a_{ij} = \delta_{ij} - u_i u_j W^{-2}$ we compute
$$ u_k (\partial_k a_{ij}) u_{ij} = - 2 |\nabla W|^2 + 2 W^{-2} (\nabla u \cdot \nabla W)^2 = - 2 a_{ij} W_i W_j . $$
The derivative of $W W_i = u_k u_{ki}$ is $W W_{ij} + W_i W_j = u_{kj} u_{ki} + u_k u_{kij}$. So
$$ W a_{ij} W_{ij} = a_{ij} u_{ki} u_{kj} - a_{ij} W_i W_j + 2 a_{ij} W_i W_j = a_{ij} u_{ki} u_{kj} + a_{ij} W_i W_j . $$
Let $\nu_k = \frac{u_k}{W}$. Then $W_i = \nu_k u_{ki}$ and $|\nu| \le 1$. The inequality of Cauchy and Schwarz for the inner product $a_{ij} \xi_i \zeta_j$ gives $a_{ij} W_i W_j \le a_{ij} u_{ki} u_{kj}$. This proves part 1.
2. At a positive maximum of $\eta W$ we have $\eta W_i = - W \eta_i$, and
$$ 0 \ge a_{ij} (\eta W)_{ij} = W a_{ij} \eta_{ij} + 2 a_{ij} \eta_i W_j + \eta \, a_{ij} W_{ij} \ge W a_{ij} \eta_{ij} - \frac{2 \eta}{W} a_{ij} W_i W_j + \frac{2 \eta}{W} a_{ij} W_i W_j . $$
So $a_{ij} \eta_{ij} \le 0$.
3. Since $\eta > 0$, also $\varphi > 0$ near this point, and $\eta_{ij} = \kappa e^{\kappa \varphi} (\varphi_{ij} + \kappa \varphi_i \varphi_j)$. By part 2 $a_{ij} \varphi_{ij} + \kappa \, a_{ij} \varphi_i \varphi_j \le 0$. Because of $a_{ij} u_{ij} = 0$ we have $a_{ij} \varphi_{ij} = - \frac{2}{R^2} \sum a_{ii} \ge - \frac{2n}{R^2}$. Further $\varphi_i = - \frac{2 x_i}{R^2} - \frac{u_i}{2 u_0}$ and $a_{ij} u_j = \frac{u_i}{W^2}$. We drop the square of the first term and get
$$ a_{ij} \varphi_i \varphi_j \ge \frac{1}{4 u_0^2} \Big( 1 - \frac{1}{W^2} \Big) - \frac{2 |x| \, |\nabla u|}{u_0 R^2 W^2} \ge \frac{1}{4 u_0^2} \Big( 1 - \frac{1}{W^2} \Big) - \frac{2}{u_0 R W} . $$
Suppose $W > W^*$. Then the first term is at least $\frac{1}{8 u_0^2}$, and the second is at most $\frac{1}{16 u_0^2}$. So $\frac{\kappa}{16 u_0^2} \le \frac{2n}{R^2}$, that is $\kappa \le \frac{32 n u_0^2}{R^2}$. This contradicts the choice of $\kappa$.
4. First let $u$ be of class $C^3$ on $\bar B_R$. Then $\eta W$ is continuous on $\bar B_R$ and $0$ on the boundary, and it has a positive maximum, since $\varphi(0) = \frac12$. Because of $u > 0$ we have $\varphi \le 1$. So
$$ (e^{\kappa/2} - 1) \, W(0) \le \max \eta W \le (e^\kappa - 1) \, W^* , $$
and we divide by $e^{\kappa/2} - 1$. In the general case we use the balls $B_{R'}$ with $R' < R$ and let $R' \to R$. With $s = \frac{u_0}{R}$ the bound is at most $2 e^{1/2} e^{16 n s^2} (\sqrt2 + 32 s)$, and $32 s \le 32 e^{s^2}$. This is @eq:eql-interior-bound with $C_2 = 16n + 1$.
:::

::: solution exr:eql-far-change
1. Let $\beta \in C^\infty(\mathbb{R})$ with $\beta(r) = 0$ for $r \le K + 1$, $\beta'' > 0$ for $K + 1 < r < K + 2$ and $\beta'' = 1$ for $r \ge K + 2$. Let $H(p) = \beta(|p|)$. The eigenvalues of $D^2 H$ are $\beta''(|p|)$ and $\frac{\beta'(|p|)}{|p|}$. For $|p| \ge K + 2$ they lie between two positive numbers, and everywhere they are $\ge 0$. Let $\chi \in C_c^\infty(\mathbb{R}^n)$ with $\chi = 1$ for $|p| \le K + 2$ and $\chi = 0$ for $|p| \ge K + 3$, and let $\tilde G = \chi G + c H$ with $c > 0$. For $|p| \le K + 2$ we have $D^2 \tilde G \ge D^2 G$, which has a positive lower bound there. For $K + 2 \le |p| \le K + 3$ the matrix $D^2(\chi G)$ is bounded, and for large $c$ the term $c D^2 H$ is larger. For $|p| \ge K + 3$ we have $\tilde G = cH$. So $\tilde G$ satisfies @eq:edg-convex, and $\tilde G = G$ for $|p| \le K + 1$.
2. Let $I(v) = \int_U \tilde G(\nabla v) \, dx$, and let $m$ be the infimum. By @eq:edg-convex and Taylor's formula $I$ is bounded below, and
$$ I \big( \tfrac{v + w}{2} \big) \le \tfrac12 I(v) + \tfrac12 I(w) - \frac{a_0}{8} \int_U |\nabla (v - w)|^2 \, dx . $$
The left side is at least $m$. So for a sequence with $I(v_j) \to m$ the gradients form a Cauchy sequence in $L^2(U)$. By Poincaré's inequality $v_j - g$ converges in $H_0^1(U)$. The limit $u$ is a minimum, because $\tilde G$ grows at most like $|p|^2$ and $I$ is continuous on $H^1(U)$. It is a weak solution of $\operatorname{div} \nabla \tilde G(\nabla u) = 0$. By @thm:edg-smooth $u \in C^\infty(U)$.
3. Let $l^+$ belong to $x_0$. We have $0 \le (u - l^+)_+ \le (u - g)_+ + (g - l^+)_+$. The first term on the right is in $H_0^1(U)$ by @prop:esb-zero-rules. The second is Lipschitz and $0$ on $\partial U$, so it is in $H_0^1(U)$ by @prop:esb-zero-boundary. Hence $\varphi = (u - l^+)_+ \in H_0^1(U)$. Both $u$ and $l^+$ are weak solutions. We test the difference of the equations with $\varphi$:
$$ 0 = \int_U \big( \nabla \tilde G(\nabla u) - \nabla \tilde G(\nabla l^+) \big) \cdot \nabla \varphi \, dx \ge a_0 \int_U |\nabla \varphi|^2 \, dx . $$
So $\varphi = 0$ and $u \le l^+$. In the same way $u \ge l^-$. This is the claim.
4. By part 3 $u$ is continuous on $\bar U$ with $u = g$ on $\partial U$. Let $\tau \ne 0$, $V = \{ z \in U : z + \tau \in U \}$ and $u_\tau(z) = u(z + \tau)$. As in the proof of @prop:eql-gradient-maximum $u_\tau \le u + K |\tau|$ on $\partial V$. Both functions are smooth solutions in $V$ and continuous on $\bar V$. So @thm:eql-comparison for $\tilde G$ gives the inequality in $V$, and $u$ is Lipschitz with the constant $K$. Hence $|\nabla u| \le K$. There $\nabla \tilde G = \nabla G$, and $u$ solves the original equation.
:::

::: solution exr:eql-leray-schauder
1. Let $(t_j, x_j) \in \Sigma$. By @eq:eql-a-priori the $x_j$ are bounded, so a subsequence of $T(x_j)$ converges. We may assume $t_j \to t$. Then $x_j = t_j T(x_j)$ converges to some $x$, and $x = tT(x)$ since $T$ is continuous.
2. In a compact metric space the component of a point is the intersection of all sets that contain the point and are both open and closed. Let $S_0 = \{ (0, 0) \}$, the only point with $t = 0$, and let $S_1$ be the set of the points with $t = 1$. The component of $(0, 0)$ does not meet $S_1$. By compactness there is one open and closed set $\Sigma_0$ that contains $(0, 0)$ and does not meet $S_1$. Let $\Sigma_1$ be its complement in $\Sigma$.
3. If $S_1$ is empty, we have a contradiction to @thm:eql-leray-schauder. The map takes the closed, bounded and convex set $[0, 1] \times D$ to itself, where $D$ is the ball of radius $M + 1$. It is continuous, and its image is relatively compact. So it has a fixed point: $t = \chi(t, x)$ and $x = \rho(tT(x))$. If $\lVert tT(x) \rVert > M + 1$, then $x = s \, t \, T(x)$ with $s < 1$ and $\lVert x \rVert = M + 1$, which contradicts @eq:eql-a-priori. So $x = tT(x)$ and $(t, x) \in \Sigma$. If $(t, x) \in \Sigma_0$, then $t = \chi = 1$. But $\Sigma_0$ has no point with $t = 1$. If $(t, x) \in \Sigma_1$, then $t = \chi = 0$ and $x = 0$. But $(0, 0) \in \Sigma_0$.
4. *The set $\Sigma$ has a connected component that contains $(0, 0)$ and a point with $t = 1$.* In @fig:eql-homotopy (a) it is the curve through $(0, 0)$. The other solutions at $t = 1$, if there are any, can lie on other components. The paper proves more with the degree of a map: it counts solutions with signs, and the count does not change with $t$.
:::

::: solution exr:eql-serrin
1. For $\kappa_i \ge 0$ and for $\kappa_i < 0$ we have $\frac{\kappa_i}{1 - \kappa_i d} \ge \kappa_i$. So $\Delta d \le - \sum \kappa_i \le 0$, because the sum is $n - 1$ times the mean curvature.
2. Let $q = \psi'(d) \ge 1$. Then $\nabla v = \nabla g + q \nabla d$ and $D^2 v = D^2 g + q D^2 d + \psi'' \, \nabla d \, (\nabla d)^{\mathsf T}$. From $|\nabla d| = 1$ we get $D^2 d \, \nabla d = 0$. We look at the three parts of $D^2 v$.
   - The part with $\psi''$ gives $\psi'' \big( 1 + |\nabla v|^2 - (\nabla v \cdot \nabla d)^2 \big) \le \psi''$, since $\psi'' \le 0$.
   - The part $q D^2 d$ gives $q (1 + |\nabla v|^2) \, \Delta d - q \, D^2 d \, \nabla v \cdot \nabla v$. The first term is $\le 0$ by part 1. In the second one $D^2 d \, \nabla v \cdot \nabla v = D^2 d \, \nabla g \cdot \nabla g$ is bounded. So the sum is at most $Cq$.
   - The part $D^2 g$ gives at most $C (1 + |\nabla v|^2) \le C (1 + q)^2$.

   Since $q \ge 1$, the sum is at most $\psi'' + C_1 q^2$.
3. Let $\psi(d) = \frac{1}{C_1} \log(1 + md)$, where we may assume $C_1 \ge 1$. Then $\psi'' = - C_1 (\psi')^2$. Choose $\mu$ with $\log(1 + \mu) \ge 2 C_1 \max |g|$ and let $\delta = \frac \mu m$. Then $\psi(\delta) \ge 2 \max |g|$. On $[0, \delta]$ we have $\psi' \ge \frac{m}{C_1 (1 + \mu)}$. This is $\ge 1$, and $\delta \le \delta_0$, if $m$ is large.
4. Let $u \in C^2(\bar U)$ be a solution with $u = tg$ on $\partial U$, and take $tg$ in place of $g$ above. The same $\psi$ serves all $t \in [0, 1]$. On $\{ d < \delta \}$ part 2 says $Qv \ge 0 = Qu$. For $d = 0$ we have $v = u$, and for $d = \delta$ we have $v \ge tg + 2 \max |g| \ge \max |g| \ge u$. By @thm:eql-comparison $u \le v$ for $d \le \delta$. Hence $u(x) - u(x_0) \le K |x - x_0|$ for $x_0 \in \partial U$ and $d(x) \le \delta$, with a number $K$ that depends on $\frac{m}{C_1}$ and the Lipschitz constant of $g$. For $d(x) > \delta$ the left side is at most $2 \max |g|$ and $|x - x_0| > \delta$. For $-u$ we do the same. @prop:eql-gradient-maximum did not use that $U$ is convex. It gives $|\nabla u| \le K$ in $U$. Then @thm:eql-gradient-holder and @thm:eql-reduction give the solution, as in the proof of @thm:eql-minimal-surface.
:::

::: solution exr:eql-critical
The meshes have $32$ steps around the center. The table shows the slopes in the innermost triangles at the highest point of the inner ring, whose height is $h_0$. For the tilted ring $h_0 = \frac32 h$.

| $h_0$ | level: $16$, $32$, $64$ | quotient | tilted: $16$, $32$, $64$ | quotient |
|--:|:--|--:|:--|--:|
| $1.2$ | $1.46$, $1.61$, $1.70$ | $1.06$ | $1.70$, $1.96$, $2.14$ | $1.09$ |
| $1.5$ | $2.34$, $2.85$, $3.29$ | $1.15$ | $2.73$, $3.55$, $4.44$ | $1.25$ |
| $1.7$ | $3.24$, $4.45$, $6.00$ | $1.35$ | $3.69$, $5.35$, $7.78$ | $1.45$ |
| $1.8$ | $3.80$, $5.56$, $8.23$ | $1.48$ | $4.25$, $6.48$, $10.07$ | $1.55$ |
| $2.0$ | $5.08$, $8.24$, $13.84$ | $1.68$ | $5.50$, $9.05$, $15.41$ | $1.70$ |
| $2.4$ | $8.01$, $14.32$, $26.30$ | $1.84$ | $8.31$, $14.85$, $27.27$ | $1.84$ |

The quotient is the slope for $64$ steps divided by the slope for $32$ steps.

1. Below the critical height the slope has a limit, and the quotient tends to $1$. Above it a jump remains, and the quotient tends to $2$. At the critical height $u$ falls near the ring like $\sqrt{2(r - 1)}$, so the slope over a step of length $\delta$ is of the size $\delta^{-1/2}$, and the quotient is $\sqrt2 = 1.414$. The numbers pass $1.414$ at $h = 1.75$. The exact value is $\operatorname{arcosh} 3 = 1.763$.
2. By @prop:eql-annulus there is no film for $\frac32 h > \operatorname{arcosh} 3$, that is for $h > 1.175$. The quotient passes $1.414$ already at $h_0 = 1.66$, or $h = 1.11$. So the proposition is a safe bound, but it seems not to be sharp for a tilted ring. A computation on three meshes does not prove this.
:::

::: solution exr:eql-lean-catenary
The derivative is $r'(s) = \sinh \frac sc$, and $1 + \sinh^2 = \cosh^2$. Since $\cosh > 0$, the root is $\cosh \frac sc$.

```lean
import Mathlib

open Real

/-- The derivative of the catenary `s ↦ c * cosh (s / c)` is `sinh (s / c)`. -/
theorem catenary_hasDerivAt {c : ℝ} (hc : 0 < c) (s : ℝ) :
    HasDerivAt (fun s => c * cosh (s / c)) (sinh (s / c)) s := by
  have h := (((hasDerivAt_id' s).div_const c).cosh).const_mul c
  have e : c * (sinh (s / c) * (1 / c)) = sinh (s / c) := by
    have := hc.ne'
    field_simp
  rw [e] at h
  exact h

/-- The first integral of the catenary. -/
theorem catenary_first_integral {c : ℝ} (hc : 0 < c) (s : ℝ) :
    c * cosh (s / c) / √(1 + deriv (fun s => c * cosh (s / c)) s ^ 2) = c := by
  rw [(catenary_hasDerivAt hc s).deriv]
  have h : 1 + sinh (s / c) ^ 2 = cosh (s / c) ^ 2 := by
    rw [cosh_sq]; ring
  rw [h, sqrt_sq (cosh_pos _).le]
  have := (cosh_pos (s / c)).ne'
  field_simp
```
:::
