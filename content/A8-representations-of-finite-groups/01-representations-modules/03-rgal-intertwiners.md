---
title: Intertwining maps
---

To compare two representations, we need the linear maps that respect the action of the group.

::: definition def:rgal-intertwining (Intertwining map)
Let $(V, \rho)$ and $(W, \sigma)$ be representations of $G$ over $k$. An **intertwining map** is a linear map $f: V \to W$ with $f\rho(g) = \sigma(g)f$ for all $g \in G$. They form a subspace $\operatorname{Hom}_G(V, W)$ of $\operatorname{Hom}(V, W)$. If an intertwining map is bijective, then $V$ and $W$ are **equivalent representations**, and we write $V \cong W$.
:::

::: lean def:rgal-intertwining
:::

In bases, two matrix representations $\rho$ and $\sigma$ of degree $n$ are equivalent when there is one invertible matrix $P$ with $\sigma(g) = P\rho(g)P^{-1}$ for all $g$. So the two matrix forms of the triangle in @sec:rgal-opening are equivalent. Two representations of degree $1$ are equivalent only when they are equal, since $1 \times 1$ matrices commute. For example, the representations $g \mapsto \omega$ and $g \mapsto \omega^2$ of $C_3$, with $\omega = e^{2\pi i/3}$, are not equivalent.

::: definition def:rgal-subrepresentation (Subrepresentation)
A **subrepresentation** of $(V, \rho)$ is a subspace $U$ with $\rho(g)U \subseteq U$ for all $g \in G$.
:::

::: lean def:rgal-subrepresentation
:::

The maps $\rho(g)$ restrict to $U$ and give a representation of $G$ on $U$. In $k^n$ with the permutation action of $S_n$, the line spanned by $(1, \dots, 1)$ and the subspace $V_0$ of @sec:rgal-examples are subrepresentations.

::: proposition prop:rgal-kernel-image (Kernel and image)
Let $f: V \to W$ be an intertwining map. Then $\ker f$ is a subrepresentation of $V$ and $\operatorname{im} f$ is a subrepresentation of $W$. If $f$ is bijective, then $f^{-1}$ is an intertwining map.
:::

::: proof
If $f(v) = 0$, then $f(\rho(g)v) = \sigma(g)f(v) = 0$, so $\rho(g)v \in \ker f$. If $w = f(v)$, then $\sigma(g)w = f(\rho(g)v)$ lies in $\operatorname{im} f$. If $f$ is bijective, then $f^{-1}\sigma(g) = f^{-1}\sigma(g)ff^{-1} = f^{-1}f\rho(g)f^{-1} = \rho(g)f^{-1}$.
:::

::: lean prop:rgal-kernel-image
:::

## Irreducible representations

::: definition def:rgal-irreducible (Irreducible representation)
A representation $V$ is an **irreducible representation** if $V \ne 0$ and its only subrepresentations are $0$ and $V$.
:::

::: lean def:rgal-irreducible
:::

Every representation of degree $1$ is irreducible. The permutation representation $k^n$ for $n \ge 2$ is not, since it holds the line of $(1, \dots, 1)$. The plane of the triangle is the first case that needs an argument.

::: proposition prop:rgal-s3-irreducible (The triangle is irreducible) {lean="none: the statement is a computation with the representation of S3 on the plane of the triangle, which is left to a later pass"}
The representation of $S_3$ on the plane of the triangle is irreducible, over $\mathbb{R}$ and over $\mathbb{C}$.
:::

::: proof
A subrepresentation other than $0$ and the plane is a line $L$ with $\rho(g)L \subseteq L$ for all $g$, so it is spanned by an eigenvector of every $\rho(g)$. The matrix $s_1 = \operatorname{diag}(-1, 1)$ has the two eigenvalues $-1$ and $1$, so its only eigenlines are those of $e_1$ and $e_2$, over $\mathbb{R}$ and over $\mathbb{C}$. But $re_1 = (-\tfrac{1}{2}, \tfrac{\sqrt{3}}{2})$ is not a multiple of $e_1$, and $re_2 = (-\tfrac{\sqrt{3}}{2}, -\tfrac{1}{2})$ is not a multiple of $e_2$. So no line is kept by all of $S_3$.
:::

::: pitfall
Irreducibility depends on the field. The rotation $r$ through $90^\circ$ gives a representation of $C_4 = \langle r \rangle$ on $\mathbb{R}^2$. It is irreducible over $\mathbb{R}$, since a rotation through $90^\circ$ has no real eigenvector. Over $\mathbb{C}$ the same matrix has the eigenvectors $(1, -i)$ and $(1, i)$, with the eigenvalues $i$ and $-i$, and $\mathbb{C}^2$ is the sum of two lines.
:::

## Faithful representations

The kernel of $\rho: G \to \mathrm{GL}(V)$ is a normal subgroup of $G$, the elements that act as the identity. A **faithful representation** is one with $\ker \rho = \{1\}$, so that $G$ is a group of matrices. The plane of the triangle is faithful, the regular representation is faithful, and the sign representation of $S_n$ is not faithful for $n \ge 3$. The representation $g^j \mapsto \zeta^{mj}$ of $C_6$ has the kernel $\{g^j : 6 \mid mj\}$. It is faithful exactly when $\zeta^{m}$ has order $6$, that is, for $m = 1$ and $m = 5$ (@fig:rgal-cyclic).

::: check chk:rgal-intertwiners
1. Show that $f(x) = x_1 + \dots + x_n$ is an intertwining map from the permutation representation $k^n$ of $S_n$ to the trivial representation, and find its kernel.
2. Find the kernel of the representation $g^j \mapsto \zeta^{2j}$ of $C_6$.
3. Is the representation of $D_4$ on the plane of the square irreducible over $\mathbb{R}$?
:::
