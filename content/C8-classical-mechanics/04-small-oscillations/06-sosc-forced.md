---
title: Forced oscillations
---

In normal coordinates each mode answers a periodic force as one spring.

## One force, many oscillators

Let a force act on the linearized system at the rate $\Omega > 0$, with a constant column $f$ that says how strongly it acts on each coordinate. Let friction act in the simplest form, $-\gamma T_0q'$ with $\gamma \ge 0$. The equation is
$$ T_0q'' + \gamma T_0q' + U_0q = \cos(\Omega t)\,f . $$ {#eq:sosc-forced}
Put $q = \sum_k y_ks_k$ and multiply by $s_k$. By @eq:sosc-orthogonal the equation splits:
$$ y_k'' + \gamma y_k' + \lambda_ky_k = f_k\cos\Omega t , \qquad f_k = s_k \cdot f . $$ {#eq:sosc-forced-modes}
A force on a point where the mode $k$ is at rest has $f_k = 0$ and does not excite this mode.

::: proposition prop:sosc-forced (The response to a periodic force)
1. Let $\gamma = 0$, and let $\Omega^2 \ne \lambda_k$ for each $k$ with $f_k \ne 0$. Then
$$ q(t) = \cos(\Omega t)\sum_{f_k \ne 0}\frac{f_k}{\lambda_k - \Omega^2}\,s_k $$ {#eq:sosc-response}
is a solution of @eq:sosc-forced with the period of the force.
2. Let $\gamma = 0$, and let $\Omega^2 = \lambda_k$ for some $k$ with $f_k \ne 0$. Then every solution of @eq:sosc-forced is unbounded, and none is periodic.
3. Let $\gamma > 0$, and let $U_0$ be positive definite. Then there is exactly one solution of period $2\pi/\Omega$, and every solution approaches it as $t \to \infty$. In it $y_k$ is an oscillation with the amplitude
$$ \frac{\lvert f_k\rvert}{\sqrt{(\nu_k^2 - \Omega^2)^2 + \gamma^2\Omega^2}} . $$ {#eq:sosc-amplitude}
If $f_k \ne 0$ and $\gamma^2 < 2\nu_k^2$, this is largest at $\Omega = \sqrt{\nu_k^2 - \gamma^2/2}$.
:::

::: proof
1. The function $y_k = f_k\cos(\Omega t)/(\lambda_k - \Omega^2)$ solves @eq:sosc-forced-modes for $f_k \ne 0$, and $y_k = 0$ does for $f_k = 0$.

2. By @prop:lsys-resonance one solution of the equation for this $k$ is $f_kt\sin(\Omega t)/(2\Omega)$. Each other solution differs from it by $A\cos(\Omega t - \delta)$, which is bounded. So $y_k$ is unbounded for every solution, and $q$ is too. A continuous periodic function is bounded.

3. For each $k$ the equation @eq:sosc-forced-modes has a periodic solution with the amplitude @eq:sosc-amplitude, by the formula @eq:lsys-amplitude times $\lvert f_k\rvert$. Two solutions differ by a solution of $y'' + \gamma y' + \nu_k^2y = 0$. Its characteristic roots have negative real parts, since $\gamma > 0$ and $\nu_k^2 > 0$, so the difference tends to $0$. A periodic function that tends to $0$ is $0$, so there is only one periodic solution. The place of the maximum is part of @prop:lsys-resonance.
:::

::: lean prop:sosc-forced
:::

At resonance without friction the solution grows like $t$. In a real system the friction or the nonlinear terms stop the growth.

## Two masses

::: example ex:sosc-resonance (A force on one of two masses)
Take the chain of @eq:sosc-chain with $n = 2$ and $k/m = 1$, and let the force $\cos\Omega t$ act on the first mass. The modes have $\lambda_1 = 1$ with $s_1 = \frac{1}{\sqrt2}(1, 1)$ and $\lambda_2 = 3$ with $s_2 = \frac{1}{\sqrt2}(1, -1)$. So $f_1 = f_2 = \frac{1}{\sqrt2}$, and @eq:sosc-response gives
$$ q_1 = \frac{2 - \Omega^2}{(1 - \Omega^2)(3 - \Omega^2)}\cos\Omega t , \qquad q_2 = \frac{1}{(1 - \Omega^2)(3 - \Omega^2)}\cos\Omega t . $$ {#eq:sosc-two-masses}
The amplitudes grow without bound as $\Omega$ approaches $1$ or $\sqrt3$. With friction the two peaks are finite (@fig:sosc-resonance). For $\Omega = \sqrt2$ the first mass, the one we push, stands still. The second mass moves as $-\cos\sqrt2t$, and the spring between them cancels the force at each moment. The number $\sqrt2$ is the frequency of the second mass when the first one is held. By @prop:sosc-interlace it lies between $1$ and $\sqrt3$.
:::

::: figure fig:sosc-resonance {fig=c8-sosc-resonance width=0.85}
The amplitude of the first mass in @ex:sosc-resonance against the rate $\Omega$ of the force, without friction and with $\gamma = 0.1$. The dashed lines mark the normal frequencies $1$ and $\sqrt3$. Without friction the amplitude is unbounded near them, and it is $0$ at $\Omega = \sqrt2$.
:::

::: pitfall pit:sosc-resonance (At resonance there is no periodic response)
The formula @eq:sosc-response has a zero in the denominator at $\Omega^2 = \lambda_k$. This does not mean a periodic motion of infinite amplitude, since there is no periodic solution at all. The motion $t\sin(\Omega t)/(2\Omega)$ starts from rest and is finite at each time, and it grows with $t$.
:::

::: check chk:sosc-forced
1. The force in @ex:sosc-resonance acts on both masses equally, $f = (1, 1)$. At which rates $\Omega$ is there resonance?
2. The molecule of @ex:sosc-co2 feels a force $\cos(\Omega t)\,(1, 0, 0)$ along the line, without friction. What does the zero mode do?
3. For $y'' + 0.1y' + y = \cos\Omega t$, find the amplitude at $\Omega = 1$, and compare it with $\Omega$ close to $0$.
:::
