---
title: Solutions
---

## Check yourself

::: answer chk:bif-families
1. Its multiplier at $0$ is $\frac12$ for every $\mu$, so the fixed point is hyperbolic at $\mu = 0$, and by @prop:bif-hyperbolic the portrait near $0$ does not change for $\mu$ near $0$.
2. For $\mu = 0.1$ the equilibria are $0$ and $0.1$, with the eigenvalues $f_x = \mu - 2x$ equal to $0.1$ and $-0.1$. The time-one map has the multipliers $e^{0.1} = 1.105$ at $0$ and $e^{-0.1} = 0.905$ at $0.1$.
3. No. With $f(x, \mu) = \mu\sin x$ we have $f(0, \mu) = 0$, $f_x(0, 1) = \cos 0 = 1$ and $f_{x\mu}(0, 1) = 1$, but $f_{xx}(0, 1) = -\sin 0 = 0$, so the last condition of @eq:bif-transcritical-test fails. The fixed points near $0$ are $0$ and the solutions of $\sin x / x = 1/\mu$, two symmetric points for $\mu > 1$: a pitchfork.
:::

::: answer chk:bif-saddle-node
1. $f(0, 0) = 0$, $f_x = 1 - 2x$ is $1$ at $0$, $f_{xx} = -2 \ne 0$ and $f_\mu = 1 \ne 0$. The fixed points satisfy $\mu - x^2 = 0$, so $\rho(x) = x^2$, and $\rho''(0) = 2 = -f_{xx}/f_\mu$.
2. The fixed points satisfy $\mu = xe^{-x}$; for $\mu = 0.2$ they are $0.2592$ and $2.5426$. The multiplier $\mu e^x$ equals $x$ at a fixed point, so $0.2592$ attracts with multiplier $0.2592$, and $2.5426$ repels.
3. Here $f_\mu(x, \mu) = x(1 - x)$, so $f_\mu(0, 1) = 0$: the point $0$ is fixed for every $\mu$. The last condition of @eq:bif-fold-test fails, and the bifurcation is transcritical (@ex:bif-logistic-transcritical).
:::

::: answer chk:bif-normal-forms
1. The monomials $y^\alpha e_i$ with $\lambda_i = \lambda^\alpha$. In degree $2$, $\lambda^\alpha$ is $\frac14$, $\frac18$ or $\frac1{16}$ for $\alpha = (2, 0)$, $(1, 1)$, $(0, 2)$. Only $\frac14 = \lambda_2$ occurs, so $y_1^2 e_2$ is resonant. In degree $3$ the values are $\frac18, \frac1{16}, \frac1{32}, \frac1{64}$, and none is resonant.
2. Here $a = 1$, $b = 0$, so $c = a/2 = \frac12$, and the new map is $-y + y^3 + O(y^4)$ by @eq:bif-flip-normal, with cubic coefficient $a^2 + b = 1$.
3. $z^p \bar z^q$ is resonant when $p = q + 1$. So $z^2 \bar z$ is resonant, and $z^3$ is not.
:::

