---
title: Preservation and creation
---

A functor sends a cone to a cone. Sometimes it also sends a limit to a limit, and sometimes a limit downstairs comes from exactly one limit upstairs. This section names these properties, and finds them for the hom-functors, the forgetful functors and the functor categories.

## Three properties

Let $F \colon \mathcal{C} \to \mathcal{E}$ be a functor, and let $D \colon J \to \mathcal{C}$ be a diagram. A cone $(T, t)$ over $D$ gives the cone $(F(T), F t)$ over $F \circ D$, with legs $F(t_i)$, since $F(D(u)) \circ F(t_i) = F(D(u) \circ t_i) = F(t_j)$.

::: definition def:lim-preserves (Preserving, reflecting and creating limits)
Let $F \colon \mathcal{C} \to \mathcal{E}$ be a functor, and let $D \colon J \to \mathcal{C}$ be a diagram with $J$ small.

1. $F$ preserves the limit of $D$ when, for each limit $(L, p)$ of $D$, the cone $(F(L), F p)$ is a limit of $F \circ D$. We say that $F$ **preserves limits** when it preserves the limit of each such diagram.
2. $F$ reflects the limits of $D$ when a cone $(T, t)$ over $D$ is a limit whenever $(F(T), F t)$ is a limit of $F \circ D$.
3. $F$ creates the limits of $D$ when it reflects them, and for each limit $(M, q)$ of $F \circ D$ there are a cone $(T, t)$ over $D$ and an isomorphism of cones from $(F(T), F t)$ to $(M, q)$. We say that $F$ **creates limits** when it creates the limits of each such diagram.

Preserving, reflecting and creating colimits are the dual properties.
:::

::: lean def:lim-preserves
:::

Two facts make these properties easy to use. First, a cone $(T, t)$ that is isomorphic to a limit $(L, p)$ by an isomorphism of cones $m \colon T \to L$ is itself a limit. A cone $(S, s)$ factors through $L$ by exactly one $h$, so it factors through $T$ by $m^{-1} \circ h$ and by no other morphism. Second, by @thm:lim-unique, a functor preserves the limit of $D$ as soon as it sends one limit of $D$ to a limit.

Creation is the strongest of the three properties.

::: lemma lem:lim-creates-preserves (Creation gives limits)
Let $F$ create the limits of $D$, and let $F \circ D$ have a limit. Then $D$ has a limit, and $F$ preserves it.
:::

::: proof
Let $(M, q)$ be a limit of $F \circ D$. By the definition there is a cone $(T, t)$ over $D$ with $(F(T), F t)$ isomorphic to $(M, q)$. By the first fact above, $(F(T), F t)$ is a limit of $F \circ D$. Since $F$ reflects the limits of $D$, $(T, t)$ is a limit of $D$. Since $F$ sends this limit to a limit, it preserves the limit of $D$.
:::

::: lean lem:lim-creates-preserves
:::

## Hom-functors

The hom-functors preserve all limits. This is the definition of a limit, read in $\mathsf{Set}$.

::: theorem thm:lim-hom-preserves (Hom-functors preserve limits)
Let $\mathcal{C}$ be locally small, and let $X$ be an object of $\mathcal{C}$. The hom-functor $\operatorname{Hom}(X, -) \colon \mathcal{C} \to \mathsf{Set}$ preserves limits. In particular,
$$ \operatorname{Hom}(X, \lim D) \cong \lim_i \operatorname{Hom}(X, D(i)) $$
for each diagram $D$ with a limit, by the map $h \mapsto (p_i \circ h)_i$.
:::

::: proof
Let $(L, p)$ be a limit of $D \colon J \to \mathcal{C}$. By @prop:lim-set, a limit of the diagram $i \mapsto \operatorname{Hom}(X, D(i))$ is the set $K$ of the compatible families: the families $(h_i)$ with $h_i \colon X \to D(i)$ and $D(u) \circ h_i = h_j$ for each $u \colon i \to j$. Such a family is a cone over $D$ with apex $X$. By @def:lim-limit it is $(p_i \circ h)_i$ for exactly one $h \colon X \to L$. So the map $h \mapsto (p_i \circ h)_i$ is a bijection from $\operatorname{Hom}(X, L)$ to $K$.

The bijection is an isomorphism of cones: the image of the cone $\operatorname{Hom}(X, p)$ has the legs $h \mapsto p_i \circ h$, and these are the projections of $K$ after the bijection. So $\operatorname{Hom}(X, L)$ with these legs is a limit, by the first fact of this section.
:::

