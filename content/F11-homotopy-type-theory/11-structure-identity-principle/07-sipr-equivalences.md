---
title: Equivalences without choice
---

In set-based category theory a functor that is fully faithful and essentially surjective has an inverse up to isomorphism, but the proof picks a preimage for every object. The book [@hottbook2013, Section 9.4] notes that this statement is equivalent to the axiom of choice there. For univalent categories no choice is needed: the preimage is unique, so it can be defined. This section proves this, and shows with finite sets that the univalence of the source matters.

## Fully faithful functors

Let $F : \mathcal{A} \to \mathcal{B}$ be a functor between precategories.

1. $F$ is *fully faithful* if each map $F_{a,a'} : \mathrm{hom}(a, a') \to \mathrm{hom}(F(a), F(a'))$ is an equivalence.
2. $F$ is *essentially surjective* if for each $b : \mathcal{B}_0$ there merely is an object $a$ with an isomorphism $F(a) \cong b$, that is, $\| \sum_{a : \mathcal{A}_0} (F(a) \cong b) \|$ has an element.

A fully faithful functor also reflects isomorphisms. If $F(f)$ has the inverse $k$, then $F_{a,a'}^{-1}(k)$ is an inverse of $f$, since $F$ maps both composites to identities and $F_{a,a}$ and $F_{a',a'}$ are injective. So $F$ gives an equivalence $(a \cong a') \simeq (F(a) \cong F(a'))$.

::: theorem thm:sipr-fully-faithful (Fully faithful and essentially surjective functors) {lean="none: Mathlib has the class CategoryTheory.Functor.IsEquivalence and the noncomputable Functor.asEquivalence, which picks a preimage of each object by choice; the version without choice needs univalent categories; no tie in math3-lean yet"}
Let $\mathcal{A}$ be a univalent category, $\mathcal{B}$ a precategory and $F : \mathcal{A} \to \mathcal{B}$ a fully faithful and essentially surjective functor. Then $F$ is an equivalence of precategories (@def:sipr-functor). The proof uses no axiom of choice and no axiom beyond the univalence of $\mathcal{A}$.
:::

::: proof
The plan: show that each type $E(b) := \sum_{a : \mathcal{A}_0} (F(a) \cong b)$ is a proposition; get an element of it from essential surjectivity; build the inverse functor from these elements.

Step 1. Let $(a, h)$ and $(a', h')$ be elements of $E(b)$. The isomorphism $h'^{-1} \circ h : F(a) \cong F(a')$ is $F(g)$ for a unique isomorphism $g : a \cong a'$, since $F$ is fully faithful. Put $p := \mathrm{isotoid}(g) : a = a'$, which uses that $\mathcal{A}$ is univalent. By @thm:pths-sigma-paths it remains to show that $\mathrm{transport}^{x \mapsto F(x) \cong b}(p, h) = h'$. By part 2 of @prop:sipr-isomorphism-property it is enough to compare morphisms. The morphism of the transported isomorphism is the transport of $h$ (part 4 of @prop:pths-transport-laws, with the first projection). Part 3 of @prop:pths-transport-laws and part 3 of @lem:sipr-idtoiso-laws give
$$ \mathrm{transport}^{x \mapsto \mathrm{hom}(F(x), b)}(p, h) = h \circ \mathrm{idtoiso}(\mathrm{ap}_{F_0}(p))^{-1}. $$
A path induction on $p$ gives $\mathrm{idtoiso}(\mathrm{ap}_{F_0}(p)) = F(\mathrm{idtoiso}(p))$, since $F(1_a) = 1_{F(a)}$. Here $F(\mathrm{idtoiso}(p)) = F(g) = h'^{-1} \circ h$. So the right side is $h \circ h^{-1} \circ h' = h'$. Hence $E(b)$ is a proposition.

Step 2. Essential surjectivity gives an element of $\| E(b) \|$. By @cor:trnc-recursion, applied to the identity of the proposition $E(b)$, we get an element of $E(b)$. Call it $(G(b), \varepsilon_b)$, with $\varepsilon_b : F(G(b)) \cong b$.

Step 3. The functor $G$. For $k : \mathrm{hom}(b, b')$ put
$$ G(k) := F_{G(b), G(b')}^{-1}\bigl(\varepsilon_{b'}^{-1} \circ k \circ \varepsilon_b\bigr). $$
Then $F(G(k)) = \varepsilon_{b'}^{-1} \circ k \circ \varepsilon_b$. Both functor laws hold after applying $F$, and $F$ is injective on morphisms, so they hold. The same computation shows that $\varepsilon$ is natural: $\varepsilon_{b'} \circ F(G(k)) = k \circ \varepsilon_b$.

Step 4. The transformation $\eta : 1_{\mathcal{A}} \Rightarrow G F$. Put $\eta_a := F_{a, G(F(a))}^{-1}(\varepsilon_{F(a)}^{-1})$. It is an isomorphism since $F$ reflects isomorphisms. For $f : \mathrm{hom}(a, a')$ both $F(G(F(f)) \circ \eta_a)$ and $F(\eta_{a'} \circ f)$ are equal to $\varepsilon_{F(a')}^{-1} \circ F(f)$. So $\eta$ is natural, again since $F$ is injective on morphisms.
:::

The proof never chooses. Step 1 is the place where univalence acts: two preimages of $b$ are joined by a path, so "a preimage" is unique and Step 2 defines it.

## Finite sets and their skeleton

Let $\mathsf{FinSet}$ be the precategory whose objects are the sets $X$ in $\mathcal{U}_0$ with an element of $\| \sum_{n : \mathbb{N}} (X \simeq \mathrm{Fin}(n)) \|$, with all maps as morphisms. It is univalent, by the next lemma and @thm:sipr-sets-univalent.

::: lemma lem:sipr-full-subcategory (Full subcategories) {lean="none: Mathlib has CategoryTheory.ObjectProperty.FullSubcategory, whose objects carry proofs of a Prop; the univalence part has no counterpart; no tie in math3-lean yet"}
Let $\mathcal{A}$ be a univalent category and $Q : \mathcal{A}_0 \to \mathcal{U}$ a family of propositions. Let $\mathcal{A}_Q$ have the objects $\sum_{a} Q(a)$ and the morphisms, identities and composites of $\mathcal{A}$. Then $\mathcal{A}_Q$ is a univalent category. The proof uses no axiom.
:::

::: proof
Since $\mathcal{A}_Q$ has the morphisms of $\mathcal{A}$, the types $(a, s) \cong (b, t)$ in $\mathcal{A}_Q$ and $a \cong b$ in $\mathcal{A}$ are the same. The map $\mathrm{ap}_{\mathrm{pr}_1}$ from $(a, s) = (b, t)$ to $a = b$ is an equivalence by @prop:ntyp-subtype-paths, and so is $\mathrm{idtoiso}$ of $\mathcal{A}$. By path induction, $\mathrm{idtoiso}$ of $\mathcal{A}_Q$ is homotopic to their composite: at $\mathrm{refl}$ both give $1_a$. @prop:eqvt-two-of-three and @lem:eqvt-homotopic-equivalence finish the proof.
:::

The precategory $\mathcal{F}$ of @ex:sipr-precategory-examples has one object $n$ for each size. The functor $J : \mathcal{F} \to \mathsf{FinSet}$ sends $n$ to $\mathrm{Fin}(n)$ and each map to itself. It is fully faithful, since the morphisms are the same maps. It is essentially surjective, since an equivalence $X \simeq \mathrm{Fin}(n)$ gives an isomorphism $J(n) \cong X$. But $\mathcal{F}$ is not univalent (@ex:sipr-univalent-examples), and the conclusion of @thm:sipr-fully-faithful fails, as @fig:sipr-skeleton suggests.

::: figure fig:sipr-skeleton {fig=f11-sipr-skeleton width=0.85}
The skeleton $\mathcal{F}$ and the finite sets. On the left, the objects $0, 1, 2, 3$ of $\mathcal{F}$; the exchange is an isomorphism $2 \cong 2$ but gives no loop at $2$. On the right, finite sets; the exchange of $\mathrm{Fin}(2)$ gives the loop $\mathrm{ua}(\mathrm{exch})$. The functor $J$ sends $n$ to $\mathrm{Fin}(n)$.
:::

::: proposition prop:sipr-skeleton (No inverse for the skeleton) {lean="none: the proof uses univalence, which contradicts the proof irrelevant equality of Lean; no tie in math3-lean yet"}
There is no pair of a map $G_0 : \mathsf{FinSet}_0 \to \mathbb{N}$ and a family of isomorphisms $\varepsilon_X : \mathrm{Fin}(G_0(X)) \cong X$. In particular $J$ is not an equivalence of precategories. The proof uses the univalence axiom for $\mathcal{U}_0$.
:::

::: proof
Let $G_0$ and $\varepsilon$ be given. The type $\mathbf{2}$ is a set with an equivalence to $\mathrm{Fin}(2)$, so it gives an object $\mathbf{2}$ of $\mathsf{FinSet}$. The path $\mathrm{ua}(\mathrm{exch}) : \mathbf{2} = \mathbf{2}$ gives a loop $\ell$ at this object, by @prop:ntyp-subtype-paths twice. Apply $\mathrm{apd}_\varepsilon$ to $\ell$, for the family $Y \mapsto (\mathrm{Fin}(G_0(Y)) \to Y)$ of the underlying maps. By @prop:pths-transport-functions,
$$ \mathrm{transport}(\ell, \varepsilon_{\mathbf{2}}) = \lambda v.\, \mathrm{transport}^{Y \mapsto Y}\bigl(\ell, \varepsilon_{\mathbf{2}}(\mathrm{transport}^{Y \mapsto \mathrm{Fin}(G_0(Y))}(\ell^{-1}, v))\bigr). $$
The inner transport is along $\mathrm{ap}_{G_0}(\ell^{-1})$ by part 3 of @prop:pths-transport-laws, and this path is $\mathrm{refl}$, since $\mathbb{N}$ is a set. The outer transport is $\mathrm{exch}$ by @lem:uafe-transport-ua. So $\mathrm{apd}_\varepsilon(\ell)$ gives $\mathrm{exch}(\varepsilon_{\mathbf{2}}(v)) = \varepsilon_{\mathbf{2}}(v)$ for all $v$. Take $v := \varepsilon_{\mathbf{2}}^{-1}(0_{\mathbf{2}})$. Then $\mathrm{exch}(0_{\mathbf{2}}) = 0_{\mathbf{2}}$ up to paths, that is, $1_{\mathbf{2}} = 0_{\mathbf{2}}$, which @prop:mltt-true-false refutes. An equivalence of precategories would give such $G_0$ and $\varepsilon$.
:::

So each finite set merely has a size and an ordering, but the orderings cannot be chosen all at once. The precategory $\mathsf{FinSet}$ is the univalent one; $\mathcal{F}$ has the same morphisms but too few paths. @sec:sipr-rezk shows that every precategory has such a univalent partner.

::: check chk:sipr-equivalences

1. In Step 1 of the proof of @thm:sipr-fully-faithful, why is $g$ an isomorphism and not only a morphism?
2. Which object of $\mathsf{FinSet}$ has a loop that is not $\mathrm{refl}$, and which has none?
3. Does the proof of @prop:sipr-skeleton use the naturality of $\varepsilon$?
:::
