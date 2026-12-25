---
title: Rotations of space
---

Hold a ball with its centre fixed, turn it about one direction, and then about a second direction. The ball ends up turned about a single third direction. The composite of two rotations about lines through $0$ is a rotation about a line through $0$, and in this section we prove it. The tool is an eigenvector of an orthogonal matrix.

::: theorem thm:isp-euler (Euler's rotation theorem) {lean="none: the proof is long and is left to a later pass"}
Each matrix $A$ in $SO(3)$ is a rotation $R_{\mathbf{u}, \theta}$ about a line through $0$, with a unit vector $\mathbf{u}$ and an angle $\theta$ with $0 \le \theta \le \pi$. If $A \ne I$, the vectors that $A$ fixes are exactly the multiples of $\mathbf{u}$.
:::

::: proof
We first find a fixed vector. Since $A^{\mathsf{T}} A = I$,
$$A - I = A (I - A^{\mathsf{T}}) = A (I - A)^{\mathsf{T}}.$$
Take determinants, with $\det A = 1$: $\det(A - I) = \det(I - A) = (-1)^3 \det(A - I)$. So $\det(A - I) = 0$, and there is a unit vector $\mathbf{u}$ with $A\mathbf{u} = \mathbf{u}$.

The plane $\mathbf{u}^\perp$ of the vectors perpendicular to $\mathbf{u}$ is mapped into itself: if $x \cdot \mathbf{u} = 0$ then $Ax \cdot \mathbf{u} = Ax \cdot A\mathbf{u} = x \cdot \mathbf{u} = 0$. Choose an orthonormal basis $\mathbf{v}, \mathbf{w}$ of $\mathbf{u}^\perp$ with $\mathbf{v} \times \mathbf{w} = \mathbf{u}$. In the basis $\mathbf{v}, \mathbf{w}, \mathbf{u}$ the matrix of $A$ is
$$\begin{pmatrix} B & 0 \\ 0 & 1 \end{pmatrix},$$
where $B$ is an orthogonal $2 \times 2$ matrix with $\det B = \det A = 1$. By @prop:ipl-o2, $B$ is a rotation matrix $R_\theta$, so $A = R_{\mathbf{u}, \theta}$. If $\theta$ is in $(\pi, 2\pi)$, replace $\mathbf{u}$ by $-\mathbf{u}$ and $\theta$ by $2\pi - \theta$. This gives $0 \le \theta \le \pi$.

If $A \ne I$ then $\theta \ne 0$, so $R_\theta - I$ is invertible and $A$ fixes no nonzero vector of $\mathbf{u}^\perp$. A fixed vector $a\mathbf{u} + x$ with $x$ in $\mathbf{u}^\perp$ has $Ax = x$, so $x = 0$.
:::

::: definition def:isp-axis (Axis and angle)
For $A \ne I$ in $SO(3)$, the line $\mathbb{R}\mathbf{u}$ of @thm:isp-euler is the **axis of rotation** of $A$, and $\theta$ is its angle.
:::

::: lean def:isp-axis
:::

@fig:isp-euler shows a rotation of this kind. The proof has a second consequence. In odd dimension the same determinant trick finds the eigenvalue $1$, so a rotation of $\mathbb{R}^3$ always fixes a line. In $\mathbb{R}^2$ and $\mathbb{R}^4$ it can fix only $0$.

::: figure fig:isp-euler {fig=g2-isp-euler width=0.55}
A rotation of space about the axis $\mathbb{R}\mathbf{u}$. The plane perpendicular to $\mathbf{u}$ turns in itself by the angle $\theta$, and a point $x$ moves on a circle about the axis to $Ax$.
:::

## The axis and the angle from the matrix

::: proposition prop:isp-trace-angle (The angle from the trace)
Let $A = R_{\mathbf{u}, \theta}$ be in $SO(3)$. Then
$$\operatorname{tr} A = 1 + 2 \cos\theta,$$
and the axis is the null space of $A - I$ when $A \ne I$. Also
$$(a_{32} - a_{23},\; a_{13} - a_{31},\; a_{21} - a_{12}) = 2 \sin\theta \; \mathbf{u}.$$
:::

::: proof
The trace does not change under a change of basis (@prop:similar-trace), and in the basis $\mathbf{v}, \mathbf{w}, \mathbf{u}$ the diagonal is $\cos\theta$, $\cos\theta$, $1$. The null space of $A - I$ is the line of fixed vectors, by @thm:isp-euler. For the last formula, let $K$ be the matrix of the map $x \mapsto \mathbf{u} \times x$. In the basis $\mathbf{v}, \mathbf{w}, \mathbf{u}$ we have $\mathbf{u} \times \mathbf{v} = \mathbf{w}$ and $\mathbf{u} \times \mathbf{w} = -\mathbf{v}$, so $A - A^{\mathsf{T}} = 2 \sin\theta \, K$ there. Both sides are matrices of linear maps, and the cross product is the same in each orthonormal basis with $\mathbf{v} \times \mathbf{w} = \mathbf{u}$. So $A - A^{\mathsf{T}} = 2\sin\theta\, K$ in the standard basis too. In the standard basis
$$K = \begin{pmatrix} 0 & -u_3 & u_2 \\ u_3 & 0 & -u_1 \\ -u_2 & u_1 & 0 \end{pmatrix},$$
and the entries below the diagonal give the formula.
:::

::: lean prop:isp-trace-angle
:::

When $0 < \theta < \pi$ the last formula gives $\mathbf{u}$ with its sign. When $\theta = \pi$ it gives $0$, but then $A = 2\mathbf{u}\mathbf{u}^{\mathsf{T}} - I$, and each nonzero column of $A + I$ is a multiple of $\mathbf{u}$.

::: example ex:isp-cyclic
The permutation matrix
$$C = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}$$
maps $\mathbf{e}_1 \mapsto \mathbf{e}_2 \mapsto \mathbf{e}_3 \mapsto \mathbf{e}_1$. Its trace is $0$, so $\cos\theta = -1/2$ and $\theta = 2\pi/3$. The vector of the proposition is $(1, 1, 1)$, so the axis is the line through $(1, 1, 1)$, and seen from that point the rotation turns counterclockwise by $2\pi/3$.
:::

