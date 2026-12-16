---
title: Solutions
---

## Check yourself

::: answer chk:bvp-problems
1. The solutions of $y'' = 0$ are $y = c_1 t + c_2$. The condition $y(0) = 1$ gives $c_2 = 1$, and $y'(1) = c_1 = 2$. So $y = 2t + 1$.
2. The condition $y(0) = 0$ leaves $y = c \sin 2t$, and $y(b) = c \sin 2b = 1$ has exactly one solution $c$ when $\sin 2b \ne 0$, that is, when $b$ is not a multiple of $\frac{\pi}{2}$. For those multiples there is no solution.
3. They are not separated, since each involves both ends: $B_1 y = y(0) - y(1)$ and $B_2 y = y'(0) + y'(1)$.
:::

::: answer chk:bvp-alternative
1. The homogeneous problem has the solutions $c \sin \omega t$ with $\sin \omega \pi = 0$, so the second case holds exactly when $\omega$ is a positive integer.
2. By @prop:bvp-solvability with $z = \sin t$, a solution exists only if $\int_0^\pi t \sin t \, dt = 0$. This integral is $\big[ -t \cos t + \sin t \big]_0^\pi = \pi$, so there is no solution.
3. The solutions of $y'' = 0$ are $c_1 t + c_2$, and $y' = c_1 = 0$ at both ends, so they are the constants. If $y$ solves $y'' = g$ with these conditions, then $\int_0^1 g \, dt = y'(1) - y'(0) = 0$.
:::

