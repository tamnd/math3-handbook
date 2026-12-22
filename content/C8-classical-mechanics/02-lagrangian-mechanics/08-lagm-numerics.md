---
title: Computing a Lagrangian system
---

The pendulum has a formula for its motion. For the double pendulum we compute, and the energy tells us how good the computation is. The Go package `examples/C8/lagrange` has all programs of this section.

## The double pendulum

To use a Runge-Kutta method we need the vector field of @prop:lagm-second-order-field. So we solve @eq:lagm-double-equations for the accelerations with the inverse of the matrix @eq:lagm-double-matrix.

::: algorithm alg:lagm-double-pendulum (The double pendulum)
1. input: the start $y_0 = (\theta_1, \theta_2, v_1, v_2)$, the step $h > 0$ and the number of steps $N$
2. define the field $Z(\theta_1, \theta_2, v_1, v_2)$ by the steps 3 to 6:
3. $\quad$ set $s = \sin(\theta_1 - \theta_2)$ and $c = \cos(\theta_1 - \theta_2)$
4. $\quad$ set $r_1 = -sv_2^2 - 2\sin\theta_1$ and $r_2 = sv_1^2 - \sin\theta_2$
5. $\quad$ set $D = 2 - c^2$, $a_1 = (r_1 - cr_2)/D$ and $a_2 = (2r_2 - cr_1)/D$
6. $\quad$ return $(v_1, v_2, a_1, a_2)$
7. for $k = 0, \dots, N - 1$: compute $y_{k+1}$ from $y_k$ by one step of @alg:foe-rk4 for $y' = Z(y)$
8. return $y_0, \dots, y_N$ and the largest $\lvert E(y_k) - E(y_0)\rvert$
:::

Here $E = v_1^2 + \frac12v_2^2 + v_1v_2\cos(\theta_1 - \theta_2) - 2\cos\theta_1 - \cos\theta_2$ is the energy of @ex:lagm-natural-energy. Steps 3 to 6 are this code, where `y` holds the two angles and then the two velocities.

```go file=examples/C8/lagrange/lagrange.go region=double
s, c := math.Sincos(y[0] - y[1])
r1 := -s*y[3]*y[3] - 2*math.Sin(y[0])
r2 := s*y[2]*y[2] - math.Sin(y[1])
d := 2 - c*c
return State{y[2], y[3], (r1 - c*r2) / d, (2*r2 - c*r1) / d}
```

::: example ex:lagm-energy-error (The energy checks the step)
Start at rest at $\theta_1 = 2.5$, $\theta_2 = 2$, as in @fig:lagm-opening. On $0 \le t \le 10$ the largest error of the energy is

| step $h$ | $0.02$ | $0.01$ | $0.005$ |
| --- | --- | --- | --- |
| largest $\lvert E(t) - E(0)\rvert$ | $1.66 \times 10^{-5}$ | $1.11 \times 10^{-6}$ | $7.22 \times 10^{-8}$ |

Halving the step divides the error by $14.9$ and by $15.4$, close to $2^4 = 16$. This is what the order $4$ of the method predicts (@prop:dep-rk4-order). A wrong sign in the field would leave an error that does not shrink. @fig:lagm-energy-error shows the error against the time.
:::

::: figure fig:lagm-energy-error {fig=c8-lagm-energy-error width=0.95}
The largest energy error of the double pendulum up to the time $t$, for three steps of the Runge-Kutta method, on a scale of powers of ten. Each halving of the step moves the whole curve down by a factor near $16$.
:::

## The residual

The energy is one number, and a wrong curve can keep it. The second test puts the computed curve into Lagrange's equations. It needs only the function $L$, and no equations made by hand, so it also finds mistakes in the equations.