The rotation with a given axis and angle has a closed formula.

::: theorem thm:isp-rodrigues (Rodrigues's formula)
Let $\mathbf{u}$ be a unit vector. The rotation by $\theta$ about $\mathbf{u}$ is
$$R_{\mathbf{u}, \theta}\, x = \cos\theta \; x + \sin\theta \; (\mathbf{u} \times x) + (1 - \cos\theta)(\mathbf{u} \cdot x)\, \mathbf{u}.$$
As a matrix, $R_{\mathbf{u}, \theta} = I + \sin\theta \, K + (1 - \cos\theta) K^2$, with $K$ as in @prop:isp-trace-angle.
:::

::: proof
Write $x = (\mathbf{u} \cdot x)\mathbf{u} + x_\perp$ with $x_\perp$ in $\mathbf{u}^\perp$. The rotation fixes the first part. In the plane $\mathbf{u}^\perp$ the vector $\mathbf{u} \times x_\perp$ is $x_\perp$ turned by $\pi/2$ in the positive sense, since $\mathbf{u} \times \mathbf{v} = \mathbf{w}$ and $\mathbf{u} \times \mathbf{w} = -\mathbf{v}$. So the rotation maps $x_\perp$ to $\cos\theta \, x_\perp + \sin\theta \, (\mathbf{u} \times x_\perp)$. Now use $x_\perp = x - (\mathbf{u} \cdot x)\mathbf{u}$ and $\mathbf{u} \times x_\perp = \mathbf{u} \times x$. For the matrix form, $K^2 x = \mathbf{u} \times (\mathbf{u} \times x) = (\mathbf{u} \cdot x)\mathbf{u} - x$.
:::

::: lean thm:isp-rodrigues
:::

## Rotations from reflections

::: proposition prop:isp-two-reflections (Two reflections in planes) {lean="none: the proof is long and is left to a later pass"}
Let $\Pi_1$ and $\Pi_2$ be planes. If they meet in a line $\ell$ at the angle $\varphi$, then $\sigma_{\Pi_2} \sigma_{\Pi_1}$ is the rotation about $\ell$ by $2\varphi$. If they are parallel, it is the translation by twice the vector from $\Pi_1$ to $\Pi_2$.
:::

::: proof
For meeting planes, put a point of $\ell$ at $0$ and take the basis $\mathbf{v}, \mathbf{w}, \mathbf{u}$ with $\mathbf{u}$ along $\ell$. Both reflections fix $\mathbf{u}$, and each maps $\mathbf{u}^\perp$ to itself. On $\mathbf{u}^\perp$ they are the reflections in the lines where the planes meet $\mathbf{u}^\perp$, and these lines meet at the angle $\varphi$. By @prop:ipl-two-reflections their product is the rotation of $\mathbf{u}^\perp$ by $2\varphi$. For parallel planes, take $\mathbf{n}$ normal to both. The two reflections change only the coordinate along $\mathbf{n}$, and on that line they are reflections in two points at distance $d$. Their product is the shift by $2d$.
:::

So each rotation is a product of two reflections, in any two planes through its axis at the angle of half its angle. This explains the fact of the opening. Let $A$ and $A'$ be rotations about axes through $0$, and let $\Pi$ be a plane that contains both axes. Write $A' = \sigma_\Pi \sigma_{\Pi_1}$ and $A = \sigma_{\Pi_2} \sigma_\Pi$, with $\Pi_1$ through the axis of $A'$ and $\Pi_2$ through the axis of $A$. Then $AA' = \sigma_{\Pi_2} \sigma_\Pi \sigma_\Pi \sigma_{\Pi_1} = \sigma_{\Pi_2} \sigma_{\Pi_1}$. The planes $\Pi_1$ and $\Pi_2$ pass through $0$, so $AA'$ is a rotation about their common line.

## The classification

::: theorem thm:isp-classification (Classification of isometries of space) {lean="none: the proof is long and is left to a later pass"}
Each direct isometry of space is the identity, a translation, a rotation about a line or a screw motion. Each opposite isometry is a reflection in a plane, a glide reflection or a rotary reflection.
:::

::: proof
Let $f(x) = Ax + b$. First let $A$ be direct. If $A = I$, then $f$ is the identity or a translation. Otherwise $A = R_{\mathbf{u}, \theta}$ with $\theta \ne 0$ by @thm:isp-euler. Write $b = t\mathbf{u} + b_\perp$ with $b_\perp$ in $\mathbf{u}^\perp$. On $\mathbf{u}^\perp$ the map $I - A$ is invertible, so there is $c$ in $\mathbf{u}^\perp$ with $c - Ac = b_\perp$. Then
$$f(x) = A(x - c) + c + t\mathbf{u}.$$
The map $x \mapsto A(x - c) + c$ is the rotation about the line through $c$ in the direction $\mathbf{u}$. If $t = 0$ this is $f$; if $t \ne 0$, then $f$ is this rotation followed by the translation by $t\mathbf{u}$ along the axis, a screw motion.

Now let $A$ be opposite. Then $-A$ is in $SO(3)$, so $-A = R_{\mathbf{u}, \alpha}$ by @thm:isp-euler, and $A = R_{\mathbf{u}, \alpha + \pi} M$, where $M$ is the reflection matrix $I - 2\mathbf{u}\mathbf{u}^{\mathsf{T}}$ in the plane $\mathbf{u}^\perp$. Let $\theta = \alpha + \pi$. If $\theta \equiv 0$, then $A = M$ fixes the plane $\mathbf{u}^\perp$. Write $b = t\mathbf{u} + b_\perp$. The map $x \mapsto Mx + t\mathbf{u}$ is the reflection in the plane $\mathbf{u} \cdot x = t/2$, so $f$ is a reflection if $b_\perp = 0$ and a glide reflection otherwise. If $\theta \not\equiv 0$, the eigenvalues of $A$ are $-1$ and $e^{\pm i\theta}$, so $I - A$ is invertible, and $f$ has a unique fixed point $c$ with $c - Ac = b$. Then $f(x) = A(x - c) + c$ is the rotation by $\theta$ about the line through $c$ in the direction $\mathbf{u}$, followed by the reflection in the plane through $c$ perpendicular to it.
:::

The theorem gives the number of reflections that each type needs. By @prop:isp-two-reflections a product of two reflections is a rotation or a translation. A screw motion fixes no point and is not a translation, so it needs four reflections. A glide reflection and a rotary reflection are not reflections, so they need three.

::: check chk:isp-rotations
1. Find the axis and the angle of the matrix with rows $(0, -1, 0)$, $(1, 0, 0)$, $(0, 0, 1)$.
2. A matrix in $SO(3)$ has trace $-1$. What is its angle, and what is its square?
3. Is the map $(x, y, z) \mapsto (-y, x, z + 1)$ a rotation or a screw motion?
:::