::: answer chk:bif-hopf
1. $f = -x^3$, $g = -y^3$, so $f_{xxx} = g_{yyy} = -6$ and all second derivatives vanish. Then $a = -12/16 = -\frac34$.
2. The radius is $\sqrt{\alpha'(0)\mu/|a|} = \sqrt\mu$, which is the exact radius.
3. $r^2 = \frac12 (1 \pm \sqrt{0.6})$, so $r = 0.3357$ and $r = 0.9420$. Between them $r' = r(\mu + r^2 - r^4) > 0$, since $\mu + r^2 - r^4 = -0.1 + 0.25 - 0.0625 = 0.0875$ at $r = 0.5$. So the solution moves out to the attracting orbit of radius $0.9420$.
:::

::: answer chk:bif-flip
1. $\lambda(\mu) = -(1 + \mu)$, $\lambda'(0) = -1$, $f_{xx} = 2$, $f_{xxx} = 0$, so $c = 1 > 0$. The cycle exists when $\lambda'(0)\mu/c = -\mu < 0$, that is for $\mu > 0$, and it attracts.
2. If $f$ is increasing, $f'(p) \ge 0$, so the multiplier cannot be $-1$. Also $f$ can have no point of prime period $2$: if $x < f(x)$ then $f(x) \le f^2(x)$, so $f^2(x) \ne x$, and the case $x > f(x)$ is the same.
3. $4 + 2\mu - \mu^2 = 4 + 6.4 - 10.24 = 0.16$, against $1 - 4 \cdot 0.2 = 0.2$. The difference is the term $-\nu^2 = -0.04$ of the exact multiplier.
:::

::: answer chk:bif-neimark-sacker
1. The map rotates by $2\pi/5$ and multiplies the radius by $1 + \mu$. For $\mu < 0$ all orbits tend to $0$, for $\mu > 0$ they go to infinity, and for $\mu = 0$ every circle about $0$ is invariant. No isolated invariant curve exists for $\mu \ne 0$: the cubic coefficient is $d = 0$, and @thm:bif-neimark-sacker does not apply.
2. $\lambda_0 = i$ has $\lambda_0^4 = 1$, so the condition @eq:bif-strong-resonance fails for $k = 4$.
3. The discriminant $1 - 4(\mu - 1)$ is negative for $\mu > \frac54$. At $\mu = 2.1$ the modulus is $\sqrt{\mu - 1} = \sqrt{1.1} = 1.0488$.
:::

::: answer chk:bif-global
1. $2\pi/\sqrt{3} = 3.628$.
2. The Hopf analysis is local: it describes the field in a small neighbourhood of $(1, 0)$ and the orbits of radius about $2\sqrt{\mu + 1}$. At $\mu_c$ the periodic orbit is large and meets the saddle at $(0, 0)$, far from that neighbourhood, and the eigenvalues at both equilibria are still hyperbolic there.
3. The saddle-node on an invariant circle, where the period grows like $|\mu - \mu_c|^{-1/2}$; near a homoclinic loop it grows only like $-\ln|\mu - \mu_c|$.
:::

## Exercises

::: solution exr:bif-fold-flow
1. The equilibria satisfy $\cosh x = \mu$. For $\mu < 1$ there are none, for $\mu = 1$ only $x = 0$, and for $\mu > 1$ there are two, $x = \pm \operatorname{arccosh} \mu$. The derivative $-\sinh x$ is negative at the positive one, which attracts, and positive at the negative one, which repels.
2. With $f = \mu - \cosh x$: $f(0, 1) = 0$, $f_x(0, 1) = -\sinh 0 = 0$, $f_{xx}(0, 1) = -1 \ne 0$ and $f_\mu = 1 \ne 0$.
3. The curve $\mu = \cosh x$ in the $(\mu, x)$-plane opens to the right from its vertex $(1, 0)$; the upper half is attracting and the lower half repelling.
:::

::: solution exr:bif-transcritical-flow
1. The equilibria are $0$, $\mu$ and $-1$; near $0$ only $0$ and $\mu$. The eigenvalue at $0$ is $f_x(0, \mu) = \mu$, and at $\mu$ it is $-\mu(1 + \mu)$.
2. $f = \mu x + (\mu - 1)x^2 - x^3$, so $f_x(0, 0) = 0$, $f_{x\mu}(0, 0) = 1$ and $f_{xx}(0, 0) = -2$. @prop:bif-transcritical gives $q'(0) = -2 \cdot 1/(-2) = 1$, and indeed $q(\mu) = \mu$. The eigenvalues $\pm f_{x\mu}\mu = \pm\mu$ agree with $\mu$ and $-\mu(1 + \mu)$ to first order.
3. For $\mu < 0$ the equilibrium $0$ attracts and $\mu$ repels; for $\mu > 0$ it is the other way round.
:::

::: solution exr:bif-logistic-multiplier
1. $f_\mu'(x) = \mu(1 - 2x)$, so the multiplier is $\mu$ at $0$ and $\mu(1 - 2p_\mu) = 2 - \mu$ at $p_\mu$.
2. $0$ attracts for $0 < \mu < 1$. $p_\mu$ attracts when $|2 - \mu| < 1$, that is $1 < \mu < 3$.
3. At $\mu = 1$ both multipliers are $1$, and the two fixed points cross: a transcritical bifurcation (@ex:bif-logistic-transcritical). At $\mu = 3$ the multiplier $2 - \mu$ is $-1$: the flip of @prop:bif-logistic-flip.
:::

::: solution exr:bif-brusselator
1. $y' = 0$ gives $x^2 y = Bx$, and then $x' = A - x = 0$, so $x = A$ and $y = B/A$. The Jacobian matrix of @ex:bif-brusselator has trace $B - 1 - A^2$ and determinant $-(B - 1)A^2 + A^2 B = A^2$.
2. The eigenvalues are $\frac12 \operatorname{tr} J \pm \frac12 \sqrt{(\operatorname{tr} J)^2 - 4A^2}$. Near $B_c = 1 + A^2$ the trace is small and they are complex, with $\alpha(B) = \frac12 (B - B_c)$, so $\alpha'(B_c) = \frac12$, and $\omega(B_c) = \sqrt{\det J} = A$.
3. For $A = 1$, $a = -\frac38$, and $r \approx \sqrt{\alpha'(B - B_c)/|a|} = \sqrt{0.5 \cdot 0.03 \cdot 8/3} = 0.2$.
:::

::: solution exr:bif-normal-form-cubic
1. The inverse of $h(y) = y + cy^2$ is $h^{-1}(z) = z - cz^2 + 2c^2 z^3 + O(z^4)$. First, $f(h(y)) = y + (a + c)y^2 + (2ac + b)y^3 + O(y^4)$. Applying $h^{-1}$, with $z^2 = y^2 + 2(a + c)y^3 + O(y^4)$,
$$ g(y) = y + (a + c)y^2 + (2ac + b)y^3 - cy^2 - 2c(a + c)y^3 + 2c^2 y^3 + O(y^4) = y + ay^2 + by^3 + O(y^4) . $$
This matches the resonance count: with $\lambda = 1$ every monomial is resonant, and $L_A h_m = h_m - h_m = 0$.
2. $x + \mu + x^2 + x^3 = x$ gives $\mu = -x^2 - x^3 = -x^2(1 + x)$.
3. $y^2 = x^2(1 + x)$, so $\mu = -y^2$, and the fixed points of $y \mapsto y + \mu + y^2$ satisfy the same equation. Further $dy/dx = \sqrt{1 + x} + x/(2\sqrt{1 + x}) = (2 + 3x)/(2\sqrt{1 + x})$, which is positive for $x > -\frac23$. So $y$ is a coordinate near $0$ that turns the curve of fixed points into the parabola of the normal form.
:::

::: solution exr:bif-lyapunov-system
1. Here $\omega = 1$, $f = x^2$ and $g = x^2$. The only nonzero derivatives are $f_{xx} = g_{xx} = 2$, so $a = \frac{1}{16}(-f_{xx} g_{xx}) = -\frac14$. By @eq:bif-hopf-displacement the displacement is about $2\pi a r_0^3/\omega = -\frac{\pi}{2} \cdot 10^{-6} = -1.571 \cdot 10^{-6}$. The computed $-1.56 \cdot 10^{-6}$ differs by the terms of order $r_0^4$.
2. The rotation $u' = y$, $y' = -u$ is clockwise. With $v = -y$ the system is $u' = -v$, $v' = u + u^2 + uv$. So $f = 0$, $g = u^2 + uv$, with $g_{uu} = 2$, $g_{uv} = 1$, $g_{vv} = 0$ and no third derivatives. Then $a = \frac{1}{16}\big( -g_{uv}(g_{uu} + g_{vv}) \big) = -\frac{2}{16} = -\frac18$.
:::

::: solution exr:bif-flip-cubic
1. $\lambda(\mu) = -(1 + \mu)$, so $\lambda'(0) = -1$. $f_{xx}(0, 0) = 0$ and $f_{xxx} = 6$, so $c = 1$. The cycle exists for $\lambda'(0)\mu/c = -\mu < 0$, that is $\mu > 0$, and it attracts since $c > 0$.
2. A cycle $\{ x, -x \}$ with $x \ne 0$ needs $f(x) = -x$, since $f$ is odd: $-(1 + \mu)x + x^3 = -x$ gives $x^2 = \mu$. So the cycle is $\{ \sqrt\mu, -\sqrt\mu \}$. It is the only one near $0$ by @thm:bif-flip.
3. $f'(x) = -(1 + \mu) + 3x^2 = 2\mu - 1$ at $x = \pm\sqrt\mu$, so the multiplier is $(2\mu - 1)^2 = 1 - 4\mu + 4\mu^2$. @eq:bif-flip-multiplier predicts $1 + 4\lambda'(0)\mu = 1 - 4\mu$ to first order. The cycle attracts when $|2\mu - 1| < 1$, that is $0 < \mu < 1$.
:::

::: solution exr:bif-snic-integral
1. $\sin^3\theta$ takes every value in $[-1, 1]$, so there are equilibria exactly for $|\mu| \le 1$. The maximum $1$ is taken only at $\theta = \pi/2$. So as $\mu \uparrow 1$ the two solutions of $\sin^3\theta = \mu$ near $\pi/2$ meet there.
2. With $\theta = \pi/2 + u$, $\sin\theta = \cos u = 1 - u^2/2 + O(u^4)$, so $\sin^3\theta = 1 - \frac32 u^2 + O(u^4)$.
3. $\theta' = (\mu - 1) + \frac32 u^2 + O(u^4)$. The bottleneck takes the time $\int_{\mathbb{R}} du/((\mu - 1) + \frac32 u^2) = \pi/\sqrt{\frac32(\mu - 1)}$ to leading order, and the rest of the circle a bounded time. So $C = \pi\sqrt{2/3} = 2.565$.
:::

::: solution exr:bif-henon-flip
1. The Jacobian matrix is $\left(\begin{smallmatrix} -2ax & 1 \\ b & 0 \end{smallmatrix}\right)$, with trace $-2ax$ and determinant $-b$. So the characteristic polynomial is $\lambda^2 + 2ax\lambda - b$.
2. $\lambda = -1$ gives $1 - 2ax - b = 0$, so $x = (1 - b)/(2a)$. A fixed point satisfies $ax^2 + (1 - b)x - 1 = 0$. Substituting gives $(1 - b)^2/(4a) + (1 - b)^2/(2a) = 1$, so $a = \frac34 (1 - b)^2$.
3. For $b = 0.3$: $a_1 = 0.75 \cdot 0.49 = 0.3675$, $x = 0.7/0.735 = 0.9524$, $y = bx = 0.2857$. The product of the multipliers is $-b$, so the second multiplier is $0.3$. The tests of @alg:bif-continuation find this flip.
:::

::: solution exr:bif-delayed-logistic
1. At $(0, 0)$ the Jacobian matrix is $\left(\begin{smallmatrix} 0 & 1 \\ 0 & \mu \end{smallmatrix}\right)$, with the multipliers $0$ and $\mu$. It attracts for $0 < \mu < 1$.
2. The roots of $\lambda^2 - \lambda + (\mu - 1)$ are $\frac12 (1 \pm \sqrt{5 - 4\mu})$, real for $\mu \le \frac54$. For $1 < \mu \le \frac54$, $0 \le \sqrt{5 - 4\mu} < 1$, so both roots lie in $(0, 1)$.
3. At $\mu = 2$, $\lambda = \frac12 (1 \pm i\sqrt3) = e^{\pm i\pi/3}$, with argument $\pi/3$. At $\mu = 2.1$ the modulus is $\sqrt{1.1} = 1.0488$.
:::

::: solution exr:bif-subcritical-radii
1. $\mu + r^2 - r^4 = 0$ gives $r^2 = \frac12 (1 \pm \sqrt{1 + 4\mu})$. For $-\frac14 < \mu < 0$ both values are positive, and there are two periodic orbits. For $\mu > 0$ only the $+$ sign gives $r^2 > 0$, so there is one.
2. The derivative is $\mu + 3r^2 - 5r^4$. On a periodic orbit $\mu = r^4 - r^2$, so it equals $2r^2 - 4r^4 = 2r^2(1 - 2r^2)$. It is negative, and the orbit attracts, when $r^2 > \frac12$, the $+$ sign. It is positive, and the orbit repels, for the $-$ sign.
3. At $\mu = -\frac14$ the two radii coincide at $r^2 = \frac12$, and there $2r^2(1 - 2r^2) = 0$.
:::

::: solution exr:bif-ns-model
1. With $z = re^{i\varphi}$, $f_\mu(z) = r(1 + \mu - r^2) e^{i(\varphi + \theta_0)}$. So $r \mapsto g(r) = r(1 + \mu - r^2)$, $\varphi \mapsto \varphi + \theta_0$, as long as $r^2 < 1 + \mu$.
2. $g(\sqrt\mu) = \sqrt\mu$, so the circle is invariant. Let $0 < \mu \le \frac12$. The function $g$ increases on $(0, r_m]$ with $r_m = \sqrt{(1 + \mu)/3} \ge \sqrt\mu$, and $g(r) > r$ for $r < \sqrt\mu$, $g(r) < r$ for $r > \sqrt\mu$. So on $(0, r_m]$ the orbit of $r$ moves monotonically to $\sqrt\mu$. For $r_m < r < 1$, $0 < g(r) \le g(r_m) = \frac23 (1 + \mu) r_m \le r_m$, so one step leads into $(0, r_m]$. For $-1 < \mu \le 0$ and $0 < r < \sqrt{1 + \mu}$, $0 < g(r) < r$, so $r$ decreases to a fixed point of $g$ in $[0, r)$, which can only be $0$.
3. On the circle the map is the rotation by $\theta_0$, with rotation number $\theta_0/2\pi$ modulo $1$. It has periodic orbits there exactly when $\theta_0/2\pi$ is rational, and then every point of the circle is periodic.
:::

::: solution exr:bif-pitchfork-theorem
1. $h(x, \mu) = \int_0^1 f_x(sx, \mu) \, ds$ is $C^4$, and it is even since $f_x$ is even in $x$. Then $h(0, \mu) = f_x(0, \mu)$, so $h(0, 0) = 0$ and $h_\mu(0, 0) = f_{x\mu}(0, 0)$. Further $h_{xx}(0, 0) = \int_0^1 s^2 f_{xxx}(0, 0) \, ds = \frac13 f_{xxx}(0, 0)$.
2. The equilibria other than $0$ are the zeros of $h$ with $x \ne 0$. Since $h_\mu(0, 0) \ne 0$, @thm:bder-implicit-function gives them near $(0, 0)$ as a $C^4$ curve $\mu = m(x)$. By uniqueness $m$ is even, so $m'(0) = m'''(0) = 0$. Differentiating $h(x, m(x)) = 0$ twice at $0$ gives $h_{xx} + h_\mu m''(0) = 0$, so $m''(0) = -f_{xxx}/(3f_{x\mu})$, which gives the stated $m$.
3. Let $k = -f_{xxx}/(6f_{x\mu})$. Then $m$ is monotone on each side of $0$, with values of the sign of $k$. So for small $\mu$ of that sign there are exactly two solutions $\pm x(\mu)$, with $x^2 = (\mu/k)(1 + o(1))$, and none on the other side. At such a point $h = 0$, so $f_x = h + xh_x = xh_x$. As in the proof of @thm:bif-flip, $h_x = -h_\mu m'(x) = -f_{x\mu} \cdot 2kx(1 + o(1)) = \frac13 f_{xxx} x(1 + o(1))$. So $f_x = \frac13 f_{xxx}x^2(1 + o(1))$, which is negative when $f_{xxx} < 0$.
4. $f = \mu\sin x - x^3$ is odd, $f_x(0, \mu) = \mu$, $f_{x\mu}(0, 0) = 1$ and $f_{xxx}(0, 0) = -\mu - 6 = -6$. So for small $\mu > 0$ there are two attracting equilibria with $x^2 = \mu(1 + o(1))$ besides $0$, which repels. For $\mu < 0$, $0$ is the only equilibrium near $0$, and it attracts. This is a supercritical pitchfork.
:::

::: solution exr:bif-hopf-average
1. $r' = \cos\theta \, x' + \sin\theta \, y'$. The linear terms give $-\omega r\cos\theta\sin\theta + \omega r\sin\theta\cos\theta = 0$, and the cubic terms give $r^3\Phi(\theta)$ by homogeneity. Similarly $r\theta' = \cos\theta \, y' - \sin\theta \, x' = \omega r + r^3(\cos\theta \, g - \sin\theta \, f)$, so $\theta' = \omega + r^2\Psi(\theta)$.
2. $dr/d\theta = r^3\Phi/(\omega + r^2\Psi) = r^3\Phi/\omega + O(r^5)$. So $r(\theta) = r_0 + O(r_0^3)$, then $r^3 = r_0^3 + O(r_0^5)$, and integrating over $[0, 2\pi]$ gives the formula.
3. Write $c = \cos\theta$, $s = \sin\theta$. The terms of $\Phi$ with an odd power of $c$ or of $s$ have mean $0$. What remains is $f_{30}c^4 + f_{12}c^2 s^2 + g_{21}c^2 s^2 + g_{03}s^4$. The means are $\langle c^4 \rangle = \langle s^4 \rangle = \frac38$ and $\langle c^2 s^2 \rangle = \frac18$. So the mean of $\Phi$ is $\frac18 (3f_{30} + f_{12} + g_{21} + 3g_{03})$. Since $f_{xxx} = 6f_{30}$, $f_{xyy} = 2f_{12}$, $g_{xxy} = 2g_{21}$ and $g_{yyy} = 6g_{03}$, this is $\frac1{16}(f_{xxx} + f_{xyy} + g_{xxy} + g_{yyy})$, and the second bracket of @eq:bif-lyapunov-coefficient vanishes. By part 2, $P(r_0) - r_0 = (2\pi/\omega) a r_0^3 + O(r_0^5)$ with $a$ this mean, as in @eq:bif-hopf-displacement.
:::

::: solution exr:bif-transcritical-maps
1. Apply @prop:bif-transcritical to $F(x, \mu) = f(x, \mu) - x$, which has $F(0, \mu) = 0$, $F_x(0, 0) = 0$, $F_{x\mu} = f_{x\mu}$ and $F_{xx} = f_{xx}$. Near $0$ the fixed points are $0$ and a $C^1$ curve $q(\mu)$ with $q(0) = 0$ and $q'(0) = -2f_{x\mu}/f_{xx}$. The multipliers are $1 + F_x$, that is $1 + f_{x\mu}(0, 0)\mu + o(\mu)$ at $0$ and $1 - f_{x\mu}(0, 0)\mu + o(\mu)$ at $q(\mu)$. So the two fixed points exchange stability at $\mu = 0$.
2. $xe^{\mu - x} = x$ with $x \ne 0$ gives $x = \mu$. Then $f_x = e^{\mu - x}(1 - x)$ is $e^\mu$ at $0$ and $1 - \mu$ at $\mu$. Also $f_{x\mu}(0, 0) = 1$ and $f_{xx}(0, 0) = -2$, so $q'(0) = 1$, in agreement with $q(\mu) = \mu$.
3. For small $\mu > 0$, $e^\mu > 1$ and $0 < 1 - \mu < 1$. So $0$ repels and $\mu$ attracts.
:::

::: solution exr:bif-homoclinic-period
1. $u = \delta e^{\lambda_+ t}$ reaches $1$ at $t = \ln(1/\delta)/\lambda_+$. Then $v = e^{\lambda_- t} = \delta^{-\lambda_-/\lambda_+} = \delta^{|\lambda_-|/\lambda_+}$.
2. The period is the time in the square plus a bounded time outside. With $\delta = K(\mu_c - \mu)$ the time in the square is $\ln(1/\delta)/\lambda_+ = -\ln(\mu_c - \mu)/\lambda_+ - \ln K/\lambda_+$. Near the saddle the field is close to its linear part, and the change of coordinates of @thm:hgr-hartman-grobman, or a smooth linearization, changes the time by a bounded amount.
3. In @ex:bif-homoclinic, $1/\lambda_+ = 1.52$ at $\mu_c$, and each factor $10$ in $\mu_c - \mu$ adds $1.52 \ln 10 = 3.50$ to the period. The computed periods $10.25$, $13.73$, $17.23$ differ by $3.48$ and $3.50$.
:::

::: solution exr:bif-hopf-paper
Hopf considers $x' = F(x, \mu)$ on $\mathbb{R}^n$, analytic, with $F(0, \mu) = 0$. He assumes that $D_x F(0, \mu)$ has a pair $\alpha(\mu) \pm i\omega(\mu)$ with $\alpha(0) = 0$, $\omega(0) \ne 0$ and $\alpha'(0) \ne 0$, and that no other eigenvalue at $\mu = 0$ is an integer multiple of $i\omega(0)$. He proves that there is a family of periodic orbits $x(t, \varepsilon)$ with $\mu = \mu(\varepsilon)$, of amplitude about $\varepsilon$ and period near $2\pi/\omega(0)$. Its stability, when the other eigenvalues have negative real part, is decided by the sign of a coefficient computed from the Taylor terms of order $2$ and $3$, the first Lyapunov coefficient. Hopf did not assume that this coefficient is nonzero. Instead he noted that when it vanishes, either $\mu(\varepsilon) \equiv 0$, a family of periodic orbits at the critical parameter, or the first nonzero term of $\mu(\varepsilon)$ decides the side. In the reduction, the extended system $x' = F(x, \mu)$, $\mu' = 0$ has a centre manifold of dimension $3$ at $(0, 0)$ by @thm:stm-center-manifold, which attracts the nearby orbits when the other eigenvalues are in the left half-plane. On it the system is a family of planar fields that satisfies the hypotheses of @thm:bif-hopf, and periodic orbits near $0$ lie on it. See [@marsden1976], which gives the translation, the commentary and the reduction.
:::

::: solution exr:bif-ns-proof
For the truncated normal form $r \mapsto (1 + \beta) r + d r^3$, $\varphi \mapsto \varphi + \theta(\beta)$ with $d < 0$ and small $\beta > 0$, the circle $r_0 = \sqrt{-\beta/d}$ is invariant, and the radial map has derivative $1 + \beta + 3dr_0^2 = 1 - 2\beta$ there, so it attracts. For the full map write $r = r_0(1 + \rho)$. The map becomes $\rho \mapsto (1 - 2\beta)\rho + O(\beta\rho^2) + O(\sqrt\beta \, \beta)$, $\varphi \mapsto \varphi + \theta + O(\beta)$, where the error terms come from the $O(r^4)$ remainder and depend on $\varphi$. On the space of Lipschitz functions $\rho = R(\varphi)$ with $|R| \le C\sqrt\beta$ and Lipschitz constant at most $1$, the graph transform maps the graph of $R$ onto the graph of a new function $\mathcal{T}R$. The radial contraction $1 - 2\beta$ is stronger than the change of angles, which expands angle differences by at most a factor $1 + O(\beta)$. So $\mathcal{T}$ is a contraction for small $\beta$ once $C$ is chosen large enough. Its fixed point is the invariant curve. Kuznetsov carries out these estimates, after the change of parameter $\beta = \rho(\mu) - 1$, and shows that the curve is unique and attracting [@kuznetsov2004, Sections 4.6 and 4.7].
:::

::: solution exr:bif-continuation
1. The fixed points satisfy $\mu - x^2 = x$, so $\mu = x^2 + x$. A fold is a turning point in $\mu$: $d\mu/dx = 2x + 1 = 0$ at $x = -\frac12$, $\mu = -\frac14$. The multiplier is $-2x$, which is $-1$ at $x = \frac12$, $\mu = \frac34$: a flip.
2. Started at $(0, 0)$ with step $0.02$ towards increasing $\mu$, the program reports one flip at $\mu = 0.75$, $x = 0.5$, to $10^{-8}$. Every computed point lies on $\mu = x^2 + x$ to $10^{-10}$. In the other direction it reports one fold at $\mu = -0.25$, $x = -0.5$. The test `TestQuadraticFamily` checks these values.
3. At $\mu = 1$ the fixed points are $x = \frac12 (-1 \pm \sqrt5)$, that is $0.618$ and $-1.618$, with the multipliers $-1.236$ and $3.236$. Both repel. The branch reaches $x = -1.618$ only after passing the fold.
:::

::: solution exr:bif-lean
Multiplying out, $\mu x(1 - x) = x$ is $x(\mu(1 - x) - 1) = 0$. The second factor vanishes exactly when $1 - x = 1/\mu$. The proof below follows this. It was checked with Lean 4 and Mathlib.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

theorem logistic_fixed_points (μ x : ℝ) (hμ : μ ≠ 0) :
    μ * x * (1 - x) = x ↔ x = 0 ∨ x = 1 - 1 / μ := by
  constructor
  · intro h
    have h2 : x * (μ * (1 - x) - 1) = 0 := by linear_combination h
    rcases mul_eq_zero.mp h2 with h0 | h1
    · exact Or.inl h0
    · have h3 : μ * (1 - x) = 1 := by linear_combination h1
      have h4 : 1 - x = 1 / μ := eq_one_div_of_mul_eq_one_right h3
      exact Or.inr (by linarith)
  · rintro (h | h)
    · rw [h]; ring
    · rw [h]; field_simp; ring
```

The lemma `eq_one_div_of_mul_eq_one_right` turns $\mu(1 - x) = 1$ into $1 - x = 1/\mu$, and `field_simp` clears the denominator in the converse.
:::
