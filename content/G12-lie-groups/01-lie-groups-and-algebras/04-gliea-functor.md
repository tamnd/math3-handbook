---
title: The Lie algebra as a functor
---

G4 showed that a [[lie-group-homomorphism|homomorphism]] $F$ of Lie groups gives a homomorphism $dF_e$ of Lie algebras (@thm:lgp-homomorphism). New here: such a map has constant rank, so its kernel is a Lie group, and a bijective one is an isomorphism.

Take $\det \colon U(n) \to U(1)$. Its differential at $I$ is $\operatorname{tr} \colon \mathfrak{u}(n) \to i\mathbb{R}$. The kernel of $\det$ is $SU(n)$, and the kernel of $\operatorname{tr}$ is $\mathfrak{su}(n)$. This is no accident. A homomorphism looks the same near each point as it does near $e$.

::: proposition prop:gliea-constant-rank (Homomorphisms have constant rank) {lean="none: the proof needs the constant rank theorem for manifolds, which Mathlib does not have"}
Let $F \colon G \to H$ be a homomorphism of Lie groups, with $\varphi = dF_e \colon \mathfrak{g} \to \mathfrak{h}$.

1. $F$ has the rank of $\varphi$ at each point of $G$.
2. The kernel of $F$ is a closed embedded submanifold of $G$ and a Lie group. Its Lie algebra is $\ker \varphi$, and its dimension is $\dim G - \operatorname{rank} \varphi$.
3. If $F$ is injective, then $\varphi$ is injective and $F$ is an immersion.
:::

::: proof
1. From $F(gh) = F(g)F(h)$ we get $F \circ L_g = L_{F(g)} \circ F$. The differentials at $e$ satisfy
$$ dF_g \circ d(L_g)_e = d(L_{F(g)})_e \circ \varphi . $$ {#eq:gliea-equivariant}
The translations are diffeomorphisms, so $dF_g$ and $\varphi$ have the same rank $r$.
2. $K = \ker F$ is closed, as the preimage of a point. Let $k \in K$. By @thm:sie-rank-theorem there are charts at $k$ and at $e \in H$ in which $F$ is $(x^1, \dots, x^m) \mapsto (x^1, \dots, x^r, 0, \dots, 0)$. In this chart $K$ is the set where $x^1, \dots, x^r$ have the same values as at $k$. So $K$ is an embedded submanifold of dimension $m - r$. The product and the inverse of $G$ restrict to smooth maps of $K$ by @thm:sie-immersed-smooth. Since $F$ is constant on $K$, $T_eK \subseteq \ker \varphi$, and both have the dimension $m - r$. The inclusion $K \to G$ is a homomorphism. So the bracket of $T_eK$ is the bracket of $\mathfrak{g}$.
3. If $K = \{e\}$, then $m - r = 0$. So $\varphi$ is injective, and by part 1 so is each $dF_g$.
:::

The case $\det \colon GL(n, \mathbb{R}) \to \mathbb{R}^\times$ gives $SL(n, \mathbb{R})$ again, now with no calculation at points other than $I$.

::: corollary cor:gliea-bijective (Bijective homomorphisms) {lean="none: the proof needs the constant rank theorem for manifolds, which Mathlib does not have"}
Let $F \colon G \to H$ be a bijective homomorphism of Lie groups, where the topology of $G$ has a countable base. Then $F$ is an isomorphism of Lie groups.
:::

::: proof
By part 3 of @prop:gliea-constant-rank, $F$ is an immersion, so $\dim G \le \dim H$. Suppose that $\dim G < \dim H$. Since $G$ has a countable base, @prop:pou-mini-sard applies, and $F(G)$ has measure zero in $H$. But $F(G) = H$, and a nonempty open set does not have measure zero. So the dimensions are equal, and each $dF_g$ is invertible. By the inverse function theorem (@thm:tgt-inverse-function), the inverse map is smooth near each point.
:::

In G4 each manifold has a countable base by definition, and this book keeps this rule. The corollary names the hypothesis because it does work there. Let $\mathbb{R}_d$ be the group $\mathbb{R}$ with the discrete topology. If we allowed it as a Lie group of dimension $0$, the identity $\mathbb{R}_d \to \mathbb{R}$ would be a bijective smooth homomorphism with no continuous inverse. Many books allow it, and then the hypothesis is needed.

::: pitfall pit:gliea-same-algebra
If $dF_e$ is an isomorphism, $F$ need not be one. For $\rho \colon SU(2) \to SO(3)$ the differential is an isomorphism, and the kernel is $\{I, -I\}$. For the inclusion $SO(3) \to O(3)$ it is the identity of $\mathfrak{so}(3)$, and the map is not onto. The kernel of $dF_e$ is the Lie algebra of $\ker F$, so $\ker dF_e = 0$ says only that $\ker F$ is discrete.
:::

## Composition and products

For homomorphisms $F \colon G \to H$ and $F' \colon H \to K$, the chain rule gives $d(F' \circ F)_e = dF'_e \circ dF_e$, and the identity of $G$ goes to the identity of $\mathfrak{g}$. In the language of categories, $G \mapsto \mathfrak{g}$, $F \mapsto dF_e$ is a functor from Lie groups to real Lie algebras. The rest of the book asks how far one can go back. Which subalgebras come from subgroups (Chapter 3), and which homomorphisms of algebras come from homomorphisms of groups (Chapter 4)?

The product $G \times H$ of two Lie groups is a Lie group with the product manifold. Its Lie algebra is $\mathfrak{g} \oplus \mathfrak{h}$ with
$$ [(X, A), (Y, B)] = ([X, Y], [A, B]) . $$ {#eq:gliea-product}
Indeed the projections to $G$ and $H$ are homomorphisms, so they respect the brackets, and a vector of $T_eG \oplus T_eH$ is determined by its two projections.

::: example ex:gliea-u2 (The groups $SU(2) \times U(1)$ and $U(2)$)
The map $F(A, z) = zA$ from $SU(2) \times U(1)$ to $U(2)$ is a homomorphism, because scalars commute with matrices. Its differential $(X, is) \mapsto X + isI$ is an isomorphism, since each $Y \in \mathfrak{u}(2)$ is $\big( Y - \frac{\operatorname{tr} Y}{2} I \big) + \frac{\operatorname{tr} Y}{2} I$. The kernel has two elements, $(I, 1)$ and $(-I, -1)$. So the two groups have isomorphic Lie algebras. The groups are not isomorphic, since their centers are not: the center of the first is $\{I, -I\} \times U(1)$, with two components, and that of the second is a circle. @exr:gliea-un-quotient treats $U(n)$.
:::

::: check chk:gliea-functor
1. Find the kernel and the rank of the homomorphism $\mathbb{R} \to U(1)$, $t \mapsto e^{it}$, and check part 2 of @prop:gliea-constant-rank.
2. Is there an injective homomorphism from $SU(2)$ to a Lie group of dimension 2?
3. The group $U(1) \times U(1)$ has the Lie algebra $\mathbb{R}^2$. Name two other connected Lie groups with this Lie algebra.
:::
