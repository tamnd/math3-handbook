---
title: Isometries as affine maps
---

The maps $x \mapsto Ax + b$, with a matrix $A$ and a vector $b$, are the affine maps of the plane; Chapter 5 studies them. We now show that each isometry is such a map, with an orthogonal matrix $A$.

::: theorem thm:ipl-affine (Isometries are affine)
A map $f \colon \mathbb{R}^2 \to \mathbb{R}^2$ is an isometry exactly when $f(x) = Ax + b$ for an [[orthogonal-matrix]] $A$ and a vector $b$. The pair $(A, b)$ is unique: $b = f(O)$, and the columns of $A$ are $f(1, 0) - b$ and $f(0, 1) - b$.
:::

::: proof
If $A$ is orthogonal, then $\lVert (Ax + b) - (Ay + b) \rVert = \lVert A(x - y) \rVert = \lVert x - y \rVert$, so $x \mapsto Ax + b$ is an isometry.

Conversely, let $f$ be an isometry, let $b = f(O)$ and $g(x) = f(x) - b$. Then $g$ is an isometry with $g(O) = O$, so $\lVert g(x) \rVert = \lVert x \rVert$ for each $x$. From
$$\lVert g(x) - g(y) \rVert^2 = \lVert g(x) \rVert^2 - 2\, g(x) \cdot g(y) + \lVert g(y) \rVert^2$$
and the same equation without $g$, we get $g(x) \cdot g(y) = x \cdot y$. Let $\mathbf{e}_1 = (1, 0)$ and $\mathbf{e}_2 = (0, 1)$. The vectors $g(\mathbf{e}_1)$ and $g(\mathbf{e}_2)$ are orthonormal, so the matrix $A$ with these columns is orthogonal. The coordinates of $g(x)$ in this basis are $g(x) \cdot g(\mathbf{e}_i) = x \cdot \mathbf{e}_i = x_i$. So $g(x) = x_1 g(\mathbf{e}_1) + x_2 g(\mathbf{e}_2) = Ax$, and $f(x) = Ax + b$. The formulas for $b$ and the columns show that the pair is unique.
:::

::: lean thm:ipl-affine
:::

In the proof the dot product did the work. Stanisław Mazur and Stanisław Ulam proved in 1932 that an isometry of one real normed space onto another is affine, with no dot product at all [@mazurulam1932].

::: definition def:ipl-orthogonal-group (Orthogonal groups)
The **orthogonal group** $O(2)$ is the set of the orthogonal $2 \times 2$ matrices, with the product of matrices. The **special orthogonal group** $SO(2)$ is its subgroup of the matrices with determinant $1$.
:::

::: lean def:ipl-orthogonal-group
:::

These are groups: the product of two orthogonal matrices is orthogonal, and the inverse of $A$ is $A^{\mathsf{T}}$. Since $\det(A^{\mathsf{T}} A) = 1$, the determinant of an orthogonal matrix is $1$ or $-1$. For an angle $\varphi$ let
$$S_\varphi = \begin{pmatrix} \cos 2\varphi & \sin 2\varphi \\ \sin 2\varphi & -\cos 2\varphi \end{pmatrix}.$$

::: proposition prop:ipl-o2 (The elements of O(2))
Each element of $SO(2)$ is a rotation matrix $R_\theta$. Each element of $O(2)$ with determinant $-1$ is a matrix $S_\varphi$, and $x \mapsto S_\varphi x$ is the reflection in the line through $O$ with the direction $(\cos\varphi, \sin\varphi)$.
:::

