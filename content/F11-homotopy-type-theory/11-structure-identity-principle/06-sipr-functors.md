---
title: Functor categories
---

The functors between two precategories form a precategory, with the natural transformations as morphisms. If the target is univalent, then so is this precategory, whatever the source. The proof is a direct computation with transport, and @sec:sipr-rezk uses the result for presheaves.

## The precategory of functors

Let $\mathcal{A}$ and $\mathcal{B}$ be precategories, and let $\mathcal{U}$ be a universe that contains their types of objects and of morphisms. The precategory $\mathrm{Fun}(\mathcal{A}, \mathcal{B})$ has the functors $F : \mathcal{A} \to \mathcal{B}$ as objects and the natural transformations $F \Rightarrow G$ as morphisms (@def:sipr-functor). The identity $1_F$ has the components $1_{F(a)}$, and $(\delta \circ \gamma)_a := \delta_a \circ \gamma_a$.

A natural transformation is a family of morphisms in $\prod_{a} \mathrm{hom}(F(a), G(a))$, a set by part 4 of @thm:ntyp-closure, with naturality as a proposition. So $\mathrm{hom}(F, G)$ is a set, and two natural transformations are equal when their components are equal, by @prop:ntyp-subtype-paths and function extensionality. The laws of $\mathrm{Fun}(\mathcal{A}, \mathcal{B})$ follow from those of $\mathcal{B}$, one component at a time. In this section function extensionality is used for $\mathcal{U}$, and so the univalence axiom for $\mathcal{U}$.

The *opposite* precategory $\mathcal{A}^{\mathrm{op}}$ has the same objects, $\mathrm{hom}_{\mathcal{A}^{\mathrm{op}}}(a, b) := \mathrm{hom}_{\mathcal{A}}(b, a)$, and the composites of $\mathcal{A}$ in the other order. A functor $\mathcal{A}^{\mathrm{op}} \to \mathcal{B}$ reverses the direction of morphisms of $\mathcal{A}$.

::: lemma lem:sipr-natural-iso (Natural isomorphisms) {lean="none: Mathlib has one direction as CategoryTheory.NatIso.isIso_of_isIso_app and the other as an instance; no tie in math3-lean yet"}
A natural transformation $\gamma : F \Rightarrow G$ is an isomorphism in $\mathrm{Fun}(\mathcal{A}, \mathcal{B})$ if and only if each component $\gamma_a$ is an isomorphism in $\mathcal{B}$.
:::

::: proof
If $\delta$ is an inverse of $\gamma$, then $\delta_a$ is an inverse of $\gamma_a$, by the components of the two paths. Conversely, put $\delta_a := \gamma_a^{-1}$. For $f : \mathrm{hom}(a, b)$, naturality of $\gamma$ gives $\gamma_b \circ F(f) = G(f) \circ \gamma_a$. Composing with $\delta_b$ on the left and with $\delta_a$ on the right gives $F(f) \circ \delta_a = \delta_b \circ G(f)$, which is the naturality of $\delta$. The two paths $\delta \circ \gamma = 1_F$ and $\gamma \circ \delta = 1_G$ hold in each component, so they hold.
:::

## The theorem

Write $F_0$ for the map of objects of a functor $F$, and $\mathrm{ap}_0$ for $\mathrm{ap}$ of $F \mapsto F_0$. Also write $\mathrm{idtoiso}$ for the maps of both $\mathcal{B}$ and $\mathrm{Fun}(\mathcal{A}, \mathcal{B})$. Two facts about paths come first. Neither uses that $\mathcal{B}$ is univalent.

::: lemma lem:sipr-functor-paths (Paths of functors) {lean="none: in Lean the equality of functors is a proposition, so these computations with paths have no content there; no tie in math3-lean yet"}
Let $F, G : \mathcal{A} \to \mathcal{B}$ be functors and $q : F = G$.

1. For each $a : \mathcal{A}_0$ there is a path $\mathrm{idtoiso}(q)_a = \mathrm{idtoiso}(\mathrm{happly}(\mathrm{ap}_0(q))(a))$.
2. Let $K_0 : \mathcal{A}_0 \to \mathcal{B}_0$ and $r : F_0 = K_0$. Let $\Phi(K_0)$ be the type of maps of morphisms over $K_0$. Then for $f : \mathrm{hom}(a, b)$ there is a path
$$ \mathrm{transport}^{\Phi}(r, F_1)(f) = \mathrm{idtoiso}(r_b) \circ F(f) \circ \mathrm{idtoiso}(r_a)^{-1}, $$
where $F_1$ is the map of morphisms of $F$ and $r_a := \mathrm{happly}(r)(a)$.
3. If $q' : F = G$ is a path with $\mathrm{happly}(\mathrm{ap}_0(q'))(a) = \mathrm{happly}(\mathrm{ap}_0(q))(a)$ for all $a$, then $q' = q$.
:::

