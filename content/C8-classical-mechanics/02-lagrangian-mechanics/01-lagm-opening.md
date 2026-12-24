---
title: Constraints and configurations
---

A system of $N$ points in space has the position $\mathbf{x} = (\mathbf{x}_1, \dots, \mathbf{x}_N) \in \mathbb{R}^d$ with $d = 3N$, or $d = 2N$ for points in a plane. Rods, rails and surfaces do not let the points go everywhere. This section describes the positions that remain [@arnold1989, §§17-18].

## Holonomic constraints

The bob of a pendulum of length $\ell$ keeps the equation $x^2 + y^2 = \ell^2$. This is an equation between positions, and velocities do not occur in it.

::: definition def:lagm-holonomic-constraint (Holonomic constraint)
Let $W \subseteq \mathbb{R}^d$ be open, let $\mathbf{g} = (g_1, \dots, g_k) \colon W \to \mathbb{R}^k$ be smooth, and let $\mathbf{c}$ be a [[regular-value|regular value]] of $\mathbf{g}$ with $\mathbf{g}^{-1}(\mathbf{c})$ not empty. The **holonomic constraint** given by $\mathbf{g}$ and $\mathbf{c}$ is the condition that the position satisfies
$$ \mathbf{g}(\mathbf{x}(t)) = \mathbf{c} \qquad \text{at every time } t . $$ {#eq:lagm-constraint}
:::

::: lean def:lagm-holonomic-constraint
:::

At a regular value the gradients $\nabla g_1(\mathbf{x}), \dots, \nabla g_k(\mathbf{x})$ are linearly independent at each point of the level set. So no equation of the constraint repeats another one, even to first order.

::: definition def:lagm-configuration-space (Configuration space)
The **configuration space** of a system with the constraint @eq:lagm-constraint is $Q = \mathbf{g}^{-1}(\mathbf{c})$. By @thm:sie-regular-level-set it is an [[embedded-submanifold|embedded submanifold]] of $\mathbb{R}^d$ of dimension $n = d - k$, with the tangent spaces
$$ T_{\mathbf{x}}Q = \{ \mathbf{v} \in \mathbb{R}^d : \nabla g_j(\mathbf{x}) \cdot \mathbf{v} = 0 \text{ for } j = 1, \dots, k \} . $$ {#eq:lagm-tangent}
Without a constraint, $Q$ is an open set of $\mathbb{R}^d$. The number $n$ is the number of degrees of freedom of the system.
:::

::: lean def:lagm-configuration-space
:::

::: example ex:lagm-spaces (Four configuration spaces)
1. The plane pendulum: $\lvert\mathbf{x}\rvert^2 = \ell^2$ in $\mathbb{R}^2$. The gradient $2\mathbf{x}$ is not $\mathbf{0}$ there. So $Q$ is a circle and $n = 1$.
2. The spherical pendulum, with a rod that turns in every direction: $\lvert\mathbf{x}\rvert^2 = \ell^2$ in $\mathbb{R}^3$. So $Q$ is a sphere (@thm:smf-sphere) and $n = 2$.
3. The double pendulum in a plane: $\lvert\mathbf{x}_1\rvert^2 = \ell_1^2$ and $\lvert\mathbf{x}_2 - \mathbf{x}_1\rvert^2 = \ell_2^2$ in $\mathbb{R}^4$. The gradients $(2\mathbf{x}_1, \mathbf{0})$ and $2(\mathbf{x}_1 - \mathbf{x}_2, \mathbf{x}_2 - \mathbf{x}_1)$ are independent, since $\mathbf{x}_1 \ne \mathbf{0}$ and $\mathbf{x}_2 \ne \mathbf{x}_1$. So $n = 2$. In @exr:lagm-torus you show that $Q$ is the torus $T^2$ of @ex:smf-torus.
4. A rigid body with one fixed point $\mathbf{0}$: let the body in a first position have its points at $\mathbf{b}_1, \dots, \mathbf{b}_N$, not all on one line through $\mathbf{0}$. Every other position is $\mathbf{x}_i = A\mathbf{b}_i$ with exactly one rotation $A$. So $Q = SO(3)$, a compact manifold of dimension $3$ (@thm:smf-so3). A free body also has the position of its center of mass, and $Q = \mathbb{R}^3 \times SO(3)$ has dimension $6$.
:::

In part 4 we did not write the equations between the positions. The manifold is what matters, and not the functions $\mathbf{g}$ that cut it out.

## Generalized coordinates

::: definition def:lagm-generalized-coordinates (Generalized coordinates)
**Generalized coordinates** of a system with the configuration space $Q$ are the coordinates $q = (q^1, \dots, q^n)$ of a [[smooth-chart|smooth chart]] of $Q$. For a motion in the chart we write $q(t)$, and $q'(t)$ for the generalized velocities. The inverse of the chart is a map $\mathbf{x} = \mathbf{X}(q)$ into $\mathbb{R}^d$, and the vectors $\partial \mathbf{X}/\partial q^i$ form a basis of $T_{\mathbf{x}}Q$.
:::

::: lean def:lagm-generalized-coordinates
:::

The last statement holds since $\mathbf{X}$ is the inclusion of $Q$ in a chart. The inclusion is an immersion, and its differential maps the coordinate vectors to $\partial\mathbf{X}/\partial q^i$. @fig:lagm-pendulums shows the coordinates of three pendulums. We measure angles from the lowest position, and the third axis points up:
$$ \begin{aligned} \text{pendulum:} \quad & \mathbf{X}(q) = \ell(\sin q, -\cos q) , \\ \text{double pendulum:} \quad & \mathbf{X}_1 = \ell(\sin\theta_1, -\cos\theta_1) , \quad \mathbf{X}_2 = \mathbf{X}_1 + \ell(\sin\theta_2, -\cos\theta_2) , \\ \text{spherical pendulum:} \quad & \mathbf{X}(\theta, \varphi) = \ell(\sin\theta\cos\varphi, \sin\theta\sin\varphi, -\cos\theta) . \end{aligned} $$ {#eq:lagm-pendulum-charts}
The double pendulum has two equal rods here. Both of its angles are measured from the vertical, and $\theta_2$ is not measured from the upper rod.

::: figure fig:lagm-pendulums {fig=c8-lagm-pendulums width=1.0}
Three pendulums and their generalized coordinates. (a) One angle $q$. (b) Two angles, each from the vertical. (c) The angle $\theta$ from the vertical and the angle $\varphi$ around it. The dashed circle is the circle of the positions with the same $\theta$.
:::

::: pitfall pit:lagm-one-chart (One chart is seldom enough)
The angle $q$ in $(-\pi, \pi)$ misses the upright position, and no single chart covers a circle, a torus or a sphere. The coordinates $\theta, \varphi$ also fail at both poles, where $\partial\mathbf{X}/\partial\varphi = \mathbf{0}$. A failure of the coordinates is not a failure of the mechanics: near a pole you use another chart, such as $(x, y)$.
:::

Not every constraint is holonomic. A disk that rolls on a table keeps an equation between its velocities. In @exr:lagm-rolling-disk you prove that no equation between positions can replace it.

::: check chk:lagm-opening
1. Two points move in space and are joined by a rod of length $1$. Find the dimension of $Q$. Which manifold is it?
2. For $g(x, y) = x^2 - y^2$ on $\mathbb{R}^2$, is $g = 0$ a holonomic constraint in the sense of @def:lagm-holonomic-constraint? Is $g = 1$?
3. Compute $\partial\mathbf{X}/\partial\theta$ and $\partial\mathbf{X}/\partial\varphi$ for the spherical pendulum, and check that they are tangent to the sphere.
:::