::: algorithm alg:lagm-residual (The residual of Lagrange's equations)
1. input: a function $L(q, v)$, points $q_0, \dots, q_N$ of a curve at times with the step $h$, and a small $\varepsilon > 0$
2. for $k = 0, \dots, N - 1$:
3. $\quad$ set $\bar{q}_k = \frac12(q_k + q_{k+1})$ and $v_k = (q_{k+1} - q_k)/h$
4. $\quad$ compute $P_k \approx \partial L/\partial v$ and $G_k \approx \partial L/\partial q$ at $(\bar{q}_k, v_k)$ by central differences with $\varepsilon$
5. $\quad$ if $k \ge 1$, set $r_k = (P_k - P_{k-1})/h - \frac12(G_k + G_{k-1})$
6. return the largest entry $\lvert r_k^i\rvert$ of all $r_k$
:::

```go file=examples/C8/lagrange/lagrange.go region=residual
m, v := make([]float64, n), make([]float64, n)
for i := range m {
    m[i] = (q[k][i] + q[k+1][i]) / 2
    v[i] = (q[k+1][i] - q[k][i]) / h
}
now := append(partials(l, m, v, m, eps), partials(l, m, v, v, eps)...)
for i := 0; k > 0 && i < n; i++ {
    r := (now[n+i]-before[n+i])/h - (now[i]+before[i])/2
    worst = math.Max(worst, math.Abs(r))
}
before = now
```

All differences and means are central. So for a smooth curve $r_k$ differs from the left side minus the right side of @eq:lagm-lagrange at $t_k$ by $O(h^2)$, plus the error of the differences with $\varepsilon$. For the exact pendulum motion of amplitude $\pi/2$ with $h = 10^{-3}$ and $\varepsilon = 10^{-4}$ the residual is $1.3 \times 10^{-7}$. The curve $\frac{\pi}{2}\cos t$ is not a motion, and its residual is $0.57$. For the computed double pendulum the residual is $0.0079$ at $h = 0.01$ and $0.0020$ at $h = 0.005$, four times less.

## Two motions that separate

::: example ex:lagm-chaos (A difference of $10^{-8}$)
Start a second double pendulum at rest at $\theta_1 = 2.5 + 10^{-8}$, $\theta_2 = 2$. @fig:lagm-chaos shows both motions. For a long time you cannot tell them apart, but their distance grows by a roughly constant factor in each unit of time. At $t = 20.5$ it passes $10^{-2}$, a million times the start. Soon after, the two pendulums have nothing in common. The steps $0.01$, $0.005$ and $0.001$ give the same time to $0.01$.
:::

::: figure fig:lagm-chaos {fig=c8-lagm-chaos width=1.0}
Two double pendulums whose starts differ by $10^{-8}$ in $\theta_1$. (a) The angle $\theta_2$ of both against the time. (b) The distance of the two pairs of angles, on a scale of powers of ten. The dashed line is $10^{-2}$.
:::

This is the behavior that @def:dep-sensitive describes: near each start there are starts whose motions reach a fixed distance. The figure is an experiment, not a proof. It also limits what we can compute. An error of rounding, near $10^{-16}$, grows in the same way, so after some time the computed motion is not the motion of the start that you typed. From rest at $\theta_1 = \theta_2 = 1$ the two motions stay together: the distance is still below $10^{-2}$ at $t = 40$. So one system has regular and irregular motions side by side. The last chapters of this volume return to this.

::: pitfall pit:lagm-energy-check (A small energy error is not a small error)
In the run of @ex:lagm-chaos the energy error stays tiny, also after the two motions have separated. Both keep the energy, and at most one is the motion you asked for. The energy tests the step of the method. It does not test the position on the energy surface.
:::

::: check chk:lagm-numerics
1. Check step 5 of @alg:lagm-double-pendulum: show that $(a_1, a_2)$ solves @eq:lagm-double-equations.
2. For $L = \frac12v^2$, what does @alg:lagm-residual compute from three points $q_0, q_1, q_2$?
3. In @ex:lagm-chaos the distance grows from $10^{-8}$ to $10^{-2}$ in the time $20.5$. At this rate, when would an error of $10^{-16}$ reach $10^{-2}$?
:::
