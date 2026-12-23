---
title: Lie subgroups
---

The dense line $L_{\sqrt 2}$ is not closed, but it is far from a wild subset. It is the image of the Lie group $\mathbb{R}$ under an injective homomorphism. Such subgroups come up often, because each subalgebra belongs to one (Chapter 4). They need a name of their own.

::: definition def:gsub-lie-subgroup (Lie subgroup)
A **Lie subgroup** of a Lie group $G$ is a subgroup $H$ with a topology and a smooth structure that make $H$ a Lie group and the inclusion $H \to G$ an [[immersion|immersion]].
:::

The topology of $H$ need not be the subspace topology. It can have more open sets. On $L_{\sqrt 2}$ we take the topology of $\mathbb{R}$, and then the points $(0, s_k)$ do not converge to $(0, 0)$ in $L_{\sqrt 2}$. In the words of G4, $H$ is an [[immersed-submanifold|immersed submanifold]]. A closed subgroup is a Lie subgroup by @thm:gsub-closed-subgroup.

If $F \colon K \to G$ is any injective homomorphism of Lie groups, then $F$ is an immersion (@prop:gliea-constant-rank). So $F(K)$ is a Lie subgroup, with the smooth structure of $K$.

::: proposition prop:gsub-subgroup-algebra (The Lie algebra of a Lie subgroup)
Let $H$ be a Lie subgroup of $G$, where the topology of $H$ has a countable base. Then
$$ T_eH = \{ X \in \mathfrak{g} : \exp(tX) \in H \text{ for all } t \in \mathbb{R} \} . $$
:::

::: proof
Let $\mathfrak{h} = T_eH$. The one-parameter subgroups of $H$ are one-parameter subgroups of $G$, so $\exp(tX) \in H$ for $X \in \mathfrak{h}$. Conversely, let $\exp(tX) \in H$ for all $t$. Take $\mathfrak{m}$, $\Phi$, $U_{\mathfrak{m}}$ and $U_{\mathfrak{h}}$ as in Step 3 of the proof of @thm:gsub-closed-subgroup, but with any small radius. Consider the $Y \in U_{\mathfrak{m}}$ with $\exp Y \in H$. For each of them $(\exp Y)(\exp U_{\mathfrak{h}})$ is a nonempty open subset of $H$ in the topology of $H$. These sets are disjoint, because $\Phi$ is injective. Since $H$ has a countable base, there are only countably many such $Y$.

For small $|t|$ write $\exp(tX) = \Phi(Y(t), Z(t))$. Then $\exp Y(t) = \exp(tX)\exp(-Z(t)) \in H$. So the continuous curve $Y(t)$ takes only countably many values. By the intermediate value theorem each coordinate of $Y(t)$ is constant, and $Y(t) = Y(0) = 0$. So $\exp(tX) = \exp Z(t)$ with $Z(t) \in \mathfrak{h}$. For small $t$ the exponential map is injective near $0$, so $tX = Z(t) \in \mathfrak{h}$.
:::

::: pitfall pit:gsub-countable
Without the countable base this is false. The group $\mathbb{R}$ with the discrete topology is a manifold of dimension $0$ if we do not ask for a countable base. Its inclusion in $\mathbb{R}$ is an injective immersion, and $T_eH = 0$. But the set of the $X$ with $tX \in H$ for all $t$ is $\mathbb{R}$. In this book each manifold has a countable base. We name the hypothesis where a proof uses it.
:::

## Embedded and closed

::: proposition prop:gsub-embedded-closed (Embedded means closed)
Let $H$ be a Lie subgroup of $G$, where the topology of $H$ has a countable base. Then $H$ is an embedded submanifold of $G$ if and only if $H$ is a closed subset of $G$.
:::

::: proof
Let $H$ be closed. By @thm:gsub-closed-subgroup there is a Lie group $H'$ with the same elements that is an embedded submanifold. The inclusion $H \to G$ is smooth with values in $H'$, so the identity $H \to H'$ is smooth (@thm:sie-immersed-smooth). It is a bijective homomorphism of Lie groups, and $H$ has a countable base. So it is a diffeomorphism by @cor:gliea-bijective.

Let $H$ be embedded. In a slice chart at $e$ we see an open set $U \ni e$ of $G$ such that $H \cap U$ is closed in $U$. Let $x$ be in the closure $\bar H$. The set $xU^{-1}$ is a neighborhood of $x$, so it contains some $h \in H$. Write $h = xu^{-1}$ with $u \in U$. Then $u = h^{-1}x$ is in $\bar H$, because $\bar H$ is a subgroup. So $u$ is a point of $U$ and a limit of points of $H$. These points are in $U$ at last, since $U$ is open. As $H \cap U$ is closed in $U$, we get $u \in H$, and $x = hu \in H$.
:::

So a subgroup of $G$ can carry the smooth structure of an embedded submanifold only if it is closed. The proof shows more. A subgroup that is closed near one of its points is closed everywhere, because the translations carry the picture at $e$ to each point.

::: example ex:gsub-so4-line (A dense line in $SO(4)$)
Let $R(t)$ be the rotation of the plane by $t$, and let $H_a = \{ \operatorname{diag}(R(t), R(at)) : t \in \mathbb{R} \}$ in $SO(4)$. For $a = 2/3$ this is a closed circle: the matrix is $I$ exactly for $t \in 6\pi\mathbb{Z}$. For $a = \sqrt 2$ it is a Lie subgroup of dimension $1$ that is not closed. Its closure is the torus of all $\operatorname{diag}(R(t), R(s))$, by @ex:gsub-closures. So a compact group can have Lie subgroups that are not compact. Its closed subgroups are compact.
:::

::: check chk:gsub-lie-subgroups
1. Which open sets of the Lie group $L_{\sqrt 2}$ are not of the form $L_{\sqrt 2} \cap U$ with $U$ open in $T^2$? Give one.
2. Is $\mathbb{Q}$, with the discrete topology, a Lie subgroup of $\mathbb{R}$? What is its Lie algebra?
3. Let $F \colon K \to G$ be an injective homomorphism of Lie groups with $K$ compact. Show that $F(K)$ is an embedded submanifold.
:::
