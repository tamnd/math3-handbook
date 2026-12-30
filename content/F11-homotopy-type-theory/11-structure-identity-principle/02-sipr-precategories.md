---
title: Precategories
---

A category in set theory has a set or a class of objects. Here the objects form a type, with its paths, and the morphisms form sets. We fix two universe levels $i$ and $j$: the objects live in $\mathcal{U}_i$ and the morphisms in $\mathcal{U}_j$.

::: definition def:sipr-precategory (Precategory) {lean="none: Mathlib has CategoryTheory.Category, whose objects form a type with the proof irrelevant equality of Lean, so it has no counterpart of a type of objects with paths; no tie in math3-lean yet"}
A **precategory** $\mathcal{A}$ with objects in $\mathcal{U}_i$ and morphisms in $\mathcal{U}_j$ consists of:

1. a type $\mathcal{A}_0 : \mathcal{U}_i$, whose elements are the *objects*;
2. for $a, b : \mathcal{A}_0$ a type $\mathrm{hom}_{\mathcal{A}}(a, b) : \mathcal{U}_j$, whose elements are the *morphisms* from $a$ to $b$, together with an element of $\mathrm{isSet}(\mathrm{hom}_{\mathcal{A}}(a, b))$;
3. for each $a$ an identity $1_a : \mathrm{hom}_{\mathcal{A}}(a, a)$;
4. for $f : \mathrm{hom}_{\mathcal{A}}(a, b)$ and $g : \mathrm{hom}_{\mathcal{A}}(b, c)$ a composite $g \circ f : \mathrm{hom}_{\mathcal{A}}(a, c)$;
5. paths $f \circ 1_a = f$, $1_b \circ f = f$ and $h \circ (g \circ f) = (h \circ g) \circ f$ for all morphisms that compose.
:::

We drop the index $\mathcal{A}$ of $\mathrm{hom}$ when one precategory is in view. The composite $g \circ f$ means first $f$ and then $g$. This is the order of composition of functions, and the opposite of the order in $p \bullet q$, which means first $p$ and then $q$. The objects may form a type of any level, but the laws of part 5 are paths in sets, so they are propositions (@prop:ntyp-prop-characterization). Two precategories with the same objects, morphisms, identities and composites are therefore equal as soon as they are equal without the laws, by @prop:ntyp-subtype-paths.

::: example ex:sipr-precategory-examples (Four precategories)
1. *Sets.* The precategory $\mathsf{Set}_i$ has as objects the type $\mathcal{U}_i^{\leq 0}$ of sets of @thm:ntyp-type-of-types, and $\mathrm{hom}((X, u), (Y, v)) := X \to Y$. This type is a set by part 4 of @thm:ntyp-closure, which uses function extensionality for $\mathcal{U}_i$. Identities and composites are those of functions, and the laws hold by a judgement. Its objects live in $\mathcal{U}_{i+1}$ and its morphisms in $\mathcal{U}_i$.
2. *A group.* Let $G$ be a group with carrier $X$, a set in $\mathcal{U}_i$. The precategory $\mathbf{B}G$ has $\mathbf{1}$ as its type of objects, $\mathrm{hom}(\star, \star) := X$, the unit of $G$ as $1_\star$, and $g \circ h := gh$.
3. *A preorder.* Let $A : \mathcal{U}_i$ carry a family of propositions $x \le y$ with elements $r_x : x \le x$ and $t : x \le y \to y \le z \to x \le z$. Put $\mathrm{hom}(x, y) := (x \le y)$, a proposition and so a set. All laws hold since any two elements of a proposition are equal.
4. *Finite sets by size.* The precategory $\mathcal{F}$ has the objects $\mathbb{N}$ and $\mathrm{hom}(m, n) := \mathrm{Fin}(m) \to \mathrm{Fin}(n)$, with the identities and composites of functions. The morphisms form sets, since $\mathrm{Fin}(n)$ is a set by the remark after @ex:ntyp-nat-hedberg.
:::

::: definition def:sipr-isomorphism (Isomorphism) {lean="none: Mathlib has CategoryTheory.Iso, a structure with the inverse as data; no tie in math3-lean yet"}
Let $f : \mathrm{hom}(a, b)$ in a precategory. Put
$$ \mathrm{isIso}(f) := \sum_{g : \mathrm{hom}(b, a)} (g \circ f = 1_a) \times (f \circ g = 1_b), \qquad (a \cong b) := \sum_{f : \mathrm{hom}(a, b)} \mathrm{isIso}(f). $$
An element of $a \cong b$ is an *isomorphism* from $a$ to $b$. We write $f$ for the isomorphism $(f, g, \eta, \varepsilon)$ and $f^{-1}$ for $g$.
:::

The identity $1_a$ is an isomorphism with inverse $1_a$, by the two unit laws. For isomorphisms $f : a \cong b$ and $g : b \cong c$ the composite $g \circ f$ is an isomorphism with inverse $f^{-1} \circ g^{-1}$, by associativity. The inverse $f^{-1}$ is an isomorphism $b \cong a$ with inverse $f$. In $\mathsf{Set}_i$ an isomorphism is a map with a two-sided inverse up to paths of functions. In $\mathbf{B}G$ every morphism is an isomorphism, with the inverse from $G$.

