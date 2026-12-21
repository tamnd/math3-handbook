---
title: Rigid motions
---

A bent wire looks the same wherever we put it on the table and however we turn it. So the curvature and the torsion, which describe its shape, should not change when the curve is moved. This section makes the moves precise and checks the claim. It also finds the one exception: a mirror keeps the curvature but changes the sign of the torsion, as a mirror turns a right-handed screw into a left-handed one.

## Rigid motions of space

S12 called a map of the plane a rigid motion when it keeps the distance between every two points (@def:mov-rigid). The same definition works in space: a map $M : \mathbb{R}^3 \to \mathbb{R}^3$ is a rigid motion when $\lVert M(\mathbf{x}) - M(\mathbf{y}) \rVert = \lVert \mathbf{x} - \mathbf{y} \rVert$ for all $\mathbf{x}, \mathbf{y}$. Rotations, translations and reflections in planes are rigid motions, and so is every composition of them.

::: proposition prop:scv-rigid-form (The form of a rigid motion)
A map $M : \mathbb{R}^3 \to \mathbb{R}^3$ is a rigid motion if and only if $M(\mathbf{x}) = Q\mathbf{x} + \mathbf{b}$ for an orthogonal matrix $Q$ and a vector $\mathbf{b}$. The matrix $Q$ and the vector $\mathbf{b}$ are unique.
:::

::: proof
If $M(\mathbf{x}) = Q\mathbf{x} + \mathbf{b}$, then $M(\mathbf{x}) - M(\mathbf{y}) = Q(\mathbf{x} - \mathbf{y})$, and $Q$ keeps lengths by @prop:orthogonal-matrix.

Conversely, let $M$ be a rigid motion, let $\mathbf{b} = M(\mathbf{0})$ and $F(\mathbf{x}) = M(\mathbf{x}) - \mathbf{b}$. Then $F$ keeps distances and $F(\mathbf{0}) = \mathbf{0}$, so $\lVert F(\mathbf{x}) \rVert = \lVert \mathbf{x} \rVert$. We expand $\lVert F(\mathbf{x}) - F(\mathbf{y}) \rVert^2 = \lVert \mathbf{x} - \mathbf{y} \rVert^2$ on both sides and cancel the squared lengths, and we get $F(\mathbf{x}) \cdot F(\mathbf{y}) = \mathbf{x} \cdot \mathbf{y}$. So the vectors $\mathbf{f}_i = F(\mathbf{e}_i)$ of the standard basis form an orthonormal basis, and the matrix $Q$ with the columns $\mathbf{f}_1, \mathbf{f}_2, \mathbf{f}_3$ is orthogonal. For every $\mathbf{x}$, the coordinates of $F(\mathbf{x})$ in this basis are $F(\mathbf{x}) \cdot \mathbf{f}_i = \mathbf{x} \cdot \mathbf{e}_i = x_i$. So $F(\mathbf{x}) = \sum x_i\mathbf{f}_i = Q\mathbf{x}$. Uniqueness: $\mathbf{b} = M(\mathbf{0})$, and then $Q\mathbf{x} = M(\mathbf{x}) - \mathbf{b}$ for all $\mathbf{x}$.
:::

::: lean prop:scv-rigid-form
:::

By @prop:orth-matrix-group, $\det Q = \pm 1$. The sign divides the rigid motions into two kinds.

::: definition def:scv-rigid-motion (Proper and improper rigid motions)
A rigid motion $M(\mathbf{x}) = Q\mathbf{x} + \mathbf{b}$ of $\mathbb{R}^3$ is a **proper rigid motion** if $\det Q = 1$ and an **improper rigid motion** if $\det Q = -1$.
:::

::: lean def:scv-rigid-motion
:::

Translations and rotations are proper. The reflection $(x, y, z) \mapsto (-x, y, z)$ in the plane $x = 0$ is improper, and so is the map $\mathbf{x} \mapsto -\mathbf{x}$, since $\det(-I) = (-1)^3$. The compositions of two proper motions, or of two improper ones, are proper, by the product rule for determinants. In @exr:scv-rigid-matrix you find the rigid motion that carries one frame to another.

## The cross product under an orthogonal matrix

A rotation carries the cross product of two vectors to the cross product of their images. A reflection reverses it, because the cross product depends on the orientation of space.

::: lemma lem:scv-cross-orthogonal (Cross products and orthogonal matrices)
For an orthogonal $3 \times 3$ matrix $Q$ and vectors $\mathbf{u}, \mathbf{v}$,
$$ Q\mathbf{u} \times Q\mathbf{v} = (\det Q)\, Q(\mathbf{u} \times \mathbf{v}) . $$
:::

