---
title: Momentum and energy
---

Newton's equations for $N$ points form a system of $6N$ equations of first order. In general we cannot solve it in closed form. But some functions of the positions and the velocities stay constant along every motion, and each such function removes one unknown. This section finds two of them, the linear momentum and the total energy [@arnold1989, §§3, 10].

Throughout, the system has the points $\mathbf{x}_1, \dots, \mathbf{x}_N$ with the masses $m_1, \dots, m_N > 0$, the forces $\mathbf{F}_i$ are of class $C^1$, and $m = m_1 + \dots + m_N$ is the total mass.

## Linear momentum and the center of mass

::: definition def:nwtn-linear-momentum (Linear momentum)
The **linear momentum** of the point $i$ is $\mathbf{p}_i = m_i \mathbf{x}_i'$, and the linear momentum of the system is $\mathbf{P} = \mathbf{p}_1 + \dots + \mathbf{p}_N$. The center of mass of the system is the point
$$ \mathbf{X} = \frac{1}{m} \sum_{i=1}^N m_i \mathbf{x}_i . $$ {#eq:nwtn-center}
:::

The point $\mathbf{X}$ is the [[centre-of-mass|center of mass]] of @def:centre-of-mass with the mass put at finitely many points in place of a density. Since $m\mathbf{X}' = \mathbf{P}$, the momentum of the system is the momentum of one point of mass $m$ that moves with the center of mass.

Newton's equations give $\mathbf{P}' = \sum_i m_i \mathbf{x}_i'' = \sum_i \mathbf{F}_i$. So the momentum changes at the rate of the total force. In many systems the forces cancel in this sum. Newton's third law says that the points act on each other in pairs: the force on $i$ is a sum of forces $\mathbf{F}_{ij}$ from the other points, with $\mathbf{F}_{ji} = -\mathbf{F}_{ij}$. A system with a potential that depends only on the differences $\mathbf{x}_i - \mathbf{x}_j$ also has this property, as the next proof shows.

::: proposition prop:nwtn-momentum (Conservation of momentum)
Let the forces satisfy $\mathbf{F}_1 + \dots + \mathbf{F}_N = \mathbf{0}$ at every state. Then along every motion the momentum $\mathbf{P}$ is constant, and the center of mass moves on a line at a constant velocity:
$$ \mathbf{X}(t) = \mathbf{X}(0) + \frac{t}{m} \mathbf{P} . $$
The hypothesis holds in two cases:

1. the forces come in pairs with $\mathbf{F}_i = \sum_{j \ne i} \mathbf{F}_{ij}$ and $\mathbf{F}_{ji} = -\mathbf{F}_{ij}$;
2. $\mathbf{F}_i = -\partial U / \partial \mathbf{x}_i$ for a function $U$ of class $C^2$ with $U(\mathbf{x}_1 + \mathbf{b}, \dots, \mathbf{x}_N + \mathbf{b}) = U(\mathbf{x}_1, \dots, \mathbf{x}_N)$ for every $\mathbf{b} \in \mathbb{R}^3$.
:::

::: proof
We have $\mathbf{P}' = \sum_i \mathbf{F}_i = \mathbf{0}$, so $\mathbf{P}$ is constant. Then $\mathbf{X}' = \mathbf{P}/m$ is constant, and integration gives the formula for $\mathbf{X}$.

In case 1, $\sum_i \mathbf{F}_i = \sum_{i \ne j} \mathbf{F}_{ij}$, and the terms with $(i, j)$ and $(j, i)$ cancel. In case 2, differentiate the identity for $U$ with respect to $\mathbf{b}$ at $\mathbf{b} = \mathbf{0}$. By the chain rule, $\sum_i \partial U / \partial \mathbf{x}_i = \mathbf{0}$, that is $\sum_i \mathbf{F}_i = \mathbf{0}$.
:::

By @prop:nwtn-galilean-invariance the forces of a closed system depend only on differences. That alone does not give $\sum_i \mathbf{F}_i = \mathbf{0}$, so the third law is an extra law of nature. For forces with a potential, case 2 shows that the third law follows from the invariance of $U$ under shifts.

## Kinetic energy and conservative forces

::: definition def:nwtn-kinetic-energy (Kinetic energy)
The **kinetic energy** of the system is
$$ T = \frac12 \sum_{i=1}^N m_i \lvert \mathbf{x}_i' \rvert^2 . $$
:::

Along a motion, $T' = \sum_i m_i \mathbf{x}_i' \cdot \mathbf{x}_i'' = \sum_i \mathbf{F}_i \cdot \mathbf{x}_i'$. Integrate from $t_0$ to $t_1$. The change of the kinetic energy is the work of the forces along the path $\boldsymbol{\gamma}(t) = \mathbf{x}(t)$ in $\mathbb{R}^{3N}$:
$$ T(t_1) - T(t_0) = \int_{t_0}^{t_1} \sum_i \mathbf{F}_i \cdot \mathbf{x}_i' \, dt = \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} , $$ {#eq:nwtn-work}
where $\mathbf{F} = (\mathbf{F}_1, \dots, \mathbf{F}_N)$ and the forces depend only on the positions.

A system is conservative when its forces depend only on the positions and $\mathbf{F}$ is a [[conservative-field|conservative field]] on an open set $D \subseteq \mathbb{R}^{3N}$. We write its potential as $-U$, so that $\mathbf{F}_i = -\partial U / \partial \mathbf{x}_i$, and call $U$ the potential energy. When $D$ is path-connected, @thm:conservative-iff-path-independent says that this holds exactly when the work in @eq:nwtn-work depends only on the two ends of the path. The work is then $U(\mathbf{x}(t_0)) - U(\mathbf{x}(t_1))$.

::: theorem thm:nwtn-energy (Conservation of energy)
Let the system be conservative with the potential energy $U$ of class $C^2$. Then the **total energy**
$$ E = T + U = \frac12 \sum_{i=1}^N m_i \lvert \mathbf{x}_i' \rvert^2 + U(\mathbf{x}_1, \dots, \mathbf{x}_N) $$ {#eq:nwtn-total-energy}
is constant along every motion.
:::

::: proof
Along a motion,
$$ E' = \sum_i m_i \mathbf{x}_i' \cdot \mathbf{x}_i'' + \sum_i \frac{\partial U}{\partial \mathbf{x}_i} \cdot \mathbf{x}_i' = \sum_i \mathbf{x}_i' \cdot \Bigl( \mathbf{F}_i + \frac{\partial U}{\partial \mathbf{x}_i} \Bigr) = 0 , $$
by the chain rule and Newton's equations.
:::

For one point on a line with $m = 1$ this is the energy integral of @thm:phpl-energy. The total energy is also called the mechanical energy. Friction, which depends on the velocity, has no potential, and with friction the energy falls.

::: example ex:nwtn-gravity (The gravitation of N bodies)
Newton's law of gravitation gives the potential energy
$$ U = -\sum_{i < j} \frac{G m_i m_j}{\lvert \mathbf{x}_i - \mathbf{x}_j \rvert} $$
on the open set $D$ where no two points meet. Here $G > 0$ is the constant of gravitation. The force on the point $i$ is
$$ \mathbf{F}_i = -\frac{\partial U}{\partial \mathbf{x}_i} = -\sum_{j \ne i} \frac{G m_i m_j (\mathbf{x}_i - \mathbf{x}_j)}{\lvert \mathbf{x}_i - \mathbf{x}_j \rvert^3} , $$
an attraction toward each other point that falls as the inverse square of the distance. The function $U$ is invariant under shifts, so by @prop:nwtn-momentum the center of mass moves uniformly, and by @thm:nwtn-energy the energy $E$ is constant. For $N = 3$ these integrals do not suffice to solve the motion. For $N = 2$ they do, as @sec:nwtn-two-body shows.
:::

::: pitfall pit:nwtn-energy-frame (Energy depends on the frame)
The momentum and the kinetic energy change under a uniform motion of the frame: with $\mathbf{x}_i'$ replaced by $\mathbf{x}_i' + \mathbf{u}$, the momentum becomes $\mathbf{P} + m\mathbf{u}$. So the statement "the energy is $-0.28$" refers to one frame. The laws of conservation hold in each inertial frame, with different constants.
:::

::: check chk:nwtn-energy
1. Two points of mass 1 and 3 sit at $(0, 0, 0)$ and $(4, 0, 0)$. Where is their center of mass?
2. A unit mass moves in the field $\mathbf{F} = (-x, -4y, 0)$. Find a potential energy $U$, and the energy of the motion through $(1, 0, 0)$ with the velocity $(0, 1, 0)$.
3. Is the field $(-y, x, 0)$ conservative on $\mathbb{R}^3$? What does it do to the kinetic energy of a point that moves around the circle $x^2 + y^2 = 1$ counterclockwise?
:::
