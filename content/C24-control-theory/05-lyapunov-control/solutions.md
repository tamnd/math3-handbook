---
title: Solutions
---

## Check yourself

::: answer chk:lyct-opening
1. By the chain rule, $E' = \theta' \theta'' - \theta' \sin \theta$. Put $\theta'' = \sin \theta - u \cos \theta$ from @eq:lyct-pendulum. Then $E' = \theta' \sin \theta - u \theta' \cos \theta - \theta' \sin \theta = -u \theta' \cos \theta$.
2. At rest at the bottom, $E = 0 + \cos \pi - 1 = -2$. At rest at the top, $E = 0 + 1 - 1 = 0$. At the bottom with $\theta' = 2$, $E = 2 - 1 - 1 = 0$. This state has the energy of the rest at the top. The free rod keeps $E = 0$, so from this state it swings up and slows down, and it tends to the top without reaching it.
3. Write $\theta = \pi + s$. Then $\sin \theta = -\sin s$ and $\cos \theta = -\cos s$, so the condition is $\tan s = 0.2$. The rod hangs below the pivot when $\cos \theta < 0$, so $s = \arctan 0.2 \approx 0.1974$ and $\theta_* = \pi + \arctan 0.2 \approx 3.3390$.
:::

::: answer chk:lyct-global
1. No. On the axis $x_1 = 0$ we have $V = x_2^2 / (1 + x_2^2) < 1$, however large $|x_2|$ is. The set $\Omega_1$ is given by $x_1^2 \le 1 - x_2^2/(1 + x_2^2) = 1/(1 + x_2^2)$, so $\Omega_1 = \{ |x_1| \le 1 / \sqrt{1 + x_2^2} \}$. It contains the whole $x_2$ axis, so it is not bounded.
2. Here $\dot V = x_1 x_2 + x_2 (-x_1 - x_2^3) = -x_2^4 \le 0$, and $V$ is radially unbounded. Let $x$ be a solution on $\mathbb{R}$ with $\dot V = 0$. Then $x_2 \equiv 0$, so $0 = x_2' = -x_1$, and $x \equiv 0$. By part 2 of @thm:lyct-global the origin is globally asymptotically stable.
3. The function $\beta$ is continuous on $[0, \infty)^2$, with $\beta(0, t) = 0$. Its derivative in $r$ is $(1 + 2r^2 t)^{-3/2} > 0$, so $\beta(\cdot, t)$ is strictly increasing. For fixed $r > 0$ it decreases in $t$ and tends to $0$. So $\beta$ is of class $\mathcal{KL}$.
4. No. The lemma needs a finite limit of $\int_0^t g$, and here the integral $\ln(1 + t)$ tends to $\infty$. The lemma says nothing about this case. Its conclusion $g \to 0$ holds anyway.
:::

::: answer chk:lyct-converse
1. Here $\varphi_t(x) = e^{-t} x$, so $V(x) = x^2 \int_0^T e^{-2t} \, dt = c x^2$ with $c = (1 - e^{-2T})/2$. Hence $c_1 = c_2 = c$. Also $\nabla V \cdot f = 2cx \cdot (-x) = -2c x^2$, so $c_3 = 2c = 1 - e^{-2T}$, and $|\nabla V| = 2c |x|$, so $c_4 = 2c$.
2. Here $A^{\mathsf T} P$ has the rows $(-\frac12, -\frac12)$ and $(\frac12, -\frac12)$, and $PA = (A^{\mathsf T} P)^{\mathsf T}$ has the rows $(-\frac12, \frac12)$ and $(-\frac12, -\frac12)$. The sum is $-I$.
3. By the theorem, part (3) gives part (1), exponential stability. But the origin of $x' = -x^3$ is not exponentially stable: the solution $x / \sqrt{1 + 2x^2 t}$ decays like $1/\sqrt{2t}$, more slowly than each exponential. Also $Df(0) = 0$ is not a Hurwitz matrix, so part (2) fails.
:::