::: answer chk:bvp-green
1. For $g(s) = s$,
$$ y(t) = (1 - t) \int_0^t s^2 \, ds + t \int_t^1 (1 - s) s \, ds = \frac{(1 - t) t^3}{3} + t \Big( \frac16 - \frac{t^2}{2} + \frac{t^3}{3} \Big) = \frac{t - t^3}{6} , $$
and $y(\frac12) = \frac{1}{16}$.
2. By the formula of @ex:bvp-green-tent with $a = 0$, $b = 2$: $G_0(t, s) = \frac12 t (2 - s)$ for $t \le s$ and $\frac12 s (2 - t)$ for $s \le t$. The slope in $t$ is $\frac12 (2 - s)$ on the left of $s$ and $-\frac{s}{2}$ on the right, and the difference is $-1$.
3. Not in general. By Abel's formula the Wronskian of $y'' + t y' = 0$ is $W(s) = W(0) e^{-s^2/2}$, and $G(t, s) = u(\min) v(\max) / W(s)$ changes when $t$ and $s$ are exchanged, since $W(s) \ne W(t)$ for $s \ne t$ in $[0, 1]$. Multiplication by $P = e^{t^2/2}$ gives the self-adjoint form $(e^{t^2/2} y')' = e^{t^2/2} g$, and the kernel of @prop:bvp-green-symmetric for it is symmetric.
:::

::: answer chk:bvp-maximum
1. $y = t^2$ has $y'' = 2 \ge 0$ and its minimum at $0$. The theorem is about maxima. Applied to $-y$ it would need $y'' \le 0$.
2. Here $q = e^t \ge 0$ and $g = 1 \ge 0$, so $y \ge 0$ by @prop:bvp-green-sign. The bound @eq:bvp-max-bound with $K = 1$ and $b - a = 1$ gives $y \le \frac18$.
3. It gives $\gamma + p > 0$, so $z'' + p z' = \gamma (\gamma + p) e^{\gamma(t - c)} > 0$, which is the strict inequality that the contradiction at $t_1$ needs.
:::

::: answer chk:bvp-eigen
1. By @prop:bvp-dirichlet-eigen with $L = 2$: $\lambda_n = \frac{n^2 \pi^2}{4}$ for $n \ge 1$, with the eigenfunctions $\sin \frac{n\pi t}{2}$.
2. The integration by parts of the proof works, since $y y'$ vanishes at both ends, so $\lambda > 0$. Then $y = \sin \mu t$ with $\lambda = \mu^2$, and $y'(1) = \mu \cos \mu = 0$ gives $\mu = (n - \frac12)\pi$. So $\lambda_n = (n - \frac12)^2 \pi^2$ for $n \ge 1$, with the eigenfunctions $\sin (n - \frac12)\pi t$.
3. $b_1 = 2 \int_0^1 \sin \pi t \, dt = \frac{4}{\pi}$.
:::

::: answer chk:bvp-nonlinear
1. $f(t, y) = \frac12 \sin y + t$ has $|f_y| \le \frac12$, so $L = \frac12$ and $\kappa = \frac{1}{2 \cdot 8} = \frac{1}{16} < 1$. @thm:bvp-nonlinear gives exactly one solution for all end values.
2. The derivative of $2 \arctan y$ is $\frac{2}{1 + y^2} \le 2$, so $L = 2$, and the condition is $\frac{2 b^2}{8} < 1$, that is, $b < 2$. Since $2 \arctan y$ is increasing, the monotone argument gives uniqueness on every interval, but not existence.
3. With $\ell = 0$ and $f(s, 1) = 1$, $T y_0(t) = -\int_0^1 G_0(t, s) \, ds = -\frac12 t (1 - t)$.
:::

::: answer chk:bvp-numerics
1. $y(t; m) = m \sinh t$, so $F(m) = m \sinh 1 - 1$. With $F(0) = -1$ and $F(1) = \sinh 1 - 1$, the secant step gives $m_2 = 1 - \frac{\sinh 1 - 1}{\sinh 1} = \frac{1}{\sinh 1} = 0.85092$, the exact slope.
2. The equations are $2 y_1 - y_2 = \frac{1}{16}$, $-y_1 + 2 y_2 - y_3 = \frac{1}{16}$ and $-y_2 + 2 y_3 = \frac{1}{16}$, with the solution $y_1 = y_3 = \frac{3}{32}$, $y_2 = \frac18$. These are the exact values of $\frac12 t(1 - t)$, since $y'''' = 0$.
3. It is divided by $100$.
:::

## Exercises

::: solution exr:bvp-simple
1. $y = \frac12 t^2 + c_1 t + c_2$ with $c_2 = 0$ and $\frac12 + c_1 = 0$, so $y = \frac12 t (t - 1)$. This is $-1$ times $\int_0^1 G_0(t, s) \, ds = \frac12 t(1 - t)$, as it should be, since $-y = \frac12 t(1-t)$ solves $-y'' = 1$.
2. $y(0) = 0$ gives $c_2 = 0$, and $y'(1) = 1 + c_1 = 0$ gives $y = \frac12 t^2 - t$.
3. $y'(0) = c_1 = 0$, and then $y'(1) = 1 \ne 0$. The homogeneous problem has the constant solutions, so the problem is in the second case of @thm:bvp-alternative, and the condition of @chk:bvp-alternative, $\int_0^1 1 \, dt = 0$, fails.
:::

::: solution exr:bvp-which
1. $y(0) = 0$ leaves $y = c \sin t$, and $y'(\pi) = -c = 1$. Exactly one solution, $y = -\sin t$.
2. $y'(0) = 0$ leaves $y = c \cos t$, and $y'(\pi) = -c \sin \pi = 0 \ne 1$. No solution.
3. $y(0) = 1$ gives $y = \cos t + c \sin t$, and $y(\frac{\pi}{2}) = c = 0$. Exactly one solution, $y = \cos t$.
4. $y(0) = 0$ leaves $y = c \sin 2t$, which vanishes at $\pi$ for each $c$. Infinitely many solutions.
:::

::: solution exr:bvp-neumann
1. The solutions are $y = c_1 \cosh \mu t + c_2 \sinh \mu t$. Then $y'(0) = c_2 \mu = 0$ gives $c_2 = 0$, and $y'(\pi) = c_1 \mu \sinh \mu\pi = 0$ gives $c_1 = 0$, since $\sinh \mu \pi > 0$.
2. For $\lambda = 0$ the solutions $c_1 t + c_2$ with $y' = 0$ at the ends are the constants. For $\lambda = \mu^2 > 0$, $y'(0) = 0$ leaves $y = c \cos \mu t$, and $y'(\pi) = -c \mu \sin \mu \pi = 0$ needs $\mu = n$. So the eigenvalues are $n^2$ for $n \ge 0$, with the eigenfunctions $\cos nt$, as in @prop:bvp-dirichlet-eigen with $L = \pi$.
:::

::: solution exr:bvp-cable
1. $y' = \sinh\big( k(t - t_0) \big)$ and $y'' = k \cosh\big( k(t - t_0) \big)$. Since $1 + \sinh^2 = \cosh^2$ and $\cosh > 0$, $k \sqrt{1 + y'^2} = k \cosh\big( k(t - t_0) \big) = y''$.
2. By symmetry $t_0 = 0$, and $\cosh 1 + c = 2$ gives $c = 2 - \cosh 1 = 0.45692$. The lowest point is $(0, 1 + c) = (0, 1.45692)$.
3. The equations are $\cosh(1 + t_0) + c = 0$ and $\cosh(1 - t_0) + c = 1$. Their difference is $\cosh(1 - t_0) - \cosh(1 + t_0) = -2 \sinh 1 \sinh t_0 = 1$, so $\sinh t_0 = -\frac{1}{2 \sinh 1}$ and $t_0 = -0.41357$. Then $c = -\cosh(1 + t_0) = -1.17694$. The lowest point is at $t_0$, on the side of the lower post.
:::

::: solution exr:bvp-green-mixed
1. $y = c_1 t + c_2$ with $y(0) = c_2 = 0$ and $y'(1) = c_1 = 0$.
2. For $L y = y''$ the construction gives $u = -t$ and $v = 1$; take $u = t$. Then $W = u v' - u' v = -1$, and @eq:bvp-green-formula gives $-t$ for $t \le s$ and $-s$ for $s \le t$, that is, $-\min(t, s)$. The Green's function of $-y''$ is $\min(t, s)$.
3. $y(t) = \int_0^t s \, ds + \int_t^1 t \, ds = \frac{t^2}{2} + t(1 - t) = t - \frac{t^2}{2}$. This is $-1$ times the answer of the second part of @exr:bvp-simple, since there the equation was $y'' = 1$.
:::

::: solution exr:bvp-green-helmholtz
1. For $L y = y'' - y$ take $u = \sinh t$ with $u(0) = 0$ and $v = \sinh(1 - t)$ with $v(1) = 0$. Then
$$ W = u v' - u' v = -\sinh t \cosh(1 - t) - \cosh t \sinh(1 - t) = -\sinh 1 . $$
@eq:bvp-green-formula gives $-\frac{\sinh t \sinh(1 - s)}{\sinh 1}$ for $t \le s$, and the Green's function of $-y'' + y$ is $-1$ times this, which is the given formula.
2. For $0 \le t, s \le 1$ both factors $\sinh \min(t, s)$ and $\sinh(1 - \max(t, s))$ are at least $0$, so $G \ge 0$. The formula does not change when $t$ and $s$ are exchanged.
3. The constant $1$ is a particular solution, and the solution is $1 + c_1 \cosh(t - \frac12) + c_2 \sinh(t - \frac12)$. Symmetry about $\frac12$ gives $c_2 = 0$, and $y(0) = 0$ gives $c_1 = -1/\cosh \frac12$. The same function comes out of $\int_0^1 G(t, s) \, ds$.
:::

::: solution exr:bvp-shooting-linear
1. The function $t$ solves the equation, so $y(t; m) = t + (m - 1) \sin t$, which has $y(0) = 0$ and $y'(0) = m$. Then $F(m) = 1 + (m - 1) \sin 1 - 2 = (m - 1) \sin 1 - 1$.
2. $F(m) = 0$ gives $m = 1 + \frac{1}{\sin 1} = 1 + 1.18840 = 2.18840$.
3. $F(0) = -\sin 1 - 1$ and $F(1) = -1$, so $m_2 = 1 - (-1) \frac{1 - 0}{-1 + \sin 1 + 1} = 1 + \frac{1}{\sin 1}$. The equation is linear, so $F$ is affine by @prop:bvp-shooting, and the secant is the graph of $F$.
:::

::: solution exr:bvp-tridiagonal-small
1. With $h^2 = \frac{1}{16}$ and $g(t_i) = \frac{i}{4}$ the equations are
$$ 2 y_1 - y_2 = \tfrac{1}{64} , \qquad -y_1 + 2 y_2 - y_3 = \tfrac{2}{64} , \qquad -y_2 + 2 y_3 = \tfrac{3}{64} . $$
The elimination gives $m_1 = 2$, $x_1 = \frac{1}{128}$; $c_1 = -\frac12$, $m_2 = \frac32$, $x_2 = \frac{5}{192}$; $c_2 = -\frac23$, $m_3 = \frac43$, $x_3 = \frac{7}{128}$. Back substitution gives $y_3 = \frac{7}{128}$, $y_2 = \frac{5}{192} + \frac23 \cdot \frac{7}{128} = \frac{1}{16}$ and $y_1 = \frac{1}{128} + \frac12 \cdot \frac{1}{16} = \frac{5}{128}$.
2. The exact solution is $y = \frac16 (t - t^3)$, from @chk:bvp-green, with $y(\frac14) = \frac{5}{128}$, $y(\frac12) = \frac{8}{128}$ and $y(\frac34) = \frac{7}{128}$. The proof of @thm:bvp-finite-difference bounds the error by $M_4 = \max |y''''|$, and here $y'''' = 0$. The difference quotient @eq:bvp-central-difference is exact for cubics, so the exact values solve the system.
:::

::: solution exr:bvp-solvability
1. $\int_0^\pi \sin 2t \sin t \, dt = \int_0^\pi 2 \sin^2 t \cos t \, dt = \big[ \frac23 \sin^3 t \big]_0^\pi = 0$. The function $-\frac13 \sin 2t$ has $y'' + y = \frac43 \sin 2t - \frac13 \sin 2t = \sin 2t$ and vanishes at $0$ and $\pi$, and the solutions are this function plus the multiples of $\sin t$.
2. $\int_0^\pi \sin^2 t \, dt = \frac{\pi}{2} \ne 0$.
3. $\int_0^\pi (t - \frac{\pi}{2}) \sin t \, dt = \pi - \frac{\pi}{2} \cdot 2 = 0$, so there is a solution. The function $t - \frac{\pi}{2} + A \cos t$ solves the equation, and $y(0) = 0$ gives $A = \frac{\pi}{2}$; then $y(\pi) = \frac{\pi}{2} - \frac{\pi}{2} = 0$. The solutions are $t - \frac{\pi}{2} + \frac{\pi}{2} \cos t + c \sin t$.
:::

::: solution exr:bvp-compute
1. With $4000$ Runge-Kutta steps, $F$ changes its sign between $-36$ and $-35$ and between $-9$ and $-8$, and the secant method gives the slopes $-8.0000000$ and $-35.858549$. The first agrees with $y'(0) = -8$ of the exact solution.
2. With $M_4 = \max |y''''| = 1$ the bound is $\frac{h^2}{96}$. The largest errors are $8.53 \cdot 10^{-5}$, $2.13 \cdot 10^{-5}$, $5.34 \cdot 10^{-6}$ and $1.33 \cdot 10^{-6}$ for $n = 10, 20, 40, 80$, below the bounds $1.04 \cdot 10^{-4}$, $2.60 \cdot 10^{-5}$, $6.51 \cdot 10^{-6}$ and $1.63 \cdot 10^{-6}$, with the ratio $4.0$ between neighbours.
3. Shooting with $100$ Runge-Kutta steps gives $y(\frac12) = 0.1131811$, close to the exact $1 - 1/\cosh\frac12 = 0.11318112$, with an error of about $2 \cdot 10^{-11}$ from the fourth order of the method. Finite differences with $n = 80$ have an error of about $10^{-6}$ there. For this problem shooting is more accurate for the same work, while finite differences extend to problems where shooting is unstable, as in @pit:bvp-shooting-unstable.
:::

::: solution exr:bvp-lean
The two integrals are $\frac{1}{16}$ each. For the first, `intervalIntegral.integral_div` takes out the factor $\frac12$ and `integral_id` gives $\int_0^{1/2} s \, ds = \frac18$. For the second, `intervalIntegral.integral_sub` splits $1 - s$, which needs that both functions are integrable, from continuity, and `intervalIntegral.integral_const` handles the constant. Then `norm_num` does the arithmetic. The file was checked against Mathlib.

```lean
theorem bvp_tent :
    (∫ s in (0:ℝ)..(1/2), s / 2) + (∫ s in (1/2:ℝ)..1, (1 - s) / 2) = 1 / 8 := by
  have h1 : ∫ s in (0:ℝ)..(1/2), s / 2 = 1 / 16 := by
    rw [intervalIntegral.integral_div, integral_id]
    norm_num
  have h2 : ∫ s in (1/2:ℝ)..1, (1 - s) / 2 = 1 / 16 := by
    rw [intervalIntegral.integral_div, intervalIntegral.integral_sub, integral_id,
      intervalIntegral.integral_const]
    · norm_num
    · exact continuous_const.intervalIntegrable _ _
    · exact continuous_id.intervalIntegrable _ _
  rw [h1, h2]
  norm_num
```
:::

::: solution exr:bvp-periodic
1. All solutions $c_1 \cos t + c_2 \sin t$ of $y'' + y = 0$ have the period $2\pi$, so they meet both conditions.
2. If $y$ is a solution and $z$ is $\cos t$ or $\sin t$, then $\int_0^{2\pi} g z \, dt = \big[ y' z - y z' \big]_0^{2\pi} = 0$, since $y$, $y'$, $z$ and $z'$ take the same values at $0$ and $2\pi$. Conversely, the solutions of the equation are $y_p + c_1 \cos t + c_2 \sin t$. The term with $c_1$ and $c_2$ meets the conditions, so a solution exists exactly when $y_p(2\pi) = y_p(0) = 0$ and $y_p'(2\pi) = y_p'(0) = 0$. Here
$$ y_p(2\pi) = \int_0^{2\pi} \sin(2\pi - s) g(s) \, ds = -\int_0^{2\pi} g \sin s \, ds , \qquad y_p'(2\pi) = \int_0^{2\pi} g \cos s \, ds , $$
which gives the condition.
3. Both integrals vanish for $g = \cos 2t$, and $-\frac13 \cos 2t$ is a periodic solution. The solutions are $-\frac13 \cos 2t + c_1 \cos t + c_2 \sin t$.
:::

::: solution exr:bvp-maximum-q
1. $y'' + y = 0 \ge 0$, and $\sin t$ has its largest value $1$ at $\frac{\pi}{2} \in (0, \pi)$ without being constant.
2. Let $C = \cos \frac{\omega\pi}{2} = \cos \frac{3\pi}{4} = -\frac{1}{\sqrt 2}$. Then $-y'' = \frac{1}{C} \cos\big( \omega(t - \frac{\pi}{2}) \big)$ and $-\omega^2 y = -\frac{1}{C} \cos\big( \omega(t - \frac{\pi}{2}) \big) + 1$, with the sum $1$. At $t = 0$ and $t = \pi$ the cosine is $\cos(\mp \frac{\omega\pi}{2}) = C$, so $y = 0$. At the middle $y(\frac{\pi}{2}) = \frac49 (-\sqrt2 - 1) = -1.073 < 0$, although $g = 1 \ge 0$.
3. In the first part of the proof, on $(\alpha, \beta)$ we have $e'' \ge q e$, and with $q < 0$ and $e > 0$ the right side is negative. So $e'' \ge 0$ fails, and @thm:bvp-maximum cannot be applied.
:::

::: solution exr:bvp-monotone
1. Let $y$ and $z$ be solutions and $e = y - z$, so $e(a) = e(b) = 0$ and $e'' = f(t, y) - f(t, z)$. Where $e > 0$ we have $y > z$, so $e'' \ge 0$. If $e$ had a positive value, then on the largest interval $(\alpha, \beta)$ around that point where $e > 0$, the function $e$ would be convex with $e(\alpha) = e(\beta) = 0$, so $e \le 0$ there, a contradiction. In the same way $e$ has no negative value, so $y = z$.
2. Both $y^3$ and $2 \arctan y$ are increasing, so each problem has at most one solution on every interval.
3. Here $f = \frac32 y^2$ is decreasing for $y < 0$. The difference $e$ of the two solutions is positive on $(0, 1)$, since the second solution lies below the first. Where the second solution is negative and $|z| > |y|$, we get $y^2 < z^2$, so $e'' = \frac32 (y^2 - z^2) < 0$, and the convexity fails.
:::

::: solution exr:bvp-green-trace
1. $\int_0^1 t (1 - t) \, dt = \frac12 - \frac13 = \frac16$.
2. By @eq:bvp-sine-coefficient and the symmetry of $G_0$, the coefficient is $2 \int_0^1 G_0(t, s) \sin (n\pi s) \, ds = \frac{2 \sin n\pi t}{n^2 \pi^2}$, by @eq:bvp-green-eigen.
3. With $s = t$, the uniform convergence allows integration term by term, and $\int_0^1 2 \sin^2 n\pi t \, dt = 1$. So $\frac16 = \sum_{n \ge 1} \frac{1}{n^2 \pi^2}$, which gives $\sum_n \frac{1}{n^2} = \frac{\pi^2}{6}$.
:::

::: solution exr:bvp-fourier-tent
1. With $c = n\pi$, one integration by parts gives $\int_0^1 t(1 - t) \sin ct \, dt = \frac1c \int_0^1 (1 - 2t) \cos ct \, dt$, since the boundary term vanishes. A second gives $\frac{1}{c^2} \big[ (1 - 2t) \sin ct \big]_0^1 + \frac{2}{c^2} \int_0^1 \sin ct \, dt = \frac{2 (1 - \cos c)}{c^3}$. With $\cos n\pi = (-1)^n$, $b_n = \frac{4 (1 - (-1)^n)}{n^3 \pi^3}$.
2. At $t = \frac12$, $\sin \frac{n\pi}{2}$ is $1, -1, 1, \dots$ for $n = 1, 3, 5, \dots$, so $\frac14 = \frac{8}{\pi^3} \big( 1 - \frac{1}{3^3} + \frac{1}{5^3} - \cdots \big)$.
3. The sum of the first $10$ terms is $0.968885$, and $\frac{\pi^3}{32} = 0.968946$. The error is less than the first omitted term $\frac{1}{21^3} = 0.000108$, as for each alternating series with decreasing terms.
:::

::: solution exr:bvp-green-paper
1. In Article 5 Green considers the conducting surface "in communication with the earth", so that its potential is $0$, and a unit charge at $p$. The charge induces an electric density on the surface. $U$ is the total potential, of the point charge and of the induced charge: it behaves like $\frac1r$ near $p$, and it vanishes on the surface. From his theorem on two functions he obtains $V$ at $p$ as the integral over the surface of $\bar V$ times the induced density, with the sign of his formula (6). The density is a multiple of the normal derivative of $U$.
2. Let $z = G_0(\cdot, s)$. On $[0, s]$ and on $[s, 1]$ we have $z'' = 0$, so the integral of $y'' z - y z'' = (y' z - y z')'$ over the two pieces is
$$ -\int_0^1 g z \, dt = \big[ y' z - y z' \big]_0^{s^-} + \big[ y' z - y z' \big]_{s^+}^1 . $$
With $z(0) = z(1) = 0$, $z$ continuous at $s$ and the jump $z'(s^+) - z'(s^-) = -1$, the right side is $-y(s) + \alpha z'(0) - \beta z'(1)$. So $y(s) = \int_0^1 G_0(t, s) g(t) \, dt + \alpha z'(0) - \beta z'(1)$, with $z'(0) = 1 - s$ and $z'(1) = -s$.
3. $G_0(\cdot, s)$ plays the role of $U$: it vanishes at the boundary $\{0, 1\}$ and has the singularity of the one-dimensional problem at $s$, a corner with the jump $-1$ in place of $\frac1r$. The derivatives $z'(0)$ and $-z'(1)$ are the derivatives along the inner normal at the two boundary points. The boundary values $\alpha$, $\beta$ enter weighted by them, as $\bar V$ enters weighted by the normal derivative of $U$.
:::

::: solution exr:bvp-bratu-paper
1. Let $c = \cosh \frac{\theta}{4}$ and $x = (t - \frac12) \frac{\theta}{2}$. Then $u = -2 \ln \cosh x + 2 \ln c$, $u' = -\theta \tanh x$ and $u'' = -\frac{\theta^2}{2} \cosh^{-2} x$. Also $e^u = c^2 \cosh^{-2} x$, so $u'' + \lambda e^u = \cosh^{-2} x \big( \lambda c^2 - \frac{\theta^2}{2} \big)$, which is $0$ when $\theta^2 = 2 \lambda c^2$. At $t = 0$ and $t = 1$, $\cosh x = c$, so $u = 0$.
2. The line $\frac{\theta}{\sqrt{2\lambda}}$ through $0$ touches the convex curve $\cosh \frac{\theta}{4}$ when the values and the slopes agree: $\frac{\theta}{\sqrt{2\lambda}} = \cosh \frac{\theta}{4}$ and $\frac{1}{\sqrt{2\lambda}} = \frac14 \sinh \frac{\theta}{4}$. Dividing gives $\frac{\theta}{4} \tanh \frac{\theta}{4} = 1$. Newton's method gives $x = 1.199679$, so $\theta_c = 4.798715$ and $\lambda_c = \frac{\theta_c^2}{2 \cosh^2 x} = 3.513831$.
3. $\sqrt{\lambda_c} = 1.874521$, which is Bratu's $1.8745$. If $u$ solves $u'' + \lambda e^u = 0$ on $[0, b]$, then $w(\tau) = u(b\tau)$ has $w'' = b^2 u''$, so $w'' + \lambda b^2 e^w = 0$ on $[0, 1]$. Solutions exist on $[0, b]$ for $\lambda b^2 \le \lambda_c$, that is, $\lambda \le \frac{1.8745^2}{b^2}$.
4. With $400$ steps, Newton's method converges from $y = 0$ to the lower solution with $u(\frac12) = 0.14054$, and from $4 \sin \pi t$ to the upper solution with $u(\frac12) = 4.091$, in agreement with the table to the accuracy of the grid.
:::
