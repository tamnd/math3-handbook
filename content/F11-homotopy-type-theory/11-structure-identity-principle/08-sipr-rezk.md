---
title: The Rezk completion
---

The precategory $\mathcal{F}$ has the right morphisms but too few paths, and $\mathsf{FinSet}$ repairs this. Every precategory has such a repair. This section builds it inside the presheaves, with the Yoneda lemma as the tool.

Fix a precategory $\mathcal{A}$ whose objects and morphisms are both in $\mathcal{U}_i$. A *presheaf* on $\mathcal{A}$ is a functor $\mathcal{A}^{\mathrm{op}} \to \mathsf{Set}_i$. The presheaves form the precategory $\mathrm{PSh}(\mathcal{A}) := \mathrm{Fun}(\mathcal{A}^{\mathrm{op}}, \mathsf{Set}_i)$. Its objects lie in $\mathcal{U}_{i+1}$, since $\mathsf{Set}_i$ has its objects there, and its morphisms lie in $\mathcal{U}_i$. By @thm:sipr-sets-univalent and @thm:sipr-functors-univalent it is a univalent category; this uses the univalence axiom for $\mathcal{U}_i$ and for $\mathcal{U}_{i+1}$.

## The Yoneda lemma

For $a : \mathcal{A}_0$ the presheaf $\mathsf{y}(a)$ sends $c$ to the set $\mathrm{hom}(c, a)$ and a morphism $f : \mathrm{hom}(c, d)$ of $\mathcal{A}$ to the map $g \mapsto g \circ f$ from $\mathrm{hom}(d, a)$ to $\mathrm{hom}(c, a)$. A morphism $k : \mathrm{hom}(a, b)$ gives the natural transformation $\mathsf{y}(k)$ with components $g \mapsto k \circ g$. The functor laws hold by associativity, the unit laws and function extensionality. This is the *Yoneda embedding* $\mathsf{y} : \mathcal{A} \to \mathrm{PSh}(\mathcal{A})$.

::: lemma lem:sipr-yoneda (Yoneda lemma) {lean="none: Mathlib has it as CategoryTheory.yonedaEquiv and proves that CategoryTheory.yoneda is fully faithful; no tie in math3-lean yet"}
Let $P$ be a presheaf on $\mathcal{A}$ and $a : \mathcal{A}_0$.

1. The map $\gamma \mapsto \gamma_a(1_a)$ from $\mathrm{hom}(\mathsf{y}(a), P)$ to $P(a)$ is an equivalence.
2. The functor $\mathsf{y}$ is fully faithful.

The proof uses function extensionality for $\mathcal{U}_i$.
:::

::: proof
Part 1. For $x : P(a)$ define $\theta(x)$ by $\theta(x)_c(f) := P(f)(x)$ for $f : \mathrm{hom}(c, a)$. It is natural: for $g : \mathrm{hom}(d, c)$ we have $\theta(x)_d(f \circ g) = P(f \circ g)(x) = P(g)(P(f)(x))$, by the functor law of $P$, which reverses the order. We show that $\theta$ is an inverse with two homotopies. First, $\theta(x)_a(1_a) = P(1_a)(x) = x$. Second, let $\gamma : \mathrm{hom}(\mathsf{y}(a), P)$ and $f : \mathrm{hom}(c, a)$. Naturality of $\gamma$ at $f$, applied to $1_a$, gives
$$ P(f)(\gamma_a(1_a)) = \gamma_c(1_a \circ f) = \gamma_c(f). $$
So $\theta(\gamma_a(1_a))$ and $\gamma$ have equal components, and they are equal by function extensionality. Part 2 of @lem:eqvt-biinv-inverse finishes part 1.

Part 2. Take $P := \mathsf{y}(b)$, and call the map of part 1 $Y$. For $k : \mathrm{hom}(a, b)$ we get $Y(\mathsf{y}(k)) = k \circ 1_a = k$. So $Y \circ \mathsf{y}_{a,b}$ is homotopic to the identity. Since $Y$ and the identity are equivalences, so is $\mathsf{y}_{a,b}$, by @lem:eqvt-homotopic-equivalence and part 2 of @prop:eqvt-two-of-three.
:::

## The completion

::: proposition prop:sipr-rezk (The Rezk completion) {lean="none: the statement is about univalent categories, which the proof irrelevant equality of Lean cannot express; no tie in math3-lean yet"}
Let $\widehat{\mathcal{A}}$ be the full subcategory of $\mathrm{PSh}(\mathcal{A})$ on the presheaves $P$ with $\| \sum_{a : \mathcal{A}_0} (\mathsf{y}(a) \cong P) \|$. Then:

