---
title: Isometries of space
---

An isometry of space keeps all distances. In this section we show that it is an orthogonal matrix followed by a translation. Then we write it as a product of reflections in planes, and we name the seven kinds of isometry.

We give $\mathbb{R}^3$ the distance $|x - y|$, where $|v| = \sqrt{\langle v, v \rangle}$. An [[isometry]] of $\mathbb{R}^3$ is a map $f : \mathbb{R}^3 \to \mathbb{R}^3$ with $|f(x) - f(y)| = |x - y|$ for all $x$ and $y$. We write $e_1, e_2, e_3$ for the standard basis.

## Isometries are affine

::: theorem thm:isp-affine (Isometries of space are affine)
Each isometry $f$ of $\mathbb{R}^3$ has the form $f(x) = Ax + b$ with a unique orthogonal matrix $A$ and a unique vector $b$. Conversely, each map of this form is an isometry.
:::

::: proof
Let $b = f(0)$ and $g(x) = f(x) - b$. Then $g$ is an isometry with $g(0) = 0$, so $|g(x)| = |x|$ for each $x$. From $|g(x) - g(y)| = |x - y|$ we get
$$\langle g(x), g(y) \rangle = \tfrac12 \big( |g(x)|^2 + |g(y)|^2 - |g(x) - g(y)|^2 \big) = \langle x, y \rangle .$$
So $g$ keeps inner products. The vectors $g(e_1), g(e_2), g(e_3)$ are then orthonormal, and the matrix $A$ with these columns is orthogonal. For each $x$ and each $i$,
$$\langle g(x), A e_i \rangle = \langle g(x), g(e_i) \rangle = \langle x, e_i \rangle = \langle Ax, A e_i \rangle .$$
The vectors $A e_i$ form a basis, so $g(x) = Ax$ and $f(x) = Ax + b$. The vector $b = f(0)$ and the columns $A e_i = f(e_i) - b$ are fixed by $f$, which gives uniqueness. Conversely, $|Ax - Ay| = |A(x - y)| = |x - y|$ for an orthogonal $A$.
:::

The matrix $A$ is the linear part of $f$. Since $\det A = \pm 1$, there are two kinds of isometry. We call $f$ direct if $\det A = 1$ and opposite if $\det A = -1$. The isometries form a group under composition. The linear part of $f \circ g$ is the product of the linear parts, so the direct isometries form a subgroup of index $2$.

## Rotations about an axis

Let $u$ be a unit vector and $\theta$ an angle. Choose a unit vector $v$ orthogonal to $u$ and let $w = u \times v$. Then $(u, v, w)$ is an orthonormal basis with $\det(u, v, w) = 1$.

::: definition def:isp-rotation (Rotation about an axis)
The rotation $R_{u, \theta}$ is the linear map with
$$R_{u,\theta}\, u = u, \qquad R_{u,\theta}\, v = \cos\theta\, v + \sin\theta\, w, \qquad R_{u,\theta}\, w = -\sin\theta\, v + \cos\theta\, w .$$
For a point $p$, the rotation about the line $\ell = p + \mathbb{R} u$ by $\theta$ is the map $x \mapsto p + R_{u,\theta}(x - p)$. The line $\ell$ is its **axis of rotation**, and $\theta$ is its angle.
:::

The map $R_{u,\theta}$ fixes the axis and turns the plane $u^\perp$ by $\theta$. Seen from the tip of $u$, the turn is counterclockwise. The map does not depend on the choice of $v$, since two rotations of the plane $u^\perp$ commute. In the basis $(u, v, w)$ its matrix is
$$\begin{bmatrix} 1 & 0 & 0 \\ 0 & \cos\theta & -\sin\theta \\ 0 & \sin\theta & \cos\theta \end{bmatrix},$$
which is orthogonal with determinant $1$. Replacing $u$ by $-u$ replaces $w$ by $-w$, so $R_{-u, \theta} = R_{u, -\theta}$. Thus each rotation other than $I$ has an angle in $(0, \pi]$ about one of the two directions of its axis. The rotation $R_{u, \pi}$ is the half turn about $u$.

## Reflections in planes

A plane is a set $\Pi = \{ x : \langle x, n \rangle = c \}$ with a unit normal $n$ and a number $c$. The reflection in $\Pi$ is
$$\sigma_\Pi(x) = x - 2 \big(\langle x, n \rangle - c\big)\, n .$$
It fixes each point of $\Pi$, and $\sigma_\Pi \circ \sigma_\Pi$ is the identity. Its linear part is the [[householder-reflection]] $I - 2 n n^{\mathsf{T}}$ of @def:householder-reflection, with determinant $-1$, so $\sigma_\Pi$ is an opposite isometry.

::: lemma lem:isp-swap (The plane that swaps two points)
Let $x \ne y$ be points of $\mathbb{R}^3$. The points $z$ with $|z - x| = |z - y|$ form a plane $\Pi$, and $\sigma_\Pi$ swaps $x$ and $y$.
:::

::: proof
The equation $|z - x|^2 = |z - y|^2$ says $2 \langle z, y - x \rangle = |y|^2 - |x|^2$. With $n = (y - x)/|y - x|$ this is a plane $\langle z, n \rangle = c$. The midpoint $m = (x + y)/2$ lies on it, and $x = m - t n$, $y = m + t n$ with $t = |y - x|/2$. The reflection maps $m + s n$ to $m - s n$ for each $s$, so it swaps $x$ and $y$.
:::

