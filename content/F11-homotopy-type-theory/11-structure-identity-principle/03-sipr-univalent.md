---
title: Univalent categories
---

A precategory has two kinds of arrows between two objects: paths in $\mathcal{A}_0$ and isomorphisms. A path gives an isomorphism by path induction. A univalent category is a precategory in which this map is an equivalence, so that the paths are exactly the isomorphisms. This section defines the map, proves its laws, and shows that the sets of one universe form a univalent category.

## From paths to isomorphisms

Let $\mathcal{A}$ be a precategory and $a : \mathcal{A}_0$. By based path induction we define
$$ \mathrm{idtoiso}_{a,b} : (a = b) \to (a \cong b), \qquad \mathrm{idtoiso}_{a,a}(\mathrm{refl}_a) := 1_a, $$
where $1_a$ is the isomorphism with inverse $1_a$ and the two unit laws as paths. We drop the indices $a, b$ when they are clear.

::: lemma lem:sipr-idtoiso-laws (Laws of idtoiso) {lean="none: in Lean the equality of objects is a proposition with one proof, so the map from equalities to isomorphisms carries no data; no tie in math3-lean yet"}
Let $p : a = b$ and $q : b = c$ in $\mathcal{A}_0$. There are paths

1. $\mathrm{idtoiso}(p \bullet q) = \mathrm{idtoiso}(q) \circ \mathrm{idtoiso}(p)$;
2. $\mathrm{idtoiso}(p^{-1}) = \mathrm{idtoiso}(p)^{-1}$;
3. $\mathrm{transport}^{x \mapsto \mathrm{hom}(x, d)}(p, f) = f \circ \mathrm{idtoiso}(p)^{-1}$ for each $f : \mathrm{hom}(a, d)$;
4. $\mathrm{transport}^{y \mapsto \mathrm{hom}(d, y)}(p, g) = \mathrm{idtoiso}(p) \circ g$ for each $g : \mathrm{hom}(d, a)$.

In parts 1 and 2 the paths are between isomorphisms, and in parts 3 and 4 between morphisms.
:::

::: proof
By part 2 of @prop:sipr-isomorphism-property it is enough in parts 1 and 2 to give paths between the underlying morphisms. Each part is by path induction.

Part 1. By based path induction on $q$ we may take $q \equiv \mathrm{refl}_b$. Then $p \bullet \mathrm{refl}_b \equiv p$ by the rule of @def:pths-concatenation, and $\mathrm{idtoiso}(\mathrm{refl}_b) \circ \mathrm{idtoiso}(p) \equiv 1_b \circ \mathrm{idtoiso}(p)$. The unit law gives a path from this to $\mathrm{idtoiso}(p)$.

Part 2. By path induction on $p$ we may take $p \equiv \mathrm{refl}_a$. Then $\mathrm{refl}_a^{-1} \equiv \mathrm{refl}_a$ by @def:pths-concatenation, so both sides are $1_a$.

Parts 3 and 4. Take $p \equiv \mathrm{refl}_a$. Transport along $\mathrm{refl}_a$ is the identity by its computation rule. The right sides are $f \circ 1_a$ and $1_a \circ g$, and the unit laws finish.
:::

Part 1 has the order of @sec:sipr-precategories: the path $p \bullet q$ goes first along $p$, and the composite $\mathrm{idtoiso}(q) \circ \mathrm{idtoiso}(p)$ applies $\mathrm{idtoiso}(p)$ first.

::: definition def:sipr-univalent-category (Univalent category) {lean="none: in Lean the map from equalities of objects to isomorphisms cannot be an equivalence unless every isomorphism is an identity, so Mathlib has no counterpart; it has CategoryTheory.Skeletal for categories in which isomorphic objects are equal; no tie in math3-lean yet"}
A precategory $\mathcal{A}$ is a **univalent category** if $\mathrm{idtoiso}_{a,b}$ is an equivalence for all $a, b : \mathcal{A}_0$. We write
$$ \mathrm{isotoid}_{a,b} : (a \cong b) \to (a = b) $$
for an inverse, and $\mathrm{isUnivalent}(\mathcal{A})$ for the type $\prod_{a, b : \mathcal{A}_0} \mathrm{biinv}(\mathrm{idtoiso}_{a,b})$.
:::

The book [@hottbook2013, Section 9.1] calls a univalent category a *category*. We keep the longer name, and in this chapter we do not use the word "category" without a qualifier. In a univalent category an isomorphism $f : a \cong b$ gives a path $\mathrm{isotoid}(f)$ with $\mathrm{idtoiso}(\mathrm{isotoid}(f)) = f$. Parts 3 and 4 of @lem:sipr-idtoiso-laws then compute transport of morphisms along this path: precompose with $f^{-1}$, or postcompose with $f$.

