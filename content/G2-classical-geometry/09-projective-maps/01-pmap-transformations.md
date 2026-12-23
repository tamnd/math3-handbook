---
title: Projective transformations
---

Let $F$ be a [[field]] and $V$ a [[vector-space]] over $F$ of finite dimension. An invertible [[linear-map]] of $V$ maps subspaces of dimension $1$ to subspaces of dimension $1$. So it moves the points of $\mathbf{P}(V)$.

::: definition def:pmap-projective-transformation (Projective transformation)
Let $A \colon V \to V$ be an invertible linear map. The map $f_A \colon \mathbf{P}(V) \to \mathbf{P}(V)$, $[v] \mapsto [Av]$, is the **projective transformation** of $A$. On $\mathbf{P}^n(F)$ the map $A$ is an invertible $(n + 1) \times (n + 1)$ matrix.
:::

::: lean def:pmap-projective-transformation
:::

The map is well defined. If $[v] = [w]$, then $w = \lambda v$ with $\lambda \ne 0$, so $Aw = \lambda Av$ and $[Aw] = [Av]$. Also $Av \ne 0$ for $v \ne 0$, so $[Av]$ is a point.

A projective transformation maps lines onto lines, since $A$ maps a subspace of dimension $2$ onto a subspace of dimension $2$. It keeps incidence, since $U \subseteq W$ implies $AU \subseteq AW$. It is a bijection with inverse $f_{A^{-1}}$, and $f_A \circ f_B = f_{AB}$. So the general linear group $\mathrm{GL}(V)$ acts on $\mathbf{P}(V)$ by $A \cdot [v] = [Av]$, in the sense of @def:act-action.

::: example ex:pmap-chart-map (A projective map in a chart)
The matrix
$$A = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 1 & 0 & 1 \end{pmatrix}$$
maps $[x : y : 1]$ to $[x : y : x + 1]$. In the chart $z \ne 0$ this is the map $(x, y) \mapsto (x / (x + 1), y / (x + 1))$. It sends the line $x = -1$ to the line at infinity, and the line at infinity $z = 0$ to the line $z = x$, which is $x = 1$ in the chart. The map is not defined on all of $F^2$, but it is defined on all of $\mathbf{P}^2(F)$.
:::

The affine maps of Chapter 5 (@def:afg-affine-map) are projective transformations that keep the line at infinity.

::: proposition prop:pmap-affine-maps (Affine maps as projective maps) {lean="none: this library has not stated it yet"}
A projective transformation $f_A$ of $\mathbf{P}^2(F)$ maps the line $z = 0$ onto itself if and only if $A$ is a nonzero multiple of a matrix
$$\begin{pmatrix} M & t \\ 0 & 1 \end{pmatrix}$$
with $M \in \mathrm{GL}_2(F)$ and $t \in F^2$. In the chart $z \ne 0$, this map is the affine map $x \mapsto Mx + t$.
:::

::: proof
The line $z = 0$ is the subspace spanned by $e_1$ and $e_2$. The map $A$ keeps it exactly when the third coordinates of $Ae_1$ and $Ae_2$ are $0$, that is when the last row of $A$ is $(0, 0, c)$. Then $c \ne 0$, since $A$ is invertible, and we divide $A$ by $c$. The matrix maps $(x, 1)$ to $(Mx + t, 1)$.
:::

## The kernel of the action

Different matrices can give the same map. The matrix $\lambda I$ with $\lambda \ne 0$ sends $v$ to $\lambda v$, so $f_{\lambda I}$ is the identity.

::: proposition prop:pmap-pgl-kernel (Matrices that give the same map) {lean="none: this library has the centre of the general linear group, but not this statement"}
Let $\dim V \ge 2$. Then $f_A = f_B$ if and only if $B = \lambda A$ for some $\lambda \ne 0$ in $F$.
:::

::: proof
Since $f_A = f_B$ exactly when $f_{A^{-1}B}$ is the identity, we may take $A = I$ and show: if $[Bv] = [v]$ for all $v \ne 0$, then $B$ is a multiple of $I$. Each $v \ne 0$ is then an [[eigenvector]] of $B$, with $Bv = c_v v$. Let $u$ and $w$ be linearly independent. Then
$$c_{u + w}(u + w) = B(u + w) = c_u u + c_w w,$$
and independence gives $c_u = c_{u + w} = c_w$. So all the $c_v$ are equal to one $\lambda$, and $B = \lambda I$.
:::

::: definition def:pmap-pgl (Projective linear group)
The **projective linear group** $\mathrm{PGL}(V)$ is the quotient of $\mathrm{GL}(V)$ by the normal subgroup $\{\lambda I : \lambda \ne 0\}$. We write $\mathrm{PGL}_{n+1}(F)$ for $\mathrm{PGL}(F^{n+1})$.
:::

::: lean def:pmap-pgl
:::

The map $A \mapsto f_A$ is a homomorphism from $\mathrm{GL}(V)$ onto the group of projective transformations of $\mathbf{P}(V)$. Its kernel is the group of scalar matrices, by @prop:pmap-pgl-kernel. By the first isomorphism theorem (@thm:hom-first-isomorphism), the group of projective transformations is isomorphic to $\mathrm{PGL}(V)$. So we treat an element of $\mathrm{PGL}_3(F)$ as a matrix that is defined up to a nonzero factor, like the coordinates of a point.

For a finite field $\mathbb{F}_q$, the group $\mathrm{GL}_3(\mathbb{F}_q)$ has $(q^3 - 1)(q^3 - q)(q^3 - q^2)$ elements: the first column is any nonzero vector, the second avoids the multiples of the first, and the third avoids their span. The kernel has $q - 1$ elements, so
$$|\mathrm{PGL}_3(\mathbb{F}_q)| = q^3(q^3 - 1)(q^2 - 1).$$
For $q = 2$ this is $168$, the order of the group of symmetries of the Fano plane.

## Collineations

A projective transformation keeps lines. We name the maps with this property.

::: definition def:pmap-collineation (Collineation)
A **collineation** of a projective plane is a bijection of its points that maps each line onto a line.
:::

::: lean def:pmap-collineation
:::

Every projective transformation of $\mathbf{P}^2(F)$ is a collineation. The converse fails for some fields. On $\mathbf{P}^2(\mathbb{C})$ the map $[x : y : z] \mapsto [\bar{x} : \bar{y} : \bar{z}]$ is a collineation, because the conjugate of a line $ax + by + cz = 0$ is the line $\bar{a}x + \bar{b}y + \bar{c}z = 0$. It is not projective (@exr:pmap-conjugation). @sec:pmap-frames shows that over $\mathbb{R}$ the converse holds.

::: check chk:pmap-transformations
1. Find the image of the point $[2 : 3 : 1]$ under the map of @ex:pmap-chart-map, and its point in the chart $z \ne 0$.
2. Do the matrices $\begin{pmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{pmatrix}$ and $I$ give the same projective transformation? Do $\operatorname{diag}(1, 1, -1)$ and $\operatorname{diag}(-1, -1, 1)$?
3. How many elements has $\mathrm{PGL}_3(\mathbb{F}_3)$?
:::