::: theorem thm:isp-four-reflections (Four reflections)
Each isometry of $\mathbb{R}^3$ is a product of at most four reflections in planes. A direct isometry is a product of an even number of them, and an opposite isometry of an odd number.
:::

::: proof
Let $f$ be an isometry. If $f(0) \ne 0$, let $\sigma_0$ be the reflection that swaps $f(0)$ and $0$ (@lem:isp-swap), and let $g = \sigma_0 \circ f$. Otherwise let $g = f$. Then $g$ fixes $0$, so $g(x) = Ax$ with $A$ orthogonal, by @thm:isp-affine. The matrix $A$ maps the unit sphere to itself. By @thm:sph-three-reflections, its restriction to the sphere is a product of at most three reflections in great circles. The reflection in the great circle with the pole $n$ is the restriction of the reflection in the plane $\langle x, n \rangle = 0$. A linear map is fixed by its values on the sphere, so $A$ is a product of at most three reflections in planes through $0$. Then $f = \sigma_0 \circ g$ is a product of at most four. A product of $k$ reflections has a linear part with determinant $(-1)^k$, which gives the parity.
:::

Two reflections in parallel planes give a translation. Let $\Pi_1$ be the plane $\langle x, n \rangle = 0$ and $\Pi_2$ the plane $\langle x, n \rangle = d$. Then $\langle \sigma_{\Pi_1}(x), n \rangle = -\langle x, n \rangle$, and
$$\sigma_{\Pi_2}(\sigma_{\Pi_1}(x)) = x - 2 \langle x, n \rangle n - 2\big(-\langle x, n \rangle - d\big) n = x + 2 d n .$$
So the translation by a vector $t$ is the product of the reflections in two planes orthogonal to $t$ at the distance $|t|/2$. Two reflections in planes that meet give a rotation, as @sec:isp-rotations shows.

## Seven kinds of isometry

Chapter 2 shows that the plane has five kinds of isometry: the identity, translations, rotations, reflections and glide reflections. Space has room for two more.

::: definition def:isp-screw (Screw motion)
A **screw motion** is a rotation about a line $\ell$ by an angle $\theta$ that is not a multiple of $2\pi$, followed by a translation by a nonzero vector parallel to $\ell$.
:::

The rotation and the translation commute, so their order does not matter. A screw motion moves each point along a helix about the axis, as in @fig:isp-screw, and it has no fixed point. A glide reflection is defined as in the plane: a reflection in a plane $\Pi$ followed by a translation by a nonzero vector parallel to $\Pi$.

::: figure fig:isp-screw {fig=g2-isp-screw width=0.45}
A screw motion $x \mapsto Ax + b$, with $A$ the turn by $2\pi/3$ about the axis $\ell$ and $b$ a vector along $\ell$. The lower triangle moves to the upper one, and its corner $x$ moves along a helix.
:::

::: definition def:isp-rotary-reflection (Rotary reflection)
Let $\ell$ be a line, $p$ a point of $\ell$, and $\Pi$ the plane through $p$ orthogonal to $\ell$. A **rotary reflection** is a rotation about $\ell$ by an angle $\theta$ that is not a multiple of $2\pi$, followed by the reflection in $\Pi$. For $\theta = \pi$ it is the map $x \mapsto 2p - x$, the **point reflection** in $p$.
:::

Take $p = 0$ and $\ell$ the $x_3$ axis. The rotation by $\pi$ maps $(x_1, x_2, x_3)$ to $(-x_1, -x_2, x_3)$, and the reflection then gives $(-x_1, -x_2, -x_3)$. This is the claim for $\theta = \pi$. A rotary reflection fixes $p$ and no other point. A fixed point $x$ would have its component along $\ell$ reversed, so this component is $0$. Its component in $\Pi$ would be turned by $\theta$ and fixed, so it is $0$ too.

The table lists the seven kinds. The last column gives the least number of reflections in planes whose product is an isometry of this kind.

| Kind | Linear part | Fixed points | Reflections |
| --- | --- | --- | --- |
| identity | $I$ | all of space | 0 |
| translation | $I$ | none | 2 |
| rotation | $\det = 1$, not $I$ | a line | 2 |
| screw motion | $\det = 1$, not $I$ | none | 4 |
| reflection | $\det = -1$ | a plane | 1 |
| glide reflection | $\det = -1$ | none | 3 |
| rotary reflection | $\det = -1$ | a point | 3 |

A rotation needs two reflections by @prop:isp-two-reflections in the next section. A glide reflection and a rotary reflection are a reflection followed by a translation or a rotation, so they need at most three, and one is too few since they are not reflections. @exr:isp-screw-four shows that a screw motion needs four. @thm:isp-classification proves that each isometry is of one of the seven kinds.

::: check chk:isp-space
1. Is the map $x \mapsto -x$ direct or opposite? Of which kind is it?
2. Write the translation by $(0, 0, 2)$ as a product of two reflections in planes.
3. Let $f$ be the quarter turn about the $x_3$ axis followed by the translation by $(0, 0, 1)$. Of which kind is $f$, and what is $f(1, 0, 0)$?
:::