::: answer chk:lyct-iss
1. The solution is $x(t) = e^{-t} x^0 + \int_0^t e^{-(t - s)} u(s) \, ds$. Since $|u(s)| \le \lVert u \rVert_t$ for almost every $s \le t$, the integral is at most $(1 - e^{-t}) \lVert u \rVert_t \le \lVert u \rVert_t$ in absolute value. So $|x(t)| \le e^{-t} |x^0| + \lVert u \rVert_t$.
2. Here $\nabla V \cdot f = -x^2 - x^4 + x^2 u \le -x^2 - x^4 + x^2 |u|$. If $|x| \ge \sqrt{2 |u|}$, then $x^2 |u| \le \frac12 x^4$, and $\nabla V \cdot f \le -x^2 - \frac12 x^4$. So $\chi(s) = \sqrt{2s}$ and $\alpha(r) = r^2 + \frac12 r^4$ satisfy @eq:lyct-iss-lyapunov. The function $V$ is radially unbounded, so the system is input-to-state stable by @thm:lyct-iss.
3. The first system $x' = -x + x^2 z$ is not input-to-state stable with the input $z$. The constant input $z = 1$ gives a solution that blows up.
:::

::: answer chk:lyct-clf
1. Here $a = -x^2$ and $b = x$. For $x \ne 0$, $k(x) = -\big( -x^2 + \sqrt{2} x^2 \big) x / x^2 = -(\sqrt 2 - 1) x \approx -0.4142 \, x$. The closed loop is $x' = -\sqrt 2 \, x$, and $\dot V = -\sqrt 2 \, x^2 = -\sqrt{a^2 + b^4}$. The law is smaller than the law $-(1 + \sqrt 2) x$ of @ex:lyct-sontag-linear, because the drift already helps.
2. Here $a = x_1 x_2$ and $b = x_2$. At $x = (1, 0)$ we have $b = 0$ and $a = 0$, not $a < 0$. So $V$ is not a control Lyapunov function.
3. Since $\sqrt{a^2 + \beta^2} > |a| \ge -a$, the numerator $a + \sqrt{a^2 + \beta^2}$ is positive, and so is $\phi$. For $a < 0$, @eq:lyct-phi-alt gives $\phi(a, \beta) = \beta / (\sqrt{a^2 + \beta^2} - a) \le \beta / (2|a|)$, which tends to $0$ as $a \to -\infty$.
:::

::: answer chk:lyct-backstepping
1. Here $f(x) = x$, $g = 1$, and $\nabla V \cdot (f + g \alpha) = x (x - 2x) = -x^2 < 0$ for $x \ne 0$. The law @eq:lyct-backstep-law is $u = -2(x + \xi) - x - (\xi + 2x) = -5x - 3\xi$. It is linear, so the closed loop is $x' = x + \xi$, $\xi' = -5x - 3\xi$. Its matrix has the trace $-2$ and the determinant $2$, so the eigenvalues are $-1 \pm i$.
2. Along the closed loop $\dot V = a - |b|^2$, and both terms are $\le 0$. So $\dot V = 0$ forces $a = 0$ and $b = 0$, and then $u = -b^{\mathsf T} = 0$.
3. Here $E = \frac12 + \cos(\pi/2) - 1 = -\frac12$. Since $\cos \theta = 0$, the law gives $u = kE \theta' \cos \theta = 0$ for each $k$, also for $k = 0.12$, and $E' = -u \theta' \cos \theta = 0$. At this state the energy moves neither up nor down. The motor has no lever on the energy when the rod is horizontal.
:::

::: answer chk:lyct-brockett
1. The map $x \mapsto -x^3$ is continuous and strictly decreasing, so it maps $(-r, r)$ onto $(-r^3, r^3)$. This is the ball $B_{r^3}$.
2. Here $g_1 = (1, 0, -x_2)$ and $g_2 = (0, 1, x_1)$, so $u_1 g_1 + u_2 g_2 = (u_1, u_2, x_1 u_2 - x_2 u_1)$. These fields are linear, so they are locally Lipschitz. At $0$ they are $(1, 0, 0)$ and $(0, 1, 0)$, which are independent, and $m = 2 < 3$. The vector $e$ is $(0, 0, 1)$, up to a factor.
3. The map is a rotation, with $|F(x)| = |x|$ and the inverse $(y_1, y_2) \mapsto (-y_2, y_1)$. So $F(B_r) = B_r$. The solutions run on circles about $0$ and do not tend to $0$. So Brockett's condition holds, but the origin is not asymptotically stable: the converse of @thm:lyct-brockett is false.
:::

