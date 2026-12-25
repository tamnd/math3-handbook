---
title: Angular velocity
---

The velocity of the position $R(t)$ is the matrix $R'(t)$ with nine entries. Only three of them are free, since $SO(3)$ has dimension $3$. This section finds the three numbers. Recall from G4 the skew matrix $\hat{\mathbf{w}}$ with $\hat{\mathbf{w}}\mathbf{x} = \mathbf{w} \times \mathbf{x}$ (@prop:lgp-so3-cross).

## Two vectors for one velocity

::: proposition prop:rigb-angular-velocity (The two angular velocities)
Let $R(t) \in SO(3)$ be smooth. Then $R^{\mathsf T}R'$ and $R'R^{\mathsf T}$ are skew. So there are exactly one $\boldsymbol{\Omega}(t)$ and one $\boldsymbol{\Omega}_s(t)$ in $\mathbb{R}^3$ with
$$ R' = R\,\hat{\boldsymbol{\Omega}} = \hat{\boldsymbol{\Omega}}_s\,R , \qquad \text{and} \qquad \boldsymbol{\Omega}_s = R\,\boldsymbol{\Omega} . $$ {#eq:rigb-angular-velocity}
:::

::: lean prop:rigb-angular-velocity
:::

The proof is @exr:rigb-angular-velocity. It differentiates $R^{\mathsf T}R = I$, and it uses the rule
$$ R(\mathbf{a} \times \mathbf{b}) = R\mathbf{a} \times R\mathbf{b} \qquad \text{for } R \in SO(3) . $$ {#eq:rigb-cross-rotation}
This rule holds since both sides have the same scalar product with each $R\mathbf{c}$: the two products are $\det(\mathbf{a}, \mathbf{b}, \mathbf{c})$ and $\det(R\mathbf{a}, R\mathbf{b}, R\mathbf{c})$, and $\det R = 1$.

::: definition def:rigb-angular-velocity (Angular velocity)
The vector $\boldsymbol{\Omega}$ of @eq:rigb-angular-velocity is the **angular velocity** in the body, and $\boldsymbol{\Omega}_s = R\boldsymbol{\Omega}$ is the angular velocity in space.
:::

::: lean def:rigb-angular-velocity
:::

They are the components of one arrow in the two frames. If $R(t) = R(\mathbf{n}, \nu t)$ turns about a fixed axis, then $\boldsymbol{\Omega} = \boldsymbol{\Omega}_s = \nu\mathbf{n}$ by Rodrigues' formula. This is the vector of a turning frame in Chapter 2.

::: proposition prop:rigb-velocities (Velocities in the body)
The point $\mathbf{x} = R\mathbf{b}$ of the body has the velocity $\mathbf{x}' = \boldsymbol{\Omega}_s \times \mathbf{x}$ in the space frame. The body components of this velocity are $R^{\mathsf T}\mathbf{x}' = \boldsymbol{\Omega} \times \mathbf{b}$.
:::

::: proof
By @eq:rigb-angular-velocity, $\mathbf{x}' = R'\mathbf{b} = \hat{\boldsymbol{\Omega}}_sR\mathbf{b} = \boldsymbol{\Omega}_s \times \mathbf{x}$, and $\mathbf{x}' = R\hat{\boldsymbol{\Omega}}\mathbf{b} = R(\boldsymbol{\Omega} \times \mathbf{b})$.
:::

::: lean prop:rigb-velocities
:::

So at each time with $\boldsymbol{\Omega}_s \ne \mathbf{0}$ the points at rest are those on the line of $\boldsymbol{\Omega}_s$, the instantaneous axis. The other points move at right angles to it, with a speed that grows in proportion to the distance from it.

## Angular velocity in Euler angles

Let $R$ be as in @eq:rigb-euler-angles. The product rule for $R^{\mathsf T}R'$ has three terms, one for each angle. With $R_1 = R(\mathbf{e}_1, \theta)$ and $R_3 = R(\mathbf{e}_3, \psi)$ it gives $\boldsymbol{\Omega} = \varphi' R_3^{\mathsf T}R_1^{\mathsf T}\mathbf{e}_3 + \theta' R_3^{\mathsf T}\mathbf{e}_1 + \psi'\mathbf{e}_3$. Here $R_1^{\mathsf T}\mathbf{e}_3 = (0, \sin\theta, \cos\theta)$, so
$$ \boldsymbol{\Omega} = \begin{pmatrix} \varphi'\sin\theta\sin\psi + \theta'\cos\psi \\ \varphi'\sin\theta\cos\psi - \theta'\sin\psi \\ \varphi'\cos\theta + \psi' \end{pmatrix} . $$ {#eq:rigb-euler-omega}
In particular $\Omega_1^2 + \Omega_2^2 = \theta'^2 + \varphi'^2\sin^2\theta$, without $\psi$. We use this for the top.

## A point that moves in the body

An ant walks on the turning body, so its place $\mathbf{b}(t)$ in the body frame depends on $t$.

::: proposition prop:rigb-coriolis (Velocity and acceleration in a turning frame)
Let $\mathbf{x}(t) = R(t)\mathbf{b}(t)$ with smooth $R$ and $\mathbf{b}$. Then
$$ \begin{aligned} \mathbf{x}' &= R\bigl(\mathbf{b}' + \boldsymbol{\Omega} \times \mathbf{b}\bigr) , \\ \mathbf{x}'' &= R\bigl(\mathbf{b}'' + 2\,\boldsymbol{\Omega} \times \mathbf{b}' + \boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{b}) + \boldsymbol{\Omega}' \times \mathbf{b}\bigr) . \end{aligned} $$ {#eq:rigb-coriolis}
:::

::: proof
For each smooth $\mathbf{c}(t)$ the product rule and @eq:rigb-angular-velocity give $(R\mathbf{c})' = R(\mathbf{c}' + \boldsymbol{\Omega} \times \mathbf{c})$. With $\mathbf{c} = \mathbf{b}$ this is the first formula. Take it again with $\mathbf{c} = \mathbf{b}' + \boldsymbol{\Omega} \times \mathbf{b}$. Then $\mathbf{c}' = \mathbf{b}'' + \boldsymbol{\Omega}' \times \mathbf{b} + \boldsymbol{\Omega} \times \mathbf{b}'$, and $\boldsymbol{\Omega} \times \mathbf{c}$ adds the other two terms.
:::

::: lean prop:rigb-coriolis
:::

Let $m\mathbf{x}'' = \mathbf{F}_s$, and let $\mathbf{F} = R^{\mathsf T}\mathbf{F}_s$ be the force in the body frame. Then $m\mathbf{b}''$ is $\mathbf{F}$ minus the last three terms, times $m$. For constant $\boldsymbol{\Omega}$ this is @eq:lagm-frame-equation, with the Coriolis force $-2m\,\boldsymbol{\Omega} \times \mathbf{b}'$ and the centrifugal force. The new term $-m\,\boldsymbol{\Omega}' \times \mathbf{b}$ appears when the turning itself changes [@arnold1989, §27].

::: pitfall pit:rigb-derivative (Take the derivative in one frame)
For a vector with body components $\mathbf{c}$ and space components $\mathbf{c}_s = R\mathbf{c}$, the components of $\mathbf{c}_s'$ in the body are $\mathbf{c}' + \boldsymbol{\Omega} \times \mathbf{c}$ and not $\mathbf{c}'$. A vector fixed in space has $\mathbf{c}' = \mathbf{c} \times \boldsymbol{\Omega}$. The angular velocity is special: $\boldsymbol{\Omega}_s' = R\boldsymbol{\Omega}'$, since $\boldsymbol{\Omega} \times \boldsymbol{\Omega} = \mathbf{0}$.
:::

::: check chk:rigb-angular-velocity
1. Let $R(t) = R(\mathbf{e}_3, t)R(\mathbf{e}_1, t)$. Find $\boldsymbol{\Omega}_s$ and $\boldsymbol{\Omega}$ at $t = 0$ and at $t = \pi/2$.
2. Replace $R(t)$ by $BR(t)$ with a constant rotation $B$. How do $\boldsymbol{\Omega}$ and $\boldsymbol{\Omega}_s$ change?
3. A body turns with $\theta$ constant and $\psi' = 0$. Which of the components of $\boldsymbol{\Omega}$ are zero for all $t$, if any?
:::
