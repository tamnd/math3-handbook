---
title: Lagrange's equations
---

D'Alembert's principle gives $n$ equations for $n$ coordinates. In this form each one needs the acceleration of every point. Lagrange found that the kinetic and the potential energy are enough [@lagrange1788].

## From the principle to the equations

Let the known forces have a potential, $\mathbf{F} = -\nabla U(\mathbf{x}, t)$, with the gradient in $\mathbf{x}$. Let $\mathbf{x} = \mathbf{X}(q, t)$, where for each fixed $t$ the map $\mathbf{X}(\cdot, t)$ is the inverse of a chart of $Q_t$. For a constraint that does not move, $\mathbf{X}$ does not depend on $t$. The velocity of a motion $q(t)$ is $\mathbf{x}' = \mathbf{V}(q, q', t)$ with
$$ \mathbf{V}(q, v, t) = \sum_{i=1}^n v^i \frac{\partial\mathbf{X}}{\partial q^i}(q, t) + \frac{\partial\mathbf{X}}{\partial t}(q, t) . $$ {#eq:lagm-velocity}
So the kinetic energy becomes a function $T(q, v, t) = \frac12\mathbf{V} \cdot m\mathbf{V}$, and the potential energy a function $U(q, t) = U(\mathbf{X}(q, t), t)$. Here $q$ and $v$ are $2n$ independent variables.

::: proposition prop:lagm-lagrange-equations (Lagrange's equations)
Let $L(q, v, t) = T(q, v, t) - U(q, t)$. For each smooth curve $q(t)$ and $\mathbf{x}(t) = \mathbf{X}(q(t), t)$,
$$ (m\mathbf{x}'' + \nabla U) \cdot \frac{\partial\mathbf{X}}{\partial q^i} = \frac{d}{dt}\frac{\partial L}{\partial v^i}(q, q', t) - \frac{\partial L}{\partial q^i}(q, q', t) , \qquad i = 1, \dots, n . $$ {#eq:lagm-identity}
So $\mathbf{x}(t)$ is a motion with the ideal constraint exactly when $q(t)$ satisfies
$$ \frac{d}{dt}\frac{\partial L}{\partial v^i}(q, q', t) = \frac{\partial L}{\partial q^i}(q, q', t) , \qquad i = 1, \dots, n . $$ {#eq:lagm-lagrange}
:::

::: proof
Plan: two identities move the derivative from $\mathbf{x}''$ to $T$.

By @eq:lagm-velocity, $\partial\mathbf{V}/\partial v^i = \partial\mathbf{X}/\partial q^i$. Also, along the curve,
$$ \frac{d}{dt}\frac{\partial\mathbf{X}}{\partial q^i} = \sum_j \frac{\partial^2\mathbf{X}}{\partial q^j \partial q^i}(q^j)' + \frac{\partial^2\mathbf{X}}{\partial t \, \partial q^i} = \frac{\partial\mathbf{V}}{\partial q^i}(q, q', t) . $$
So $\partial T/\partial v^i = m\mathbf{x}' \cdot \partial\mathbf{X}/\partial q^i$ and $\partial T/\partial q^i = m\mathbf{x}' \cdot \partial\mathbf{V}/\partial q^i$, and the product rule gives
$$ \frac{d}{dt}\frac{\partial T}{\partial v^i} = m\mathbf{x}'' \cdot \frac{\partial\mathbf{X}}{\partial q^i} + m\mathbf{x}' \cdot \frac{\partial\mathbf{V}}{\partial q^i} = m\mathbf{x}'' \cdot \frac{\partial\mathbf{X}}{\partial q^i} + \frac{\partial T}{\partial q^i} . $$
By the chain rule $\nabla U \cdot \partial\mathbf{X}/\partial q^i = \partial U/\partial q^i$, and $\partial U/\partial v^i = 0$. Add the two results to get @eq:lagm-identity. The last statement is part 3 of @thm:lagm-dalembert, at each fixed time for a moving constraint.
:::

::: lean prop:lagm-lagrange-equations
:::

The equations @eq:lagm-lagrange are **Lagrange's equations**. They need no constraint force and no acceleration. If other forces $\mathbf{F}_1$ act that have no potential, the same proof puts $\mathbf{F}_1 \cdot \partial\mathbf{X}/\partial q^i$ on the right side.

The method has four steps. Choose coordinates $q$. Compute the positions, then the velocities, then $T$ and $U$. Set $L = T - U$. Write one equation for each coordinate.

## Four systems

::: example ex:lagm-pendulum (The pendulum)
From $\mathbf{X}(q) = \ell(\sin q, -\cos q)$ we get $\mathbf{x}' = \ell q'(\cos q, \sin q)$. So
$$ L = \frac12 m\ell^2 v^2 + mg\ell\cos q , \qquad \frac{d}{dt}(m\ell^2 q') = -mg\ell\sin q , \qquad q'' = -\frac{g}{\ell}\sin q . $$
This is the equation of Chapter 1. The tension of the rod never appears.
:::

::: example ex:lagm-double-pendulum (The double pendulum)
Let both masses be $m$ and both rods $\ell$. With @eq:lagm-pendulum-charts, $\mathbf{x}_1' = \ell\theta_1'(\cos\theta_1, \sin\theta_1)$ and $\mathbf{x}_2' = \mathbf{x}_1' + \ell\theta_2'(\cos\theta_2, \sin\theta_2)$. The two unit vectors make the angle $\theta_1 - \theta_2$, so
$$ \begin{aligned} T &= \tfrac12 m\lvert\mathbf{x}_1'\rvert^2 + \tfrac12 m\lvert\mathbf{x}_2'\rvert^2 = m\ell^2\bigl( \theta_1'^2 + \tfrac12\theta_2'^2 + \theta_1'\theta_2'\cos(\theta_1 - \theta_2) \bigr) , \\ U &= -mg\ell(2\cos\theta_1 + \cos\theta_2) . \end{aligned} $$
We divide $L$ by $m\ell^2$, which does not change the equations, and choose the unit of time with $g/\ell = 1$:
$$ L = \theta_1'^2 + \tfrac12\theta_2'^2 + \theta_1'\theta_2'\cos(\theta_1 - \theta_2) + 2\cos\theta_1 + \cos\theta_2 . $$ {#eq:lagm-double-l}
Let $\Delta = \theta_1 - \theta_2$. For $\theta_1$ we have
$$ \frac{d}{dt}\bigl( 2\theta_1' + \theta_2'\cos\Delta \bigr) = 2\theta_1'' + \theta_2''\cos\Delta - \theta_2'(\theta_1' - \theta_2')\sin\Delta , \qquad \frac{\partial L}{\partial\theta_1} = -\theta_1'\theta_2'\sin\Delta - 2\sin\theta_1 . $$
The products $\theta_1'\theta_2'\sin\Delta$ cancel. The equation for $\theta_2$ is similar, and together
$$ \begin{aligned} 2\theta_1'' + \cos\Delta \, \theta_2'' &= -\sin\Delta \, \theta_2'^2 - 2\sin\theta_1 , \\ \cos\Delta \, \theta_1'' + \theta_2'' &= \sin\Delta \, \theta_1'^2 - \sin\theta_2 . \end{aligned} $$ {#eq:lagm-double-equations}
For small angles these are the linear equations $2\theta_1'' + \theta_2'' = -2\theta_1$ and $\theta_1'' + \theta_2'' = -\theta_2$. With $\theta_2 = \mp\sqrt2\,\theta_1$ they have solutions of the frequencies $\sqrt{2 \pm \sqrt2}$, that is $1.847759$ and $0.765367$. Chapter 4 finds such frequencies for every equilibrium.
:::

::: example ex:lagm-spherical-pendulum (The spherical pendulum)
In the coordinates $\theta, \varphi$ of @eq:lagm-pendulum-charts the vectors $\partial\mathbf{X}/\partial\theta$ and $\partial\mathbf{X}/\partial\varphi$ are orthogonal, with the lengths $\ell$ and $\ell\sin\theta$. So
$$ L = \tfrac12 m\ell^2\bigl( \theta'^2 + \sin^2\theta \, \varphi'^2 \bigr) + mg\ell\cos\theta , $$ {#eq:lagm-spherical-l}
and Lagrange's equations are
$$ \theta'' = \sin\theta\cos\theta \, \varphi'^2 - \frac{g}{\ell}\sin\theta , \qquad \frac{d}{dt}\bigl( m\ell^2\sin^2\theta \, \varphi' \bigr) = 0 . $$ {#eq:lagm-spherical}
The angle $\varphi$ does not occur in $L$, so the quantity $m\ell^2\sin^2\theta \, \varphi'$ is constant. It is the angular momentum about the vertical axis. Chapter 5 shows that each symmetry of $L$ gives such a constant.
:::

::: example ex:lagm-hoop-equation (The bead on a turning hoop)
A bead slides on a smooth hoop of radius $R$, and a motor turns the hoop about its vertical diameter at the constant rate $\Omega$. With the angle $q$ from the lowest point,
$$ \mathbf{X}(q, t) = R(\sin q\cos\Omega t, \sin q\sin\Omega t, -\cos q) . $$
This constraint moves. The velocity has the part $Rq'$ along the hoop and the part $R\Omega\sin q$ across it, so
$$ L = \tfrac12 mR^2\bigl( v^2 + \Omega^2\sin^2 q \bigr) + mgR\cos q , \qquad q'' = \Omega^2\sin q\cos q - \frac{g}{R}\sin q . $$ {#eq:lagm-hoop}
For $\Omega = 0$ this is a pendulum. @sec:lagm-rotating finds the new equilibria that a fast hoop has.
:::

::: check chk:lagm-equations
1. A point of mass $m$ moves in the plane with $U = U(r)$. Write $L$ in polar coordinates $(r, \theta)$ and find Lagrange's equations.
2. In @ex:lagm-double-pendulum, check the equation for $\theta_2$ in @eq:lagm-double-equations.
3. In @ex:lagm-spherical-pendulum the bob starts with $\varphi' = 0$ and $\theta \ne 0$. Which motion results?
:::