::: answer chk:lyct-safety
1. The edge is $x = \pm 1$, where $\nabla h = -2x \ne 0$. At $x = 1$, $\nabla h \cdot F = -2 \cdot 0 = 0$, and at $x = -1$, $\nabla h \cdot F = 2 \cdot 2 = 4$. Both are $\ge 0$, so $[-1, 1]$ is positively invariant by @thm:lyct-nagumo. Indeed each solution tends to $1$.
2. Here $h = 50 - 1.8 \cdot 25 = 5$ and $\frac{d}{dt} h = (20 - 25) - 1.8 u = -5 - 1.8 u$. The condition $-5 - 1.8 u \ge -0.5 \cdot 5 = -2.5$ gives $u \le -2.5/1.8 \approx -1.389$. So $K(x) = \{ u \le -1.389 \}$: the car must brake.
3. Here $\nabla h = -2x$, so $\nabla h \cdot F_\varepsilon = \nabla h \cdot F + \varepsilon |\nabla h|^2 = 2 x_2^2 + 4 \varepsilon |x|^2 = 2 x_2^2 + 4 \varepsilon$ on the circle. It is positive, so step 1 of the proof applies to $F_\varepsilon$.
:::

## Exercises

::: solution exr:lyct-cubic-rate
1. By Section 5.3, $\varphi_t(x) = x / \sqrt{1 + 2x^2 t}$. For $x \ne 0$ and $t > 0$, $\varphi_t(x)^2 = x^2 / (1 + 2x^2 t) < x^2 / (2x^2 t) = 1/(2t)$. For $x = 0$ the solution is $0$. So $|\varphi_t(x)| \le 1/\sqrt{2t}$.
2. From $x = 1$ we need $1 / \sqrt{1 + 2t} = 0.01$, so $1 + 2t = 10^4$ and $t = 4999.5$. For $x' = -x$ we need $e^{-t} = 0.01$, so $t = \ln 100 \approx 4.605$. The cubic decay takes about a thousand times longer.
:::

::: solution exr:lyct-which-k
(a) The function $r^{1/3}$ is continuous and strictly increasing, with the value $0$ at $0$, and it tends to $\infty$. It is of class $\mathcal{K}_\infty$.

(b) The function $1 - e^{-r}$ is continuous, with the derivative $e^{-r} > 0$ and the value $0$ at $0$. It is of class $\mathcal{K}$. It stays below $1$, so it is not of class $\mathcal{K}_\infty$.

(c) The derivative of $r - \sin r$ is $1 - \cos r \ge 0$, and it is $0$ only at the points $2\pi j$. For $r < s$ the difference of the values is $\int_r^s (1 - \cos \sigma) \, d\sigma > 0$, since the integrand is continuous, $\ge 0$ and not $0$ on all of $[r, s]$. So the function is strictly increasing, and it is $\ge r - 1$. It is of class $\mathcal{K}_\infty$.

(d) The function $r (1 + \cos r)$ is $0$ at $r = \pi$ and positive at $r = \pi/2$. So it is not increasing, and it is not of class $\mathcal{K}$.
:::

::: solution exr:lyct-clf-square
Here $a = x \cdot x^2 = x^3$ and $b = x$. The function $V$ is $C^2$, radially unbounded and positive off $0$. For $x \ne 0$ we have $b \ne 0$, so the condition of @def:lyct-clf holds, and $V$ is a control Lyapunov function. Since $\sqrt{x^6 + x^4} = x^2 \sqrt{1 + x^2}$, Sontag's law is
$$ k(x) = -\frac{x^3 + x^2 \sqrt{1 + x^2}}{x^2} \, x = -x^2 - x \sqrt{1 + x^2} \qquad (x \ne 0) . $$
The closed loop is $x' = x^2 + k(x) = -x \sqrt{1 + x^2}$, and $\dot V = -x^2 \sqrt{1 + x^2} = -\sqrt{a^2 + b^4}$. The law tends to $0$ as $x \to 0$, so it is continuous at $0$, and $V$ has the small control property by part 2 of @thm:lyct-sontag. Directly: for $0 < |x| < \delta$ the value $u = -x^2 - 2x$ has $|u| < \delta^2 + 2\delta$ and $a + bu = -2x^2 < 0$.
:::

::: solution exr:lyct-disk-three
In each case the field is a polynomial, so it is locally Lipschitz, and $\nabla h = -2x \ne 0$ on the circle $|x| = 1$. By @thm:lyct-nagumo the disk is positively invariant if and only if $\nabla h \cdot F = -2 x \cdot F \ge 0$ on the circle.

