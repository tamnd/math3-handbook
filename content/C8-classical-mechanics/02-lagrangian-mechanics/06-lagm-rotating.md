---
title: Turning frames
---

Newton's equations hold in inertial frames, and the ground under your feet turns. In Lagrange's equations a turning frame is a change of coordinates that depends on the time. We put it into $L$ and read off the forces [@arnold1989, §27; @landau1976, §39].

## The forces of a turning frame

Let the unit vector $\mathbf{n}$ be the axis of the turn and $\Omega$ its rate, and let $\boldsymbol{\Omega} = \Omega\mathbf{n}$. Let $A(t)$ be the rotation about $\mathbf{n}$ by the angle $\Omega t$. A point with the coordinates $\mathbf{y}$ in the turning frame is at $\mathbf{x} = A(t)\mathbf{y}$ in the inertial frame. Then $A'(t)\mathbf{y} = A(t)(\boldsymbol{\Omega} \times \mathbf{y})$, so
$$ \mathbf{x}' = A(t)\bigl( \mathbf{y}' + \boldsymbol{\Omega} \times \mathbf{y} \bigr) . $$ {#eq:lagm-frame-velocity}

::: proposition prop:lagm-rotating-frame (Motion in a turning frame)
Let a point of mass $m$ have a potential energy $U(\mathbf{y})$ that does not depend on $t$ in the turning frame. Its Lagrangian in the coordinates $\mathbf{y}$ is
$$ L(\mathbf{y}, \mathbf{v}) = \tfrac12 m\lvert\mathbf{v} + \boldsymbol{\Omega} \times \mathbf{y}\rvert^2 - U(\mathbf{y}) , $$ {#eq:lagm-frame-l}
and Lagrange's equations are
$$ m\mathbf{y}'' = -\nabla U - 2m\,\boldsymbol{\Omega} \times \mathbf{y}' - m\,\boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{y}) . $$ {#eq:lagm-frame-equation}
:::

::: proof
The rotation $A(t)$ keeps lengths, so @eq:lagm-frame-velocity gives $T = \frac12 m\lvert\mathbf{y}' + \boldsymbol{\Omega} \times \mathbf{y}\rvert^2$. By @prop:lagm-lagrange-equations with $\mathbf{X}(\mathbf{y}, t) = A(t)\mathbf{y}$, the motions are the solutions of Lagrange's equations of @eq:lagm-frame-l. Let $\mathbf{u} = \mathbf{v} + \boldsymbol{\Omega} \times \mathbf{y}$. Then $\partial L/\partial\mathbf{v} = m\mathbf{u}$. For a vector $\mathbf{h}$, the derivative of $\frac12\lvert\mathbf{u}\rvert^2$ in $\mathbf{y}$ along $\mathbf{h}$ is $\mathbf{u} \cdot (\boldsymbol{\Omega} \times \mathbf{h}) = -(\boldsymbol{\Omega} \times \mathbf{u}) \cdot \mathbf{h}$, so $\partial L/\partial\mathbf{y} = -m\,\boldsymbol{\Omega} \times \mathbf{u} - \nabla U$. Lagrange's equations are
$$ m(\mathbf{y}'' + \boldsymbol{\Omega} \times \mathbf{y}') = -m\,\boldsymbol{\Omega} \times \mathbf{y}' - m\,\boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{y}) - \nabla U , $$
which is @eq:lagm-frame-equation.
:::

::: lean prop:lagm-rotating-frame
:::

The second term on the right is the **Coriolis force** $-2m\,\boldsymbol{\Omega} \times \mathbf{y}'$ [@coriolis1835]. It acts only on a point that moves in the turning frame, and it is orthogonal to the velocity, so it does no work. The third term is the centrifugal force. It points away from the axis, has the size $m\Omega^2$ times the distance from the axis, and equals $\nabla\bigl( \frac12 m\lvert\boldsymbol{\Omega} \times \mathbf{y}\rvert^2 \bigr)$. The energy function is
$$ E = \tfrac12 m\lvert\mathbf{y}'\rvert^2 + U(\mathbf{y}) - \tfrac12 m\lvert\boldsymbol{\Omega} \times \mathbf{y}\rvert^2 , $$ {#eq:lagm-frame-energy}
so the centrifugal force has a potential, and the Coriolis force does not occur in $E$.

::: pitfall pit:lagm-coriolis (The Coriolis force is small on small scales)
On the Earth $\Omega = 7.292 \times 10^{-5}$ per second. A ball at $30$ m/s gets at most the acceleration $2\Omega v = 0.0044$ m/s$^2$, about $1/2200$ of $g$. A storm, which lasts for days, is turned by this force. The water in a sink is not.
:::

## The bead on the hoop

In the frame of the hoop of @ex:lagm-hoop-equation, the bead feels gravity and the centrifugal force. The equation @eq:lagm-hoop is the conservative system $q'' = -V'(q)$ with
$$ V(q) = -\frac{g}{R}\cos q - \frac{\Omega^2}{2}\sin^2 q . $$ {#eq:lagm-hoop-potential}

::: proposition prop:lagm-hoop (The equilibria of the bead)
1. If $\Omega^2 \le g/R$, the equilibria in $(-\pi, \pi]$ are $0$ and $\pi$. The lowest point $0$ is stable, and $\pi$ is unstable.
2. If $\Omega^2 > g/R$, there are two more equilibria $\pm q_*$ with $\cos q_* = g/(R\Omega^2)$. They are stable, and $0$ and $\pi$ are unstable. Small oscillations about $\pm q_*$ have the frequency $\Omega\sin q_*$.
:::

::: lean prop:lagm-hoop
:::

You prove this in @exr:lagm-hoop. So the lowest point loses its stability when the speed passes $\sqrt{g/R}$, and two new stable points leave it. This is the [[pitchfork-bifurcation|pitchfork bifurcation]] of N4 in a mechanical system. @fig:lagm-hoop shows the equilibria for all speeds.

::: figure fig:lagm-hoop {fig=c8-lagm-hoop width=1.0}
(a) The bead on the hoop at the equilibrium $q_*$, with gravity and the centrifugal force. Their sum has no part along the hoop. (b) The equilibria against $\Omega^2R/g$. Full lines are stable and dashed lines unstable. The branches $\pm q_*$ leave $0$ at $\Omega^2 = g/R$.
:::

::: example ex:lagm-hoop-numbers (A hoop of 25 centimeters)
For $R = 0.25$ m and $g = 9.81$ m/s$^2$ the critical rate is $\sqrt{g/R} = 6.264$ per second, that is $59.8$ turns a minute. Below it the bead rests at the bottom. At $\Omega^2 = 2g/R$, or $84.6$ turns a minute, $\cos q_* = \frac12$ and the bead rests at $60$ degrees. At every speed $q_* < 90$ degrees: the bead never rests at the height of the center.
:::

## Foucault's pendulum

In 1851 Foucault showed the turn of the Earth with a pendulum [@foucault1851]. Let the pendulum have a long wire of length $\ell$ at the latitude $\beta$, and let its swings be small. Let $(y_1, y_2)$ be the horizontal position in a frame on the ground, with $y_1$ to the east and $y_2$ to the north, and $\nu^2 = g/\ell$. Only the vertical part $\Omega\sin\beta$ of $\boldsymbol{\Omega}$ matters to first order, and the centrifugal force changes only the value and the direction of $g$. So @eq:lagm-frame-equation becomes
$$ y_1'' = -\nu^2y_1 + 2\Omega\sin\beta \, y_2' , \qquad y_2'' = -\nu^2y_2 - 2\Omega\sin\beta \, y_1' . $$ {#eq:lagm-foucault}
In @exr:lagm-foucault you solve these equations: the bob swings in a plane, and the plane turns at the rate $-\Omega\sin\beta$. The minus sign means clockwise from above on the northern half of the Earth. At Paris, $\beta = 48.85$ degrees, the plane turns by $11.3$ degrees an hour, and a full turn takes $31.8$ hours. At the equator it does not turn. @fig:lagm-foucault shows the path with a turn that is much too fast, so that you can see it.

::: figure fig:lagm-foucault {fig=c8-lagm-foucault width=0.6}
Foucault's pendulum from above, for $\nu = 1$ and $\Omega\sin\beta = 0.05$. The bob starts at rest at the dot. Each swing turns to its right, and the path is a rosette with cusps on the circle of the amplitude.
:::

::: check chk:lagm-rotating
1. A point rests in an inertial frame. Describe its motion in a turning frame, and check @eq:lagm-frame-equation with $U = 0$ for it.
2. A train runs north at the latitude $\beta > 0$. To which side does the Coriolis force press it?
3. At which latitude does the plane of Foucault's pendulum turn once in $48$ hours? Take $24$ hours for a turn of the Earth.
:::