::: example ex:sipr-univalent-examples (Which of the examples are univalent)
1. *A group.* In $\mathbf{B}G$ the type $\star = \star$ is contractible, since $\mathbf{1}$ is contractible. If $\mathbf{B}G$ is univalent, then $\star \cong \star$ is contractible too, so every element of $G$ is equal to the unit. So $\mathbf{B}G$ is univalent only for the trivial group.
2. *A preorder.* Let $\le$ be a preorder on $A$, as in @ex:sipr-precategory-examples. Here $x \cong y$ is equivalent to $(x \le y) \times (y \le x)$, a proposition. If the precategory is univalent, then each $x = y$ is a proposition, so $A$ is a set, and $x \le y$ with $y \le x$ gives $x = y$. Conversely, let $A$ be a set with this antisymmetry. Then $x = y$ and $x \cong y$ are propositions with maps both ways, so $\mathrm{idtoiso}$ is an equivalence by @lem:ntyp-logical-equivalence. So the univalent preorders are exactly the partial orders on sets.
3. *Finite sets by size.* In $\mathcal{F}$ the type $2 = 2$ is a proposition, since $\mathbb{N}$ is a set. The type $2 \cong 2$ has the identity of $\mathrm{Fin}(2)$ and the map that exchanges the two elements. These are different, since their values at $\mathrm{inr}(\star)$ are different by @thm:pths-coproduct. So $2 \cong 2$ is not a proposition, and $\mathcal{F}$ is not univalent.
:::

::: proposition prop:sipr-objects-level (The objects of a univalent category) {lean="none: every type of Lean is a set, so part 1 says nothing there; no tie in math3-lean yet"}
Let $\mathcal{A}$ be a precategory with objects in $\mathcal{U}_i$ and morphisms in $\mathcal{U}_j$.

1. If $\mathcal{A}$ is univalent, then $\mathcal{A}_0$ is a 1-type.
2. The type $\mathrm{isUnivalent}(\mathcal{A})$ is a proposition.

The proof of part 2 uses the univalence axiom for $\mathcal{U}_{\max(i, j)}$, through function extensionality.
:::

::: proof
Part 1. Each $a = b$ is equivalent to $a \cong b$, which is a set by part 3 of @prop:sipr-isomorphism-property. So $a = b$ is a set by part 2 of @thm:ntyp-closure, and $\mathcal{A}_0$ is a 1-type by @def:ntyp-n-type.

Part 2. Each $\mathrm{biinv}(\mathrm{idtoiso}_{a,b})$ is contractible as soon as it has an element, by part 2 of @thm:uafe-equivalence-property. So it is a proposition by @prop:ntyp-prop-characterization. A product of propositions is a proposition by part 4 of @thm:ntyp-closure with $n = -1$, and this part uses the axiom.
:::

So a univalent category may have objects with loops other than $\mathrm{refl}$, but its loops have no higher structure. Each isomorphism $f : a \cong a$ gives a loop $\mathrm{isotoid}(f)$, and two different isomorphisms give two different loops.

## The sets form a univalent category

The precategory $\mathsf{Set}_i$ of @ex:sipr-precategory-examples has the type $\mathcal{U}_i^{\leq 0}$ of sets as its objects. Its paths are given by @thm:ntyp-type-of-types, and its isomorphisms are maps with an inverse. The two agree, as @fig:sipr-univalent shows.

::: figure fig:sipr-univalent {fig=f11-sipr-univalent width=0.95}
The proof that $\mathsf{Set}_i$ is univalent. Three equivalences in a row take a path between sets to an isomorphism. Below, the map $\mathrm{idtoiso}$ goes the same way, and it agrees with their composite.
:::

::: theorem thm:sipr-sets-univalent (The sets form a univalent category) {lean="none: the statement needs univalence, which contradicts the proof irrelevant equality of Lean; no tie in math3-lean yet"}
The precategory $\mathsf{Set}_i$ is a univalent category. The proof uses the univalence axiom for $\mathcal{U}_i$.
:::

::: proof
Let $(X, u)$ and $(Y, v)$ be sets in $\mathcal{U}_i$. We give three equivalences
$$ \bigl((X, u) = (Y, v)\bigr) \xrightarrow{\ \mathrm{ap}_{\mathrm{pr}_1}\ } (X = Y) \xrightarrow{\ \mathrm{idtoeqv}\ } (X \simeq Y) \xrightarrow{\ \mathrm{tot}(\varphi)\ } \bigl((X, u) \cong (Y, v)\bigr), $$
and then show that their composite $\Phi$ is homotopic to $\mathrm{idtoiso}$.