1. Here $x \cdot F = -x_1 x_2 + x_2 x_1 = 0$. The condition holds, and the disk is positively invariant. The solutions run on circles.
2. Here $x \cdot F = -x_1^2 + x_1 x_2^2 - x_2^2 = -1 + x_1 (1 - x_1^2)$ on the circle. On $[-1, 1]$ the function $s - s^3$ has its largest value $2/(3\sqrt 3) \approx 0.385$ at $s = 1/\sqrt 3$. So $\nabla h \cdot F \ge 2(1 - 0.385) > 0$, and the disk is positively invariant.
3. Here $x \cdot F = x_1 x_2 - x_1 x_2 + x_2^2 = x_2^2$, so $\nabla h \cdot F = -2 < 0$ at $(0, 1)$. The condition fails, and the disk is not positively invariant. The solution from $(0, 1)$ has $(|x|^2)' = 2 x_2^2 = 2 > 0$ at $t = 0$, so it leaves the disk at once.
:::

::: solution exr:lyct-spikes
1. For each integer $k \ge 2$ let $T_k(t) = k \max \{ 0, 1 - k^3 |t - k| \}$, a triangle of height $k$ on the interval $[k - k^{-3}, k + k^{-3}]$. These intervals are disjoint, since $k^{-3} \le \frac18$. Put $g = \sum_{k \ge 2} T_k$. Near each point at most one term is not $0$, so $g$ is continuous, and $g \ge 0$, $g(k) = k$. The area of $T_k$ is $\frac12 \cdot 2k^{-3} \cdot k = k^{-2}$. So $\int_0^t g$ does not decrease and is bounded by $\sum_{k \ge 2} k^{-2} = \pi^2/6 - 1 \approx 0.645$. Hence it has a finite limit. But $g(k) = k \to \infty$. The function is not uniformly continuous: $g(k) - g(k + k^{-3}) = k$.
2. If $|g'| \le L$, then $|g(s) - g(t)| \le L |s - t|$ by the mean value theorem, so $g$ is uniformly continuous. By @lem:lyct-barbalat, $g(t) \to 0$. The sign of $g$ is not needed.
:::

::: solution exr:lyct-iss-product
The field $f(x, u) = -x^3 + xu$ is continuous, with a continuous derivative in $x$, and $f(0, 0) = 0$. With $V = \frac12 x^2$,
$$ \nabla V \cdot f = -x^4 + x^2 u \le -x^4 + x^2 |u| . $$
If $|x| \ge \sqrt{2|u|}$, then $x^2 |u| \le \frac12 x^4$ and $\nabla V \cdot f \le -\frac12 x^4$. So @eq:lyct-iss-lyapunov holds with $\chi(s) = \sqrt{2s}$ and $\alpha(r) = \frac12 r^4$, and the system is input-to-state stable by @thm:lyct-iss.

The proof gives $\gamma(s) = \alpha_1^{-1}(2 \alpha_2(\chi(s)))$. Here $\alpha_2(\chi(s)) = \frac12 \cdot 2s = s$ and $\alpha_1^{-1}(y) = \sqrt{2y}$, so $\gamma(s) = \sqrt{4s} = 2 \sqrt s$. For the constant input $u = s > 0$ the equation $-x^3 + sx = 0$ has the roots $0$ and $\pm \sqrt s$. The solution that starts at $\sqrt s$ stays there, and the bound @eq:lyct-iss gives $\sqrt s \le \beta(\sqrt s, t) + \gamma(s)$ for all $t$. As $t \to \infty$, each valid $\gamma$ has $\gamma(s) \ge \sqrt s$. The proof loses only the factor $2$.
:::

::: solution exr:lyct-small-input
1. The equation is linear in $x$: $x' = (-1 + u(t)) x$. The function $x(t) = x(0) \exp \int_0^t (-1 + u(s)) \, ds$ is absolutely continuous on each compact interval and satisfies the equation almost everywhere, so it is the solution. If $|u| \le \frac12$ almost everywhere, the integral is at most $-t/2$, and $|x(t)| \le e^{-t/2} |x(0)|$.
2. The input $u = 1$ gives $x' = 0$, so $x(t) = x(0)$ for all $t$. So no bound $C e^{-\mu t} |x(0)|$ with $\mu > 0$, and no other bound that tends to $0$, holds for $x(0) \ne 0$.
3. Here $f(0, u) = 0$ for every $u$, so the input never moves the state away from $0$. It only changes the rate of decay. The term $\gamma(\lVert u \rVert_t)$ of @eq:lyct-iss is needed for inputs that push the state off $0$, as in $x' = -x + u$.
:::

