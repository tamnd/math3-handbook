---
title: The Frenet frame and torsion
---

A curve in space can bend, and it can also twist out of a plane. A helix does both: it bends around its axis and climbs. In this section we attach to each point of a space curve three orthonormal vectors that move with it, and the way they turn gives two numbers, the curvature and the torsion.

## The frame

Let $\boldsymbol{\beta}$ be a unit speed curve in $\mathbb{R}^3$ of class $C^3$, with curvature $\kappa(s) > 0$ for each $s$. As in the plane, $\mathbf{T} = \boldsymbol{\beta}'$ is the unit tangent and $\mathbf{T}'$ is orthogonal to $\mathbf{T}$, with $\lVert \mathbf{T}' \rVert = \kappa$.

::: definition def:frenet-frame (Frenet frame)
The **Frenet frame** of $\boldsymbol{\beta}$ at $s$ is the triple of vectors
$$ \mathbf{T} = \boldsymbol{\beta}' , \qquad \mathbf{N} = \frac{\mathbf{T}'}{\kappa} , \qquad \mathbf{B} = \mathbf{T} \times \mathbf{N} , $$
all taken at $s$. The vector $\mathbf{N}$ is the [principal normal]{.idx} and $\mathbf{B}$ is the [binormal]{.idx}.
:::

::: lean def:frenet-frame
:::

The vectors $\mathbf{T}$ and $\mathbf{N}$ are unit vectors and orthogonal. By @prop:cross-orthogonal, $\mathbf{B}$ is orthogonal to both, and $\lVert \mathbf{B} \rVert^2 = \lVert \mathbf{T} \rVert^2 \lVert \mathbf{N} \rVert^2 - (\mathbf{T} \cdot \mathbf{N})^2 = 1$. So the Frenet frame is an orthonormal basis of $\mathbb{R}^3$ at each point, with the same orientation as the standard basis. The vectors $\mathbf{T}$ and $\mathbf{N}$ span the [osculating plane]{.idx}, the plane that contains the osculating circle. For a regular curve with any parameter, the Frenet frame at $t$ is the frame of its reparametrization by arc length at $s(t)$.

The frame needs $\kappa > 0$. On a piece of a line, $\mathbf{T}' = \mathbf{0}$ and no direction is the normal one.

## Torsion

The binormal $\mathbf{B}$ is orthogonal to the osculating plane. If the curve stays in a plane, $\mathbf{B}$ is a constant normal vector of that plane. So the change of $\mathbf{B}$ measures how fast the curve leaves its osculating plane. We compute it. By the product rule for the cross product @eq:cur-product-rules,
$$ \mathbf{B}' = \mathbf{T}' \times \mathbf{N} + \mathbf{T} \times \mathbf{N}' = \kappa \, \mathbf{N} \times \mathbf{N} + \mathbf{T} \times \mathbf{N}' = \mathbf{T} \times \mathbf{N}' . $$
So $\mathbf{B}'$ is orthogonal to $\mathbf{T}$. It is also orthogonal to $\mathbf{B}$, since $\lVert \mathbf{B} \rVert = 1$. In the orthonormal basis $\mathbf{T}, \mathbf{N}, \mathbf{B}$ this leaves only the direction of $\mathbf{N}$, and $\mathbf{B}'$ is a multiple of $\mathbf{N}$.

::: definition def:torsion (Torsion)
The **torsion** of $\boldsymbol{\beta}$ at $s$ is the number $\tau(s)$ with
$$ \mathbf{B}'(s) = -\tau(s) \, \mathbf{N}(s) . $$
:::

::: lean def:torsion
:::

The minus sign makes the torsion of a helix that turns like a common screw positive, as @ex:cur-helix-frenet shows. Unlike the curvature, the torsion has a sign. A curve and its mirror image have torsions of opposite signs.

::: theorem thm:frenet-equations (Frenet equations) {lean="none: this library has only the first equation, not the equations for the normal and the binormal"}
Let $\boldsymbol{\beta}$ be a unit speed curve in $\mathbb{R}^3$ of class $C^3$ with $\kappa > 0$. Then
$$ \mathbf{T}' = \kappa \mathbf{N} , \qquad \mathbf{N}' = -\kappa \mathbf{T} + \tau \mathbf{B} , \qquad \mathbf{B}' = -\tau \mathbf{N} . $$ {#eq:cur-frenet}
:::

