---
title: Discs and layers
---

## Lipschitz's integral

Problems with a symmetry around the $z$-axis lead to integrals over $k > 0$ of $e^{-k|z|} J_0(kr)$. Here $r$ is the distance from the axis. The simplest one has a closed form.

::: proposition prop:melh-lipschitz (Lipschitz's integral) {lean="none: Mathlib has no integral for Complex.besselJ"}
Let $\operatorname{Re} a > 0$, and let $b$ be real. With the principal root
$$ \int_0^\infty e^{-ax} J_0(bx) \, dx = \frac{1}{\sqrt{a^2 + b^2}} , $$ {#eq:melh-lipschitz}
and the integral converges absolutely.
:::

::: proof
The integral converges absolutely, because $|J_0| \le 1$ (@ex:lopc-bessel). For $b = 0$ both sides are $\frac1a$. Since $J_0$ is even, we can take $b > 0$. With $t = bx$ the integral is $\frac1b (\mathcal{L}J_0)(\frac ab)$. By @eq:lopc-bessel this is $\frac1b \big( \frac{a^2}{b^2} + 1 \big)^{-1/2}$. The factor $b$ is positive, so it can go under the principal root.
:::

For $a = 1$ and $b = 2$ the value is $\frac{1}{\sqrt5} = 0.4472135955$. In the language of @sec:melh-hankel, the function $\frac{e^{-ax}}{x}$ has the Hankel transform $\frac{1}{\sqrt{a^2 + y^2}}$ of order 0.

::: example ex:melh-layers (A charge above a layer)
We use units in which a charge $q$ in empty space has the potential $\frac{q}{\text{distance}}$. Let a unit charge be on the axis at the height $h > 0$. By @prop:melh-lipschitz its potential is
$$ \frac{1}{\sqrt{r^2 + (z - h)^2}} = \int_0^\infty e^{-k|z - h|} J_0(kr) \, dk \qquad (z \ne h) . $$ {#eq:melh-charge}
So it is a sum of the modes $e^{\pm kz} J_0(kr)$. Each mode solves Laplace's equation, since $J_0(kr)$ satisfies $u_{xx} + u_{yy} = -k^2 u$ by Bessel's equation.

Let the space $z > 0$ be empty, let $-d < z < 0$ be a layer with the dielectric constant $\varepsilon \ge 1$, and let the plane $z = -d$ be a conductor with the potential 0. We need a potential that is continuous, is 0 at $z = -d$, and has a jump of $V_z$ at $z = 0$: the limit from above is $\varepsilon$ times the limit from below. For one $k$ we try $e^{-k|z-h|} + A \, e^{-k(z+h)}$ above and $S \, e^{-kh} \, \frac{\sinh k(z + d)}{\sinh kd}$ in the layer. The conditions at $z = 0$ are $1 + A = S$ and $1 - A = \varepsilon S \coth kd$. So
$$ V = \int_0^\infty \Big( e^{-k|z-h|} + A(k) \, e^{-k(z+h)} \Big) J_0(kr) \, dk \quad (z > 0, \; z \ne h) , \qquad A(k) = \frac{1 - \varepsilon \coth kd}{1 + \varepsilon \coth kd} . $$ {#eq:melh-layer}
Since $-1 < A(k) \le 0$, the integral converges absolutely for $z > 0$, $z \ne h$. For $\varepsilon = 1$ we have $A(k) = -e^{-2kd}$, and by @eq:melh-charge the second part is the potential of a charge $-1$ at $z = -h - 2d$. This is the image of the charge in the conductor. For $d \to \infty$ we get $A = \frac{1 - \varepsilon}{1 + \varepsilon}$, which is an image too, at $z = -h$. For other values there is no closed form, and @eq:melh-layer is a Hankel transform that one computes.
:::

## A problem with mixed conditions

::: proposition prop:melh-disc (The integral for a disc) {lean="none: Mathlib has no integral for Complex.besselJ"}
Let $r \ge 0$. As an improper integral
$$ \int_0^\infty \frac{\sin x}{x} \, J_0(rx) \, dx = \begin{cases} \dfrac\pi2 , & 0 \le r \le 1 , \\[1ex] \arcsin \dfrac1r , & r > 1 . \end{cases} $$ {#eq:melh-disc}
For $r > 0$ the integral converges absolutely.
:::

::: proof
For $r = 0$ the claim is @prop:ftr-dirichlet-integral at the point 0, with $x = \pi\xi$. Let $r > 0$.

*Convergence.* Let $u(x) = \sqrt x \, J_0(x)$ and $q(x) = 1 + \frac{1}{4x^2}$. By @eq:frob-bessel-normal, $u'' + q u = 0$. Let $E = (u')^2 + q u^2$. Then $E' = 2u'(u'' + qu) + q' u^2 = q' u^2 \le 0$, so $u(x)^2 \le E(x) \le E(1)$ for $x \ge 1$. Hence $|J_0(rx)| \le C (rx)^{-1/2}$ for $rx \ge 1$, and $\frac{\sin x}{x} J_0(rx)$ is at most $C r^{-1/2} x^{-3/2}$ in modulus there. Near 0 it is bounded.

*A factor for damping.* By dominated convergence (@thm:mct-dominated) the integral is the limit of $I_a = \int_0^\infty e^{-ax} \, \frac{\sin x}{x} \, J_0(rx) \, dx$ as $a \to 0+$. We insert $\frac{\sin x}{x} = \int_0^1 \cos(tx) \, dt$ and exchange the integrals, which is allowed by @thm:fub-fubini because of the factor $e^{-ax}$. With $\cos(tx) = \operatorname{Re} e^{itx}$ and @prop:melh-lipschitz,
$$ I_a = \int_0^1 \operatorname{Re} \frac{1}{\sqrt{(a - it)^2 + r^2}} \, dt . $$ {#eq:melh-disc-damped}

*The limit.* We have $(a - it)^2 + r^2 = r^2 - t^2 + a^2 - 2iat$. Let $a \to 0+$. For $t < r$ the root tends to $\sqrt{r^2 - t^2} > 0$. For $t > r$ it tends to $-i \sqrt{t^2 - r^2}$, and the real part of the inverse tends to 0. Moreover
$$ \big| (a - it)^2 + r^2 \big| = \big| a - i(t - r) \big| \cdot \big| a - i(t + r) \big| \ge r \, |t - r| , $$
so the integrand is at most $\big( r |t - r| \big)^{-1/2}$, which is integrable on $(0, 1)$ and does not depend on $a$. By dominated convergence $I_a \to \int_0^{\min(1, r)} \frac{dt}{\sqrt{r^2 - t^2}} = \arcsin \frac{\min(1, r)}{r}$.
:::

@fig:melh-disc shows this function of $r$.

::: figure fig:melh-disc {fig=n23-melh-disc width=0.85}
The function of @prop:melh-disc for $0 \le r \le 4$. It is $\frac\pi2$ up to $r = 1$ and then $\arcsin \frac1r$. At $r = 1$ it is continuous, and the graph on the right side starts with a vertical tangent. The dotted curve is $\frac1r$.
:::

The function is constant on one part of the axis and not on the other, although the integrand is analytic in $r$. A problem needs this if it gives the potential on the disc and another condition on the rest of the plane.

::: example ex:melh-charged-disc (A charged disc)
A thin conducting disc of radius 1 lies in the plane $z = 0$ in empty space, with its center at the origin. It has the potential $V_0$. We look for a function $V$ that is continuous in $\mathbb{R}^3$, is [[harmonic-function|harmonic]] outside the disc, tends to 0 at infinity and is $V_0$ on the disc. By the maximum principle there is at most one. We claim that it is
$$ V(r, z) = \frac{2V_0}{\pi} \int_0^\infty \frac{\sin k}{k} \, J_0(kr) \, e^{-k|z|} \, dk = \frac{2V_0}{\pi} \arcsin \frac1p , \qquad p = \frac{\varrho_1 + \varrho_2}{2} , $$ {#eq:melh-disc-potential}
where $\varrho_1 = \sqrt{(r - 1)^2 + z^2}$ and $\varrho_2 = \sqrt{(r + 1)^2 + z^2}$ are the distances to the nearest and to the farthest point of the rim.

*The closed form.* For $z = 0$ we have $p = \max(1, r)$, and this is @prop:melh-disc. Let $a = |z| > 0$ and first $r > 0$. By @eq:melh-disc-damped the integral is $\int_0^1 \operatorname{Re} \big( r^2 + (a - it)^2 \big)^{-1/2} \, dt$. The function $i \operatorname{arsinh} \frac{a - it}{r}$ of $t$ has the derivative $\big( r^2 + (a - it)^2 \big)^{-1/2}$. So the integral is $-\operatorname{Im} \operatorname{arsinh} \frac{a - i}{r} = \beta$ with $r \sinh(\alpha + i\beta) = a + i$, $\alpha > 0$ and $0 < \beta < \frac\pi2$. The two parts of this equation are $r \sinh \alpha \cos \beta = a$ and $r \cosh \alpha \sin \beta = 1$. With $p = \frac{1}{\sin \beta} > 1$ they give $r \cosh \alpha = p$ and $r \sinh \alpha = \frac{ap}{\sqrt{p^2 - 1}}$, and with $\cosh^2 - \sinh^2 = 1$
$$ \frac{r^2}{p^2} + \frac{z^2}{p^2 - 1} = 1 . $$
This is the ellipse with the foci $(\pm 1, 0)$ and the longer half-axis $p$ in the plane of $r$ and $z$. So $2p = \varrho_1 + \varrho_2$. The case $r = 0$ follows, since both sides of @eq:melh-disc-potential are continuous in $r$.

*The conditions.* The closed form is continuous in $\mathbb{R}^3$, is $V_0$ for $p = 1$, which is the disc, and tends to 0 at infinity. For $z \ne 0$ we may differentiate under the integral (@thm:mct-parameter-derivative). By @eq:bsfn-fourier with $n = 0$ and a shift of $\theta$ we have $J_0(k \sqrt{x^2 + y^2}) = \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{ik(x \sin\theta + y \cos\theta)} \, d\theta$. So its derivatives of order $m$ in $x$ and $y$ are at most $k^m$ in modulus, and the factor $e^{-k|z|}$ gives a bound that is integrable. Each mode is harmonic, so $V$ is harmonic for $z \ne 0$. Near a point of the plane with $r > 1$ the closed form is a smooth function of $x$, $y$ and $z$. So its Laplacian is continuous there, and it is 0 on the plane too.

*What it says.* The surfaces of constant potential are the ellipsoids $p = \text{const}$. Far away $p$ is close to the distance from the origin, so $V \approx \frac{2V_0}{\pi \cdot \text{distance}}$, and the charge of the disc is $\frac{2V_0}{\pi}$. Close to a point of the disc with $r < 1$ the equation of the ellipse gives $p^2 - 1 \approx \frac{z^2}{1 - r^2}$, hence $V \approx V_0 \Big( 1 - \frac{2}{\pi} \frac{|z|}{\sqrt{1 - r^2}} \Big)$. The field at the surface is $\frac{2V_0}{\pi \sqrt{1 - r^2}}$ and grows without bound at the rim.
:::

::: check chk:melh-uses
1. Compute $\int_0^\infty x \, e^{-3x} J_0(4x) \, dx$.
2. The function $f(x) = \frac{e^{-ax}}{x}$ with $a > 0$ has the transform $\mathcal{H}_0 f(y) = \frac{1}{\sqrt{a^2 + y^2}}$. Does @eq:melh-hankel-plancherel hold for this $f$?
3. What is the value of $\int_0^\infty \frac{\sin x}{x} \, J_0(2x) \, dx$? For which $b > 0$ is $\int_0^\infty \frac{\sin bx}{x} \, J_0(x) \, dx = \frac\pi2$?
:::
