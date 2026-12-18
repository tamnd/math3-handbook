---
title: Exercises
---

::: exercise exr:bif-fold-flow {level=1}
Let $x' = \mu - \cosh x$.

1. Find the equilibria for each $\mu$ and their stability.
2. Check the conditions of @prop:foe-saddle-node at $(x, \mu) = (0, 1)$.
3. Draw the bifurcation diagram in the $(\mu, x)$-plane.
:::

::: exercise exr:bif-transcritical-flow {level=1}
Let $x' = x(\mu - x)(1 + x)$.

1. Find the equilibria near $0$ for small $\mu$, and their eigenvalues.
2. Check the conditions @eq:bif-transcritical-test at $(0, 0)$, and compare the branch $q(\mu)$ and its slope with @prop:bif-transcritical.
3. Which equilibrium attracts for $\mu < 0$, and which for $\mu > 0$?
:::

::: exercise exr:bif-logistic-multiplier {level=1}
For the logistic map $f_\mu(x) = \mu x(1 - x)$ with $\mu > 0$:

1. Find the multipliers of the fixed points $0$ and $p_\mu = 1 - 1/\mu$.
2. For which $\mu$ does each fixed point attract?
3. At which values of $\mu$ is a multiplier equal to $1$ or $-1$, and which bifurcation of this chapter happens there?
:::

::: exercise exr:bif-brusselator {level=1}
For the Brusselator of @ex:bif-brusselator:

1. Check that $(A, B/A)$ is the only equilibrium, and compute the trace and determinant of $J$ there.
2. Show that the eigenvalues cross the imaginary axis at $B = 1 + A^2$, with $\alpha'(B_c) = \frac12$ and $\omega = A$.
3. Using $a = -(A^2 + 2)/(8A^2)$, find the radius predicted by @thm:bif-hopf in the coordinates $(X, Y)$ for $A = 1$ and $B = 2.03$.
:::

::: exercise exr:bif-normal-form-cubic {level=2}
1. Let $f(x) = x + ax^2 + bx^3 + O(x^4)$. Show that the change $x = y + cy^2$ gives $g(y) = y + ay^2 + by^3 + O(y^4)$ for every $c$, so the coefficients of degree $2$ and $3$ cannot be changed in this way.
2. For the family $x \mapsto x + \mu + x^2 + x^3$, show that the fixed points near $0$ are the solutions of $\mu = -x^2(1 + x)$.
3. Put $y = x\sqrt{1 + x}$ for $x > -1$. Show that the fixed points become $\mu = -y^2$, the fixed points of the normal form $y \mapsto y + \mu + y^2$, and that $y$ is increasing in $x$ near $0$.
:::

::: exercise exr:bif-lyapunov-system {level=2}
Compute the first Lyapunov coefficient @eq:bif-lyapunov-coefficient of:

1. $x' = -y + x^2$, $y' = x + x^2$;
2. $u' = y$, $y' = -u - u^2 + uy$, after bringing it to the form @eq:bif-hopf-coordinates.

For the first system, @alg:bif-lyapunov-coefficient gives $a = -0.25$, and in the coordinates of its function `Normal` the displacement after one turn from $(0.01, 0)$ is about $-1.56 \cdot 10^{-6}$. Compare this with @eq:bif-hopf-displacement.
:::

::: exercise exr:bif-flip-cubic {level=2}
Let $f(x, \mu) = -(1 + \mu)x + x^3$.

1. Compute $\lambda(\mu)$ and $c$ in @eq:bif-flip-coefficient. On which side of $\mu = 0$ does @thm:bif-flip predict a cycle of period $2$, and is it attracting?
2. Find the cycle exactly, by solving $f(x) = -x$.
3. Show that its multiplier is $(2\mu - 1)^2$, and compare with @eq:bif-flip-multiplier. For which $\mu > 0$ does the cycle attract?
:::

::: exercise exr:bif-snic-integral {level=2}
Let $\theta' = \mu - \sin^3\theta$ on the circle.

