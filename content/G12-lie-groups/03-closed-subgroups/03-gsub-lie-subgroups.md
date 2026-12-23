---
title: Lie subgroups
---

The dense line $L_{\sqrt 2}$ is not closed, but it is far from a wild subset. It is the image of the Lie group $\mathbb{R}$ under an injective homomorphism. Such subgroups come up often, because each subalgebra belongs to one (Chapter 4). They need a name of their own.

::: definition def:gsub-lie-subgroup (Lie subgroup) {lean="none: the definition uses immersed submanifolds, which Mathlib does not have"}
A **Lie subgroup** of a Lie group $G$ is a subgroup $H$ with a topology and a smooth structure that make $H$ a Lie group and the inclusion $H \to G$ an [[immersion|immersion]].
:::

The topology of $H$ need not be the subspace topology. It can have more open sets. On $L_{\sqrt 2}$ we take the topology of $\mathbb{R}$. The returns of the line that converge to $(0, 0)$ in $T^2$ do not converge in $L_{\sqrt 2}$ then. In the words of G4, $H$ is an [[immersed-submanifold|immersed submanifold]]. A closed subgroup is a Lie subgroup by @thm:gsub-closed-subgroup.

If $F \colon K \to G$ is any injective homomorphism of Lie groups, then $F$ is an immersion (@prop:gliea-constant-rank). So $F(K)$ is a Lie subgroup, with the smooth structure of $K$.

::: proposition prop:gsub-embedded-closed (Embedded means closed) {lean="none: the statement uses Lie subgroups, which this library has not defined yet"}
Let $H$ be a Lie subgroup of $G$, where the topology of $H$ has a countable base. Then $H$ is an embedded submanifold of $G$ if and only if $H$ is a closed subset of $G$.
:::

::: proof
Let $H$ be closed. By @thm:gsub-closed-subgroup there is a Lie group $H'$ with the same elements that is an embedded submanifold. The inclusion $H \to G$ is smooth with values in $H'$, so the identity $H \to H'$ is smooth (@thm:sie-immersed-smooth). It is a bijective homomorphism of Lie groups, and $H$ has a countable base. So it is a diffeomorphism by @cor:gliea-bijective.

Let $H$ be embedded. In a slice chart at $e$ we see an open set $U \ni e$ of $G$ such that $H \cap U$ is closed in $U$. Let $x$ be in the closure $\bar H$. The set $xU^{-1}$ is a neighborhood of $x$, so it contains some $h \in H$. Write $h = xu^{-1}$ with $u \in U$. Then $u = h^{-1}x$ is in $\bar H$, because $\bar H$ is a subgroup. So $u$ is a point of $U$ and the limit of a sequence of $H$. From some index on the sequence is in $U$, since $U$ is open. As $H \cap U$ is closed in $U$, we get $u \in H$, and $x = hu \in H$.
:::

The proof shows more. A subgroup that is closed near one of its points is closed everywhere, because the translations carry the picture at $e$ to each point.

::: pitfall pit:gsub-countable
Without the countable base this is false. The group $\mathbb{R}$ with the discrete topology is a manifold of dimension $0$ if we do not ask for a countable base. Its inclusion in the usual $\mathbb{R}$ is an injective immersion with a closed image. But it is not an embedding. In this book each manifold has a countable base. We name the hypothesis where a proof uses it.
:::

::: check chk:gsub-lie-subgroups
1. Which open sets of the Lie group $L_{\sqrt 2}$ are not of the form $L_{\sqrt 2} \cap U$ with $U$ open in $T^2$? Give one.
2. Is $\mathbb{Q}$, with the discrete topology, a Lie subgroup of $\mathbb{R}$? What is its Lie algebra?
3. Let $F \colon K \to G$ be an injective homomorphism of Lie groups with $K$ compact. Show that $F(K)$ is an embedded submanifold.
:::