::: proof
Part 1. By based path induction on $q$ take $q \equiv \mathrm{refl}_F$. Both sides are $1_{F(a)}$, since $\mathrm{ap}_0(\mathrm{refl}) \equiv \mathrm{refl}$ and $\mathrm{happly}(\mathrm{refl}) \equiv \lambda a.\, \mathrm{refl}$.

Part 2. By based path induction on $r$ take $r \equiv \mathrm{refl}_{F_0}$. The left side is $F(f)$ and the right side is $1 \circ F(f) \circ 1$, which the unit laws turn into $F(f)$.

Part 3. A functor is a triple $(F_0, F_1, \lambda)$ with laws $\lambda$. Over a fixed $F_0$, the pairs $(F_1, \lambda)$ form a set: $\Phi(F_0)$ is a product of function types into sets, and the laws are propositions. By @thm:pths-sigma-paths a path $F = G$ is a pair of a path $F_0 = G_0$ and a path in this set, and the second part is unique by @prop:ntyp-prop-characterization. So $\mathrm{ap}_0(q') = \mathrm{ap}_0(q)$ implies $q' = q$; here the first part of the pair is $\mathrm{ap}_0$, by path induction. Since $\mathrm{happly}$ is an equivalence (@thm:uafe-funext), the hypothesis gives $\mathrm{ap}_0(q') = \mathrm{ap}_0(q)$.
:::

::: theorem thm:sipr-functors-univalent (Functor categories are univalent) {lean="none: the statement needs univalent categories, which the proof irrelevant equality of Lean cannot express; no tie in math3-lean yet"}
Let $\mathcal{A}$ be a precategory and $\mathcal{B}$ a univalent category. Then $\mathrm{Fun}(\mathcal{A}, \mathcal{B})$ is a univalent category. The proof uses the univalence axiom for $\mathcal{U}$, through function extensionality.
:::

::: proof
We build a map $\mathrm{isotoid}$ back from isomorphisms to paths and prove both homotopies. Then $\mathrm{idtoiso}$ has an inverse with two homotopies, and part 2 of @lem:eqvt-biinv-inverse makes it an equivalence.

The map. Let $\gamma : F \cong G$. Each $\gamma_a$ is an isomorphism by @lem:sipr-natural-iso. Put $r := \mathrm{funext}(\lambda a.\, \mathrm{isotoid}(\gamma_a)) : F_0 = G_0$, so that $r_a = \mathrm{isotoid}(\gamma_a)$ and $\mathrm{idtoiso}(r_a) = \gamma_a$. Part 2 of @lem:sipr-functor-paths gives
$$ \mathrm{transport}^{\Phi}(r, F_1)(f) = \gamma_b \circ F(f) \circ \gamma_a^{-1} = G(f), $$
where the second path is naturality, $\gamma_b \circ F(f) = G(f) \circ \gamma_a$, composed with $\gamma_a^{-1}$ on the right. Function extensionality turns these paths into a path $\mathrm{transport}^{\Phi}(r, F_1) = G_1$. The laws are propositions, so @thm:pths-sigma-paths gives a path $\mathrm{isotoid}(\gamma) : F = G$ with $\mathrm{ap}_0(\mathrm{isotoid}(\gamma)) = r$.

First homotopy. Two isomorphisms of functors are equal when their components are equal. By part 1 of @lem:sipr-functor-paths,
$$ \mathrm{idtoiso}(\mathrm{isotoid}(\gamma))_a = \mathrm{idtoiso}(\mathrm{happly}(r)(a)) = \mathrm{idtoiso}(\mathrm{isotoid}(\gamma_a)) = \gamma_a. $$

Second homotopy. Let $q : F = G$ and $\gamma := \mathrm{idtoiso}(q)$. By part 1 of @lem:sipr-functor-paths, $\gamma_a = \mathrm{idtoiso}(\mathrm{happly}(\mathrm{ap}_0(q))(a))$. So
$$ \mathrm{happly}(\mathrm{ap}_0(\mathrm{isotoid}(\gamma)))(a) = \mathrm{isotoid}(\gamma_a) = \mathrm{happly}(\mathrm{ap}_0(q))(a), $$
since $\mathrm{isotoid}$ of $\mathcal{B}$ is inverse to $\mathrm{idtoiso}$. Part 3 of @lem:sipr-functor-paths gives $\mathrm{isotoid}(\mathrm{idtoiso}(q)) = q$.
:::

The source $\mathcal{A}$ needs no condition at all. For example, $\mathrm{Fun}(\mathbf{B}G, \mathsf{Set}_i)$ is univalent although $\mathbf{B}G$ is not. Its objects are the sets with an action of $G$, and its isomorphisms are the bijections that respect the action. So two $G$-sets are equal exactly when they are isomorphic.

::: check chk:sipr-functors

1. In $\mathrm{Fun}(\mathbf{B}G, \mathsf{Set}_i)$, write out what a natural transformation between two functors is.
2. Why does the proof of @thm:sipr-functors-univalent need no univalence of $\mathcal{A}$?
3. Where does the proof use naturality of $\gamma$?
:::