Step 1. The family $\mathrm{isSet}$ over $\mathcal{U}_i$ is a family of propositions, by part 5 of @thm:ntyp-closure. So $\mathrm{ap}_{\mathrm{pr}_1}$ is an equivalence by @prop:ntyp-subtype-paths.

Step 2. The map $\mathrm{idtoeqv}$ is an equivalence by the univalence axiom for $\mathcal{U}_i$.

Step 3. By definition $X \simeq Y \equiv \sum_{f : X \to Y} \mathrm{biinv}(f)$ and $(X, u) \cong (Y, v) \equiv \sum_{f : X \to Y} \mathrm{isIso}(f)$, where $\mathrm{isIso}(f)$ asks for paths $g \circ f = \mathrm{id}_X$ and $f \circ g = \mathrm{id}_Y$ of functions. Fix $f$. An element of $\mathrm{biinv}(f)$ gives an inverse $g$ with homotopies $g \circ f \sim \mathrm{id}_X$ and $f \circ g \sim \mathrm{id}_Y$, by part 1 of @lem:eqvt-biinv-inverse. Function extensionality (@thm:uafe-funext) turns them into paths, so we get $\varphi_f : \mathrm{biinv}(f) \to \mathrm{isIso}(f)$. In the other direction, $\mathrm{happly}$ turns the two paths into homotopies, and part 2 of @lem:eqvt-biinv-inverse gives $\mathrm{biinv}(f)$. Both types are propositions, by @thm:uafe-equivalence-property with @prop:ntyp-prop-characterization, and by part 1 of @prop:sipr-isomorphism-property. So $\varphi_f$ is an equivalence by @lem:ntyp-logical-equivalence, and $\mathrm{tot}(\varphi)$ is an equivalence by part 1 of @thm:eqvt-total.

Step 4. The composite $\Phi$ of the three maps is an equivalence by part 1 of @prop:eqvt-two-of-three, used twice. We give a path $\Phi(e) = \mathrm{idtoiso}(e)$ for all $(Y, v)$ and $e : (X, u) = (Y, v)$, by based path induction on $e$. For $e \equiv \mathrm{refl}$ we get $\mathrm{ap}_{\mathrm{pr}_1}(\mathrm{refl}) \equiv \mathrm{refl}_X$ and $\mathrm{idtoeqv}(\mathrm{refl}_X) \equiv \mathrm{id}_X$. So $\Phi(\mathrm{refl})$ is an isomorphism whose morphism is $\lambda x.\, x$. The isomorphism $\mathrm{idtoiso}(\mathrm{refl}) \equiv 1_{(X, u)}$ has the same morphism. Part 2 of @prop:sipr-isomorphism-property gives a path between them. So $\Phi \sim \mathrm{idtoiso}$, and @lem:eqvt-homotopic-equivalence makes $\mathrm{idtoiso}$ an equivalence.
:::

Step 4 is a pattern that we use again. It is often easy to find some equivalence from paths to isomorphisms. To know that $\mathrm{idtoiso}$ is one, it is enough to check that the equivalence sends $\mathrm{refl}$ to an isomorphism with morphism $1_a$. The proof also says how to compute $\mathrm{isotoid}(f)$ in $\mathsf{Set}_i$. Let $e$ be the equivalence that $f$ and its inverse give. Then $\mathrm{isotoid}(f)$ is the pair of $\mathrm{ua}(e)$ and the path between the two proofs of $\mathrm{isSet}(Y)$.

The objects of $\mathsf{Set}_i$ form a 1-type, by @prop:sipr-objects-level, and in general not a set. For instance, at the object $\mathbf{2}$ of $\mathsf{Set}_0$ the loop given by the exchange is not $\mathrm{refl}$, by @prop:uafe-universe-not-set.

::: check chk:sipr-univalent

1. In $\mathsf{Set}_0$, how many loops at the object $\mathrm{Fin}(3)$ are there, up to paths between loops?
2. Why does part 2 of @lem:sipr-idtoiso-laws follow from part 1 together with the fact that $\mathrm{idtoiso}(\mathrm{refl}) = 1_a$?
3. In a univalent category, let $f : a \cong b$ and $g : b \cong c$. Express $\mathrm{isotoid}(g \circ f)$ by $\mathrm{isotoid}(f)$ and $\mathrm{isotoid}(g)$.
:::