::: lean thm:lim-hom-preserves
:::

The theorem says that a morphism into a limit is a compatible family of morphisms into the pieces. Three cases are familiar.

1. A map into a product is a pair of maps: $\operatorname{Hom}(X, Y \times Z) \cong \operatorname{Hom}(X, Y) \times \operatorname{Hom}(X, Z)$.
2. The forgetful functor $U \colon \mathsf{Grp} \to \mathsf{Set}$ is isomorphic to $\operatorname{Hom}(\mathbb{Z}, -)$, since a homomorphism $\mathbb{Z} \to G$ is determined by the image of $1$, and every image is possible. So $U$ preserves limits, and so do the forgetful functors from $\mathsf{Ring}$, isomorphic to $\operatorname{Hom}(\mathbb{Z}[x], -)$, and from $\mathsf{Top}$, isomorphic to $\operatorname{Hom}(\{\ast\}, -)$. A functor that is isomorphic to one that preserves limits preserves limits too, since the natural isomorphism gives an isomorphism of cones.
3. In $\mathsf{Mod}_R$, a homomorphism from $R$ is the image of $1$. So the elements of a kernel, a product or a pullback of modules are the elements of the same construction in $\mathsf{Set}$.

The contravariant hom-functor turns colimits into limits: $\operatorname{Hom}(\operatorname{colim} D, X) \cong \lim_i \operatorname{Hom}(D(i), X)$ (@exr:lim-hom-colimits). A map out of a coproduct $Y \sqcup Z$ is a pair of maps out of $Y$ and $Z$, and a map out of a coequalizer is a map that agrees on the two images.

## Forgetful functors

The forgetful functor of groups does more than preserve limits. A group structure on a limit of sets exists, and it is unique when we ask that the legs be homomorphisms.

::: proposition prop:lim-grp-creates (The forgetful functor of groups creates limits)
The forgetful functor $U \colon \mathsf{Grp} \to \mathsf{Set}$ creates limits.
:::

::: proof
Let $D \colon J \to \mathsf{Grp}$ be a diagram with $J$ small, and let $(M, q)$ be a limit of $U \circ D$. Let $K$ be the set of the compatible families of @prop:lim-set. It is a subgroup of the direct product $\prod_i D(i)$: if $(x_i)$ and $(y_i)$ are compatible, then $D(u)(x_i y_i) = D(u)(x_i) D(u)(y_i) = x_j y_j$, and the same holds for the identity and the inverses. By @thm:lim-unique there is an isomorphism of cones $m \colon M \to K$ in $\mathsf{Set}$. Give $M$ the group law $x \cdot y = m^{-1}(m(x) m(y))$. Then $m$ is an isomorphism of groups, and each $q_i$ is the projection $K \to D(i)$ after $m$, so it is a homomorphism. This gives a cone in $\mathsf{Grp}$ whose image under $U$ is $(M, q)$ itself.

For the reflection, let $(T, t)$ be a cone in $\mathsf{Grp}$ whose image is a limit in $\mathsf{Set}$. Two elements $a, b \in T$ with $t_i(a) = t_i(b)$ for all $i$ are equal. Indeed, the maps from a one-point set to $a$ and to $b$ factor the same cone over $U \circ D$, and a cone factors through a limit in only one way. Let $(S, s)$ be a cone of groups. There is exactly one map $h \colon S \to T$ with $t_i \circ h = s_i$. For $x, y \in S$,
$$ t_i(h(xy)) = s_i(xy) = s_i(x) s_i(y) = t_i(h(x)) \, t_i(h(y)) = t_i(h(x) h(y)) $$
for all $i$, so $h(xy) = h(x) h(y)$. So $h$ is a homomorphism, and it is the only one that factors the cone, since it is the only map of sets.
:::

::: lean prop:lim-grp-creates
:::

The same proof shows that the forgetful functors from $\mathsf{Ab}$, $\mathsf{Ring}$, $\mathsf{CRing}$ and $\mathsf{Mod}_R$ to $\mathsf{Set}$ create limits. These categories have all limits because $\mathsf{Set}$ has them, by @lem:lim-creates-preserves. The forgetful functors do not preserve colimits.

