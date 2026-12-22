---
title: The Yoneda embedding
---

The hom-functors $\operatorname{Hom}(-, X)$, one for each object, are the values of one functor. This section shows that this functor loses nothing: a small category sits inside its category of presheaves as a full subcategory, up to equivalence. For a group this is Cayley's theorem, and for a poset it is the down-set embedding.

## The embedding

A morphism $h \colon X \to X'$ gives the natural transformation $\operatorname{Hom}(-, h) \colon \operatorname{Hom}(-, X) \Rightarrow \operatorname{Hom}(-, X')$, $g \mapsto h \circ g$. Since $\operatorname{Hom}(-, h' \circ h) = \operatorname{Hom}(-, h') \circ \operatorname{Hom}(-, h)$ and $\operatorname{Hom}(-, 1_X)$ is the identity, this is a functor.

::: definition def:yon-embedding (Yoneda embedding)
Let $\mathcal{C}$ be small. The **Yoneda embedding** is the functor $\mathsf{y} \colon \mathcal{C} \to [\mathcal{C}^{\mathrm{op}}, \mathsf{Set}]$ with $\mathsf{y}(X) = \operatorname{Hom}(-, X)$ and $\mathsf{y}(h) = \operatorname{Hom}(-, h)$.
:::

::: lean def:yon-embedding
:::

