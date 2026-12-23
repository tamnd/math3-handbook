---
title: D'Alembert's principle
---

A rod pulls on the bob with a force that no formula gives in advance: the force depends on the motion. We need a law for it. The law says in which direction such a force can point [@arnold1989, §21].

## Forces and displacements

We write $\mathbf{x} \in \mathbb{R}^d$ for all positions together, and $m$ for the diagonal matrix that has the mass of each point in its places. The dot is the dot product of $\mathbb{R}^d$. Then $m\mathbf{x}''$ has the entries $m_i \mathbf{x}_i''$, and the kinetic energy is $T = \frac12 \mathbf{x}' \cdot m\mathbf{x}'$. The known forces, such as gravity, form the vector $\mathbf{F}(\mathbf{x}, \mathbf{x}', t)$.

::: definition def:lagm-virtual-displacement (Virtual displacement)
Let $Q \subseteq \mathbb{R}^d$ be the configuration space of a system. A **virtual displacement** at the position $\mathbf{x} \in Q$ is a [[tangent-vector-manifold|tangent vector]] $\mathbf{w} \in T_{\mathbf{x}}Q$.
:::

::: lean def:lagm-virtual-displacement
:::

A virtual displacement is the velocity of a curve in $Q$ through $\mathbf{x}$ (@prop:sie-tangent-subspace). It need not be the velocity of the motion. It says how the system could move if it moved now, and older books write $\delta\mathbf{x}$ for it.

::: definition def:lagm-ideal-constraint (Ideal constraint)
Let $\mathbf{x}(t)$ be a smooth curve in $Q$. The **constraint force** along it is
$$ \mathbf{R}(t) = m\mathbf{x}''(t) - \mathbf{F}(\mathbf{x}(t), \mathbf{x}'(t), t) . $$ {#eq:lagm-constraint-force}
The constraint is an ideal constraint along the curve when $\mathbf{R}(t)$ does no work on virtual displacements: $\mathbf{R}(t) \cdot \mathbf{w} = 0$ for all $t$ and all $\mathbf{w} \in T_{\mathbf{x}(t)}Q$. Then the curve is a motion of the system with the ideal constraint.
:::

::: lean def:lagm-ideal-constraint
:::

The force $\mathbf{R}$ is what must be added to $\mathbf{F}$ so that Newton's equations $m\mathbf{x}'' = \mathbf{F} + \mathbf{R}$ hold. A rod with free joints and a smooth rail are ideal. A rail with friction is not, since friction points against the velocity, which is tangent to $Q$. A constraint can also be made by strong springs that hold the system near $Q$. In the limit of infinitely strong springs, a motion that starts on $Q$ with a velocity tangent to $Q$ obeys an ideal constraint [@arnold1989, §17].

## The principle

::: theorem thm:lagm-dalembert (D'Alembert's principle)
Let $\mathbf{x}(t)$ be a smooth curve in the configuration space $Q \subseteq \mathbb{R}^d$. The following are equivalent.

1. The curve is a motion of the system with the ideal constraint.
2. At every time $t$ the vector $m\mathbf{x}'' - \mathbf{F}$ is normal to $Q$ at $\mathbf{x}(t)$:
$$ (m\mathbf{x}'' - \mathbf{F}) \cdot \mathbf{w} = 0 \qquad \text{for every virtual displacement } \mathbf{w} \in T_{\mathbf{x}(t)}Q . $$ {#eq:lagm-dalembert}
3. At every time $t$, in a chart at $\mathbf{x}(t)$ with the inverse $\mathbf{X}$, the $n$ equations $(m\mathbf{x}'' - \mathbf{F}) \cdot \partial\mathbf{X}/\partial q^i = 0$ hold, $i = 1, \dots, n$.
:::

::: proof
Let the curve satisfy 1. By @eq:lagm-constraint-force, $m\mathbf{x}'' - \mathbf{F} = \mathbf{R}$, and $\mathbf{R} \cdot \mathbf{w} = 0$ for each $\mathbf{w} \in T_{\mathbf{x}(t)}Q$ by @def:lagm-ideal-constraint. This is 2. Conversely, let 2 hold, and set $\mathbf{R} = m\mathbf{x}'' - \mathbf{F}$. Then Newton's equations hold with the force $\mathbf{F} + \mathbf{R}$, and $\mathbf{R}$ does no work on virtual displacements. This is 1.

The vectors $\partial\mathbf{X}/\partial q^i$ lie in $T_{\mathbf{x}(t)}Q$, so 2 gives 3. They form a basis by @def:lagm-generalized-coordinates, and the left side of @eq:lagm-dalembert is linear in $\mathbf{w}$. So 3 gives 2.
:::

::: lean thm:lagm-dalembert
:::

Part 2 of the theorem is **d'Alembert's principle**. It has no unknown force. In the picture of @fig:lagm-dalembert, $\mathbf{F}$ and $m\mathbf{x}''$ need not be tangent to $Q$ or normal to it, but their difference is normal. For $m\mathbf{x}'' = \mathbf{0}$ the principle describes equilibrium: the known forces do no work on any virtual displacement.

::: figure fig:lagm-dalembert {fig=c8-lagm-dalembert width=0.8}
D'Alembert's principle for a point on a sphere. The virtual displacement $\mathbf{w}$ lies in the tangent plane at $\mathbf{x}$. The force $\mathbf{F}$ points down, and $m\mathbf{x}''$ points into the sphere. The difference $m\mathbf{x}'' - \mathbf{F}$ is normal to the plane.
:::

## The size of the force

The principle removes the constraint force from the equations. When we want to know it, for example to choose a rope that does not tear, the gradients of the constraint give it back.

::: proposition prop:lagm-constraint-force (The constraint force by multipliers)
Let $Q = \mathbf{g}^{-1}(\mathbf{c})$ as in @def:lagm-configuration-space, and let $\mathbf{x}(t)$ be a motion with the ideal constraint. At each time there are unique numbers $\lambda_1, \dots, \lambda_k$ with
$$ m\mathbf{x}'' - \mathbf{F} = \mathbf{R} = \lambda_1 \nabla g_1(\mathbf{x}) + \dots + \lambda_k \nabla g_k(\mathbf{x}) . $$ {#eq:lagm-multipliers}
They solve the linear system, for $i = 1, \dots, k$,
$$ \sum_{j=1}^k \bigl( \nabla g_i \cdot m^{-1} \nabla g_j \bigr) \lambda_j = -\mathbf{x}' \cdot D^2 g_i(\mathbf{x}) \, \mathbf{x}' - \nabla g_i \cdot m^{-1}\mathbf{F} , $$ {#eq:lagm-multiplier-system}
where $D^2 g_i$ is the matrix of the second partial derivatives. The matrix of this system is positive definite.
:::

::: proof
Fix $t$ and let $\mathbf{a} = \mathbf{x}(t)$ and $\mathbf{R} = \mathbf{R}(t)$. In a chart at $\mathbf{a} = \mathbf{X}(q_0)$, Taylor's formula gives $\mathbf{X}(q) - \mathbf{a} = \mathbf{w} + O(\lvert q - q_0\rvert^2)$ with $\mathbf{w} \in T_{\mathbf{a}}Q$. Since $\mathbf{R} \cdot \mathbf{w} = 0$ and $\mathbf{X}$ is an immersion, there is a constant $K$ with $\lvert \mathbf{R} \cdot (\mathbf{y} - \mathbf{a}) \rvert \le K\lvert \mathbf{y} - \mathbf{a}\rvert^2$ for $\mathbf{y} \in Q$ near $\mathbf{a}$. So the function
$$ f(\mathbf{y}) = \mathbf{R} \cdot (\mathbf{y} - \mathbf{a}) - (K + 1)\lvert \mathbf{y} - \mathbf{a}\rvert^2 $$
has a local maximum on $Q$ at $\mathbf{a}$, and $\nabla f(\mathbf{a}) = \mathbf{R}$. By @thm:lagrange-several-constraints, $\mathbf{R} = \sum_j \lambda_j \nabla g_j(\mathbf{a})$ with unique $\lambda_j$.

Differentiate $g_i(\mathbf{x}(t)) = c_i$ twice: $\nabla g_i \cdot \mathbf{x}'' + \mathbf{x}' \cdot D^2 g_i \, \mathbf{x}' = 0$. Put $\mathbf{x}'' = m^{-1}(\mathbf{F} + \sum_j \lambda_j \nabla g_j)$. This is @eq:lagm-multiplier-system. For numbers $z_i$, not all $0$, let $\mathbf{n} = \sum_i z_i \nabla g_i \ne \mathbf{0}$. Then $\sum_{i,j} z_i z_j \nabla g_i \cdot m^{-1}\nabla g_j = \mathbf{n} \cdot m^{-1}\mathbf{n} > 0$, so the matrix is positive definite.
:::

::: lean prop:lagm-constraint-force
:::

::: example ex:lagm-tension (The tension of a pendulum)
A bob of mass $m$ hangs on a rod of length $\ell$, in the plane or in space, with the force $\mathbf{F} = -mg\mathbf{e}$, where $\mathbf{e}$ points up. Take $g_1(\mathbf{x}) = \lvert\mathbf{x}\rvert^2$, so $\nabla g_1 = 2\mathbf{x}$ and $D^2 g_1 = 2I$. The system @eq:lagm-multiplier-system is the single equation $(4\ell^2/m)\lambda = -2\lvert\mathbf{x}'\rvert^2 + 2g\,\mathbf{x} \cdot \mathbf{e}$. With $\mathbf{x} \cdot \mathbf{e} = -\ell\cos\theta$,
$$ \mathbf{R} = 2\lambda\mathbf{x} = -m\Bigl( \frac{\lvert\mathbf{x}'\rvert^2}{\ell} + g\cos\theta \Bigr) \frac{\mathbf{x}}{\ell} . $$ {#eq:lagm-tension}
At rest at the bottom the rod pulls up with the force $mg$. A bob that starts at rest with a horizontal rod has $\lvert\mathbf{x}'\rvert^2 = 2g\ell$ at the bottom, by the energy, and there the rod pulls with $3mg$. @fig:lagm-constraint shows $\mathbf{R}$ along a motion of the spherical pendulum.
:::

::: figure fig:lagm-constraint {fig=c8-lagm-constraint width=0.75}
The constraint force $\mathbf{R}$ at five points of a motion of the spherical pendulum. The arrows lie along the rod, normal to the sphere, and they are longest at the low points, where the bob is fast. Along the computed motion, $\mathbf{R}$ is normal to the velocity to $10^{-10}$.
:::

::: pitfall pit:lagm-moving-constraint (A moving constraint can do work)
Let the constraint change with the time, as for a bead on a hoop that a motor turns. At each time $t$ the positions form a manifold $Q_t$, and virtual displacements are the tangent vectors of $Q_t$ at that fixed time. The velocity of the bead also has a part along the motion of the hoop. So the velocity need not be a virtual displacement, and the constraint force can do work on the bead.
:::

::: check chk:lagm-dalembert
1. A block slides down a smooth plane that makes the angle $\alpha$ with the horizontal. Find the size of the constraint force.
2. A point of mass $m$ moves on a circle of radius $\ell$ with the speed $v$, and no known force acts. Find $\lambda$ for $g_1 = \lvert\mathbf{x}\rvert^2$, and $\mathbf{R}$.
3. For the block of question 1, give a virtual displacement that is not a multiple of the velocity.
:::
