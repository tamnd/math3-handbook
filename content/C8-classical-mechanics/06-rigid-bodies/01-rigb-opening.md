---
title: The positions of a rigid body
---

A book has too many atoms to follow, but its position needs few numbers. This section replaces the book by one rotation [@arnold1989, §28].

## One rotation for the whole body

::: definition def:rigb-rigid-body (Rigid body with a fixed point)
A **rigid body** with the fixed point $\mathbf{0}$ is a finite system of points with the masses $m_i > 0$ and vectors $\mathbf{b}_i \in \mathbb{R}^3$, not all on one line through $\mathbf{0}$. Its positions are
$$ \mathbf{x}_i = R\,\mathbf{b}_i \qquad \text{for all } i, \text{ with one rotation } R \in SO(3) . $$ {#eq:rigb-position}
The vector $\mathbf{b}_i$ does not depend on the time.
:::

::: lean def:rigb-rigid-body
:::

A body with a continuous density $\rho$ on a region $D$ is treated in the same way. The sums $\sum_i m_i(\dots)$ become integrals $\int_D (\dots)\,\rho\,d\mathbf{b}$, and we write sums for both.

By part 4 of @ex:lagm-spaces the configuration space is $Q = SO(3)$. The condition on the line is needed there. If all $\mathbf{b}_i$ lie on one line, a turn about this line moves no point, and different $R$ give the same position. In the other case two of the vectors $\mathbf{b}_i$ are independent, and their images determine $R$. Moreover $R \mapsto (R\mathbf{b}_i)_i$ is an embedding of the compact manifold $SO(3)$ of @thm:smf-so3. Its differential is injective, since $\mathbf{w} \times \mathbf{b}_i = \mathbf{0}$ for all $i$ needs $\mathbf{w} = \mathbf{0}$. So $Q$ has dimension $3$.

A book in the air has no fixed point. Its center of mass moves like a point of mass $m$, and the turning about the center of mass is a problem of its own: @exr:rigb-konig splits the Lagrangian into two parts. So for a free body we put $\mathbf{0}$ at the center of mass.

## Two frames

::: definition def:rigb-frames (Body frame and space frame)
The **space frame** is the fixed orthonormal basis $\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$ of $\mathbb{R}^3$. The **body frame** at the position $R$ is the basis $R\mathbf{e}_1, R\mathbf{e}_2, R\mathbf{e}_3$, which turns with the body. If a vector has the components $\mathbf{v}$ in the space frame, then its components in the body frame are $R^{\mathsf T}\mathbf{v}$.
:::

::: lean def:rigb-frames
:::

So a point of the body has the constant components $\mathbf{b}$ in the body frame and the moving components $\mathbf{x} = R\mathbf{b}$ in the space frame, as in @fig:rigb-frames. The matrix $R$ takes body components to space components. In this chapter a vector with the index $s$ holds space components, and $\boldsymbol{\Omega}$, $\mathbf{M}$ and $\boldsymbol{\gamma}$ hold body components.

::: figure fig:rigb-frames {fig=c8-rigb-frames width=0.7}
The space frame (thin) and the body frame (thick) at one position $R$. The point has the components $\mathbf{b} = (0.7, 0.5, 0.6)$ in the body frame, which are read along $R\mathbf{e}_1$ and then along the dashed path. In the space frame its components are $\mathbf{x} = R\mathbf{b}$.
:::

## Euler angles

Three angles are a common way to write down $R$.

::: definition def:rigb-euler-angles (Euler angles)
The **Euler angles** $\varphi, \theta, \psi$ of a rotation are numbers with $0 \le \theta \le \pi$ and
$$ R = R(\mathbf{e}_3, \varphi)\,R(\mathbf{e}_1, \theta)\,R(\mathbf{e}_3, \psi) . $$ {#eq:rigb-euler-angles}
:::

::: lean def:rigb-euler-angles
:::

Read from the right: turn by $\psi$ about the third axis, tilt by $\theta$ about the first axis, and turn by $\varphi$ about the third axis, always with the axes of the space frame. @fig:rigb-euler-angles shows the result. Other books use other triples of axes, so look for the formula before you use a table. The third axis of the body points in the direction
$$ R\mathbf{e}_3 = (\sin\theta\sin\varphi, \; -\sin\theta\cos\varphi, \; \cos\theta) . $$ {#eq:rigb-axis}
So $\theta$ is its angle from the vertical.

::: figure fig:rigb-euler-angles {fig=c8-rigb-euler-angles width=0.65}
The Euler angles $\varphi = 50°$, $\theta = 40°$, $\psi = 60°$. The angle $\varphi$ turns $\mathbf{e}_1$ to the dashed line where the horizontal disk and the tilted disk meet, $\theta$ tilts the axis about this line, and $\psi$ turns the body about its own axis.
:::

::: proposition prop:rigb-euler-chart (Where Euler angles are coordinates)
Let $C_+$ and $C_-$ be the sets of all $R \in SO(3)$ with $R\mathbf{e}_3 = \mathbf{e}_3$ and with $R\mathbf{e}_3 = -\mathbf{e}_3$. They are two circles. The formula @eq:rigb-euler-angles gives a diffeomorphism of $S^1 \times (0, \pi) \times S^1$ onto $SO(3)$ without $C_+$ and $C_-$.
:::

::: proof
A rotation that fixes $\mathbf{e}_3$ is $R(\mathbf{e}_3, \alpha)$ with one $\alpha$ modulo $2\pi$. So $C_+$ is a circle, and $C_- = R(\mathbf{e}_1, \pi)\,C_+$ is one too.

Let $R \notin C_+ \cup C_-$. By @eq:rigb-axis the vector $R\mathbf{e}_3 \ne \pm\mathbf{e}_3$ determines $\theta \in (0, \pi)$, and then $\varphi$ modulo $2\pi$. The rotation $R(\mathbf{e}_1, \theta)^{\mathsf T}R(\mathbf{e}_3, \varphi)^{\mathsf T}R$ fixes $\mathbf{e}_3$, so it is $R(\mathbf{e}_3, \psi)$ with one $\psi$ modulo $2\pi$. So the smooth map is a bijection. Its differential is invertible by @eq:rigb-euler-omega below: the three columns of the coefficients of $\varphi', \theta', \psi'$ have the determinant $-\sin\theta \ne 0$. By the inverse function theorem the inverse map is smooth too.
:::

::: lean prop:rigb-euler-chart
:::

At $\theta = 0$ the rotation is $R(\mathbf{e}_3, \varphi + \psi)$, and only the sum of two angles is determined. At $\theta = \pi$ only $\varphi - \psi$ is. A body whose third axis passes near the vertical has a smooth motion with angles $\varphi$ and $\psi$ that change fast. This is a failure of the coordinates and not of the body.

::: check chk:rigb-opening
1. A rod is thin, and it can turn about its end in every direction. What is its configuration space?
2. At one position the body frame is $R\mathbf{e}_1 = \mathbf{e}_2$, $R\mathbf{e}_2 = -\mathbf{e}_1$, $R\mathbf{e}_3 = \mathbf{e}_3$. Which space components has the body point $\mathbf{b} = (1, 0, 2)$? Which body components has the space vector $\mathbf{e}_1$?
3. Find $\theta$ and all pairs $(\varphi, \psi)$ for the rotation of question 2.
:::
