---
title: Reduction by a cyclic coordinate
---

In Chapter 1 the central field became a problem on the half-line $r > 0$ with an effective potential. The general form of this step is named after Routh. If you know the momentum of a cyclic coordinate, you can remove the coordinate from the Lagrangian [@marsdenratiu1999, Chapter 8; @landau1976, §41].

## Routh's function

Let $q^1$ be a cyclic coordinate of $L$ in a chart, and write $\bar{q} = (q^2, \dots, q^n)$ and $\bar{v} = (v^2, \dots, v^n)$ for the rest. Fix a value $c$ and look at the motions with $p_1 = c$. The equation
$$ \frac{\partial L}{\partial v^1}(\bar{q}, v^1, \bar{v}, t) = c $$ {#eq:symn-level}
should give $v^1$. For this we assume $\partial^2L/\partial(v^1)^2 \ne 0$. By the [[implicit-function|implicit function theorem]] (@thm:implicit-function), @eq:symn-level then has near each of its solutions exactly one smooth solution $v^1 = \psi(\bar{q}, \bar{v}, t)$. For a natural system, $\partial^2L/\partial(v^1)^2 = g_{11} > 0$, the equation is linear in $v^1$, and $\psi$ is defined everywhere.

::: definition def:symn-routhian (Routh's function)
Let $q^1$ be cyclic and let $v^1 = \psi(\bar{q}, \bar{v}, t)$ solve @eq:symn-level. The function
$$ R(\bar{q}, \bar{v}, t) = L(\bar{q}, \psi, \bar{v}, t) - c\,\psi $$ {#eq:symn-routhian}
is **Routh's function** of $L$ on the level $p_1 = c$. It is also called the Routhian.
:::

::: lean def:symn-routhian
:::

::: proposition prop:symn-routh (Routh's reduction)
Let $q^1$ be cyclic, let $\partial^2L/\partial(v^1)^2 \ne 0$, and let $R$ be Routh's function on the level $p_1 = c$.

1. Along each motion with $p_1 = c$ and $v^1 = \psi$, the coordinates $\bar{q}(t)$ satisfy Lagrange's equations of $R$.
2. Conversely, let $\bar{q}(t)$ satisfy Lagrange's equations of $R$, and let $q^1(t) = q^1_0 + \int_{t_0}^t \psi(\bar{q}, \bar{q}', \tau)\,d\tau$. Then $(q^1(t), \bar{q}(t))$ is a motion of $L$ with $p_1 = c$.
:::

::: proof
Let $y$ be one of the variables $q^a$, $v^a$ with $a \ge 2$. By the chain rule,
$$ \frac{\partial R}{\partial y} = \frac{\partial L}{\partial y} + \Bigl( \frac{\partial L}{\partial v^1} - c \Bigr)\frac{\partial\psi}{\partial y} = \frac{\partial L}{\partial y} $$ {#eq:symn-routh-derivative}
at $v^1 = \psi$, since the bracket is $0$ there. So along a curve with $(q^1)' = \psi$ the equations of $R$ for $q^a$ are the equations of $L$ for $q^a$. This is part 1. In part 2 the curve has $(q^1)' = \psi$, so it satisfies the equations of $L$ for $a \ge 2$. The equation for $q^1$ is $\frac{d}{dt}p_1 = 0$, and it holds since $p_1 = c$.
:::

::: lean prop:symn-routh
:::

A system with $n$ degrees of freedom became one with $n - 1$. At the end one integral gives the removed coordinate.

::: pitfall pit:symn-routh-sign (Subtract $cv^1$ first)
It is wrong to put $v^1 = \psi$ into $L$ and use the result as a Lagrangian. For the central field this gives $\frac12mr'^2 + \frac{c^2}{2mr^2} - U$. Its equation has the centrifugal force with the wrong sign.
:::

## Natural systems

Let $L = \frac12\sum g_{ij}v^iv^j - U$ with $g_{ij}$ and $U$ independent of $q^1$. If $g_{1a} = 0$ for $a \ge 2$, then $p_1 = g_{11}v^1$, $\psi = c/g_{11}$, and
$$ R = \frac12\sum_{a, b \ge 2} g_{ab}v^av^b - U_{\mathrm{eff}}(\bar{q}) , \qquad U_{\mathrm{eff}} = U + \frac{c^2}{2g_{11}} . $$ {#eq:symn-amended}
So the reduced system is natural again, with a new part in its potential energy. If some $g_{1a} \ne 0$, then with $\beta = \sum_a g_{1a}v^a$ the same calculation gives
$$ R = \frac12\sum_{a, b \ge 2} \Bigl( g_{ab} - \frac{g_{1a}g_{1b}}{g_{11}} \Bigr)v^av^b + \frac{c\beta}{g_{11}} - U - \frac{c^2}{2g_{11}} . $$ {#eq:symn-routh-general}
The term $c\beta/g_{11}$ is linear in the velocities, like the magnetic term of @eq:lagm-charge-l.

::: example ex:symn-central (The central field)
For @eq:symn-polar the cyclic coordinate is $\theta$, with $g_{11} = mr^2$ and $c = M$. So
$$ R = \tfrac12mr'^2 - \Bigl( U(r) + \frac{M^2}{2mr^2} \Bigr) . $$
This is the [[effective-potential|effective potential]] of @def:nwtn-effective-potential. Lagrange's equation of $R$ is @eq:nwtn-radial, and $\theta' = \psi = M/(mr^2)$.
:::

## The spherical pendulum

The Lagrangian @eq:lagm-spherical-l has the cyclic coordinate $\varphi$, with $g_{11} = m\ell^2\sin^2\theta$ and no mixed term. Its momentum is $p_\varphi = m\ell^2\sin^2\theta\,\varphi' = M_z$. On the level $M_z = c$, @eq:symn-amended gives
$$ R = \tfrac12m\ell^2\theta'^2 - U_{\mathrm{eff}}(\theta) , \qquad U_{\mathrm{eff}}(\theta) = \frac{c^2}{2m\ell^2\sin^2\theta} - mg\ell\cos\theta . $$ {#eq:symn-spherical-r}
So the pendulum in space is a point on the interval $0 < \theta < \pi$. For $c \ne 0$ the potential grows to $+\infty$ at both ends. A motion with the energy $E$ stays where $U_{\mathrm{eff}} \le E$, so it never reaches the poles, where the chart fails.

::: pitfall pit:symn-poles (Zero vertical angular momentum)
For $c = 0$ both walls are absent. The bob stays in a vertical plane. When it passes through the lowest or the highest point, $\varphi$ jumps by $\pi$. The reduction holds only between two passages. For the whole motion use the angle of the plane pendulum, which may be negative.
:::

::: example ex:symn-spherical (A pendulum thrown sideways)
Let $m = \ell = g = 1$. Hold the bob at the height of the center, $\theta = \pi/2$, and throw it horizontally with the speed $1$. Then $c = 1$ and $E = \frac12$. The turning points of $\theta$ satisfy $U_{\mathrm{eff}}(\theta) = \frac12$. With $z = \cos\theta$ this is
$$ (1 + 2z)(1 - z^2) = 1 , \qquad z\,(2 - z - 2z^2) = 0 . $$
The roots in $(-1, 1)$ are $z = 0$ and $z = \frac14(\sqrt{17} - 1) = 0.780776$. So $\theta$ moves between $38.67$ degrees and $90$ degrees, as @fig:symn-reduced shows. By numerical integration one swing of $\theta$, down and up again, takes the time $3.4731$. In this time $\varphi$ grows by $279.5$ degrees. So the path of @fig:symn-spherical-pendulum does not close after one swing.
:::

::: figure fig:symn-reduced {fig=c8-symn-reduced width=0.85}
The effective potential of the spherical pendulum for $m = \ell = g = 1$ and $c = 1$. The motion of @ex:symn-spherical has the energy $\frac12$ and stays in the shaded band between its two turning points.
:::

::: figure fig:symn-spherical-pendulum {fig=c8-symn-spherical-pendulum width=0.6}
The motion of @ex:symn-spherical from above, for five swings of $\theta$. The dot is the start. The path stays between the unit circle, which it meets at the height of the center, and the inner circle of radius $\sin 38.67^\circ$.
:::

::: check chk:symn-routh
1. For which $c$ does $U_{\mathrm{eff}}$ of @eq:symn-spherical-r have its minimum at $\theta = 60$ degrees, if $m = \ell = g = 1$?
2. Let $L = \frac12(v^1)^2 + v^1v^2 + (v^2)^2 - U(q^2)$. Compute $R$ on the level $p_1 = c$, and Lagrange's equation for $q^2$.
3. Why does the method fail for $L = q^2v^1 + \frac12(v^2)^2$?
:::
