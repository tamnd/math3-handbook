---
title: The heavy top
---

A spinning top does not fall over, although gravity pulls it down. Its axis moves around the vertical. This section explains this with three constants of the motion.

## The body and its potential energy

::: definition def:rigb-heavy-top (Heavy top)
A **heavy top** is a rigid body with a fixed point $\mathbf{0}$ in the constant gravity $-g\,\mathbf{e}_3$ of space, whose center of mass $\mathbf{c} \ne \mathbf{0}$ in the body is not the fixed point. It is a **Lagrange top** if $I_1 = I_2$ and $\mathbf{c} = l\,\mathbf{e}_3$ with $l > 0$, for the principal moments about the fixed point.
:::

::: lean def:rigb-heavy-top
:::

The potential energy is $mg$ times the height of the center of mass, $U(R) = mg\,(R\mathbf{c}) \cdot \mathbf{e}_3$. Let $\boldsymbol{\gamma} = R^{\mathsf T}\mathbf{e}_3$ be the upward direction in the body frame. The torque of gravity in the body is $\mathbf{N} = \mathbf{c} \times (-mg\boldsymbol{\gamma})$. A vector fixed in space turns in the body, so with @eq:rigb-torque
$$ \mathbf{M}' = \mathbf{M} \times \boldsymbol{\Omega} + mg\,\boldsymbol{\gamma} \times \mathbf{c} , \qquad \boldsymbol{\gamma}' = \boldsymbol{\gamma} \times \boldsymbol{\Omega} . $$ {#eq:rigb-heavy}

::: pitfall pit:rigb-fixed-point (Moments about the fixed point)
In this section $I_1$ and $I_3$ belong to the point of support and not to the center of mass. For a top with the moments $I_1^c, I_3^c$ about its center of mass, @prop:rigb-parallel-axis gives $I_1 = I_1^c + ml^2$ and $I_3 = I_3^c$.
:::

For a Lagrange top $U = mgl\cos\theta$ with the Euler angle $\theta$ of the axis. By @eq:rigb-euler-omega the Lagrangian is, for $0 < \theta < \pi$,
$$ L = \tfrac12I_1\bigl(\theta'^2 + \varphi'^2\sin^2\theta\bigr) + \tfrac12I_3\bigl(\psi' + \varphi'\cos\theta\bigr)^2 - mgl\cos\theta . $$ {#eq:rigb-top-lagrangian}
The angles $\varphi$ and $\psi$ do not occur. They are cyclic (@def:symn-cyclic), so $\partial L/\partial\varphi'$ and $\partial L/\partial\psi'$ are constant (@prop:symn-cyclic).

::: proposition prop:rigb-top-integrals (Three integrals of the Lagrange top)
Along each motion of a Lagrange top, the energy $E = T + U$, the component $M_3 = I_3\Omega_3$ of the angular momentum along the axis of the body, and its component $M_z = \mathbf{M}_s \cdot \mathbf{e}_3 = \mathbf{M} \cdot \boldsymbol{\gamma}$ along the vertical are constant. For $0 < \theta < \pi$,
$$ M_3 = \frac{\partial L}{\partial\psi'} = I_3(\psi' + \varphi'\cos\theta) , \qquad M_z = \frac{\partial L}{\partial\varphi'} = I_1\varphi'\sin^2\theta + M_3\cos\theta . $$ {#eq:rigb-top-integrals}
:::

::: proof
The energy is constant by @thm:lagm-energy. For the others we use @eq:rigb-heavy, which also holds at $\theta = 0$ and $\theta = \pi$, where the angles fail. With $\mathbf{c} = l\mathbf{e}_3$ the third component of $\boldsymbol{\gamma} \times \mathbf{c}$ is $0$, and that of $\mathbf{M} \times \boldsymbol{\Omega}$ is $(I_1 - I_2)\Omega_1\Omega_2 = 0$. So $M_3' = 0$. In space, the torque $\mathbf{x} \times (-mg\,\mathbf{e}_3)$ is orthogonal to $\mathbf{e}_3$, so $M_z' = 0$.

The formula for $M_3$ is the third line of @eq:rigb-euler-omega. By @eq:rigb-euler-angles, $\boldsymbol{\gamma} = (\sin\theta\sin\psi, \sin\theta\cos\psi, \cos\theta)$, so $I_1(\Omega_1\gamma_1 + \Omega_2\gamma_2) = I_1\varphi'\sin^2\theta$. Both expressions are the derivatives of @eq:rigb-top-lagrangian.
:::

::: lean prop:rigb-top-integrals
:::

## One degree of freedom

The two constants give the rates of $\varphi$ and $\psi$ when $\theta$ is known:
$$ \varphi' = \frac{M_z - M_3\cos\theta}{I_1\sin^2\theta} , \qquad \psi' = \frac{M_3}{I_3} - \varphi'\cos\theta . $$ {#eq:rigb-top-rates}
Put $\varphi'$ into the energy, and leave out the constant $M_3^2/(2I_3)$:
$$ E_* = E - \frac{M_3^2}{2I_3} = \tfrac12I_1\theta'^2 + U_{\mathrm{eff}}(\theta) , \qquad U_{\mathrm{eff}}(\theta) = \frac{(M_z - M_3\cos\theta)^2}{2I_1\sin^2\theta} + mgl\cos\theta . $$ {#eq:rigb-top-energy}

::: proposition prop:rigb-top-reduction (The axis moves between two circles)
Consider the motions of a Lagrange top with given $M_z$ and $M_3$, $\lvert M_z\rvert \ne \lvert M_3\rvert$.

1. The axis is never vertical, and $I_1\theta'' = -U_{\mathrm{eff}}'(\theta)$.
2. $U_{\mathrm{eff}}$ has exactly one critical point $\theta_0$ in $(0, \pi)$. It is the minimum, and $U_{\mathrm{eff}}''(\theta_0) > 0$.
3. Either $\theta = \theta_0$ is constant, or $\theta$ oscillates periodically between two angles $\theta_1 < \theta_2$, the solutions of $U_{\mathrm{eff}}(\theta) = E_*$.
:::

::: proof
Part 1. If $\boldsymbol{\gamma} = \pm\mathbf{e}_3$ at some time, then $M_z = \mathbf{M} \cdot \boldsymbol{\gamma} = \pm M_3$, which is excluded. So the Euler angles hold for all $t$. Lagrange's equation for $\theta$ is $I_1\theta'' = I_1\varphi'^2\sin\theta\cos\theta - M_3\varphi'\sin\theta + mgl\sin\theta$, and with @eq:rigb-top-rates the right side is $-U_{\mathrm{eff}}'(\theta)$.

Part 2. Put $u = \cos\theta \in (-1, 1)$. For a number $e$, let
$$ f_e(u) = \frac{2}{I_1}(1 - u^2)(e - mgl\,u) - \frac{(M_z - M_3u)^2}{I_1^2} = \frac{2\sin^2\theta}{I_1}\bigl(e - U_{\mathrm{eff}}(\theta)\bigr) . $$ {#eq:rigb-cubic}
This is a polynomial of degree $3$ in $u$ with a positive leading coefficient, $f_e(1) < 0$ and $f_e(-1) < 0$. So it has a zero $u_3 > 1$, and at most two zeros in $(-1, 1)$, counted with multiplicity. Since $U_{\mathrm{eff}} \to \infty$ at both ends, it has a minimum. Let $\theta_0$ be any critical point, with $e = U_{\mathrm{eff}}(\theta_0)$ and $u_0 = \cos\theta_0$. Then $f_e$ and $f_e'$ vanish at $u_0$. So $f_e(u) = c\,(u - u_0)^2(u - u_3)$ with $c > 0$, which is negative at all other $u \in (-1, 1)$. So $U_{\mathrm{eff}} > e$ at all other angles, and $\theta_0$ is the only minimum and the only critical point. From $f_e''(u_0) = 2c(u_0 - u_3) < 0$ we get $U_{\mathrm{eff}}''(\theta_0) > 0$.

Part 3. If $E_* = U_{\mathrm{eff}}(\theta_0)$, then $\theta = \theta_0$. Otherwise $E_*$ is larger. By part 2, $U_{\mathrm{eff}}$ falls on $(0, \theta_0)$ and grows on $(\theta_0, \pi)$, so it takes the value $E_*$ at exactly one point on each side, with $U_{\mathrm{eff}}' \ne 0$. By @prop:phpl-period, $\theta$ is periodic between them.
:::

::: lean prop:rigb-top-reduction
:::

The motion of $\theta$ is called nutation, and the motion of $\varphi$ precession. By @eq:rigb-top-rates the precession changes its direction where $\cos\theta = M_z/M_3$. If this angle lies strictly between $\theta_1$ and $\theta_2$, the path of the axis has loops. If it lies outside, the path is a wave. If it is $\theta_1$, the path has cusps, as in @fig:rigb-top-nutation. The case $\lvert M_z\rvert = \lvert M_3\rvert$ needs care, since the axis can then become vertical.

::: example ex:rigb-top-release (A top that you let go)
Let $I_1 = 1$, $I_3 = \frac12$, $mgl = 1$ and $M_3 = 3$. You hold the spinning top with the axis at $60°$ at rest and let it go, so $\theta' = \varphi' = 0$ at the start. Then $M_z = 3\cos60° = \frac32$ and $E_* = \cos60° = \frac12$. The cubic @eq:rigb-cubic is
$$ f(u) = 2(1 - u^2)(\tfrac12 - u) - 9(\tfrac12 - u)^2 = (\tfrac12 - u)\bigl(2 - 2u^2 - \tfrac92 + 9u\bigr) . $$
The second factor vanishes at $u = (9 - \sqrt{61})/4 = 0.2974$. So the axis falls to $72.70°$, rises to $60°$, and so on. One nutation takes the time $2.28$ and advances $\varphi$ by $0.79$. The falling starts the precession: for $\theta > 60°$ the numerator $M_z - M_3\cos\theta$ is positive.
:::

::: figure fig:rigb-top-nutation {fig=c8-rigb-top-nutation width=1.0}
The path of the axis on the unit sphere, for $I_1 = 1$, $I_3 = \frac12$, $mgl = 1$ and $M_3 = 3$. (a) A wave, (b) cusps, for the top of @ex:rigb-top-release, (c) loops. The two circles are $\theta = \theta_1$ and $\theta = \theta_2$.
:::

## The sleeping top

A top that spins fast with a vertical axis seems to stand still, and it is called a sleeping top. Then $\boldsymbol{\gamma} = \mathbf{e}_3$ and $\boldsymbol{\Omega} = \Omega_3\mathbf{e}_3$ is constant, and @eq:rigb-heavy holds. The Euler angles fail exactly here, so we use $\mathbf{M}$ and $\boldsymbol{\gamma}$. We call the upright rotation stable if $\lvert\boldsymbol{\gamma} - \mathbf{e}_3\rvert$ and $\lvert\boldsymbol{\Omega} - \Omega_3\mathbf{e}_3\rvert$ stay as small as we like for all $t \ge 0$, when they are small enough at $t = 0$.

::: proposition prop:rigb-sleeping-top (When a top can sleep)
The upright rotation of a Lagrange top with the rate $\Omega_3$ is stable if $I_3^2\Omega_3^2 \ge 4I_1mgl$, and it is unstable if $I_3^2\Omega_3^2 < 4I_1mgl$.
:::

::: proof
We show the stability here, and the instability is @exr:rigb-sleeping-top. For any motion let $p = M_3$, $s = 1 - \gamma_3 \in [0, 2]$, $\mathbf{x} = (M_1, M_2)$ and $\mathbf{y} = (\gamma_1, \gamma_2)$, so $\lvert\mathbf{y}\rvert^2 = 1 - \gamma_3^2 = 2s - s^2$. By @prop:rigb-top-integrals the number
$$ V = \Bigl(E - \frac{p^2}{2I_3} - mgl\Bigr) - \frac{p}{2I_1}(M_z - p) = \frac{\lvert\mathbf{x}\rvert^2}{2I_1} - mgl\,s - \frac{p}{2I_1}(\mathbf{x} \cdot \mathbf{y} - ps) $$
is constant. Complete the square, and use $\lvert\mathbf{y}\rvert^2 = 2s - s^2$:
$$ V = \frac{1}{2I_1}\Bigl\lvert\mathbf{x} - \frac p2\mathbf{y}\Bigr\rvert^2 + \Bigl(\frac{p^2}{4I_1} - mgl\Bigr)s + \frac{p^2}{8I_1}s^2 . $$ {#eq:rigb-sleeping-v}
Let $p_0 = I_3\Omega_3$ with $p_0^2 \ge 4I_1mgl$, and let a motion start near the upright rotation. Its constant $p$ is near $p_0$, and $V$ is near $0$. The coefficient of $s$ may be negative, but it is at least $-\eta$ with an $\eta \ge 0$ that is as small as we like. Since $s \le 2$, @eq:rigb-sleeping-v gives
$$ \frac{p^2}{8I_1}s^2 \le V + 2\eta , \qquad \frac{1}{2I_1}\Bigl\lvert\mathbf{x} - \frac p2\mathbf{y}\Bigr\rvert^2 \le V + 2\eta $$
at all times. Since $p^2 \ge p_0^2/2 > 0$ for $p$ near $p_0$, $s$ stays small, then $\mathbf{y}$, and then $\mathbf{x}$. So $\boldsymbol{\gamma}$ stays near $\mathbf{e}_3$ and $\boldsymbol{\Omega}$ near $\Omega_3\mathbf{e}_3$.
:::

::: lean prop:rigb-sleeping-top
:::

Arnold states the strict inequality [@arnold1989, §31]. The equality case is stable too, because of the term with $s^2$.

::: example ex:rigb-sleeping-top (Above and below the threshold)
Let $I_1 = 1$, $I_3 = \frac12$ and $mgl = 1$. The threshold is $M_3^2 = 4$, that is, $\Omega_3 = 4$. Take $M_z = M_3$. With $w = \tan^2(\theta/2)$ the effective potential is
$$ U_{\mathrm{eff}} = mgl + \frac{M_3^2}{2I_1}\,w - 2mgl\,\frac{w}{1 + w} . $$ {#eq:rigb-sleeping-potential}
For $M_3 = 2.5$ it grows with $\theta$, and a small error stays small. For $M_3 = 1.6$ it first falls, and it comes back to the value $mgl$ at $1 + w = 4/1.6^2 = 1.5625$. There $\cos\theta = 2/(1 + w) - 1 = 0.28$ and $\theta = 73.74°$. So a top that starts near the vertical swings out to about $74°$ and returns. @fig:rigb-sleeping-top shows both potentials.
:::

::: figure fig:rigb-sleeping-top {fig=c8-rigb-sleeping-top width=0.8}
The effective potential $U_{\mathrm{eff}}$ of an upright top with $M_z = M_3$, for $I_1 = mgl = 1$. At $\theta = 0$ it has a minimum for $M_3 = 2.5$ and at the threshold $M_3 = 2$, and a maximum for $M_3 = 1.6$. The dot marks the angle $73.74°$, where the last curve is back at the height $mgl$.
:::

::: check chk:rigb-top
1. The top of @ex:rigb-top-release spins the other way, $M_3 = -3$, with the same start at rest. In which direction does it precess?
2. A top has $\theta = \pi/2$ and $M_z = 0$ with $M_3 \ne 0$ at the start and $\theta' = 0$. Does the axis stay horizontal?
3. By which factor must the threshold rate $\Omega_3$ change if the top is twice as heavy, with the same shape?
:::