::: proposition prop:sipr-isomorphism-property (To be an isomorphism is a property) {lean="none: in Lean any two proofs of a proposition are equal by definition, so the statement is about subsingletons there; no tie in math3-lean yet"}
Let $f : \mathrm{hom}(a, b)$ in a precategory. Then:

1. $\mathrm{isIso}(f)$ is a proposition;
2. for isomorphisms $f, f' : a \cong b$ the map $\mathrm{ap}_{\mathrm{pr}_1}$ from $f = f'$ to $\mathrm{pr}_1(f) = \mathrm{pr}_1(f')$ is an equivalence;
3. $a \cong b$ is a set.

The proof uses no axiom.
:::

::: proof
Part 1. Let $(g, \eta, \varepsilon)$ and $(g', \eta', \varepsilon')$ be elements of $\mathrm{isIso}(f)$. First, the two inverses agree. The unit laws, associativity, $\varepsilon'$ and $\eta$ give paths
$$ g = g \circ 1_b = g \circ (f \circ g') = (g \circ f) \circ g' = 1_a \circ g' = g'. $$
Call the composite path $p : g = g'$. Second, the remaining parts agree. The type $(g' \circ f = 1_a) \times (f \circ g' = 1_b)$ is a product of path types in the sets $\mathrm{hom}(a, a)$ and $\mathrm{hom}(b, b)$. So it is a proposition, and the transport of $(\eta, \varepsilon)$ along $p$ is equal to $(\eta', \varepsilon')$. By @thm:pths-sigma-paths these two paths give a path $(g, \eta, \varepsilon) = (g', \eta', \varepsilon')$. This is the only step of part 1 that uses that the morphisms form sets.

Part 2 follows from part 1 and @prop:ntyp-subtype-paths. For part 3, $a \cong b$ is a $\Sigma$-type over the set $\mathrm{hom}(a, b)$ with propositions as fibers, and part 3 of @thm:ntyp-closure makes it a set.
:::

By part 2, two isomorphisms are equal when their morphisms are equal. We use this many times without a name. @fig:sipr-precategory shows the two kinds of arrows between objects that the next section compares.

::: figure fig:sipr-precategory {fig=f11-sipr-precategory width=0.8}
Three objects $a$, $b$, $c$ of a precategory. Solid arrows are isomorphisms, dashed curves are paths in $\mathcal{A}_0$. Between $a$ and $b$ there are two isomorphisms $f$ and $f'$ and one path $p$. The object $c$ has an isomorphism $g$ from $b$ and no path to $a$ or $b$.
:::

We need three more notions, each in one sentence; F6 treats them in set theory.

::: definition def:sipr-functor (Functors and natural transformations) {lean="none: Mathlib has CategoryTheory.Functor, CategoryTheory.NatTrans and CategoryTheory.Functor.FullyFaithful; no tie in math3-lean yet"}
Let $\mathcal{A}$ and $\mathcal{B}$ be precategories.

1. A *functor* $F : \mathcal{A} \to \mathcal{B}$ is a map $F_0 : \mathcal{A}_0 \to \mathcal{B}_0$ with maps $F_{a,b} : \mathrm{hom}(a, b) \to \mathrm{hom}(F_0 a, F_0 b)$ and paths $F(1_a) = 1_{F_0 a}$ and $F(g \circ f) = F(g) \circ F(f)$.
2. A *natural transformation* $\gamma : F \Rightarrow G$ is a family $\gamma_a : \mathrm{hom}(F_0 a, G_0 a)$ with paths $G(f) \circ \gamma_a = \gamma_b \circ F(f)$ for all $f : \mathrm{hom}(a, b)$.
3. An *equivalence of precategories* is a functor $F : \mathcal{A} \to \mathcal{B}$ together with a functor $G : \mathcal{B} \to \mathcal{A}$ and natural transformations $\eta : 1_{\mathcal{A}} \Rightarrow G F$ and $\varepsilon : F G \Rightarrow 1_{\mathcal{B}}$ whose components are all isomorphisms, given as data.
:::

We write $F(a)$ for $F_0(a)$ and $F(f)$ for $F_{a,b}(f)$. In part 3 the composite $G F$ sends $a$ to $G(F(a))$, and $1_{\mathcal{A}}$ is the identity functor. A functor sends an isomorphism $f$ to an isomorphism $F(f)$ with inverse $F(f^{-1})$, by the two functor laws. Part 3 asks for no triangle laws, so it is the form without adjoints; @sec:sipr-equivalences builds exactly these data.

::: check chk:sipr-precategories

1. In the precategory of a preorder, when is a morphism an isomorphism?
2. Why does the proof of part 1 of @prop:sipr-isomorphism-property not work for a morphism with a left inverse only?
3. In $\mathcal{F}$, how many isomorphisms $2 \cong 2$ are there, and how many paths $2 = 2$?
:::