::: solution exr:lyct-swing-sharp
Take $\theta = \pi$ and $\theta' = 2/\sqrt 3$, so $\theta'^2 = \frac43$. Then $E = \frac23 - 1 - 1 = -\frac43$, which lies in $[-2, 0]$, and $|\cos \theta| = 1$. So
$$ |k E \theta' \cos \theta| = k \cdot \frac43 \cdot \frac{2}{\sqrt 3} = \frac{8}{3 \sqrt 3} \, k = \Big( \frac43 \Big)^{3/2} k \approx 1.5396 \, k . $$
The proof of part 4 used $|\cos \theta| \le 1$ and $\frac12 \theta'^2 \le 2 - r$ with $r = -E$. Both are equalities at the bottom, $\theta = \pi$, and the value $r = \frac43$ is the point where $2r^2 (2 - r)$ is largest. So the bound of part 4 is the largest value of $|u|$ on the set $-2 \le E \le 0$.
:::

::: solution exr:lyct-square-brockett
1. Let $N$ be a neighbourhood of $(0, 0)$. Each value $(x_2^2, u)$ has a first component $\ge 0$, so no point $(-\varepsilon, 0)$ with $\varepsilon > 0$ lies in the image of $N$. Let $k$ be locally Lipschitz with $k(0) = 0$. The closed-loop field $F(x) = (x_2^2, k(x))$ is locally Lipschitz with $F(0) = 0$, and $F(B_r)$ lies in the half plane $y_1 \ge 0$, so it contains no ball about $0$. By @thm:lyct-brockett the origin is not asymptotically stable for $x' = F(x)$.
2. For each admissible control the solution has $x_1(t) = x_1(0) + \int_0^t x_2(s)^2 \, ds \ge x_1(0) > 0$. So $x(t)$ does not tend to $0$. No control steers the state to $0$, whether it comes from a law or not, and whether the law is continuous or not.
3. The derivative of $(x_2^2, u)$ at $(0, 0)$ gives $A = 0$ and $b = e_2$. Then $[b, Ab]$ has the columns $e_2$ and $0$, with the rank $1 < 2$. The linear part is not controllable.
:::

::: solution exr:lyct-swing-compute
The start has $E(0) = \frac12 \cdot 0.01 - 2 = -1.995$. Runge-Kutta steps of size $0.001$ give these numbers. The program tests at each step whether the state, with the angle in $(-\pi, \pi]$, lies in $Q$.

