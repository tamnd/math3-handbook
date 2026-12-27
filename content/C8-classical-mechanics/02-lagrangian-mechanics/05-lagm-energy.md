---
title: Energy
---

Chapter 1 proved that $T + U$ is constant when the forces have a potential. A Lagrangian system has only a function $L$. This section finds the energy inside $L$.

## The energy function

::: definition def:lagm-energy-function (Energy function) {lean="none: math3-lean has this definition for a configuration space that is an open set of a vector space, not yet for every manifold"}
The energy function of a Lagrangian $L$ is the function $E$ on $TQ$ (or on $TQ \times J$) with
$$ E(q, v, t) = \sum_{i=1}^n v^i\frac{\partial L}{\partial v^i}(q, v, t) - L(q, v, t) $$ {#eq:lagm-energy}
in each natural chart.
:::

The sum is the derivative of $s \mapsto L(p, sv, t)$ at $s = 1$. This has no coordinates in it, so $E$ is the same function in every chart.

::: theorem thm:lagm-energy (Conservation of energy) {lean="none: math3-lean proves this for a configuration space that is an open set of a vector space, not yet for every manifold"}
Along each motion of $(Q, L)$,
$$ \frac{d}{dt}E(q, q', t) = -\frac{\partial L}{\partial t}(q, q', t) . $$ {#eq:lagm-energy-rate}
So if $L$ does not depend on $t$, then $E$ is constant along each motion. If also the matrix $W$ is invertible on $TQ$, then $E$ is a [[first-integral|first integral]] of the field $Z$ of @prop:lagm-second-order-field.
:::

::: proof
Along a motion, the product rule and the chain rule give
$$ \frac{dE}{dt} = \sum_i (q^i)''\frac{\partial L}{\partial v^i} + \sum_i (q^i)'\frac{d}{dt}\frac{\partial L}{\partial v^i} - \sum_i\frac{\partial L}{\partial q^i}(q^i)' - \sum_i\frac{\partial L}{\partial v^i}(q^i)'' - \frac{\partial L}{\partial t} . $$
The first and the fourth sum cancel. The second and the third cancel by Lagrange's equations. Each integral curve of $Z$ is the lift of a motion, so $E$ is constant along it.
:::

::: example ex:lagm-natural-energy (Natural systems)
Let $L = T - U$ with $T = \frac12\sum g_{ij}(q)v^i v^j$. Then $\sum_i v^i\,\partial T/\partial v^i = 2T$, since $T(q, sv) = s^2T(q, v)$. So $E = 2T - (T - U) = T + U$, the total energy of Chapter 1. Since $T \ge 0$, a motion with the energy $E$ stays where $U \le E$. The double pendulum of @fig:lagm-opening starts at rest, so its energy is $E = -2\cos 2.5 - \cos 2 = 2.018434$. The potential energy has the maximum $3$, where both rods stand upright. So the motion never comes near that position.
:::

::: example ex:lagm-one-degree (One degree of freedom)
Let $n = 1$ and $L = \frac12 a(q)v^2 - U(q)$ with $a > 0$. The energy gives the whole motion: $\frac12 a(q)q'^2 = E - U(q)$. Where $q' > 0$, the time from $q_1$ to $q_2$ is
$$ t_2 - t_1 = \int_{q_1}^{q_2}\sqrt{\frac{a(q)}{2(E - U(q))}} \, dq . $$ {#eq:lagm-quadrature}
For $a = m$ this is the integral of Chapter 1.
:::

::: pitfall pit:lagm-energy-not-t-plus-u (The energy function need not be $T + U$)
For the bead on the turning hoop, @eq:lagm-hoop gives
$$ E = \tfrac12 mR^2\bigl( q'^2 - \Omega^2\sin^2 q \bigr) - mgR\cos q = (T + U) - mR^2\Omega^2\sin^2 q . $$ {#eq:lagm-hoop-energy}
The function $L$ does not depend on $t$, so $E$ is constant. But $T + U = E + mR^2\Omega^2\sin^2 q$ changes with $q$. The motor does work on the bead, as @pit:lagm-moving-constraint says. The formula $E = T + U$ needs a kinetic energy that is quadratic in $v$.
:::

::: check chk:lagm-energy
1. Find the energy function of $L = \frac12 v^2 + a(q)v - U(q)$ on $\mathbb{R}$.
2. A pendulum has the length $\ell(t)$, which a hand changes. Compute $\partial L/\partial t$ for $L = \frac12 m(\ell^2v^2 + \ell'^2) + mg\ell\cos q$ at a time with $\ell'' = 0$. When does $E$ grow?
3. The Lagrangian $L = \sqrt{1 + v^2}$ on $\mathbb{R}$ is not of the form $T - U$. Compute $E$, and conclude that $q'$ is constant.
:::