1. Show that there are equilibria for $|\mu| \le 1$ and none for $\mu > 1$, and that two equilibria meet at $\theta = \pi/2$ when $\mu = 1$.
2. Expand $\sin^3\theta$ near $\theta = \pi/2$ to second order.
3. Using the argument after @prop:bif-snic-period, find the constant $C$ with $T(\mu)\sqrt{\mu - 1} \to C$ as $\mu \to 1^+$.
:::

::: exercise exr:bif-henon-flip {level=2}
For the Hénon map $(x, y) \mapsto (1 - ax^2 + y, \, bx)$ with $0 < b < 1$ and $a > 0$, consider the fixed point with $x > 0$ (@ex:bif-henon-fold).

1. Show that the characteristic polynomial of the Jacobian matrix at a fixed point $(x, bx)$ is $\lambda^2 + 2ax\lambda - b$.
2. Show that $-1$ is a multiplier exactly when $x = (1 - b)/(2a)$, and that this happens at $a_1 = \frac34 (1 - b)^2$.
3. Find $a_1$, the fixed point and the second multiplier for $b = 0.3$.
:::

::: exercise exr:bif-delayed-logistic {level=2}
For the delayed logistic map $(x, y) \mapsto (y, \mu y(1 - x))$ of @ex:bif-delayed-logistic:

1. Find the multipliers at the fixed point $(0, 0)$. For which $\mu > 0$ does it attract?
2. Show that the multipliers at $(p, p)$ are real for $1 < \mu \le \frac54$ and lie in $(0, 1)$ there.
3. Find the argument of the multipliers at $\mu = 2$ and their modulus at $\mu = 2.1$.
:::

::: exercise exr:bif-subcritical-radii {level=2}
For the model @eq:bif-subcritical-model:

1. Find the radii of the periodic orbits for $-\frac14 < \mu < 0$ and for $\mu > 0$.
2. Decide the stability of each, from the sign of the derivative of $\mu r + r^3 - r^5$ with respect to $r$.
3. Show that this derivative vanishes at the fold $\mu = -\frac14$, $r = 1/\sqrt2$.
:::

::: exercise exr:bif-ns-model {level=2}
Let $f_\mu(z) = e^{i\theta_0} z (1 + \mu - |z|^2)$ on $\mathbb{C}$, with $\theta_0$ fixed.

1. Write $f_\mu$ in polar coordinates.
2. Show that for $0 < \mu \le \frac12$ the circle $|z| = \sqrt\mu$ is invariant and that the orbit of every $z$ with $0 < |z| < 1$ tends to it. Show that for $-1 < \mu \le 0$ the orbits with $0 < |z| < \sqrt{1 + \mu}$ tend to $0$.
3. What is the rotation number of $f_\mu$ on the circle? When does it have periodic orbits there?
:::

::: exercise exr:bif-pitchfork-theorem {level=3}
Let $f(x, \mu)$ be a $C^5$ family on $\mathbb{R}$ with $f(-x, \mu) = -f(x, \mu)$, and suppose that $f_x(0, 0) = 0$, $f_{x\mu}(0, 0) \ne 0$ and $f_{xxx}(0, 0) \ne 0$.

1. Show that $h(x, \mu) = f(x, \mu)/x$ extends to a $C^4$ function, even in $x$, with $h(0, 0) = 0$, $h_\mu(0, 0) = f_{x\mu}(0, 0)$ and $h_{xx}(0, 0) = \frac13 f_{xxx}(0, 0)$.
2. Show that near $(0, 0)$ the equilibria of $x' = f(x, \mu)$ other than $0$ lie on a curve $\mu = m(x)$ with
$$ m(x) = -\frac{f_{xxx}(0, 0)}{6 f_{x\mu}(0, 0)} x^2 + O(x^4) . $$
3. Deduce that for $\mu$ on one side of $0$ there are two equilibria $\pm x(\mu)$ besides $0$, with $x(\mu)^2 = -6 f_{x\mu} \mu / f_{xxx} \, (1 + o(1))$, and none on the other side. Show that they attract if $f_{xxx}(0, 0) < 0$.
4. Apply this to $x' = \mu \sin x - x^3$.
:::