1. The initial object of $\mathsf{Grp}$ is the trivial group. Its underlying set has one element, and the initial object of $\mathsf{Set}$ is the empty set.
2. The coproduct $\mathbb{Z}/2 \ast \mathbb{Z}/2$ is infinite, by @sec:lim-products. The disjoint union of two sets of size $2$ has $4$ elements. So $U$ does not preserve binary coproducts.
3. The inclusion $\mathsf{Ab} \to \mathsf{Grp}$ preserves limits, since a product or an equalizer of abelian groups is abelian. It does not preserve coproducts: $\mathbb{Z} \oplus \mathbb{Z}$ is abelian, and $\mathbb{Z} \ast \mathbb{Z}$ is not.

Chapter 6 explains this pattern. A functor with a left adjoint preserves limits, and the forgetful functors have the free functors as left adjoints. So a forgetful functor that does not preserve colimits has no right adjoint.

The forgetful functor $U \colon \mathsf{Top} \to \mathsf{Set}$ behaves in a new way. By @thm:lim-top, the limit and the colimit of a diagram of spaces have the limit and the colimit of the underlying sets as underlying sets. So $U$ preserves limits and colimits. But $U$ does not reflect them.

1. Let $\mathbb{R}_d$ be the set $\mathbb{R}$ with the discrete topology. The identity $\mathbb{R}_d \to \mathbb{R}$ is a cone over the diagram with one object $\mathbb{R}$ and its identity. Its image in $\mathsf{Set}$ is a bijection, so it is a limit there. It is not a limit in $\mathsf{Top}$, since the cone $1_{\mathbb{R}}$ does not factor through it by a continuous map.
2. The set $\mathbb{R}^2$ with the discrete topology and the two projections is a cone over the pair $\mathbb{R}, \mathbb{R}$. Its image is a product in $\mathsf{Set}$. It is not a product in $\mathsf{Top}$, since the product topology is not discrete.
3. Dually, the identity $\mathbb{R} \to \mathbb{R}_i$ to the indiscrete topology is a cocone over the diagram with one object $\mathbb{R}$. It is a colimit in $\mathsf{Set}$, and not in $\mathsf{Top}$.

So $U$ creates neither limits nor colimits. A cone of spaces is a limit only when its apex has the right topology, and the sets do not see the topology.

## Limits in functor categories

A diagram in a functor category $[\mathcal{C}, \mathcal{E}]$ gives a diagram in $\mathcal{E}$ at each object of $\mathcal{C}$. Limits are computed there, one object at a time.

::: theorem thm:lim-pointwise (Limits in a functor category)
Let $\mathcal{C}$ and $J$ be small, and let $D \colon J \to [\mathcal{C}, \mathcal{E}]$ be a diagram. For each object $X$ of $\mathcal{C}$, let $D_X \colon J \to \mathcal{E}$ be the diagram $i \mapsto D(i)(X)$, and let $(L(X), p_X)$ be a limit of $D_X$. Then there is exactly one way to make $L$ a functor $\mathcal{C} \to \mathcal{E}$ such that each family $p_i = (p_{i, X})_X$ is a natural transformation $L \Rightarrow D(i)$. With this functor, $(L, p)$ is a limit of $D$. In particular, $[\mathcal{C}, \mathcal{E}]$ is complete when $\mathcal{E}$ is complete.
:::

::: proof
Let $f \colon X \to Y$ be a morphism of $\mathcal{C}$. For $u \colon i \to j$ in $J$, the naturality of $D(u)$ gives $D(u)_Y \circ D(i)(f) = D(j)(f) \circ D(u)_X$. So
$$ D(u)_Y \circ D(i)(f) \circ p_{i, X} = D(j)(f) \circ D(u)_X \circ p_{i, X} = D(j)(f) \circ p_{j, X} , $$
and the morphisms $D(i)(f) \circ p_{i, X}$ form a cone over $D_Y$ with apex $L(X)$. So there is exactly one $L(f) \colon L(X) \to L(Y)$ with
$$ p_{i, Y} \circ L(f) = D(i)(f) \circ p_{i, X} \quad \text{for all } i . $$
This equation is the naturality square of $p_i$ at $f$, so $L(f)$ has no other choice. For $g \colon Y \to Z$, both $L(g) \circ L(f)$ and $L(g \circ f)$ satisfy the equation of $g \circ f$, by two uses of the equation. They factor the same cone over $D_Z$, so they are equal. In the same way, $L(1_X) = 1_{L(X)}$. So $L$ is a functor, each $p_i$ is natural, and $(L, p)$ is a cone over $D$, since $D(u) \circ p_i = p_j$ holds at each $X$.

