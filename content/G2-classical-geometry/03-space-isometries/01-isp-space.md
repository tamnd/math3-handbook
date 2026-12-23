---
title: Isometries of space
---

Turn a screw with a screwdriver. Each point of the screw goes round the axis and moves along it at the same time, and the screw does not change its shape. This motion has no counterpart in the plane. In this section we find all the isometries of space, and the screw motion is one of the new types.

An [isometry of space]{.idx} is a map $f \colon \mathbb{R}^3 \to \mathbb{R}^3$ with $|f(x) f(y)| = |xy|$ for all points $x$ and $y$, where $|xy| = \lVert x - y \rVert$. The definition is that of @def:ipl-isometry with $\mathbb{R}^3$ in place of $\mathbb{R}^2$. We write $E^3$ for $\mathbb{R}^3$ with this distance.

::: definition def:isp-orthogonal (Orthogonal groups of space)
$O(3)$ is the group of the orthogonal $3 \times 3$ matrices, and $SO(3)$ is its subgroup of the matrices with determinant $1$. $E(3)$ is the group of the isometries of space.
:::

::: lean def:isp-orthogonal
:::

An orthogonal matrix $A$ has $A^{\mathsf{T}} A = I$, so $(\det A)^2 = 1$ and $\det A = \pm 1$.

::: proposition prop:isp-affine (Isometries of space are affine)
A map $f \colon \mathbb{R}^3 \to \mathbb{R}^3$ is an isometry if and only if $f(x) = Ax + b$ for a matrix $A$ in $O(3)$ and a vector $b$. The pair $(A, b)$ is unique.
:::

::: proof
A map $x \mapsto Ax + b$ with $A$ orthogonal keeps distances, since $\lVert Ax - Ay \rVert = \lVert A(x - y) \rVert = \lVert x - y \rVert$.

Conversely, let $f$ be an isometry, let $b = f(0)$ and $g(x) = f(x) - b$. Then $g$ is an isometry with $g(0) = 0$, so $\lVert g(x) \rVert = \lVert x \rVert$ for each $x$. From
$$\lVert x - y \rVert^2 = \lVert x \rVert^2 - 2\, x \cdot y + \lVert y \rVert^2$$
and the same identity for $g(x)$ and $g(y)$ we get $g(x) \cdot g(y) = x \cdot y$. So $g(\mathbf{e}_1)$, $g(\mathbf{e}_2)$, $g(\mathbf{e}_3)$ are orthonormal. Let $A$ be the orthogonal matrix with these columns, and let $h = A^{\mathsf{T}} g$. Then $h$ keeps dot products and fixes each $\mathbf{e}_i$, so $h(x) \cdot \mathbf{e}_i = h(x) \cdot h(\mathbf{e}_i) = x \cdot \mathbf{e}_i$ for each $i$. The coordinates of $h(x)$ and $x$ agree, so $h(x) = x$ and $f(x) = Ax + b$. The vector $b$ is $f(0)$, and the columns of $A$ are $f(\mathbf{e}_i) - b$, so the pair is unique.
:::

::: lean prop:isp-affine
:::

So the rule $(A, b)(A', b') = (AA', Ab' + b)$ of Chapter 2 holds in space too, and $E(3)$ is the semidirect product of the translations and $O(3)$. An isometry is direct when $\det A = 1$ and opposite when $\det A = -1$, as in @def:ipl-direct.

## Reflections in planes

Let $\Pi$ be a plane, $P$ a point of $\Pi$ and $\mathbf{n}$ a unit normal vector of $\Pi$. The reflection in $\Pi$ is
$$\sigma_\Pi(x) = x - 2 \big( (x - P) \cdot \mathbf{n} \big) \mathbf{n}.$$
Its linear part is the Householder matrix $I - 2 \mathbf{n} \mathbf{n}^{\mathsf{T}}$ of A1 (@def:householder-reflection), with determinant $-1$. The proof of @prop:ipl-reflection-facts works word for word. The map $\sigma_\Pi$ is an opposite isometry, it fixes exactly the points of $\Pi$, and $\sigma_\Pi \sigma_\Pi = \mathrm{id}$. If $P \ne Q$, the points with $|xP| = |xQ|$ form a plane, the perpendicular bisector plane of $PQ$, and the reflection in it swaps $P$ and $Q$.

::: theorem thm:isp-four-reflections (Four reflections theorem) {lean="none: the proof is long and is left to a later pass"}
Each isometry of space is a product of at most four reflections in planes.
:::

::: proof
Let $f$ be an isometry, and let $p_0 = 0$, $p_1 = \mathbf{e}_1$, $p_2 = \mathbf{e}_2$, $p_3 = \mathbf{e}_3$. Let $g_0 = f$. For $k = 0, 1, 2, 3$ in turn, if $g_k(p_k) = p_k$ let $r_k = \mathrm{id}$. Otherwise let $r_k$ be the reflection in the perpendicular bisector plane of $g_k(p_k)$ and $p_k$. Let $g_{k+1} = r_k g_k$.

