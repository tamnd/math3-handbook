---
title: Euler's equations
---

A free rigid body has no potential energy that depends on $R$. Its Lagrangian is the kinetic energy. This section finds its motions in two steps: a constant vector in space, and then its image in the body.

## The Lagrangian and its symmetry

On $Q = SO(3)$ put
$$ L(R, R') = T = \tfrac12\,\mathbb{I}\boldsymbol{\Omega} \cdot \boldsymbol{\Omega} , \qquad \hat{\boldsymbol{\Omega}} = R^{\mathsf T}R' . $$ {#eq:rigb-lagrangian}
Since $\mathbb{I}$ is positive definite, $2T$ is a Riemannian metric on $SO(3)$, and $(SO(3), L)$ is a natural system. By @prop:lagm-second-order-field each $R(0)$ and $R'(0)$ belong to exactly one maximal motion.

Let $B$ be a constant rotation. Then $(BR)^{\mathsf T}(BR)' = R^{\mathsf T}B^{\mathsf T}BR' = R^{\mathsf T}R'$. So $\boldsymbol{\Omega}$ and $L$ do not change under the left translations $R \mapsto BR$. Turning the body first, $R \mapsto RB$, changes $\boldsymbol{\Omega}$ to $B^{\mathsf T}\boldsymbol{\Omega}$, and in general this changes $L$.

::: theorem thm:rigb-euler-equations (Euler's equations)
Let $\mathbb{I}$ be positive definite. Along each motion of the free body @eq:rigb-lagrangian the angular momentum $\mathbf{M}_s = R\,\mathbb{I}\boldsymbol{\Omega}$ in space is constant, and in the body $\mathbf{M} = \mathbb{I}\boldsymbol{\Omega}$ satisfies
$$ \mathbf{M}' = \mathbf{M} \times \boldsymbol{\Omega} . $$ {#eq:rigb-euler}
In principal axes,
$$ \begin{aligned} I_1\Omega_1' &= (I_2 - I_3)\,\Omega_2\Omega_3 , \\ I_2\Omega_2' &= (I_3 - I_1)\,\Omega_3\Omega_1 , \\ I_3\Omega_3' &= (I_1 - I_2)\,\Omega_1\Omega_2 . \end{aligned} $$ {#eq:rigb-euler-components}
Conversely, if $\boldsymbol{\Omega}$ solves @eq:rigb-euler and $R' = R\hat{\boldsymbol{\Omega}}$ with $R(0) \in SO(3)$, then $R$ is a motion of the free body.
:::

::: proof
Fix $\mathbf{w} \in \mathbb{R}^3$. The rotations $h_s(R) = e^{s\hat{\mathbf{w}}}R$ are a one-parameter group of symmetries (@def:symn-symmetry). By Noether's theorem (@thm:symn-noether), the derivative of $L$ with respect to the velocity in the direction $\frac{d}{ds}\big|_{s=0}h_s(R) = \hat{\mathbf{w}}R$ is constant along a motion. We compute it. By @eq:rigb-cross-rotation, $\hat{\mathbf{w}}R = R\hat{\mathbf{u}}$ with $\mathbf{u} = R^{\mathsf T}\mathbf{w}$. So the velocity $R' + s\hat{\mathbf{w}}R$ has the angular velocity $\boldsymbol{\Omega} + s\mathbf{u}$, and
$$ \frac{d}{ds}\Big|_{s=0}\tfrac12\,\mathbb{I}(\boldsymbol{\Omega} + s\mathbf{u}) \cdot (\boldsymbol{\Omega} + s\mathbf{u}) = \mathbb{I}\boldsymbol{\Omega} \cdot R^{\mathsf T}\mathbf{w} = \mathbf{M}_s \cdot \mathbf{w} . $$
This is constant for each $\mathbf{w}$, so $\mathbf{M}_s$ is constant. Now differentiate $\mathbf{M}_s = R\mathbf{M}$:
$$ \mathbf{0} = R'\mathbf{M} + R\mathbf{M}' = R\bigl(\boldsymbol{\Omega} \times \mathbf{M} + \mathbf{M}'\bigr) . $$
Hence $\mathbf{M}' = -\boldsymbol{\Omega} \times \mathbf{M} = \mathbf{M} \times \boldsymbol{\Omega}$. The first component of $\mathbf{M} \times \boldsymbol{\Omega}$ is $M_2\Omega_3 - M_3\Omega_2 = (I_2 - I_3)\Omega_2\Omega_3$, and the others follow by a cyclic change of the indices.

For the converse, the motion with the same $R(0)$ and $R'(0)$ gives an $\boldsymbol{\Omega}$ that solves @eq:rigb-euler with the same start. By the uniqueness of solutions (@thm:exu-picard-lindelof) this is the given $\boldsymbol{\Omega}$. Then both rotations solve the linear equation $R' = R\hat{\boldsymbol{\Omega}}$ with the same start, so they are equal.
:::

::: lean thm:rigb-euler-equations
:::

These are **Euler's equations of a rigid body** [@euler1765; @arnold1989, §29]. They do not contain $R$. So you can find $\boldsymbol{\Omega}$ first, and $R$ later. In @exr:rigb-lagrange-so3 you derive them from Lagrange's equations without Noether's theorem.

::: pitfall pit:rigb-sign (The sign depends on the frame)
In space $\mathbf{M}_s' = \mathbf{0}$. In the body the same arrow has $\mathbf{M}' = \mathbf{M} \times \boldsymbol{\Omega}$, since the body turns away from it. With $\boldsymbol{\Omega} \times \mathbf{M}$ in place of $\mathbf{M} \times \boldsymbol{\Omega}$ you get the motion with the time reversed.
:::

## With a torque

Let the force $\mathbf{F}_i$ act on the point $\mathbf{x}_i$, in space components, and let the constraints of the body be ideal. Then
$$ \mathbf{M}_s' = \sum_i\mathbf{x}_i \times \mathbf{F}_i , \qquad \mathbf{M}' = \mathbf{M} \times \boldsymbol{\Omega} + \mathbf{N} , \qquad \mathbf{N} = R^{\mathsf T}\sum_i\mathbf{x}_i \times \mathbf{F}_i . $$ {#eq:rigb-torque}
You prove this in @exr:rigb-torque from d'Alembert's principle. With $\mathbf{F}_i = \mathbf{0}$ it gives a second proof that $\mathbf{M}_s$ is constant. The tops of @sec:rigb-top need it.

## Two integrals

::: proposition prop:rigb-integrals (Energy and the length of the momentum)
Let $I_1, I_2, I_3 > 0$. The functions
$$ 2E = I_1\Omega_1^2 + I_2\Omega_2^2 + I_3\Omega_3^2 , \qquad \lvert\mathbf{M}\rvert^2 = I_1^2\Omega_1^2 + I_2^2\Omega_2^2 + I_3^2\Omega_3^2 $$ {#eq:rigb-integrals}
are first integrals of Euler's equations. All solutions exist for all $t \in \mathbb{R}$.
:::

::: lean prop:rigb-integrals
:::

The proof is @exr:rigb-integrals. The value of $E$ is the energy $T$. The length $\lvert\mathbf{M}\rvert = \lvert\mathbf{M}_s\rvert$ is all that the body can see of the constant vector $\mathbf{M}_s$, since it does not know its own position.

::: example ex:rigb-symmetric (The symmetric free body)
Let $I_1 = I_2$. Then $\Omega_3' = 0$. With the constant $\kappa = \frac{I_3 - I_1}{I_1}\Omega_3$ the other equations are $\Omega_1' = -\kappa\Omega_2$ and $\Omega_2' = \kappa\Omega_1$. So $\boldsymbol{\Omega}$ turns in the body about the third axis with the rate $\kappa$.

In space, $\mathbf{M} = I_1\boldsymbol{\Omega} + (I_3 - I_1)\Omega_3\mathbf{e}_3$ gives $\boldsymbol{\Omega}_s = \mathbf{M}_s/I_1 - \kappa\,\mathbf{d}$, where $\mathbf{d} = R\mathbf{e}_3$ is the direction of the axis of the body. So $\mathbf{d}' = \boldsymbol{\Omega}_s \times \mathbf{d} = (\mathbf{M}_s/I_1) \times \mathbf{d}$. The axis moves on a circular cone about $\mathbf{M}_s$ with the constant rate $\lvert\mathbf{M}\rvert/I_1$. This motion is the regular precession. @exr:rigb-precession writes $R(t)$ as a product of two rotations.
:::

::: check chk:rigb-euler
1. Which solutions of Euler's equations does a body with $I_1 = I_2 = I_3$ have? How does it move in space?
2. Let $I = (1, 2, 3)$, and let $\Omega_1\Omega_2\Omega_3 > 0$ at some time. Which of the three numbers $\lvert\Omega_i\rvert$ grow at this time?
3. The book of the opening question starts with $\boldsymbol{\Omega}$ near $(0, 1, 0)$ and later has $\boldsymbol{\Omega}$ near $(0, -1, 0)$. In space the direction of the turning does not change much. What has turned over?
:::
