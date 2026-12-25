---
title: Inertia
---

A point of mass $m$ has the kinetic energy $\frac12m\lvert\mathbf{v}\rvert^2$. For a turning body the angular velocity takes the place of $\mathbf{v}$, and a symmetric matrix takes the place of $m$.

## The inertia tensor

By @prop:rigb-velocities the point $\mathbf{b}_i$ has the speed $\lvert\boldsymbol{\Omega} \times \mathbf{b}_i\rvert$, and $\lvert\boldsymbol{\Omega} \times \mathbf{b}\rvert^2 = \lvert\boldsymbol{\Omega}\rvert^2\lvert\mathbf{b}\rvert^2 - (\boldsymbol{\Omega} \cdot \mathbf{b})^2$ by @prop:cross-orthogonal. This is a quadratic form in $\boldsymbol{\Omega}$.

::: definition def:rigb-inertia-tensor (Inertia tensor)
The **inertia tensor** of the body about $\mathbf{0}$ is the symmetric matrix
$$ \mathbb{I} = \sum_i m_i\bigl(\lvert\mathbf{b}_i\rvert^2\,I - \mathbf{b}_i\mathbf{b}_i^{\mathsf T}\bigr) . $$ {#eq:rigb-inertia}
:::

::: lean def:rigb-inertia-tensor
:::

So the kinetic energy is
$$ T = \tfrac12\sum_i m_i\lvert\boldsymbol{\Omega} \times \mathbf{b}_i\rvert^2 = \tfrac12\,\mathbb{I}\boldsymbol{\Omega} \cdot \boldsymbol{\Omega} . $$ {#eq:rigb-kinetic}
For a unit vector $\mathbf{n}$ the number $\mathbb{I}\mathbf{n} \cdot \mathbf{n} = \sum_i m_i\lvert\mathbf{n} \times \mathbf{b}_i\rvert^2$ is the sum of the masses times the squares of their distances from the line of $\mathbf{n}$. This is the moment of inertia about this axis (@def:moment-of-inertia). The matrix $\mathbb{I}$ is constant, since the $\mathbf{b}_i$ are. In the space frame the matrix would be $R\,\mathbb{I}R^{\mathsf T}$, which changes with the body.

The angular momentum has the same matrix. In space, $\mathbf{M}_s = \sum_i m_i\,\mathbf{x}_i \times \mathbf{x}_i'$ (@def:nwtn-angular-momentum). By @prop:rigb-velocities and @eq:rigb-cross-rotation it is $R\sum_i m_i\,\mathbf{b}_i \times (\boldsymbol{\Omega} \times \mathbf{b}_i)$. The identity $\mathbf{b} \times (\boldsymbol{\Omega} \times \mathbf{b}) = \lvert\mathbf{b}\rvert^2\boldsymbol{\Omega} - (\mathbf{b} \cdot \boldsymbol{\Omega})\mathbf{b}$ gives
$$ \mathbf{M}_s = R\,\mathbf{M} , \qquad \mathbf{M} = \mathbb{I}\,\boldsymbol{\Omega} . $$ {#eq:rigb-momentum}
The vector $\mathbf{M}$ is the angular momentum in the body frame. In general it is not parallel to $\boldsymbol{\Omega}$, and the rest of the chapter is about this fact.

::: definition def:rigb-principal-moments (Principal moments of inertia)
The eigenvalues $I_1, I_2, I_3$ of $\mathbb{I}$ are the **principal moments of inertia** of the body about $\mathbf{0}$. The lines of an orthonormal basis of eigenvectors are its principal axes.
:::

::: lean def:rigb-principal-moments
:::

By @cor:principal-axes such a basis exists. We turn the body coordinates so that the axes are the coordinate axes. Then $\mathbb{I} = \operatorname{diag}(I_1, I_2, I_3)$ and $2T = I_1\Omega_1^2 + I_2\Omega_2^2 + I_3\Omega_3^2$.

By @eq:rigb-kinetic, $\mathbb{I}\mathbf{w} \cdot \mathbf{w} \ge 0$, and it is $0$ only if all $\mathbf{b}_i$ are parallel to $\mathbf{w}$. So for a rigid body in the sense of @def:rigb-rigid-body the matrix $\mathbb{I}$ is positive definite, and $I_1, I_2, I_3 > 0$. If the mass lies on one line through $\mathbf{0}$, at least one moment is $0$ and $\mathbb{I}$ has no inverse. The formulas of this section hold for such a body, but Euler's equations below need $I_i > 0$.

## Computing moments

::: example ex:rigb-rod-box-cube (A rod, a box and a cube)
All three have constant density and mass $m$, and $\mathbf{0}$ is the center.

1. A thin rod of length $l$ along $\mathbf{e}_3$: $\int b_3^2 = \frac ml\int_{-l/2}^{l/2}z^2\,dz = \frac{1}{12}ml^2$. So $I_1 = I_2 = \frac{1}{12}ml^2$ and $I_3 = 0$.
2. A box with the sides $a_1, a_2, a_3$ along the axes: the integral of $\rho\,b_j^2$ is $\frac{1}{12}ma_j^2$, as for the rod, and the products $b_jb_k$ have the integral $0$ by symmetry. So
$$ I_1 = \tfrac{1}{12}m(a_2^2 + a_3^2) , \qquad I_2 = \tfrac{1}{12}m(a_3^2 + a_1^2) , \qquad I_3 = \tfrac{1}{12}m(a_1^2 + a_2^2) . $$ {#eq:rigb-box}
3. A cube with the side $a$ has $\mathbb{I} = \frac16ma^2I$. So every axis through the center is a principal axis, and the moment about a diagonal of the cube is also $\frac16ma^2$.
:::

The longest side has the smallest moment. A sheet of A4 paper has sides with the ratio $\sqrt2$. With $a_1 = \sqrt2\,a_2$ and $a_3 = 0$ the formula @eq:rigb-box gives the moments $1 : 2 : 3$. This is our standard body: $I = (1, 2, 3)$ in a suitable unit.

::: proposition prop:rigb-parallel-axis (Parallel axes)
Let $m$ be the mass of the body, $\mathbb{I}_c$ the inertia tensor about the center of mass, and $\mathbf{a}$ the vector from another point $P$ to the center of mass. The inertia tensor about $P$, with parallel axes, is
$$ \mathbb{I}_P = \mathbb{I}_c + m\bigl(\lvert\mathbf{a}\rvert^2\,I - \mathbf{a}\mathbf{a}^{\mathsf T}\bigr) . $$ {#eq:rigb-parallel-axis}
:::

::: proof
From $P$ the points are $\mathbf{a} + \mathbf{b}_i$ with $\sum_i m_i\mathbf{b}_i = \mathbf{0}$. For a vector $\mathbf{w}$,
$$ \mathbb{I}_P\mathbf{w} \cdot \mathbf{w} = \sum_i m_i\lvert\mathbf{w} \times \mathbf{a} + \mathbf{w} \times \mathbf{b}_i\rvert^2 = m\lvert\mathbf{w} \times \mathbf{a}\rvert^2 + \mathbb{I}_c\mathbf{w} \cdot \mathbf{w} . $$
The mixed term is $2(\mathbf{w} \times \mathbf{a}) \cdot (\mathbf{w} \times \sum_i m_i\mathbf{b}_i) = 0$. Two symmetric matrices with the same quadratic form are equal.
:::

::: lean prop:rigb-parallel-axis
:::

So for each direction the moment about the axis through the center of mass is the smallest, and an axis at the distance $d$ adds $md^2$.

::: proposition prop:rigb-triangle (Which moments are possible)
The principal moments satisfy $I_1 + I_2 \ge I_3$, $I_2 + I_3 \ge I_1$ and $I_3 + I_1 \ge I_2$. The equality $I_1 + I_2 = I_3$ holds exactly when all the mass lies in the plane $b_3 = 0$.
:::

::: lean prop:rigb-triangle
:::

The proof is @exr:rigb-triangle. So no body has the moments $1, 1, 3$. The moments $1, 2, 3$ are the extreme case of a flat body.

@fig:rigb-ellipsoid shows the set $\mathbb{I}\mathbf{w} \cdot \mathbf{w} = 1$ for a box, its inertia ellipsoid. In the direction of the unit vector $\mathbf{n}$ its points have the distance $1/\sqrt{\mathbb{I}\mathbf{n} \cdot \mathbf{n}}$ from $\mathbf{0}$. It is long where the moment is small, so it has roughly the shape of the body.

::: figure fig:rigb-ellipsoid {fig=c8-rigb-ellipsoid width=0.7}
A box with the sides $1.6$, $1$, $0.5$ and its inertia ellipsoid $\mathbb{I}\mathbf{w} \cdot \mathbf{w} = 1$, drawn at a suitable scale. Both have the same principal axes, and the longest axis of the ellipsoid is along the longest side.
:::

::: check chk:rigb-inertia
1. Four equal masses are at the corners of a square with center $\mathbf{0}$ in the plane $b_3 = 0$. Show that $I_1 = I_2$ and $I_3 = 2I_1$.
2. For which bodies is $\mathbb{I}$ not positive definite?
3. The moment of a body about some axis is $5$, its mass is $2$, and the axis has the distance $1$ from the center of mass. Find its moment about the parallel axis at the distance $2$ from the center of mass.
:::
