---
title: Curl and divergence
---

In this chapter a vector field in space is a map $\mathbf{F} = (P, Q, R)$ from an open set $U \subseteq \mathbb{R}^3$ to $\mathbb{R}^3$. In the plane, Chapter 13 gave two functions of a field: the scalar curl $Q_x - P_y$, which measures the turning, and the divergence $P_x + Q_y$, which measures the spreading. In space the divergence stays a function. The curl becomes a vector, because a fluid in space can turn around each axis, and the amount of turning depends on the axis.

## The two definitions

::: definition def:curl (Curl)
Let $\mathbf{F} = (P, Q, R)$ be a vector field of class $C^1$ on an open set $U \subseteq \mathbb{R}^3$. The **curl** of $\mathbf{F}$ is the vector field
$$ \operatorname{curl} \mathbf{F} = \Big( \frac{\partial R}{\partial y} - \frac{\partial Q}{\partial z}, \ \frac{\partial P}{\partial z} - \frac{\partial R}{\partial x}, \ \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \Big) \quad \text{on } U . $$ {#eq:sg-curl}
:::

::: lean def:curl
:::

::: definition def:divergence (Divergence)
Let $\mathbf{F} = (F_1, \dots, F_n)$ be a vector field of class $C^1$ on an open set $U \subseteq \mathbb{R}^n$. The [divergence]{.idx} of $\mathbf{F}$ is the function
$$ \operatorname{div} \mathbf{F} = \frac{\partial F_1}{\partial x_1} + \dots + \frac{\partial F_n}{\partial x_n} \quad \text{on } U . $$
For $\mathbf{F} = (P, Q, R)$ in space it is $P_x + Q_y + R_z$.
:::

::: lean def:divergence
:::

For $n = 2$ this is the divergence of @def:divergence-plane. The third coordinate of the curl is the scalar curl of @def:scalar-curl. In particular, a plane field $(P(x, y), Q(x, y))$, extended to the field $(P, Q, 0)$ in space, has the curl $(0, 0, Q_x - P_y)$: it turns only around vertical axes.

There is a rule to remember both formulas. Write $\nabla = (\partial_x, \partial_y, \partial_z)$ as a vector whose coordinates are the operators of partial differentiation. This vector is the **nabla operator**. Then
$$ \operatorname{div} \mathbf{F} = \nabla \cdot \mathbf{F} , \qquad \operatorname{curl} \mathbf{F} = \nabla \times \mathbf{F} = \det \begin{pmatrix} \mathbf{e}_1 & \mathbf{e}_2 & \mathbf{e}_3 \\ \partial_x & \partial_y & \partial_z \\ P & Q & R \end{pmatrix} , $$
where the determinant is expanded along its first row, as for the cross product in A1, and $\partial_x$ times $Q$ means $Q_x$. For a function $f$, the gradient is $\nabla f$. Many books write $\nabla \cdot \mathbf{F}$ and $\nabla \times \mathbf{F}$ instead of $\operatorname{div} \mathbf{F}$ and $\operatorname{curl} \mathbf{F}$.

::: example ex:sg-rotation (A rigid rotation)
A solid body turns around the $z$-axis with the angular speed $\omega$. The velocity of its point $\mathbf{x} = (x, y, z)$ is $\mathbf{F} = (-\omega y, \ \omega x, \ 0)$. Then
$$ \operatorname{curl} \mathbf{F} = \big( 0 - 0, \ 0 - 0, \ \omega - (-\omega) \big) = (0, 0, 2\omega) , \qquad \operatorname{div} \mathbf{F} = 0 . $$
The curl points along the axis of rotation, and its length is twice the angular speed. In general, the rotation with the angular velocity vector $\boldsymbol{\omega}$ has the velocity field $\boldsymbol{\omega} \times \mathbf{x}$, and its curl is $2\boldsymbol{\omega}$ (@exr:sg-compute).
:::

::: example ex:sg-radial (Radial fields)
The field $\mathbf{F}(\mathbf{x}) = \mathbf{x}$ has $\operatorname{div} \mathbf{F} = 1 + 1 + 1 = 3$ and $\operatorname{curl} \mathbf{F} = \mathbf{0}$. The inverse square field $\mathbf{E}(\mathbf{x}) = \mathbf{x}/\lVert \mathbf{x} \rVert^3$ of @ex:surf-inverse-square is defined for $\mathbf{x} \ne \mathbf{0}$. Write $\rho = \lVert \mathbf{x} \rVert$, so that $\partial \rho / \partial x = x/\rho$. Then
$$ \frac{\partial}{\partial x} \Big( \frac{x}{\rho^3} \Big) = \frac{1}{\rho^3} - \frac{3x^2}{\rho^5} , $$
and the same holds for $y$ and $z$. The sum is $3/\rho^3 - 3(x^2 + y^2 + z^2)/\rho^5 = 0$. So $\operatorname{div} \mathbf{E} = 0$ at each point $\mathbf{x} \ne \mathbf{0}$, and also $\operatorname{curl} \mathbf{E} = \mathbf{0}$ there.
:::

## The curl as a density of circulation

Put a small paddle wheel into a moving fluid at the point $\mathbf{p}$, with its axis along a unit vector $\mathbf{n}$. The fluid pushes on the paddles, and the wheel turns when the push on one side is stronger than on the other side. In @sec:sg-stokes-patch we prove that
$$ \mathbf{n} \cdot \operatorname{curl} \mathbf{F}(\mathbf{p}) = \lim_{\rho \to 0} \frac{1}{\pi \rho^2} \oint_{C_\rho} \mathbf{F} \cdot d\mathbf{r} , $$ {#eq:sg-curl-limit}
where $C_\rho$ is the circle of radius $\rho$ around $\mathbf{p}$ in the plane orthogonal to $\mathbf{n}$. The circle runs counterclockwise when seen from the tip of $\mathbf{n}$. So $\mathbf{n} \cdot \operatorname{curl} \mathbf{F}(\mathbf{p})$ is the circulation per unit area around the axis $\mathbf{n}$, and the wheel turns fastest when its axis points along $\operatorname{curl} \mathbf{F}(\mathbf{p})$. A field with $\operatorname{curl} \mathbf{F} = \mathbf{0}$ on $U$ is [irrotational]{.idx}.

@fig:sg-curl-paddle compares two fields that both flow around the $z$-axis. The flow lines do not show the curl. The vortex field of panel (b) flows in circles, but it does not turn the wheel.

::: figure fig:sg-curl-paddle {fig=n2-curl-paddle width=0.95}
Two fields that flow in circles around the $z$-axis, seen from above, with a paddle wheel at the point $(1, 0, 0)$. (a) The rigid rotation $(-y, x, 0)$ has the curl $(0, 0, 2)$, and the wheel turns counterclockwise, as the curved arrow shows. (b) The vortex $(-y, x, 0)/(x^2 + y^2)$ is faster near the axis, and its curl is $\mathbf{0}$ away from the axis. The fluid moves faster at the inner paddle than at the outer paddle, but the flow lines also bend around the axis, and the two effects cancel: the wheel does not turn.
:::

## The divergence as a density of sources

The divergence measures how much fluid leaves a small region around a point. Let $Q_h$ be the cube of side $h$ with the centre $\mathbf{p}$. In @sec:sg-gauss-box we prove that
$$ \operatorname{div} \mathbf{F}(\mathbf{p}) = \lim_{h \to 0} \frac{1}{h^3} \iint_{\partial Q_h} \mathbf{F} \cdot d\mathbf{S} , $$ {#eq:sg-div-limit}
where $\partial Q_h$ has the outward normal. So the divergence is the flux out per unit volume. Where $\operatorname{div} \mathbf{F} > 0$ the field has a source, where $\operatorname{div} \mathbf{F} < 0$ it has a sink, and a field with $\operatorname{div} \mathbf{F} = 0$ on $U$ is [divergence free]{.idx}. @fig:sg-divergence-source shows the three cases.

::: figure fig:sg-divergence-source {fig=n2-divergence-source width=0.95}
Three fields in the $xy$-plane and a small square around the point $(0.5, 0.5)$. (a) The field $(x, y, 0)$ has the divergence 2: more fluid leaves the square than enters it. (b) The field $(-x, -y, 0)$ has the divergence $-2$. (c) The rotation $(-y, x, 0)$ has the divergence 0: the fluid enters the square through two sides and leaves through the other two at the same rate.
:::

The inverse square field of @ex:sg-radial is divergence free, but its flux out of each sphere around the origin is $4\pi$ by @ex:surf-inverse-square. There is no contradiction. The field is not defined at the origin, and the source of all the flux sits there. We return to this in @sec:sg-applications.

::: check chk:sg-curl-div
1. Compute the curl and the divergence of $\mathbf{F} = (yz, \ xz, \ xy)$ and of $\mathbf{G} = (x^2, \ -2xy, \ z)$.
2. Let $\mathbf{F} = (0, 0, f(x, y))$, with $f$ of class $C^1$. Show that $\operatorname{curl} \mathbf{F} = (f_y, -f_x, 0)$, and that this vector is orthogonal to $\nabla f$.
:::