::: theorem thm:yon-embedding (The Yoneda embedding is fully faithful)
Let $\mathcal{C}$ be small. The functor $\mathsf{y}$ is fully faithful: for all objects $X$ and $X'$, the map $h \mapsto \operatorname{Hom}(-, h)$ is a bijection from $\operatorname{Hom}(X, X')$ to $\operatorname{Nat}(\operatorname{Hom}(-, X), \operatorname{Hom}(-, X'))$.
:::

::: proof
By @cor:yon-hom, each natural transformation $\operatorname{Hom}(-, X) \Rightarrow \operatorname{Hom}(-, X')$ is $\operatorname{Hom}(-, h)$ for exactly one $h \colon X \to X'$. This says that the map is surjective and injective.
:::

::: lean thm:yon-embedding
:::

So $\mathcal{C}$ is equivalent to the full subcategory of $[\mathcal{C}^{\mathrm{op}}, \mathsf{Set}]$ on the presheaves isomorphic to some $\operatorname{Hom}(-, X)$, which are the representable presheaves. This follows from @thm:eqv-criterion, since $\mathsf{y}$ is fully faithful and each such presheaf is isomorphic to an object in its image. A small category is, up to equivalence, a full subcategory of a category of functors to $\mathsf{Set}$, as a group is a group of permutations.

@fig:yon-embedding draws $\mathsf{y}$ for the category $\mathsf{2}$, with one morphism $a \colon 0 \to 1$. A presheaf on $\mathsf{2}$ is a map $F(a) \colon F(1) \to F(0)$. The presheaf $\mathsf{y}(0)$ is the map from $\operatorname{Hom}(1, 0) = \varnothing$ to $\operatorname{Hom}(0, 0) = \{1_0\}$, and $\mathsf{y}(1)$ is the map from $\{1_1\}$ to $\{a\}$. There is one natural transformation from $\mathsf{y}(0)$ to $\mathsf{y}(1)$, and none back, since no map goes from $\{1_1\}$ to $\varnothing$. These counts are the sizes of the hom-sets of $\mathsf{2}$, as @thm:yon-embedding says.

::: figure fig:yon-embedding {fig=f6-yon-embedding width=0.85}
The Yoneda embedding of the category $\mathsf{2}$. Left: the category $\mathsf{2}$, with $a \colon 0 \to 1$. Right: its image. Each presheaf is drawn as two sets, $F(1)$ above and $F(0)$ below, with the map $F(a)$ down. The accent arrow is $\mathsf{y}(a)$, with the component $1_0 \mapsto a$ at the object $0$. The program lists the natural transformations between $\mathsf{y}(0)$ and $\mathsf{y}(1)$, in both directions and from each to itself, and finds $1$, $0$, $1$ and $1$, the sizes of the hom-sets of $\mathsf{2}$.
:::

## Isomorphic objects

A fully faithful functor reflects isomorphisms (@lem:eqv-reflect). For the Yoneda embedding the proof works without any condition of size.

::: corollary cor:yon-iso (Objects with isomorphic hom-functors)
Let $\mathcal{C}$ be a locally small category, and let $X$ and $X'$ be objects. Then $X \cong X'$ exactly when $\operatorname{Hom}(-, X) \cong \operatorname{Hom}(-, X')$. More precisely, each natural isomorphism $\operatorname{Hom}(-, X) \Rightarrow \operatorname{Hom}(-, X')$ is $\operatorname{Hom}(-, h)$ for exactly one isomorphism $h \colon X \to X'$.
:::

::: proof
If $h$ is an isomorphism, $\operatorname{Hom}(-, h^{-1})$ is an inverse of $\operatorname{Hom}(-, h)$. Conversely, let $\alpha$ be a natural isomorphism with inverse $\beta$. By @cor:yon-hom, $\alpha = \operatorname{Hom}(-, h)$ and $\beta = \operatorname{Hom}(-, k)$ for some $h \colon X \to X'$ and $k \colon X' \to X$. Then $\operatorname{Hom}(-, k \circ h) = \beta \circ \alpha$ is the identity, which is $\operatorname{Hom}(-, 1_X)$. By the uniqueness in @cor:yon-hom, $k \circ h = 1_X$. In the same way $h \circ k = 1_{X'}$.
:::

::: lean cor:yon-iso
:::

So an object is fixed up to isomorphism by the morphisms into it, with their composites. The morphisms out of it do the same, by @cor:yon-covariant applied in the same way. This is the precise form of the sentence at the start of the chapter.

## Groups, posets and graphs

For the two categories of @sec:yon-cayley, the theorem gives back the two embeddings.

::: example ex:yon-embedding (The embedding for groups, posets and graphs)
1. *Groups.* Let $\mathcal{C} = \mathsf{B}G$. Then $\mathsf{y}(\ast)$ is $G$ with $G$ acting on the right by multiplication, and the natural transformations $\mathsf{y}(\ast) \Rightarrow \mathsf{y}(\ast)$ are the maps $\sigma \colon G \to G$ with $\sigma(h g) = \sigma(h) g$. By @thm:yon-embedding they are the maps $\mathsf{y}(g) = \lambda_g$, one for each $g$, and $\mathsf{y}$ preserves composites, so $g \mapsto \lambda_g$ is an isomorphism onto them. This is @thm:yon-cayley. Each $\lambda_g$ is a bijection of $G$, so $G$ is isomorphic to a subgroup of $S_G$, which is Cayley's theorem.
2. *Posets.* Let $\mathcal{C}$ be the category of a poset $P$. Then $\mathsf{y}(x)(y)$ has one element when $y \le x$ and none otherwise. So $\mathsf{y}(x)$ is the down-set $\mathord{\downarrow} x$, written as a presheaf as in @ex:yon-lemma. Between two such presheaves there is at most one natural transformation, and there is one exactly when the first down-set lies in the second. So @thm:yon-embedding says that $x \le x'$ exactly when $\mathord{\downarrow} x \subseteq \mathord{\downarrow} x'$. This is @prop:yon-down-sets.
3. *Graphs.* On the parallel pair, $\mathsf{y}(0)$ is one vertex and $\mathsf{y}(1)$ is one edge with two different ends. There are two morphisms of graphs from $\mathsf{y}(0)$ to $\mathsf{y}(1)$, which send the vertex to the source or to the target of the edge. They are $\mathsf{y}(u)$ and $\mathsf{y}(v)$.
:::

The test `TestEmbeddingIsFullyFaithful` counts the natural transformations $\mathsf{y}(x) \Rightarrow \mathsf{y}(x')$ for all objects of three finite categories: the parallel pair, the divisors of $12$, and $\mathsf{B}S_3$. Each count is the size of $\operatorname{Hom}(x, x')$. The test `TestCayley` checks part 1 for $S_3$: there are six transformations, the transformation of $g$ is the left multiplication by $g$, and $g \mapsto \lambda_g$ is an injective homomorphism $S_3 \to S_6$.

## Large categories

The functor category $[\mathcal{C}^{\mathrm{op}}, \mathsf{Set}]$ needs $\mathcal{C}$ small (@def:fnt-functor-category). For a large category such as $\mathsf{Set}$ or $\mathsf{Grp}$, the natural transformations between two presheaves can form a proper class, so the presheaves do not form a locally small category. The Yoneda lemma does not need this. It compares $\operatorname{Nat}(\operatorname{Hom}(-, X), F)$ with the set $F(X)$ one pair at a time. So part 1 of @thm:yon-lemma, @cor:yon-hom and @cor:yon-iso hold for every locally small category, and this is how the next section uses them.

::: check chk:yon-embedding
1. Let $\mathcal{C}$ be the category $\mathsf{3}$ of the order $0 < 1 < 2$. Write the presheaf $\mathsf{y}(1)$ as three sets and two maps.
2. Let $G = \mathbb{Z}/3$. Write $\mathsf{y}(1)$, as a map of $G$ to itself, and check that it commutes with each right multiplication.
3. Let $M$ be a monoid. Use @thm:yon-embedding for $\mathsf{B}M$ to show that $M$ is isomorphic to a monoid of maps $M \to M$, with composition. Must these maps be bijections?
:::