We show by induction that $g_{k+1}$ fixes $p_0, \ldots, p_k$. Suppose $g_k$ fixes $p_j$ for each $j < k$. Then $|p_j\, g_k(p_k)| = |g_k(p_j)\, g_k(p_k)| = |p_j p_k|$, so $p_j$ has the same distance from $g_k(p_k)$ and from $p_k$. It lies on the mirror of $r_k$, and $r_k$ fixes it. Also $r_k$ moves $g_k(p_k)$ to $p_k$. So $g_{k+1}$ fixes $p_0, \ldots, p_k$.

Now $g_4 = r_3 r_2 r_1 r_0 f$ fixes $0$ and the three basis vectors. By @prop:isp-affine it is $x \mapsto Ax + b$ with $b = g_4(0) = 0$ and $A \mathbf{e}_i = \mathbf{e}_i$, so it is the identity. Hence $f = r_0 r_1 r_2 r_3$.
:::

The proof shows that four reflections are enough because four points not in one plane fix an isometry. Two isometries that agree on such four points are equal, and the proof is the same.

A product of $k$ reflections has determinant $(-1)^k$. So a direct isometry is a product of $0$, $2$ or $4$ reflections, and an opposite one of $1$ or $3$. @sec:isp-rotations shows that some direct isometries need all four.

## The types of isometries

Let $\ell$ be a line with a unit direction vector $\mathbf{u}$, and let $P$ be a point of $\ell$. The [rotation about the line]{.idx} $\ell$ by the angle $\theta$ fixes each point of $\ell$. In each plane perpendicular to $\ell$ it turns the points by $\theta$ about the point where the plane meets $\ell$, counterclockwise as seen from the tip of $\mathbf{u}$. In an orthonormal basis $\mathbf{v}, \mathbf{w}, \mathbf{u}$ with $\mathbf{v} \times \mathbf{w} = \mathbf{u}$, it is $x \mapsto P + R_{\mathbf{u}, \theta}(x - P)$, where the linear map $R_{\mathbf{u}, \theta}$ has the matrix
$$\begin{pmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{pmatrix}.$$
This matrix is orthogonal with determinant $1$, and we also write $R_{\mathbf{u}, \theta}$ for the matrix of the same map in the standard basis. The rotation by $\theta$ about $\mathbf{u}$ is the rotation by $-\theta$ about $-\mathbf{u}$.

::: definition def:isp-screw (Screw motion)
A **screw motion** is a rotation about a line $\ell$ by an angle $\theta \ne 0$, followed by a translation by a vector $\mathbf{t} \ne 0$ parallel to $\ell$. The line $\ell$ is its axis.
:::

::: lean def:isp-screw
:::

::: definition def:isp-rotary-reflection (Rotary reflection)
A **rotary reflection** is a rotation about a line $\ell$ by an angle $\theta \ne 0$, followed by the reflection in a plane $\Pi$ perpendicular to $\ell$. The rotary reflection with $\theta = \pi$ is the **point reflection** in the point $C$ where $\ell$ meets $\Pi$, the map $x \mapsto 2C - x$.
:::

::: lean def:isp-rotary-reflection
:::

In the second definition the two maps commute, and so do the rotation and the translation in the first. For the point reflection, take $C = 0$ and $\ell$ the $z$-axis: the rotation by $\pi$ is $(x, y, z) \mapsto (-x, -y, z)$, and then the reflection in the $xy$-plane gives $(-x, -y, -z)$.

A [glide reflection]{.idx sub="in space"} of space is the reflection in a plane $\Pi$ followed by a translation by a vector $\mathbf{t} \ne 0$ parallel to $\Pi$. @fig:isp-screw shows a screw motion and its powers. The figure turns by $\theta$ and climbs by $\mathbf{t}$ at each step, so its corners lie on helices around the axis.

::: figure fig:isp-screw {fig=g2-isp-screw width=0.5}
A triangle and its images under the powers $s, s^2, \ldots, s^6$ of a screw motion $s$. Here $s$ turns by $\pi/3$ about the vertical axis $\ell$ and climbs by a fixed step. The grey curve is the helix of one vertex.
:::

@thm:isp-classification at the end of the next section shows that the list is complete. A direct isometry of space is the identity, a translation, a rotation or a screw motion. An opposite isometry is a reflection, a glide reflection or a rotary reflection.

::: check chk:isp-space
1. Find the reflection in the plane $x + y + z = 3$ as a formula.
2. Is $(x, y, z) \mapsto (y, x, z)$ direct or opposite? Name it.
3. Find the point reflection in $C = (1, 2, 3)$, and write it as a rotary reflection.
:::