::: proof
The first equation is the definition of $\mathbf{N}$, and the third is the definition of $\tau$. For the second we write $\mathbf{N}'$ in the orthonormal basis, $\mathbf{N}' = (\mathbf{N}' \cdot \mathbf{T})\mathbf{T} + (\mathbf{N}' \cdot \mathbf{N})\mathbf{N} + (\mathbf{N}' \cdot \mathbf{B})\mathbf{B}$. We differentiate the constant products $\mathbf{N} \cdot \mathbf{T} = 0$, $\mathbf{N} \cdot \mathbf{N} = 1$ and $\mathbf{N} \cdot \mathbf{B} = 0$:
$$ \mathbf{N}' \cdot \mathbf{T} = -\mathbf{N} \cdot \mathbf{T}' = -\kappa , \qquad \mathbf{N}' \cdot \mathbf{N} = 0 , \qquad \mathbf{N}' \cdot \mathbf{B} = -\mathbf{N} \cdot \mathbf{B}' = \tau . $$
These are the three coefficients.
:::

In matrix form the equations say that the frame turns by a skew-symmetric matrix:
$$ \frac{d}{ds} \begin{pmatrix} \mathbf{T} \\ \mathbf{N} \\ \mathbf{B} \end{pmatrix} = \begin{pmatrix} 0 & \kappa & 0 \\ -\kappa & 0 & \tau \\ 0 & -\tau & 0 \end{pmatrix} \begin{pmatrix} \mathbf{T} \\ \mathbf{N} \\ \mathbf{B} \end{pmatrix} . $$
The matrix is skew-symmetric because the frame stays orthonormal. The curvature is the rate at which $\mathbf{T}$ turns toward $\mathbf{N}$, and the torsion is the rate at which $\mathbf{N}$ turns toward $\mathbf{B}$, a rotation about the tangent.

::: example ex:cur-helix-frenet (The Frenet frame of a helix)
Take the helix by arc length from @ex:cur-arc-length-examples, $\boldsymbol{\beta}(s) = (r\cos(s/w), \, r\sin(s/w), \, cs/w)$ with $r > 0$ and $w = \sqrt{r^2 + c^2}$. Write $\theta = s/w$. Then
$$ \mathbf{T} = \tfrac{1}{w}(-r\sin\theta, \, r\cos\theta, \, c) , \qquad \mathbf{T}' = \tfrac{1}{w^2}(-r\cos\theta, \, -r\sin\theta, \, 0) . $$
So $\kappa = r/w^2 = r/(r^2 + c^2)$, and $\mathbf{N} = (-\cos\theta, -\sin\theta, 0)$ points from the curve to the axis, horizontally. The binormal is
$$ \mathbf{B} = \mathbf{T} \times \mathbf{N} = \tfrac{1}{w}(c\sin\theta, \, -c\cos\theta, \, r) , \qquad \mathbf{B}' = \tfrac{c}{w^2}(\cos\theta, \sin\theta, 0) = -\tfrac{c}{w^2}\mathbf{N} . $$
So $\tau = c/(r^2 + c^2)$. Both the curvature and the torsion are constant. For $c > 0$ the helix turns counterclockwise as it climbs, like a common screw, and its torsion is positive. For $c = 0$ the helix is a circle of radius $r$, with $\kappa = 1/r$ and $\tau = 0$. @fig:cur-helix-frenet shows the frame at three points.
:::

::: figure fig:cur-helix-frenet {fig=n2-helix-frenet width=0.7}
Two turns of the helix $(\cos t, \sin t, 0.25\,t)$ with its Frenet frame at three points. The tangent $\mathbf{T}$ follows the curve, the principal normal $\mathbf{N}$ points horizontally to the axis, and the binormal $\mathbf{B}$ is close to the direction of the axis. All the frames are congruent, since $\kappa$ and $\tau$ are constant.
:::

## Plane curves

The torsion measures how a curve leaves a plane. The next proposition makes this exact in one direction, and @exr:cur-planar-torsion asks for the other.

::: proposition prop:cur-torsion-zero-planar (Zero torsion gives a plane curve) {lean="none: the proof needs the second and third Frenet equations, which this library has not stated yet"}
Let $\boldsymbol{\beta}$ be a unit speed curve in $\mathbb{R}^3$ of class $C^3$ on an interval, with $\kappa > 0$ and $\tau = 0$ at each point. Then $\boldsymbol{\beta}$ lies in a plane.
:::

::: proof
Since $\mathbf{B}' = -\tau \mathbf{N} = \mathbf{0}$, the binormal is a constant vector $\mathbf{B}_0$ by @prop:zero-derivative-constant, applied to each coordinate. Fix a parameter $s_0$ and let $g(s) = (\boldsymbol{\beta}(s) - \boldsymbol{\beta}(s_0)) \cdot \mathbf{B}_0$. Then $g' = \mathbf{T} \cdot \mathbf{B}_0 = 0$, so $g$ is constant, and $g(s_0) = 0$. So each point $\boldsymbol{\beta}(s)$ lies in the plane through $\boldsymbol{\beta}(s_0)$ with the normal vector $\mathbf{B}_0$.
:::

For a curve with any parameter there is a formula like @eq:cur-curvature-space,
$$ \tau = \frac{(\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'') \cdot \boldsymbol{\gamma}'''}{\lVert \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \rVert^2} , $$ {#eq:cur-torsion-formula}
which @exr:cur-torsion-formula derives. The numerator is a determinant with the columns $\boldsymbol{\gamma}'$, $\boldsymbol{\gamma}''$, $\boldsymbol{\gamma}'''$. It is 0 when the three derivatives lie in a plane, so a curve that stays in a plane has torsion 0.

::: remark rem:cur-fundamental-theorem (Curvature and torsion determine the curve)
The Frenet equations @eq:cur-frenet are a linear system of differential equations for the frame. A theorem on such systems shows that for continuous functions $\kappa > 0$ and $\tau$ on an interval there is a unit speed curve with this curvature and torsion. Two such curves differ by a rotation followed by a translation. This is the fundamental theorem of the local theory of curves. In particular, a curve with constant $\kappa > 0$ and constant $\tau \ne 0$ is a helix.
:::

::: check chk:cur-frenet
1. For the helix $(\cos t, \sin t, t)$ find $\mathbf{T}$, $\mathbf{N}$, $\mathbf{B}$, $\kappa$ and $\tau$ at $t = 0$.
2. A unit speed curve has $\mathbf{N}' = -\kappa\mathbf{T}$ at each point. What is its torsion, and what can you say about its shape?
:::