1. $\widehat{\mathcal{A}}$ is a univalent category, with objects in $\mathcal{U}_{i+1}$ and morphisms in $\mathcal{U}_i$;
2. the functor $I : \mathcal{A} \to \widehat{\mathcal{A}}$ with $I(a) := (\mathsf{y}(a), |(a, 1_{\mathsf{y}(a)})|)$ and $I(k) := \mathsf{y}(k)$ is fully faithful and essentially surjective.

The proof uses the univalence axiom for $\mathcal{U}_i$ and for $\mathcal{U}_{i+1}$.
:::

::: proof
Part 1. Being merely isomorphic to some $\mathsf{y}(a)$ is a proposition, by @def:trnc-propositional. So @lem:sipr-full-subcategory applies to the univalent category $\mathrm{PSh}(\mathcal{A})$.

Part 2. The morphisms of $\widehat{\mathcal{A}}$ are those of $\mathrm{PSh}(\mathcal{A})$, so $I$ is fully faithful by part 2 of @lem:sipr-yoneda. Let $(P, s)$ be an object of $\widehat{\mathcal{A}}$. The goal $\| \sum_a (I(a) \cong (P, s)) \|$ is a proposition. By @cor:trnc-recursion applied to $s$, it is enough to map each $(a, h)$ with $h : \mathsf{y}(a) \cong P$ to $|(a, h)|$. Here $h$ is an isomorphism $I(a) \cong (P, s)$, since the morphisms are the same.
:::

A univalent category $\widehat{\mathcal{A}}$ with a fully faithful and essentially surjective functor from $\mathcal{A}$ is a **Rezk completion** of $\mathcal{A}$. Such a functor is called a *weak equivalence*. The completion has a universal property, which we state and do not prove here [@hottbook2013, Section 9.9]. Let $\mathcal{B}$ be a univalent category. Then composition with $I$ gives a functor $\mathrm{Fun}(\widehat{\mathcal{A}}, \mathcal{B}) \to \mathrm{Fun}(\mathcal{A}, \mathcal{B})$ that is an equivalence on objects and on each set of morphisms. So every functor from $\mathcal{A}$ to a univalent category extends to $\widehat{\mathcal{A}}$, in a unique way. Ahrens, Kapulkin and Shulman proved these results [@ahrens2015].

Two examples show what the completion adds.

1. *Finite sets.* The functor $J : \mathcal{F} \to \mathsf{FinSet}$ of @sec:sipr-equivalences is a weak equivalence into a univalent category. So $\mathsf{FinSet}$ is a Rezk completion of $\mathcal{F}$, and by the universal property it agrees with $\widehat{\mathcal{F}}$ up to an equivalence of precategories.
2. *A group.* Let $G$ be a group with carrier in $\mathcal{U}_i$. A presheaf on $\mathbf{B}G$ is a set with an action of $G$ from the right. The presheaf $\mathsf{y}(\star)$ is the carrier of $G$, on which $G$ acts by right multiplication. The objects of $\widehat{\mathbf{B}G}$ are the $G$-sets that are merely isomorphic to it. Any two objects are merely equal, and the loops at $I(\star)$ correspond to the automorphisms of $\mathsf{y}(\star)$. By @lem:sipr-yoneda these are the morphisms $\star \to \star$, the elements of $G$. @fig:sipr-rezk compares $\mathbf{B}G$ with its completion.

::: figure fig:sipr-rezk {fig=f11-sipr-rezk width=0.85}
The precategory $\mathbf{B}G$ for $G = \mathbb{Z}/3$ and its Rezk completion. On the left, one object with three isomorphisms $0, 1, 2$ and no loop other than $\mathrm{refl}$. On the right, the object $I(\star)$ with three loops, one for each isomorphism, where $0$ gives $\mathrm{refl}$. The functor $I$ turns isomorphisms into paths.
:::

In the second example the completion has the same morphisms as $\mathbf{B}G$, and its type of objects has a single point up to mere paths, with loops $G$. The completion turned the isomorphisms of $\mathbf{B}G$ into paths. The construction raises the universe level of the objects by one, from $\mathcal{U}_i$ to $\mathcal{U}_{i+1}$. The book [@hottbook2013, Section 9.9] gives a second construction with a higher inductive type that stays in the universe of $\mathcal{A}$.

::: check chk:sipr-rezk

1. Why is $I_0 : \mathcal{A}_0 \to \widehat{\mathcal{A}}_0$ in general not an equivalence?
2. Let $\mathcal{A}$ be univalent. What does @thm:sipr-fully-faithful say about $I$?
3. In the second example, why does a loop at $I(\star)$ give an element of $G$?
:::
