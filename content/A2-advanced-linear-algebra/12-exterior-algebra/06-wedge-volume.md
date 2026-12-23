---
title: Volume and the Hodge star
---

In this section $V$ is a real inner product space of finite dimension $n$, as in A1. The inner product of vectors gives an inner product of $k$-vectors, and then the length of $v_1 \wedge \dots \wedge v_k$ is the $k$-dimensional volume of the box on the $v_i$.

::: proposition prop:wedge-inner (The inner product of $k$-vectors) {lean="none: Mathlib has the bilinear form on exterior powers from a bilinear form, but not the orthonormal basis e_S for an inner product"}
There is exactly one inner product on $\Lambda^k V$ with
$$ \langle u_1 \wedge \dots \wedge u_k , \, v_1 \wedge \dots \wedge v_k \rangle = \det \big[ \langle u_i, v_j \rangle \big]_{i, j = 1}^{k} $$ {#eq:wedge-inner}
for all $u_1, \dots, u_k, v_1, \dots, v_k \in V$. If $e_1, \dots, e_n$ is an orthonormal basis of $V$, then the $e_S$ form an orthonormal basis of $\Lambda^k V$.
:::

::: proof
The right side of @eq:wedge-inner is multilinear and alternating in the $u_i$, which fill the rows, and in the $v_j$, which fill the columns. The universal property, used twice as in @prop:wedge-product-exists, gives exactly one bilinear form $B$ with these values. For sets $S \ne T$, the matrix $[\langle e_{s_i}, e_{t_j} \rangle]$ has a zero row, and for $S = T$ it is the identity. So the $e_S$ are orthonormal for $B$, and $B$ is an inner product. @exr:wedge-inner-proof asks for the details.
:::

So the norm $|\alpha|$ of a $k$-vector is the length of the list of its coefficients in an orthonormal basis $e_S$.

::: theorem thm:wedge-gram-volume (Volume from a wedge) {lean="none: the proof needs the inner product of k-vectors and the Cauchy-Binet formula, which Mathlib does not have"}
Let $v_1, \dots, v_k \in V$, let $G = [\langle v_i, v_j \rangle]$ be their Gram matrix, and let $A$ be the $n \times k$ matrix of their coordinates in an orthonormal basis. Then
$$ |v_1 \wedge \dots \wedge v_k|^2 = \det G = \sum_{S} \det(A_S)^2 , $$ {#eq:wedge-gram-volume}
where $S$ runs over the $k$-element subsets of $\{1, \dots, n\}$. If the $v_i$ are independent, $|v_1 \wedge \dots \wedge v_k|$ is the $k$-dimensional volume of the parallelotope with the edges $v_1, \dots, v_k$. If they are dependent, all three sides are 0.
:::

::: proof
The first equality is @eq:wedge-inner with $u_i = v_i$. For the second, @eq:wedge-coords gives the coefficients $\det(A_S)$ of the wedge in the orthonormal basis $e_S$ of @prop:wedge-inner, and the squared norm is the sum of their squares. In coordinates $G = A^{\mathsf T} A$, so for independent $v_i$ the volume statement is @prop:lsq-gram-determinant. For dependent $v_i$ the wedge is 0 by @thm:wedge-independence.
:::

The second equality is also the Cauchy-Binet formula @eq:wedge-cauchy-binet for $A^{\mathsf T} A$. In words: the square of a $k$-dimensional volume is the sum of the squares of the volumes of its shadows on the $k$-dimensional coordinate planes. For $k = 1$ this is the theorem of Pythagoras, $|v|^2 = \sum_i v_i^2$, and for $k = 2$ it is the Lagrange identity
$$ |u|^2 |v|^2 - \langle u, v \rangle^2 = \sum_{i < j} (u_i v_j - u_j v_i)^2 . $$ {#eq:wedge-lagrange}
The left side is $|u|^2 |v|^2 (1 - \cos^2 \theta) = (|u|\, |v| \sin \theta)^2$, where $\theta$ is the angle between $u$ and $v$, and this is the square of the base times the height, as in @fig:wedge-gram.

::: figure fig:wedge-gram {fig=a2-wedge-gram width=0.55}
The parallelogram on $u = (2.2, 0)$ and $v = (0.9, 1.3)$, drawn in the plane of the two vectors. Its height over $u$ is $h = |v| \sin \theta = 1.3$, and its area is $|u|\, h = 2.86$. The Gram determinant is $|u|^2 |v|^2 - \langle u, v \rangle^2 = 4.84 \cdot 2.5 - 1.98^2 = 8.1796 = 2.86^2$.
:::

## Orientation and the volume element

The line $\Lambda^n V$ without 0 has two halves, and an orientation of $V$ is the choice of one half. An ordered basis is positive if its wedge lies in the chosen half. For $\mathbb{R}^n$ we choose the half of the standard basis. By @prop:wedge-subspace another basis is positive if and only if the change of basis has a positive determinant.

Two positive orthonormal bases differ by an orthogonal matrix of determinant 1, so by part 1 of @prop:wedge-subspace they have the same wedge. So an oriented inner product space has one element
$$ \mathrm{vol} = e_1 \wedge \dots \wedge e_n , \quad e_1, \dots, e_n \text{ any positive orthonormal basis} , $$
the volume element. It has the norm 1, and $v_1 \wedge \dots \wedge v_n$ is the signed volume of the box times $\mathrm{vol}$.

## The Hodge star

By @thm:wedge-basis, $\Lambda^k V$ and $\Lambda^{n - k} V$ have the same dimension. An inner product and an orientation give an isomorphism between them. For a $k$-element set $S \subseteq \{1, \dots, n\}$ write $S'$ for its complement, and $\varepsilon(S) = \pm 1$ for the sign with
$$ e_S \wedge e_{S'} = \varepsilon(S) \, \mathrm{vol} . $$
By part 4 of @prop:wedge-product-rules, $\varepsilon(S) = (-1)^m$ where $m$ is the number of pairs $s \in S$, $t \in S'$ with $s > t$.

::: proposition prop:wedge-hodge-exists (The Hodge star exists) {lean="none: Mathlib has a Hodge star on exterior powers, but not the identity alpha wedge star beta equals the inner product of alpha and beta times vol"}
Let $V$ be an oriented real inner product space of dimension $n$ and $0 \le k \le n$. There is exactly one linear map $\star : \Lambda^k V \to \Lambda^{n - k} V$ with
$$ \alpha \wedge \star \beta = \langle \alpha, \beta \rangle \, \mathrm{vol} \quad \text{for all } \alpha, \beta \in \Lambda^k V . $$ {#eq:wedge-hodge}
In a positive orthonormal basis it is $\star e_S = \varepsilon(S)\, e_{S'}$.
:::

::: proof
Define $\star$ on the basis by $\star e_T = \varepsilon(T)\, e_{T'}$. Both sides of @eq:wedge-hodge are bilinear, so it is enough to take $\alpha = e_S$ and $\beta = e_T$. If $S \ne T$, then $S$ meets $T'$, so $e_S \wedge e_{T'} = 0 = \langle e_S, e_T \rangle$. If $S = T$, both sides are $\mathrm{vol}$. For uniqueness, the difference $\gamma$ of two values has $e_S \wedge \gamma = 0$ for all $S$, and this forces each coefficient of $\gamma$ to be 0 (@exr:wedge-hodge-unique).
:::

::: definition def:wedge-hodge-star (Hodge star) {lean="none: the definition is the map of the statement on the existence of the Hodge star, which needs an identity that Mathlib does not have"}
The map $\star$ of @prop:wedge-hodge-exists is the **Hodge star** of $V$.
:::

The formula in a basis shows that $\star$ maps the orthonormal basis $e_S$ to the orthonormal basis $e_{S'}$, up to signs, so $\star$ preserves the inner product. For the two ends, $\star 1 = \mathrm{vol}$ and $\star \mathrm{vol} = 1$. Applied twice, $\star \star e_S = \varepsilon(S)\, \varepsilon(S')\, e_S$, and $e_{S'} \wedge e_S = (-1)^{k(n - k)} e_S \wedge e_{S'}$ by part 2 of @prop:wedge-product-rules, so
$$ \star \star \alpha = (-1)^{k (n - k)} \alpha \quad \text{for } \alpha \in \Lambda^k V . $$

::: example ex:wedge-cross (The cross product)
Let $V = \mathbb{R}^3$. Then $\star e_1 = e_2 \wedge e_3$, $\star e_2 = -e_1 \wedge e_3$, $\star e_3 = e_1 \wedge e_2$, and on $\Lambda^2 \mathbb{R}^3$
$$ \star (e_1 \wedge e_2) = e_3 , \qquad \star (e_1 \wedge e_3) = -e_2 , \qquad \star (e_2 \wedge e_3) = e_1 . $$
For $u \wedge v = p_{12}\, e_1 \wedge e_2 + p_{13}\, e_1 \wedge e_3 + p_{23}\, e_2 \wedge e_3$ with $p_{ij} = u_i v_j - u_j v_i$, this gives
$$ \star (u \wedge v) = (p_{23}, -p_{13}, p_{12}) = (u_2 v_3 - u_3 v_2, \; u_3 v_1 - u_1 v_3, \; u_1 v_2 - u_2 v_1) = u \times v , $$
the cross product of @def:cross-product. Its length is $|u \wedge v|$, the area of the parallelogram, because $\star$ preserves the norm. Since $\star \star = 1$ here, @eq:wedge-hodge gives $w \wedge u \wedge v = \langle w, u \times v \rangle \, \mathrm{vol}$. The left side is 0 for $w = u$ and $w = v$, so $u \times v$ is orthogonal to $u$ and $v$.
:::

@fig:wedge-hodge shows the Hodge star of one parallelogram in space.

::: figure fig:wedge-hodge {fig=a2-wedge-hodge width=0.55}
The Hodge star in $\mathbb{R}^3$. The parallelogram on $u = (1.2, 0.2, 0)$ and $v = (0.3, 1, 0.4)$ has $u \wedge v = 1.14\, e_1 \wedge e_2 + 0.48\, e_1 \wedge e_3 + 0.08\, e_2 \wedge e_3$, and $\star (u \wedge v) = (0.08, -0.48, 1.14) = u \times v$. This vector is orthogonal to the parallelogram, and its length is the area.
:::

::: pitfall pit:wedge-cross-only-3 (The cross product lives in dimension 3)
In $\mathbb{R}^n$ the star of $u \wedge v$ lies in $\Lambda^{n - 2} \mathbb{R}^n$, which is a space of vectors only for $n = 3$. In $\mathbb{R}^4$, $\star (e_1 \wedge e_2) = e_3 \wedge e_4$ is a plane, not a vector. What carries over to all $n$ is the wedge $u \wedge v$ itself, with its length and its plane.
:::

In `examples/A2/exterior`, the function `Hodge` applies $\star e_S = \varepsilon(S)\, e_{S'}$ term by term, with the sign from the function `merge` of @sec:wedge-algebra.

::: check chk:wedge-volume
1. Find the area of the parallelogram on $(1, 1, 1)$ and $(1, 0, -1)$ in two ways: by the Gram determinant and by the coefficients of the wedge.
2. In $\mathbb{R}^4$, find $\star e_1$ and $\star (e_1 \wedge e_3)$.
3. What is $\star \star$ on $\Lambda^1 \mathbb{R}^4$, and on $\Lambda^2 \mathbb{R}^4$?
:::
