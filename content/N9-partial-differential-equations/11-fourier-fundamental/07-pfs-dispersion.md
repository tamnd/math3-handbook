---
title: Dispersion
---

## Plane waves

Put $u(x, t) = e^{i(k \cdot x - \omega t)}$ into an equation with constant coefficients, with $k \in \mathbb{R}^n$ and $\omega \in \mathbb{C}$. Each $\partial_{x_l}$ gives the factor $ik_l$ and each $\partial_t$ the factor $-i\omega$.

::: definition def:pfs-dispersion (Dispersion relation)
Let $P(\partial_x, \partial_t)$ be an operator with constant coefficients on $\mathbb{R}^n \times \mathbb{R}$. Its **dispersion relation** is the equation $P(ik, -i\omega) = 0$ between the wave vector $k \in \mathbb{R}^n$ and the frequency $\omega$. Let $\omega(k)$ be a real and differentiable solution of it. For $k \ne 0$ the *phase speed* is $\frac{\omega(k)}{|k|}$, and the *group velocity* is the gradient $\nabla\omega(k)$. For $n = 1$ the group velocity is $\omega'(k)$.
:::

::: lean def:pfs-dispersion
:::

The crests of the wave move in the direction of $k$ with the phase speed. Here $k = 2\pi\xi$ in the letters of the transform. @fig:pfs-dispersion shows five equations on the line:

| Equation | Relation | Phase speed | Group velocity |
| --- | --- | --- | --- |
| Transport, $u_t + cu_x = 0$ | $\omega = ck$ | $c$ | $c$ |
| Waves, $u_{tt} = u_{xx}$ | $\omega^2 = k^2$ | $\pm 1$ | $\pm 1$ |
| Klein-Gordon, $u_{tt} = u_{xx} - \mu^2 u$ | $\omega^2 = k^2 + \mu^2$ | $\frac{\omega}{k}$ | $\frac{k}{\omega}$ |
| Schrödinger, $iu_t + u_{xx} = 0$ | $\omega = k^2$ | $k$ | $2k$ |
| Linear Korteweg-de Vries, $u_t + u_x + u_{xxx} = 0$ | $\omega = k - k^3$ | $1 - k^2$ | $1 - 3k^2$ |

The phase speeds in the table are $\frac{\omega}{k}$ with the sign of the direction. In the first two rows they do not depend on $k$. In the others the waves of different $k$ separate, which is called *dispersion*. For the heat equation $\omega = -ik^2$ is not real. The wave becomes smaller, and nothing travels.

::: figure fig:pfs-dispersion {fig=n9-pfs-dispersion width=0.75}
The branch $\omega \ge 0$ or the only branch of the five relations: transport with $c = \frac12$, waves, Klein-Gordon with $\mu = 1$, Schrödinger, and linear Korteweg-de Vries. The slope of a curve is the group velocity, and the slope of the line from the origin to the point is the phase speed. The last curve has the slope $0$ at $k = \frac{1}{\sqrt3} = 0.577$.
:::

## Why packets move with the derivative

