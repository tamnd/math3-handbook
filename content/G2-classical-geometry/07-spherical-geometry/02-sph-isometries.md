---
title: Isometries of the sphere
---

A motion of the sphere keeps all distances. In this section we prove that the motions are the orthogonal matrices, and that each one is a product of at most three reflections.

::: definition def:sph-isometry (Isometry of the sphere)
An **isometry of the sphere** is a map $f : S^2 \to S^2$ such that $d(f(x), f(y)) = d(x, y)$ for all $x$ and $y$ in $S^2$.
:::

::: lean def:sph-isometry
:::

Since $d(x, y) = \arccos \langle x, y \rangle$ and arccos is injective, a map $f$ of the sphere is an isometry exactly when it keeps inner products: $\langle f(x), f(y) \rangle = \langle x, y \rangle$ for all $x$ and $y$.

## Reflections

A great circle $C$ with the pole $n$ lies in the plane orthogonal to $n$, and the reflection of $\mathbb{R}^3$ in this plane is the Householder matrix $I - 2 n n^{\mathsf{T}}$.

::: definition def:sph-reflection (Reflection in a great circle)
The **reflection in a great circle** $C$ with the pole $n$ is the map
$$\sigma_C(x) = x - 2 \langle x, n \rangle n$$
from $S^2$ to $S^2$.
:::

::: lean def:sph-reflection
:::

The map $\sigma_C$ fixes each point of $C$, and $\sigma_C \circ \sigma_C$ is the identity. It is an orthogonal matrix with the determinant $-1$, so it keeps inner products and is an isometry. For the equator, $\sigma_C(x_1, x_2, x_3) = (x_1, x_2, -x_3)$.

::: lemma lem:sph-swap (The reflection that swaps two points)
Let $x \ne y$ be points of $S^2$, and let $C$ be the great circle with the pole $n = (x - y)/|x - y|$. Then $\sigma_C(x) = y$ and $\sigma_C(y) = x$. A point $z$ of $S^2$ satisfies $d(z, x) = d(z, y)$ exactly when $z$ lies on $C$.
:::

::: proof
We have $\langle x, x - y \rangle = 1 - \langle x, y \rangle$ and $|x - y|^2 = 2 - 2 \langle x, y \rangle$. So $2 \langle x, n \rangle n = 2 (1 - \langle x, y \rangle)(x - y)/|x - y|^2 = x - y$, and $\sigma_C(x) = x - (x - y) = y$. Since $\sigma_C$ is its own inverse, $\sigma_C(y) = x$. For the second claim, $d(z, x) = d(z, y)$ holds exactly when $\langle z, x \rangle = \langle z, y \rangle$, that is, when $\langle z, x - y \rangle = 0$.
:::

::: lean lem:sph-swap
:::

## All isometries

Each orthogonal matrix $A \in \mathrm{O}(3)$ keeps inner products, so it maps the sphere to itself and is an isometry. The converse is the main theorem of this section.

::: theorem thm:sph-isometries (The isometries of the sphere) {lean="none: the proof is long and is left to a later pass"}
Each isometry of $S^2$ is the restriction of a unique orthogonal matrix. So the isometries of the sphere form a group, which is $\mathrm{O}(3)$.
:::

::: proof
Let $f$ be an isometry, and let $e_1, e_2, e_3$ be the standard basis. The vectors $f(e_1), f(e_2), f(e_3)$ are orthonormal, since $f$ keeps inner products. Let $A$ be the matrix with these columns. Then $A$ is orthogonal and $A e_i = f(e_i)$.

The map $g = A^{-1} \circ f$ is an isometry of $S^2$ that fixes $e_1$, $e_2$ and $e_3$. For $x \in S^2$ and each $i$,
$$\langle g(x), e_i \rangle = \langle g(x), g(e_i) \rangle = \langle x, e_i \rangle.$$
So $g(x)$ and $x$ have the same coordinates, and $g(x) = x$. Thus $f(x) = A x$ for each $x$. The matrix is unique, because its columns are $f(e_1)$, $f(e_2)$, $f(e_3)$.
:::

The proof shows more: an isometry that fixes three points not on one great circle is the identity (@exr:sph-fix-three). The isometries with the determinant $1$ form the subgroup $\mathrm{SO}(3)$ of the rotations, which Chapter 3 studies in detail. The antipodal map is the matrix $-I$, with the determinant $-1$.

## Three reflections

Chapter 2 proves that each isometry of the plane is a product of at most three reflections in lines. The same holds on the sphere, with great circles in place of lines. @fig:sph-reflections follows the proof.

::: theorem thm:sph-three-reflections (Three reflections) {lean="none: the proof needs the isometries of the sphere as orthogonal matrices, which this library has not stated yet"}
Each isometry of $S^2$ is a product of at most three reflections in great circles.
:::

::: proof
Let $f$ be an isometry. If $f(e_1) \ne e_1$, let $\sigma_1$ be the reflection that swaps $f(e_1)$ and $e_1$, from @lem:sph-swap, and let $f_1 = \sigma_1 \circ f$. Otherwise let $f_1 = f$. In both cases $f_1$ fixes $e_1$.

In the same way, let $\sigma_2$ swap $f_1(e_2)$ and $e_2$, and let $f_2 = \sigma_2 \circ f_1$. The pole of $\sigma_2$ is a multiple of $f_1(e_2) - e_2$, which is orthogonal to $e_1$, so $f_2$ fixes $e_1$ and $e_2$.

The point $f_2(e_3)$ is a unit vector orthogonal to $e_1$ and $e_2$, so it is $e_3$ or $-e_3$. By the uniqueness in @thm:sph-isometries, $f_2$ is the identity or the reflection $\sigma_3$ in the equator. Each reflection is its own inverse, so $f = \sigma_1 \circ \sigma_2 \circ f_2$, a product of at most three reflections.
:::

::: figure fig:sph-reflections {fig=g2-sph-reflections width=1}
The proof of @thm:sph-three-reflections for a triangle $XYZ$ and its image under an isometry $f$ with the determinant $-1$. (a) The reflection $\sigma_1$ swaps $f(X)$ and $X$. (b) The reflection $\sigma_2$ fixes $X$ and moves the second corner to $Y$. (c) The image now shares the side $XY$ with $XYZ$, and the reflection $\sigma_3$ in the great circle $XY$ moves it onto $XYZ$.
:::

The determinant of a reflection is $-1$, so a product of $k$ reflections has the determinant $(-1)^k$. A rotation is therefore a product of zero or two reflections, and an isometry with the determinant $-1$ is a product of one or three. Two reflections in great circles that meet at $\pm u$ at the angle $\theta$ give the rotation about $u$ by $2\theta$ (@exr:sph-two-reflections).

::: check chk:sph-isometries
1. Write down the reflection that swaps $(1, 0, 0)$ and $(0, 1, 0)$. Which great circle is its mirror?
2. Is the antipodal map a reflection in a great circle? How many reflections does it need?
3. An isometry fixes $e_1$ and $e_2$ and is not the identity. What is it?
:::