::: proof
The first column of an orthogonal matrix $A$ is a unit vector $(\cos\theta, \sin\theta)$. The second column is a unit vector perpendicular to it, so it is $(-\sin\theta, \cos\theta)$ or $(\sin\theta, -\cos\theta)$. In the first case $A = R_\theta$ and $\det A = 1$. In the second case $\det A = -1$ and $A = S_\varphi$ with $\varphi = \theta/2$. Let $\mathbf{u} = (\cos\varphi, \sin\varphi)$ and $\mathbf{n} = (-\sin\varphi, \cos\varphi)$. The double angle formulas give $S_\varphi \mathbf{u} = \mathbf{u}$ and $S_\varphi \mathbf{n} = -\mathbf{n}$. The reflection in the line through $O$ with the direction $\mathbf{u}$ does the same to $\mathbf{u}$ and $\mathbf{n}$, so the two linear maps agree.
:::

::: lean prop:ipl-o2
:::

::: definition def:ipl-euclidean-group (Euclidean group)
The **Euclidean group** $E(2)$ is the set of the isometries of the plane, with composition as the product.
:::

::: lean def:ipl-euclidean-group
:::

By @thm:ipl-three-reflections each isometry has an inverse that is an isometry, so $E(2)$ is a group. With @thm:ipl-affine we write an element of $E(2)$ as a pair $(A, b)$. The composite of $x \mapsto A'x + b'$ and then $x \mapsto Ax + b$ is $x \mapsto AA'x + (Ab' + b)$, so
$$(A, b)(A', b') = (AA', Ab' + b).$$
This is the rule of the [[semidirect-product]] of A3.

::: proposition prop:ipl-semidirect (E(2) as a semidirect product) {lean="none: this library has not stated it yet"}
The translations form a normal subgroup $T$ of $E(2)$, isomorphic to $\mathbb{R}^2$. The isometries that fix $O$ form a subgroup isomorphic to $O(2)$. The group $E(2)$ is the semidirect product $\mathbb{R}^2 \rtimes O(2)$, in which $A$ acts on $\mathbb{R}^2$ by $\mathbf{v} \mapsto A\mathbf{v}$.
:::

::: proof
The map $(A, b) \mapsto A$ is a homomorphism from $E(2)$ onto $O(2)$, by the product rule. Its kernel is the set of the pairs $(I, b)$, the translations, so $T$ is normal. The pairs $(A, 0)$ form a subgroup that meets $T$ only in the identity. Each pair is a product $(A, b) = (I, b)(A, 0)$. By @thm:sdp-internal-semidirect, $E(2)$ is the semidirect product of $T$ by this subgroup, with the action $(A, 0)(I, \mathbf{v})(A, 0)^{-1} = (I, A\mathbf{v})$.
:::

The determinant of $A$ splits the isometries into two kinds.

::: definition def:ipl-direct (Direct and opposite isometries)
An isometry $x \mapsto Ax + b$ is a **direct isometry** when $\det A = 1$, and an **opposite isometry** when $\det A = -1$.
:::

::: lean def:ipl-direct
:::

A translation and a rotation are direct. A reflection is opposite: in the proof of @prop:ipl-reflection-facts its linear part is a Householder matrix $I - 2\mathbf{n}\mathbf{n}^{\mathsf{T}}$, with determinant $-1$. A direct isometry keeps the orientation of each triangle, and an opposite isometry reverses it, as in @fig:ipl-opening.

::: corollary cor:ipl-orientation (Counting reflections) {lean="none: this library has not stated it yet"}
A product of $k$ reflections is direct when $k$ is even and opposite when $k$ is odd. So no isometry is both a product of an even and of an odd number of reflections.
:::

::: proof
The map $(A, b) \mapsto \det A$ is a homomorphism from $E(2)$ onto $\{1, -1\}$, and it sends each reflection to $-1$.
:::

In particular, a reflection is never a product of two reflections, and a rotation is never a product of one or three.

::: check chk:ipl-affine
1. Write the rotation $\rho_{P, \pi/2}$ about $P = (1, 2)$ as $x \mapsto Ax + b$.
2. Is the matrix with rows $(3/5, 4/5)$ and $(4/5, -3/5)$ in $SO(2)$? If not, find its mirror line.
3. Compute the product $(R_{\pi/2}, (1, 0))(I, (0, 1))$ in $E(2)$.
:::