- For $k = 0.12$ the energy increases at each step. It passes $-1$ at $t \approx 29.5$ and $-0.1$ at $t \approx 62.5$. The state enters $Q$ at $t \approx 137.4$, at $(\theta, \theta') \approx (0.068, -0.042)$. The largest $|u|$ before the switch is $0.1824$, below the bound $(4/3)^{3/2} \cdot 0.12 \approx 0.1848$. After the switch the largest $|u|$ is $0.053$, and the state tends to $0$.
- For $k = 0.06$ the energy also increases at each step. The state enters $Q$ at $t \approx 269.8$, at $(\theta, \theta') \approx (-0.067, 0.034)$. The largest $|u|$ before the switch is $0.09237$, a little below the bound $0.09238$. This solution passes near the state of @exr:lyct-swing-sharp.

Halving $k$ nearly doubles the time, because $E' = -k E (\theta' \cos \theta)^2$ has the factor $k$. The function `SwingUp` of the Go package `examples/C24/lyapunov` computes the same numbers.
:::

::: solution exr:lyct-backstep-double
1. Here $n = 1$, $f = 0$, $g = 1$ and $\xi = x_2$. The condition @eq:lyct-virtual holds: $x_1 (-a x_1) = -a x_1^2 < 0$ for $x_1 \ne 0$. The law @eq:lyct-backstep-law is
$$ u = -a x_2 - x_1 - c (x_2 + a x_1) = -(1 + ac) x_1 - (a + c) x_2 . $$
The closed loop $x_1' = x_2$, $x_2' = u$ has the characteristic polynomial $s^2 + (a + c) s + (1 + ac)$. So $p = a + c$ and $q = 1 + ac$.
2. The double root $-2$ needs $p = 4$ and $q = 4$, so $a + c = 4$ and $ac = 3$. Hence $a = 1$, $c = 3$ or $a = 3$, $c = 1$.
3. For $a, c > 0$ we have $p > 0$ and $q - 1 = ac > 0$. Also $ac \le ((a + c)/2)^2 = p^2/4$. Conversely, let $p > 0$ and $1 < q \le 1 + p^2/4$. The equation $\lambda^2 - p \lambda + (q - 1) = 0$ has a discriminant $p^2 - 4(q - 1) \ge 0$, so its roots are real. Their sum $p$ and product $q - 1$ are positive, so both roots are positive, and they serve as $a$ and $c$. The double root $-\frac12$ needs $q = \frac14 < 1$, so backstepping with these $V$ and $\alpha$ cannot give it.
:::

::: solution exr:lyct-cascade-slow
1. The field is a polynomial, so solutions are unique. By Section 5.3, $z(t) = z_0 / \sqrt{1 + 2 z_0^2 t}$, which exists for all $t \ge 0$. Then $x$ solves the linear equation $x' = (-1 + z(t)) x$, so $x(t) = x(0) \exp(-t + I(t))$ with $I(t) = \int_0^t z$. For $z_0 \ne 0$,
$$ I(t) = \int_0^t \frac{z_0 \, ds}{\sqrt{1 + 2 z_0^2 s}} = \frac{\sqrt{1 + 2 z_0^2 t} - 1}{z_0} , $$
and $I = 0$ for $z_0 = 0$. The solution exists for all $t \ge 0$.
2. For $p \ge 0$ we have $(1 + \sqrt p)^2 \ge 1 + p$, so $\sqrt{1 + p} - 1 \le \sqrt p$. With $p = 2 z_0^2 t$ this gives $|I(t)| \le \sqrt{2t}$. Then
$$ -t + I(t) \le -t + \sqrt{2t} = \tfrac12 - \big( \sqrt t - \tfrac{1}{\sqrt 2} \big)^2 \le \tfrac12 , $$
so $|x(t)| \le \sqrt e \, |x(0)|$.
3. *Stability.* By part 2 and $|z(t)| \le |z_0|$, the solution has $|(x(t), z(t))| \le |x(t)| + |z(t)| \le (1 + \sqrt e) \, |(x(0), z_0)|$. For $\varepsilon > 0$ take $\delta = \varepsilon / (1 + \sqrt e)$. *Attraction.* The bound of part 2 gives $-t + I(t) \le -t + \sqrt{2t} \to -\infty$, so $x(t) \to 0$, and $z(t) \to 0$. So the origin is globally asymptotically stable. The first system $x' = -x + xu$ is not input-to-state stable, since $u = 2$ gives $x(t) = x(0) e^t$. So @thm:lyct-cascade does not apply, and its conclusion still holds. The integral of $z$ grows only like $\sqrt t$, more slowly than the decay $-t$.
:::

::: solution exr:lyct-bounded-damping
1. For a row vector $b$, $|b| / \sqrt{1 + |b|^2} < 1$, so $|u| < 1$. The map $y \mapsto y / \sqrt{1 + |y|^2}$ of $\mathbb{R}^m$ is $C^\infty$, since $1 + |y|^2 > 0$. The function $b = \nabla V^{\mathsf T} G$ is $C^1$, because $V$ is $C^2$ and $G$ is $C^1$. So the law is $C^1$, and so is the closed-loop field $F = f + G u$. Since $V$ has its minimum at $0$, $\nabla V(0) = 0$, so $b(0) = 0$, $u(0) = 0$ and $F(0) = 0$.
2. Along the closed loop
$$ \dot V = a + b u = a - \frac{|b|^2}{\sqrt{1 + |b|^2}} \le 0 , $$
since $a \le 0$. We use part 2 of @thm:lyct-global with the $C^1$ field $F$. Let $x \colon \mathbb{R} \to \mathbb{R}^n$ solve $x' = F(x)$ with $\dot V(x(t)) = 0$ for all $t$. Both terms above are $\le 0$, so $a(x(t)) = 0$ and $b(x(t)) = 0$ for all $t$. Then $u = 0$ along $x$, so $x$ solves $x' = f(x)$ on $\mathbb{R}$, with $a = 0$ and $b = 0$ along it. By the hypothesis of @prop:lyct-damping, $x \equiv 0$. So the origin is globally asymptotically stable.
3. Here $a = x_1 x_2 - x_2 x_1 = 0$ and $b = x_2$. A free solution with $x_2 \equiv 0$ has $x_1 = -x_2' = 0$, so the hypotheses hold, and $u = -x_2 / \sqrt{1 + x_2^2}$. Let $x(0) \ne 0$. By uniqueness $x(t) \ne 0$ for all $t$, since $0$ is an equilibrium, so $r = |x|$ is $C^1$. Then $(r^2)' = 2 x_1 x_2 + 2 x_2 (-x_1 + u) = 2 x_2 u$, so $r' = x_2 u / r \ge -|u| \ge -1$, and $r(t) \ge r(0) - t$. Suppose that $|x(t)| \le C e^{-\mu t} |x(0)|$ for all starts and all $t \ge 0$. Take $|x(0)| = R$ and $t = R/2$. Then $R/2 \le |x(R/2)| \le C e^{-\mu R/2} R$, so $C e^{-\mu R/2} \ge \frac12$ for all $R > 0$. This is false for large $R$. So the closed loop is not globally exponentially stable.
:::

::: solution exr:lyct-cubic-error
1. The origin is an equilibrium, so by uniqueness a solution with $x(0) \ne 0$ never reaches $0$. Then $y = 1/x^2$ is $C^1$, and
$$ y' = -\frac{2x'}{x^3} = -\frac{2(-x^3 + \gamma x)}{x^3} = 2 - 2 \gamma y . $$
So $y(t) = e^{-2\gamma t} y(0) + (1 - e^{-2\gamma t}) / \gamma$, which lies between $y(0)$ and $1/\gamma$ and is positive. Hence $x(t) = \operatorname{sgn}(x(0)) / \sqrt{y(t)}$ on all of $[0, \infty)$, and $x(t) \to \operatorname{sgn}(x(0)) \sqrt \gamma$.
2. Put $p(x) = -x^3 + \delta$. It is strictly decreasing, with the only zero $x_* = \delta^{1/3}$. A solution never crosses the equilibrium $x_*$, by uniqueness. Let $x(0) < x_*$. Then $x' = p(x) > 0$, so $x$ increases and stays below $x_*$. It exists for all $t \ge 0$ and has a limit $L \le x_*$. If $L < x_*$, then $x' \ge p(L) > 0$ for all $t$, and $x \to \infty$, which is false. So $L = x_*$. The case $x(0) > x_*$ is the same with the signs reversed.
3. Suppose that $V$ with the constants $c_1, \dots, c_4$ of part (3) of @thm:lyct-converse existed on a ball $B_r$ for $f(x) = -x^3$. Put $M = (c_4/c_3) \sqrt{c_2/c_1}$, and take $g = \delta$ with $\delta < (c_3/c_4) \, r \sqrt{c_1/c_2}$. Part 2 of @prop:lyct-robust, for the start $x(0) = 0$, gives $\limsup |x(t)| \le M \delta$. By part 2 of this exercise the limit is $\delta^{1/3}$, and $\delta^{1/3} > M \delta$ for $\delta < M^{-3/2}$. This is a contradiction, so no such $V$ exists. This agrees with @thm:lyct-converse, since $Df(0) = 0$ is not a Hurwitz matrix. Without exponential stability a small error can move the state much further than its own size.
:::

