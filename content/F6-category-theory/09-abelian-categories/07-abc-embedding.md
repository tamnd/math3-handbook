---
title: The embedding theorem
---

This section states the Freyd-Mitchell embedding theorem: each small abelian category is a full subcategory of a category of modules, by an exact functor. With it, the chases of @sec:abc-chase prove the five lemma and the snake lemma in every abelian category. A link section then points to A6, where these lemmas and the exactness of tensor and Hom come back for modules.

## The theorem

The proofs of @sec:abc-chase use elements of modules. An abelian category $\mathcal{A}$ has no elements, but it can have an exact functor to modules that loses no information. The theorem says that such a functor exists when the objects of $\mathcal{A}$ form a set.

::: theorem thm:abc-freyd-mitchell (The Freyd-Mitchell embedding theorem)
Let $\mathcal{A}$ be a small abelian category. Then there are a ring $R$ and a [[fully-faithful-functor|fully faithful]] exact functor $F \colon \mathcal{A} \to \mathsf{Mod}_R$.
:::

::: lean thm:abc-freyd-mitchell
:::

We state the theorem without proof. The **Freyd-Mitchell embedding theorem** needs more tools than this chapter has. One proof embeds $\mathcal{A}$ in the opposite $\mathcal{D}^{\mathrm{op}}$ of an abelian category $\mathcal{D}$ with infinite sums and an injective object $E$ that detects nonzero morphisms. Then $F$ is a hom-functor $\operatorname{Hom}(G, -)$ on $\mathcal{D}^{\mathrm{op}}$, where $G$ is a product of copies of $E$ in $\mathcal{D}$, and $R$ comes from the ring of endomorphisms of $G$. Three instances show what the theorem asserts.

1. *Finite abelian groups.* The inclusion of the finite abelian groups in $\mathsf{Ab} = \mathsf{Mod}_{\mathbb{Z}}$ is fully faithful and exact, since kernels and cokernels of finite groups are finite.
2. *Finitely generated modules.* For a Noetherian ring $R$, a submodule of a finitely generated module is finitely generated. So the finitely generated modules form an abelian full subcategory of $\mathsf{Mod}_R$, and the inclusion is exact.
3. *Representations.* For a group $G$, the functors $\mathsf{B}G \to \mathsf{Ab}$ are the modules over the group ring $\mathbb{Z}[G]$, and $[\mathsf{B}G, \mathsf{Ab}]$ is equivalent to $\mathsf{Mod}_{\mathbb{Z}[G]}$. An equivalence is fully faithful and exact. Here the category is not small, but the conclusion still holds.

## What the theorem buys

A [[faithful-functor|faithful]] exact functor $F \colon \mathcal{A} \to \mathcal{B}$ between abelian categories reflects zero objects. If $F(X) = 0$, then $F(1_X) = 0 = F(0)$, so $1_X = 0$ and $X$ is a zero object. It also reflects exactness. Let $F(A) \to F(B) \to F(C)$ be exact. Then $F(g f) = F(g) F(f) = 0$, so $g f = 0$ by faithfulness. The failure of exactness at $B$ is measured by the cokernel $H$ of the map $\operatorname{im} f \to \ker g$. An exact functor keeps kernels, cokernels and images, so $F(H)$ is the same object for the sequence $F(A) \to F(B) \to F(C)$. This object is $0$, so $H = 0$, and $A \to B \to C$ is exact. In the same way $F$ reflects monomorphisms and epimorphisms.

Now let $\mathcal{A}$ be any abelian category, and take a diagram in $\mathcal{A}$ with finitely many objects and morphisms. @exr:abc-mitchell shows that the diagram lies in a small full subcategory $\mathcal{A}_0$ that is abelian and has the kernels, cokernels and biproducts of $\mathcal{A}$. Apply @thm:abc-freyd-mitchell to $\mathcal{A}_0$. The diagram goes to a diagram of modules with the same exact rows and the same commuting squares. For the five lemma, the chase shows that $F(a_3)$ is an isomorphism, so $a_3$ is mono and epi, and an isomorphism. For the snake lemma, the connecting map $\delta$ of modules is a morphism $F(\ker c) \to F(\operatorname{coker} a)$. Since $F$ is full, it is $F(\delta)$ for a morphism $\delta$ of $\mathcal{A}_0$, and the six-term sequence is exact in $\mathcal{A}$ because $F$ reflects exactness. So:

1. @thm:abc-five and @thm:abc-snake hold in every abelian category.
2. @lem:abc-three-by-three holds in every abelian category.
3. Each statement about a finite diagram that the theorem proves for modules, in terms of exactness, commuting squares, monomorphisms and epimorphisms, holds in every abelian category.

The theorem does not transfer statements about infinite sums or products. A category of sheaves is abelian, but infinite products of sheaves need not be exact, while products of modules are exact. Grothendieck's axioms AB3 to AB5 (@exr:abc-grothendieck) sort the abelian categories by such properties.

## Modules, tensors and homological algebra {#sec:abc-link-a6 link=A6}

This section links the chapter to A6, and the rest of the book does not depend on it. A6 proves the [[five-lemma|five lemma]] (@thm:exsq-five) and the short five lemma (@prop:exsq-short-five) for modules, and the [[snake-lemma|snake lemma]] (@thm:exsq-snake) with its connecting homomorphism. These are the module cases of @thm:abc-five and @thm:abc-snake. A6 also proves that the tensor product of modules is right exact (@thm:tnsm-right-exact, in @sec:tnsm-right-exact) and that Hom is left exact (@thm:hadj-left-exact, in @sec:hadj-left-exact). @prop:abc-adjoint-exact gives both from the tensor-Hom adjunction of modules.

A module $P$ is projective when $\operatorname{Hom}(P, -)$ is exact (@def:proj-projective), and a module $I$ is injective when $\operatorname{Hom}(-, I)$ is exact (@def:injf-injective). These definitions make sense in any abelian category. A10 (Homological Algebra) builds the derived functors of a left exact or right exact functor from projective and injective resolutions. The derived functors of $\operatorname{Hom}$ and $\otimes$ measure how far these functors are from exact.

::: check chk:abc-embedding
1. Why does a faithful exact functor send a nonzero object to a nonzero object?
2. The functor $\mathsf{Ab} \to \mathsf{Ab}$, $A \mapsto A \oplus A$, is faithful and exact. Is it full?
3. In the proof of the snake lemma in $\mathcal{A}$, where does the fullness of $F$ enter?
:::