::: proof
Let $\mathbf{w}$ be any vector. The triple product is a determinant (@prop:triple-product), so by the product rule
$$ (Q\mathbf{u} \times Q\mathbf{v}) \cdot Q\mathbf{w} = \det(Q\mathbf{u}, Q\mathbf{v}, Q\mathbf{w}) = \det Q \, \det(\mathbf{u}, \mathbf{v}, \mathbf{w}) = (\det Q)\,(\mathbf{u} \times \mathbf{v}) \cdot \mathbf{w} . $$
Since $Q$ keeps dot products, the right side is $(\det Q)\, Q(\mathbf{u} \times \mathbf{v}) \cdot Q\mathbf{w}$. So the two vectors of the lemma have the same dot product with every vector $Q\mathbf{w}$. As $\mathbf{w}$ runs through $\mathbb{R}^3$, so does $Q\mathbf{w}$, and two vectors with the same dot products with all vectors are equal.
:::

::: lean lem:scv-cross-orthogonal
:::

## Invariance of curvature and torsion

::: proposition prop:scv-invariance (Curvature and torsion under rigid motions)
Let $\boldsymbol{\gamma}$ be a regular curve of class $C^3$ with $\kappa > 0$, let $M(\mathbf{x}) = Q\mathbf{x} + \mathbf{b}$ be a rigid motion and $\tilde{\boldsymbol{\gamma}} = M \circ \boldsymbol{\gamma}$. Then $\tilde{\boldsymbol{\gamma}}$ has the same speed and the same curvature as $\boldsymbol{\gamma}$, its torsion is $\tilde\tau = (\det Q)\,\tau$, and its frame is
$$ \tilde{\mathbf{T}} = Q\mathbf{T} , \qquad \tilde{\mathbf{N}} = Q\mathbf{N} , \qquad \tilde{\mathbf{B}} = (\det Q)\,Q\mathbf{B} . $$
:::

::: proof
The derivatives are $\tilde{\boldsymbol{\gamma}}^{(k)} = Q\boldsymbol{\gamma}^{(k)}$ for $k = 1, 2, 3$, since $\mathbf{b}$ is constant. So $\lVert \tilde{\boldsymbol{\gamma}}' \rVert = \lVert \boldsymbol{\gamma}' \rVert$, and by @lem:scv-cross-orthogonal $\tilde{\boldsymbol{\gamma}}' \times \tilde{\boldsymbol{\gamma}}'' = (\det Q)\,Q(\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'')$, a vector of the same length. The determinant in the torsion gets the factor $\det Q$. Now @eq:scv-frame-any and @eq:scv-kappa-tau-any give all the claims, and $\tilde{\mathbf{N}} = \tilde{\mathbf{B}} \times \tilde{\mathbf{T}} = (\det Q)^2\, Q(\mathbf{B} \times \mathbf{T}) = Q\mathbf{N}$.
:::

::: lean prop:scv-invariance
:::

::: example ex:scv-mirror-helix (The mirror of a helix)
The reflection $(x, y, z) \mapsto (-x, y, z)$ carries the helix $(r\cos t, r\sin t, ct)$ with $c > 0$ to $(-r\cos t, r\sin t, ct)$. By @prop:scv-invariance its curvature is $r/(r^2 + c^2)$ and its torsion is $-c/(r^2 + c^2) < 0$. Seen from above, the new helix turns clockwise as it climbs: it is a left-handed screw. @fig:scv-rigid shows a helix with a rotated copy and a mirror copy.
:::

::: figure fig:scv-rigid {fig=g3-scv-rigid width=0.85}
A helix (middle), its image under a proper rigid motion (right) and its image under the reflection in a plane (left, the plane dashed). The first two have the same torsion. The mirror image turns the other way and has the opposite torsion.
:::

So $\kappa$ is a property of the shape of the curve, and $\tau$ is a property of its shape together with the orientation of space. The torsion also does not depend on the direction in which the curve is run. If $\tilde{\boldsymbol{\beta}}(s) = \boldsymbol{\beta}(-s)$, then $\tilde{\mathbf{T}} = -\mathbf{T}$, $\tilde{\mathbf{N}} = \mathbf{N}$ and $\tilde{\mathbf{B}} = -\mathbf{B}$, and $\tilde{\mathbf{B}}' = \mathbf{B}'(-s) = -\tau\mathbf{N}$ shows $\tilde\tau = \tau$. A helix is right-handed from both ends, as a screw is.

::: check chk:scv-rigid-motions
1. Is the map $(x, y, z) \mapsto (y, x, z)$ a proper or an improper rigid motion? And $(x, y, z) \mapsto (-x, -y, z + 1)$?
2. A map $M$ satisfies $\lVert M(\mathbf{x}) \rVert = \lVert \mathbf{x} \rVert$ for all $\mathbf{x}$. Must it be a rigid motion?
3. Find the torsion of the curve $(-t, t^2, t^3)$ at $t = 0$ without computing.
:::
