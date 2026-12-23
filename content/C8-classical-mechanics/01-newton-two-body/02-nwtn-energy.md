---
title: Momentum and energy
---

We cannot solve Newton's equations in closed form in general. But some functions of the state stay constant along every motion, and each removes one unknown. This section finds two of them [@arnold1989, §§3, 10]. The system has $N$ points with the masses $m_i > 0$ and the total mass $m = m_1 + \dots + m_N$.

## Linear momentum

::: definition def:nwtn-linear-momentum (Linear momentum)
The **linear momentum** of the system is $\mathbf{P} = \sum_i m_i \mathbf{x}_i'$. Its center of mass is $\mathbf{X} = \frac{1}{m} \sum_i m_i \mathbf{x}_i$.
:::

::: lean def:nwtn-linear-momentum
:::

This is the [[centre-of-mass|center of mass]] of @def:centre-of-mass with the mass at finitely many points in place of a density. Since $m\mathbf{X}' = \mathbf{P}$, and $\mathbf{P}' = \sum_i \mathbf{F}_i$ by Newton's equations, the momentum changes at the rate of the total force.

::: proposition prop:nwtn-momentum (Conservation of momentum)
Let $\mathbf{F}_1 + \dots + \mathbf{F}_N = \mathbf{0}$ at every state. Then $\mathbf{P}$ is constant along every motion, and the center of mass moves uniformly: $\mathbf{X}(t) = \mathbf{X}(0) + t\mathbf{P}/m$. The hypothesis holds in two cases:

1. the forces come in pairs, $\mathbf{F}_i = \sum_{j \ne i} \mathbf{F}_{ij}$ with $\mathbf{F}_{ji} = -\mathbf{F}_{ij}$;
2. $\mathbf{F}_i = -\partial U / \partial \mathbf{x}_i$ for a function $U$ of class $C^2$ with $U(\mathbf{x}_1 + \mathbf{b}, \dots, \mathbf{x}_N + \mathbf{b}) = U(\mathbf{x}_1, \dots, \mathbf{x}_N)$ for all $\mathbf{b} \in \mathbb{R}^3$.
:::

::: proof
We have $\mathbf{P}' = \sum_i \mathbf{F}_i = \mathbf{0}$, so $\mathbf{P}$ and $\mathbf{X}' = \mathbf{P}/m$ are constant. In case 1 the terms $\mathbf{F}_{ij}$ and $\mathbf{F}_{ji}$ of the sum cancel. In case 2, differentiate the identity for $U$ with respect to $\mathbf{b}$ at $\mathbf{b} = \mathbf{0}$. The chain rule gives $\sum_i \partial U / \partial \mathbf{x}_i = \mathbf{0}$.
:::

::: lean prop:nwtn-momentum
:::

Case 1 is Newton's third law. It does not follow from @prop:nwtn-galilean-invariance, so it is an extra law of nature. For forces with a potential, case 2 derives it from the invariance of $U$ under shifts.

## Kinetic energy and conservative forces

::: definition def:nwtn-kinetic-energy (Kinetic energy)
The **kinetic energy** of the system is $T = \frac12 \sum_i m_i \lvert \mathbf{x}_i' \rvert^2$.
:::

::: lean def:nwtn-kinetic-energy
:::

Along a motion, $T' = \sum_i m_i \mathbf{x}_i' \cdot \mathbf{x}_i'' = \sum_i \mathbf{F}_i \cdot \mathbf{x}_i'$. When the forces depend only on the positions, integration gives the work of $\mathbf{F} = (\mathbf{F}_1, \dots, \mathbf{F}_N)$ along the path $\boldsymbol{\gamma}$ of $\mathbf{x}$ in $\mathbb{R}^{3N}$:
$$ T(t_1) - T(t_0) = \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} . $$ {#eq:nwtn-work}
The system is conservative when $\mathbf{F}$ is a [[conservative-field|conservative field]] on an open set $D \subseteq \mathbb{R}^{3N}$. We write its potential as $-U$, so $\mathbf{F}_i = -\partial U / \partial \mathbf{x}_i$, and call $U$ the potential energy. For a path-connected $D$, @thm:conservative-iff-path-independent says that this holds exactly when the work @eq:nwtn-work depends only on the ends of the path. The work is then $U(\mathbf{x}(t_0)) - U(\mathbf{x}(t_1))$.

::: theorem thm:nwtn-energy (Conservation of energy)
Let the system be conservative with the potential energy $U$ of class $C^2$. Then the **total energy** $E = T + U$ is constant along every motion.
:::

::: proof
By the chain rule and Newton's equations,
$$ E' = \sum_i m_i \mathbf{x}_i' \cdot \mathbf{x}_i'' + \sum_i \frac{\partial U}{\partial \mathbf{x}_i} \cdot \mathbf{x}_i' = \sum_i \mathbf{x}_i' \cdot \Bigl( \mathbf{F}_i + \frac{\partial U}{\partial \mathbf{x}_i} \Bigr) = 0 . $$
:::

::: lean thm:nwtn-energy
:::

For one point on a line this is @thm:phpl-energy. Friction depends on the velocity and has no potential, and with friction the energy falls.

::: example ex:nwtn-gravity (The gravitation of N bodies)
Newton's law of gravitation, with the constant $G > 0$, has the potential energy
$$ U = -\sum_{i < j} \frac{G m_i m_j}{\lvert \mathbf{x}_i - \mathbf{x}_j \rvert} $$
where no two points meet. The force $-\partial U / \partial \mathbf{x}_i$ pulls the point $i$ toward each other point $j$ with the strength $G m_i m_j / \lvert \mathbf{x}_i - \mathbf{x}_j \rvert^2$. The function $U$ is invariant under shifts, so the center of mass moves uniformly, and $E$ is constant. For $N = 2$ these constants solve the motion, as @sec:nwtn-two-body shows.
:::

::: pitfall pit:nwtn-energy-frame (Energy depends on the frame)
In a frame that moves with the velocity $-\mathbf{u}$, the momentum becomes $\mathbf{P} + m\mathbf{u}$, and $T$ changes too. The laws of conservation hold in each inertial frame, with other constants.
:::

::: check chk:nwtn-energy
1. Two points of mass 1 and 3 sit at $(0, 0, 0)$ and $(4, 0, 0)$. Where is their center of mass?
2. A unit mass moves in the field $(-x, -4y, 0)$. Find a potential energy $U$, and the energy of the motion through $(1, 0, 0)$ with the velocity $(0, 1, 0)$.
3. Is the field $(-y, x, 0)$ conservative? What does it do to the kinetic energy of a point that runs counterclockwise round the circle $x^2 + y^2 = 1$?
:::