Let $(T, t)$ be a cone over $D$, with $t_i \colon T \Rightarrow D(i)$. At each $X$, the morphisms $t_{i, X}$ form a cone over $D_X$, so there is exactly one $m_X \colon T(X) \to L(X)$ with $p_{i, X} \circ m_X = t_{i, X}$. For $f \colon X \to Y$, the morphisms $L(f) \circ m_X$ and $m_Y \circ T(f)$ both give
$$ p_{i, Y} \circ L(f) \circ m_X = D(i)(f) \circ t_{i, X} = t_{i, Y} \circ T(f) = p_{i, Y} \circ m_Y \circ T(f) . $$
They factor the same cone over $D_Y$, so they are equal, and $m$ is natural. It is the only morphism of cones, since each component is unique.
:::

::: lean thm:lim-pointwise
:::

The dual statement computes colimits at each object, so $[\mathcal{C}, \mathsf{Set}]$ is complete and cocomplete. Three examples follow.

1. *Actions.* The $G$-sets are the functors $\mathsf{B}G \to \mathsf{Set}$. The product of two $G$-sets $X$ and $Y$ is $X \times Y$ with $g \cdot (x, y) = (g \cdot x, g \cdot y)$. The coproduct is the disjoint union, with $G$ acting on each part.
2. *Arrows.* The functors $\mathsf{2} \to \mathsf{Set}$ are the maps $f \colon A \to B$. The product of $f$ and $f' \colon A' \to B'$ is $f \times f' \colon A \times A' \to B \times B'$.
3. *Presheaves.* For a space $X$, the presheaves on the poset of the open sets of $X$ form a functor category. The product of the presheaves $C(-, \mathbb{R})$ and $C(-, \mathbb{Z})$ assigns $C(V, \mathbb{R}) \times C(V, \mathbb{Z})$ to the open set $V$.

The theorem gives a rule for exchanging two limits. Let $I$ and $J$ be small, and let $D \colon I \times J \to \mathcal{E}$ be a functor. By @thm:fnt-bifunctor, $D$ is a functor $I \to [J, \mathcal{E}]$, and also a functor $J \to [I, \mathcal{E}]$.

::: corollary cor:lim-commute (Limits commute with limits)
Let $\mathcal{E}$ be complete, and let $D \colon I \times J \to \mathcal{E}$ be a functor with $I$ and $J$ small. Then
$$ \lim_{i} \lim_{j} D(i, j) \cong \lim_{(i, j)} D(i, j) \cong \lim_{j} \lim_{i} D(i, j) . $$
:::

::: proof
A cone with apex $T$ over the diagram $i \mapsto \lim_j D(i, j)$ is a family of morphisms $T \to \lim_j D(i, j)$ that is compatible in $i$. By @def:lim-limit, each such morphism is a family $T \to D(i, j)$ that is compatible in $j$. So the cone is a family $t_{ij} \colon T \to D(i, j)$ that is compatible with the morphisms of $I$ and of $J$. These generate the morphisms of $I \times J$, so this is a cone over $D$. The correspondence is natural in $T$, so the two limits represent the same presheaf $\operatorname{Cone}(-, D)$, and they are isomorphic by @prop:lim-representation and @thm:yon-unique. The second isomorphism follows by symmetry.
:::

::: lean cor:lim-commute
:::

For example, $(X \times Y) \times Z \cong X \times (Y \times Z)$, since both are the limit of the discrete diagram on three objects. The kernel of $f \times f' \colon A \times A' \to B \times B'$ in $\mathsf{Grp}$ is $\ker f \times \ker f'$, since a kernel is an equalizer, and equalizers commute with products. Limits do not commute with colimits in general. @sec:lim-filtered finds a case where they do.

::: check chk:lim-preservation
1. Does the forgetful functor $\mathsf{Ab} \to \mathsf{Set}$ send the coproduct $\mathbb{Z} \oplus \mathbb{Z}$, with its two inclusions, to a coproduct of sets?
2. Show that the functor $\operatorname{Hom}(\{\ast\}, -) \colon \mathsf{Top} \to \mathsf{Set}$ is isomorphic to the forgetful functor.
3. Let $G = \mathbb{Z}/2$ act on $X = G$ by addition, and on a one-point set $Y$. Find the number of elements and the number of orbits of the product and of the coproduct of $X$ and $Y$ in the category of $G$-sets.
:::