::: solution exr:lyct-wall
For an admissible control $u$ with $|u| \le 1$, the solution is $v(t) = v_0 + \int_0^t u$ and $x(t) = x_0 + \int_0^t v$.

1. A start outside $S$ has $x_0 < 0$, or $v_0 < 0$ and $0 \le x_0 < \frac12 v_0^2$. In the first case $x(0) < 0$. In the second case $v(t) \le v_0 + t$ for all $t$. At $T = -v_0 > 0$,
$$ x(T) \le x_0 + v_0 T + \tfrac12 T^2 = x_0 - \tfrac12 v_0^2 < 0 . $$
2. Use $u = 1$ while $v < 0$ and $u = 0$ afterwards. *The case $v_0 \ge 0$.* Then $x_0 \ge 0$, the control is $u = 0$, $v \equiv v_0 \ge 0$, and $x(t) = x_0 + v_0 t \ge 0$. *The case $v_0 < 0$.* Then $x_0 \ge \frac12 v_0^2$. On $[0, T]$ with $T = -v_0$ we have $v = v_0 + t \le 0$ and $x(t) = x_0 + v_0 t + \frac12 t^2$. This decreases to $x(T) = x_0 - \frac12 v_0^2 \ge 0$. After $T$ the speed is $0$ and $x$ stays at $x(T) \ge 0$. With part 1, $S$ is the largest set from which $x \ge 0$ can be kept.
3. Write the system as @eq:lyct-affine with $f(x, v) = (v, 0)$ and $G = (0, 1)^{\mathsf T}$. For $h = x$ we get $a = v$ and $b = 0$ at every point. So the definition asks for $a + \alpha(h) > 0$ on all of $D$. But $D \supseteq C$ contains $(0, -1)$, where $a + \alpha(0) = -1 < 0$. So $h$ is not a control barrier function, for any $D$ and $\alpha$. The control acts on $h$ only through $v$, one derivative later, as in the failing case at the end of Section 5.8.
:::