Consider a sum of waves with $k$ near a fixed $k_0$ on the line, $u(x, t) = \int_{\mathbb{R}} a(k) \, e^{i(kx - \omega(k)t)} \, dk$, where $a$ and $k^2 a$ are integrable. Put $\omega_0 = \omega(k_0)$, $\omega_0' = \omega'(k_0)$ and $A(y) = \int a(k_0 + q) e^{iqy} \, dq$. If we replace $\omega(k_0 + q)$ by $\omega_0 + \omega_0' q$, we get
$$ u(x, t) \approx e^{i(k_0 x - \omega_0 t)} \, A(x - \omega_0' t) . $$ {#eq:pfs-packet}
The crests in the first factor move with the phase speed $\frac{\omega_0}{k_0}$. The envelope $|A|$ moves with the group velocity $\omega_0'$ (@fig:pfs-packet). This is an approximation, and we can bound its error. If $|\omega''| \le M$, Taylor's formula and $|e^{i\alpha} - 1| \le |\alpha|$ show that the two sides differ by at most $\frac{M|t|}{2} \int |a(k_0 + q)| \, q^2 \, dq$. So the formula is good for a long time if $a$ is concentrated near $k_0$. Later the envelope spreads (@ex:fpde-packet).

::: figure fig:pfs-packet {fig=n9-pfs-packet width=0.95}
A packet of the Klein-Gordon equation with $\mu = 4$, $k_0 = 3$, $\omega_0 = 5$ and the envelope $e^{-x^2/8}$ at $t = 0$, that is $a(k) = \sqrt{2/\pi} \, e^{-2(k-3)^2}$. The curves are $\operatorname{Re} u$ at the times $0$, $4$ and $8$, computed from the integral. The dashed envelope is $|A(x - 0.6t)|$ of the approximation @eq:pfs-packet. The dot marks one crest, which moves with about the phase speed $\frac53$ and runs through the packet. At $t = 8$ the exact $|u|$ has the maximum $0.984$ instead of $1$.
:::

## The Klein-Gordon equation

Let $\mu > 0$. The **Klein-Gordon equation** is
$$ u_{tt} = \Delta u - \mu^2 u . $$ {#eq:pfs-klein-gordon}
It describes a string that springs hold to its rest position, and in quantum physics a free particle of the mass $\mu$, with the speed of light $1$. We put $\omega(k) = \sqrt{|k|^2 + \mu^2}$ for $k \in \mathbb{R}^n$.

::: proposition prop:pfs-klein-gordon (The Klein-Gordon equation) {lean="none: this library has only the phase speed and the group velocity, not the solution formula or the energy"}
1. For $k \ne 0$ the phase speed $\frac{\omega(k)}{|k|}$ is larger than $1$. The group velocity $\nabla\omega(k) = \frac{k}{\omega(k)}$ has a length less than $1$, and the product of the two speeds is $1$.
2. Let $g, h \in \mathcal{S}(\mathbb{R}^n)$ and write $\omega = \omega(2\pi\xi)$. Then
$$ \hat u(\xi, t) = \cos(\omega t) \, \hat g(\xi) + \frac{\sin(\omega t)}{\omega} \, \hat h(\xi) $$ {#eq:pfs-klein-gordon-solution}
is the transform in $x$ of a smooth solution of @eq:pfs-klein-gordon with $u = g$ and $u_t = h$ at $t = 0$. It is the only solution of class $C^2$ on $\mathbb{R}^n \times \mathbb{R}$ with these data and the following property. The functions $u$, $u_t$, $u_{tt}$ and the derivatives of $u$ in $x$ up to the order $2$ fall fast. For each $T$ they are at most $C_T(1 + |x|)^{-n-1}$ in modulus for $|t| \le T$, with a constant $C_T$.
3. The energy $\frac12 \int_{\mathbb{R}^n} \big( |u_t|^2 + |\nabla u|^2 + \mu^2|u|^2 \big) \, dx$ of this solution does not depend on $t$.
:::

::: proof
*Part 1.* We have $\omega > |k|$, and the derivative of $\sqrt{|k|^2 + \mu^2}$ is $\frac{k}{\omega}$.

*Part 2.* The functions $\cos(\omega t)$ and $\frac{\sin(\omega t)}{\omega}$ and all their derivatives in $\xi$ and $t$ are at most $C(1 + |\xi|)^N$ for $|t| \le T$, with $C$ and $N$ that depend on $T$ and on the derivative. So $\hat u(\cdot, t)$ and its derivatives in $t$ are Schwartz functions, with seminorms bounded for $|t| \le T$. The inverse transform keeps such bounds (@thm:ftr-schwartz-invariant and @thm:ftr-inversion), so the same holds for $u(\cdot, t)$, and $u$ has the property in the statement. Since $\hat u_{tt} = -\omega^2 \hat u = -(4\pi^2|\xi|^2 + \mu^2)\hat u$, the equation holds.

Let $u$ be any solution with the property. The bound is integrable over $\mathbb{R}^n$. So we may take the transform of the equation and differentiate twice in $t$ under the integral. By @prop:ftr-derivative $\hat u_{tt} = -\omega^2\hat u$ for each $\xi$, with $\hat u = \hat g$ and $\hat u_t = \hat h$ at $t = 0$. This has the one solution @eq:pfs-klein-gordon-solution, and $\hat u$ determines $u$.

*Part 3.* By Plancherel's theorem (@thm:plch-plancherel) the energy is $\frac12 \int (|\hat u_t|^2 + \omega^2|\hat u|^2) \, d\xi$. For each $\xi$ the integrand is constant in $t$: by the formula it is $\omega^2|\hat g|^2 + |\hat h|^2$ at each time.
:::

The crests move faster than light. No signal does. For $n = 1$ and $n = 2$ put $v(x, y, t) = u(x, t) \cos \mu y$ with one more variable $y$. Then $v_{tt} - v_{yy} - \Delta v = (u_{tt} - \Delta u + \mu^2 u) \cos \mu y = 0$. So $v$ solves the wave equation in $n + 1$ dimensions, and by @prop:pwv-huygens $u(x, t)$ depends only on the data at the distance at most $|t|$ from $x$.

::: example ex:pfs-group-speed (Crests, packets and energy)
Let $n = 1$, $\mu = 4$ and $k = 3$. Then $\omega = 5$. The phase speed is $\frac53$ and the group velocity is $\frac35$. In physics $\omega$ is the energy and $k$ the momentum, up to a constant, and $\frac k\omega$ is the velocity of a particle with the mass $\mu$.
:::

::: check chk:pfs-dispersion
1. Find the dispersion relation of the beam, $u_{tt} + u_{xxxx} = 0$, and its two speeds.
2. For which $k$ does a packet of the linear Korteweg-de Vries equation move to the left?
3. What is the group velocity of the Klein-Gordon equation as $k \to 0$ and as $|k| \to \infty$?
:::