::: exercise exr:bif-hopf-average {level=3}
Let $x' = -\omega y + f(x, y)$, $y' = \omega x + g(x, y)$, where $f$ and $g$ are homogeneous cubic polynomials, $f = f_{30}x^3 + f_{21}x^2 y + f_{12}xy^2 + f_{03}y^3$ and similarly for $g$.

1. Show that in polar coordinates $r' = r^3 \Phi(\theta)$ and $\theta' = \omega + r^2 \Psi(\theta)$, with $\Phi(\theta) = \cos\theta \, f(\cos\theta, \sin\theta) + \sin\theta \, g(\cos\theta, \sin\theta)$.
2. Show that the Poincaré map of the positive $x$-axis is $P(r_0) = r_0 + \frac{r_0^3}{\omega} \int_0^{2\pi} \Phi(\theta) \, d\theta + O(r_0^5)$.
3. Compute the mean of $\Phi$, and show that it equals $\frac18 (3f_{30} + f_{12} + g_{21} + 3g_{03})$, which is @eq:bif-lyapunov-coefficient for this system.
:::

::: exercise exr:bif-transcritical-maps {level=3}
1. Let $f(x, \mu)$ be a $C^2$ family of maps of $\mathbb{R}$ with $f(0, \mu) = 0$, $f_x(0, 0) = 1$, $f_{x\mu}(0, 0) \ne 0$ and $f_{xx}(0, 0) \ne 0$. Using @prop:bif-transcritical, describe the fixed points near $0$ for small $\mu$ and their multipliers.
2. Apply this to $f(x, \mu) = x e^{\mu - x}$. Find the second fixed point exactly, and its multiplier.
3. Which fixed point attracts for small $\mu > 0$?
:::

::: exercise exr:bif-homoclinic-period {level=3}
Let $u' = \lambda_+ u$, $v' = \lambda_- v$ with $\lambda_- < 0 < \lambda_+$ be the linear saddle.

1. Find the time that the solution from $(\delta, 1)$ with $0 < \delta < 1$ takes to reach the line $u = 1$, and the value of $v$ there.
2. A periodic orbit near a homoclinic loop enters the square $[0, 1]^2$ at $(\delta, 1)$ with $\delta$ proportional to $\mu_c - \mu$, and spends a bounded time outside it. Deduce that its period is $-\ln(\mu_c - \mu)/\lambda_+ + O(1)$.
3. Compare with the periods in @ex:bif-homoclinic.
:::

::: exercise exr:bif-hopf-paper {level=4 source=marsden1976}
Hopf's paper of 1942 is translated in Marsden and McCracken's book, with commentary. Read the translation, and state Hopf's theorem for a family of vector fields on $\mathbb{R}^n$ in which one pair of eigenvalues crosses the imaginary axis and the others stay in the left half-plane. Explain how the centre manifold of @thm:stm-center-manifold reduces it to @thm:bif-hopf, and what Hopf assumed in place of $a \ne 0$.
:::

::: exercise exr:bif-ns-proof {level=4 source=kuznetsov2004}
Following [@kuznetsov2004, Sections 4.6 and 4.7], prove @thm:bif-neimark-sacker in the supercritical case. Show first that the truncated normal form has an attracting invariant circle. Then show that a closed invariant curve survives the terms of order $4$, as the fixed point of a contraction on a space of curves $r = R(\varphi)$.
:::

::: exercise exr:bif-continuation {level=2 compute=true}
Use @alg:bif-continuation on the fixed points of the quadratic family $x \mapsto \mu - x^2$, starting at $(x, \mu) = (0, 0)$ and going in both directions.

1. Find by hand the fold and the flip on the branch $\mu = x^2 + x$.
2. Run the program, and compare the events it reports with your values.
3. Continue to $\mu = 1$, and find the multipliers of the two fixed points there.
:::

::: exercise exr:bif-lean {level=2 lean=true}
Prove in Lean that for $\mu \ne 0$ the fixed points of $x \mapsto \mu x(1 - x)$ in $\mathbb{R}$ are $0$ and $1 - 1/\mu$: state that $\mu x(1 - x) = x$ holds if and only if $x = 0$ or $x = 1 - 1/\mu$, and prove it with `field_simp` and `ring`.
:::