::: solution exr:lyct-clf-square-plus
1. The function $W$ is $C^2$, $W(0) = 0$, $W > 0$ off $0$, and $W \ge V$, so $W$ is radially unbounded. Put $\lambda = 1 + 2V$, so that $\lambda \ge 1 > 0$. Then $\nabla W = \lambda \nabla V$, hence $a_W = \lambda a$ and $b_W = \lambda b$. For $x \ne 0$ with $b_W(x) = 0$ we get $b(x) = 0$, so $a(x) < 0$ and $a_W(x) = \lambda a(x) < 0$.
2. For each $u$, $a_W + b_W u = \lambda (a + bu)$ has the sign of $a + bu$. So the $\delta$ and the small values $u$ that serve for $V$ also serve for $W$.
3. For $\beta > 0$, $\phi(\lambda a, \lambda^2 \beta) = (a + \sqrt{a^2 + \lambda^2 \beta^2}) / (\lambda \beta)$. So for $b \ne 0$,
$$ k_W = -\phi(\lambda a, \lambda^2 |b|^2) \, \lambda b^{\mathsf T} = -\frac{a + \sqrt{a^2 + \lambda^2 |b|^4}}{|b|^2} \, b^{\mathsf T} , \qquad k_V = -\frac{a + \sqrt{a^2 + |b|^4}}{|b|^2} \, b^{\mathsf T} . $$
At each $x \ne 0$ with $b(x) \ne 0$ we have $\lambda > 1$, so $k_W(x) \ne k_V(x)$. For $x' = x + u$ with $V = \frac12 x^2$ we have $a = x^2$, $b = x$ and $\lambda = 1 + x^2$. So $k_V(x) = -(1 + \sqrt 2) x$ and
$$ k_W(x) = -\Big( 1 + \sqrt{1 + (1 + x^2)^2} \Big) x . $$
For example $k_V(1) \approx -2.414$ and $k_W(1) = -(1 + \sqrt 5) \approx -3.236$. Both laws have the slope $-(1 + \sqrt 2)$ at $0$.
:::

::: solution exr:lyct-lean-sontag
Since $b \ne 0$, $b \cdot (-(a + s)/b) = -(a + s)$ with $s = \sqrt{a^2 + b^4}$, so $a + bk = -s$. Since $b^4 > 0$, $a^2 + b^4 > 0$, so $s > 0$ and $a + bk < 0$. Finally $(-s)^2 = s^2 = a^2 + b^4$ by `Real.sq_sqrt`, which needs $a^2 + b^4 \ge 0$. Lean with Mathlib accepts this proof.

```lean
import Mathlib

/-- The scalar form of Sontag's formula. For real `a` and `b ≠ 0`, the value
`k = -(a + √(a² + b⁴)) / b` gives `a + b k = -√(a² + b⁴)`, a negative number
whose square is `a² + b⁴`. -/
theorem sontag_scalar (a b : ℝ) (hb : b ≠ 0) :
    a + b * (-(a + Real.sqrt (a ^ 2 + b ^ 4)) / b) = -Real.sqrt (a ^ 2 + b ^ 4) ∧
      a + b * (-(a + Real.sqrt (a ^ 2 + b ^ 4)) / b) < 0 ∧
      (a + b * (-(a + Real.sqrt (a ^ 2 + b ^ 4)) / b)) ^ 2 = a ^ 2 + b ^ 4 := by
  have hk : a + b * (-(a + Real.sqrt (a ^ 2 + b ^ 4)) / b) = -Real.sqrt (a ^ 2 + b ^ 4) := by
    rw [mul_div_assoc', mul_div_cancel_left₀ _ hb]
    ring
  have hb4 : 0 < b ^ 4 := Even.pow_pos (by decide) hb
  have hpos : 0 < a ^ 2 + b ^ 4 := by positivity
  refine ⟨hk, ?_, ?_⟩
  · rw [hk]
    exact neg_neg_of_pos (Real.sqrt_pos.mpr hpos)
  · rw [hk, neg_sq, Real.sq_sqrt hpos.le]
```
:::
