---
title: Exercises
---

::: exercise exr:yon-abelian {level=1}
Show that the forgetful functor $\mathsf{Ab} \to \mathsf{Set}$ is represented by $\mathbb{Z}$, with the universal element $1 \in \mathbb{Z}$. Is $(\mathbb{Z}, -1)$ also a universal element?
:::

::: exercise exr:yon-products-of-sets {level=1}
Show that the identity functor of $\mathsf{Set}$ is represented by a set with one element, and that the functor $X \mapsto X \times X$, $f \mapsto f \times f$ is represented by a set with two elements. Give a universal element of each.
:::

::: exercise exr:yon-empty-presheaf {level=1}
Let $E$ be the presheaf on $\mathsf{Set}$ with $E(X) = \varnothing$ for every set $X$. Is $E$ representable? What about the presheaf on $\mathsf{Set}$ with $F(X) = \{0\}$ for every $X$?
:::

::: exercise exr:yon-down-set-representable {level=1}
Let $P$ be a poset, and let $D$ be a down-set of $P$, as a presheaf with $D(x) = \{\ast\}$ for $x \in D$ and $D(x) = \varnothing$ otherwise. Show that $D$ is representable exactly when $D$ has a greatest element, and that it is then $\mathord{\downarrow} x$ for that element $x$.
:::

::: exercise exr:yon-power-units {level=2}
Let $U \colon \mathsf{CRing} \to \mathsf{Set}$ send a ring to its group of units. Use @prop:yon-ring-units and the Yoneda lemma to find all natural transformations $U \Rightarrow U$. Which of them are homomorphisms of groups at each ring?
:::

::: exercise exr:yon-idempotents {level=2}
An element $e$ of a ring is idempotent when $e^2 = e$ (A4, @def:rng-idempotent). Show that the functor $\mathsf{CRing} \to \mathsf{Set}$ that sends $R$ to its set of idempotents is represented by $\mathbb{Z}[x]/(x^2 - x)$. Show that this ring is isomorphic to $\mathbb{Z} \times \mathbb{Z}$.
:::

::: exercise exr:yon-equivalence-relations {level=2}
For a set $X$, let $Q(X)$ be the set of the equivalence relations on $X$. For a map $f \colon Y \to X$ and $\sim$ on $X$, let $Q(f)(\sim)$ be the relation on $Y$ with $y \approx y'$ when $f(y) \sim f(y')$.

1. Show that $Q$ is a presheaf on $\mathsf{Set}$.
2. Show that $Q$ is not representable. (Compare $Q(\{0\})$ and $Q(\{0, 1\})$ with the hom-sets.)
:::

::: exercise exr:yon-down-set-meets {level=2}
Let $P$ be a poset, and send $x$ to $\mathord{\downarrow} x$.

1. Show that if $x$ and $y$ have a greatest lower bound $x \wedge y$, then $\mathord{\downarrow} (x \wedge y) = \mathord{\downarrow} x \cap \mathord{\downarrow} y$.
2. In the divisors of $12$, compare $\mathord{\downarrow} 4 \cup \mathord{\downarrow} 6$ with $\mathord{\downarrow} 12$. So the map does not send least upper bounds to unions.
:::

::: exercise exr:yon-closed-sets {level=2}
Let $C$ be the presheaf on $\mathsf{Top}$ that sends a space to its set of closed sets, and a continuous map $f$ to $Z \mapsto f^{-1}(Z)$. Show that $C$ is represented by the Sierpiński space $S$, and give a universal element. Show that $C$ is isomorphic to the presheaf of open sets, and find a natural isomorphism.
:::

::: exercise exr:yon-covariant-power-set {level=2}
Let $\mathcal{P}_\ast \colon \mathsf{Set} \to \mathsf{Set}$ send $X$ to its set of subsets and $f$ to $S \mapsto f(S)$. Show that $\mathcal{P}_\ast$ is a functor and that it is not representable. (Look at $\mathcal{P}_\ast(\varnothing)$ first.)
:::

::: exercise exr:yon-covariant-direct {level=3}
Prove the covariant form of the Yoneda lemma (@cor:yon-covariant) directly, without the opposite category. For a functor $G \colon \mathcal{C} \to \mathsf{Set}$ and an object $X$, show that $\alpha \mapsto \alpha_X(1_X)$ is a bijection from the natural transformations $\operatorname{Hom}(X, -) \Rightarrow G$ to $G(X)$, and give the inverse.
:::

::: exercise exr:yon-truth-values {level=3}
Let $P$ be a poset.

1. Show that a presheaf on $P$ with at most one element in each set $F(x)$ is a down-set, up to natural isomorphism.
2. Show that between two such presheaves there is at most one natural transformation, and that there is one exactly when the down-set of the first is contained in the down-set of the second.
3. Deduce @prop:yon-down-sets from @thm:yon-embedding.
:::

::: exercise exr:yon-frac-direct {level=3}
Let $R$ be an integral domain. Suppose a field $K$ and an injective homomorphism $\iota \colon R \to K$ have the property of A4, @thm:idom-universal: each injective $\varphi \colon R \to L$ into a field is $\Phi \circ \iota$ for exactly one $\Phi \colon K \to L$. Without the Yoneda lemma, show that $K \cong \operatorname{Frac} R$ by exactly one isomorphism that sends $\iota(a)$ to $a/1$. Compare your proof with the proof of @thm:yon-unique.
:::

::: exercise exr:yon-abelian-elements {level=3}
Let $U \colon \mathsf{Ab} \to \mathsf{Set}$ be the forgetful functor.

1. Describe the category $\operatorname{el}(U)$: its objects, its morphisms, and its composition.
2. Find all initial objects of $\operatorname{el}(U)$, and the isomorphisms between them.
3. Find all terminal objects of $\operatorname{el}(U)$.
:::

::: exercise exr:yon-ext {level=4 source=yoneda1954}
Let $p$ be a prime. An extension of $\mathbb{Z}/p$ by $\mathbb{Z}/p$ is an abelian group $E$ with an injective homomorphism $i \colon \mathbb{Z}/p \to E$ and a surjective homomorphism $q \colon E \to \mathbb{Z}/p$ with $\operatorname{im} i = \ker q$. Two extensions are equivalent when an isomorphism $E \to E'$ respects $i$ and $q$.

1. Show that $E$ has $p^2$ elements, so it is $\mathbb{Z}/p^2$ or $\mathbb{Z}/p \times \mathbb{Z}/p$.
2. Show that there are exactly $p$ classes of extensions: one with $E = \mathbb{Z}/p \times \mathbb{Z}/p$, and $p - 1$ with $E = \mathbb{Z}/p^2$.

Yoneda made such classes into a group, with the split extension as zero. It is a description of $\operatorname{Ext}^1(\mathbb{Z}/p, \mathbb{Z}/p) \cong \mathbb{Z}/p$ without projective modules.
:::

::: exercise exr:yon-enriched {level=4 source=kelly1982}
Let $A$ be an algebra over a field $K$, and let $\mathsf{B}A$ be the category with one object $\ast$ and the elements of $A$ as morphisms. A $K$-linear presheaf on $\mathsf{B}A$ is a presheaf $F$ with $F(\ast)$ a vector space, each $F(a)$ a linear map, and $a \mapsto F(a)$ linear.

1. Show that a $K$-linear presheaf on $\mathsf{B}A$ is a right $A$-module $M$, and that $\operatorname{Hom}(-, \ast)$ is $A$ acting on itself by right multiplication.
2. Show that the module homomorphisms $A \to M$ form a vector space, and that $\varphi \mapsto \varphi(1)$ is a linear isomorphism onto $M$. This is the Yoneda lemma for $K$-linear categories.
3. Deduce that the homomorphisms $A \to A$ of right $A$-modules form an algebra isomorphic to $A$.
:::

::: exercise exr:yon-graph-compute {level=2 compute=true}
Let $F$ be the graph with the vertices $0$ and $1$ and the three edges $0 \to 1$, $1 \to 0$ and $1 \to 1$, as a presheaf on the parallel pair. This is the presheaf of the test `TestGraph`.

1. By the Yoneda lemma, how many natural transformations $\operatorname{Hom}(-, 0) \Rightarrow F$ and $\operatorname{Hom}(-, 1) \Rightarrow F$ are there? Run `Nats` and compare.
2. Find by hand all natural transformations $F \Rightarrow F$, the maps of the graph to itself. Check that `Nats(F, F)` finds $2$.
3. Count the objects and the morphisms of $\operatorname{el}(F)$ by hand, and compare with `Elements`. Change $F$ so that `Terminal` finds a terminal object.
:::

::: exercise exr:yon-lean-iso {level=2 lean=true}
In Mathlib the Yoneda embedding is `yoneda : C ⥤ Cᵒᵖ ⥤ Type v`, and `Yoneda.fullyFaithful` says that it is fully faithful. A proof `hF : F.FullyFaithful` that `F` is fully faithful has `hF.preimageIso`, which turns an isomorphism `F.obj X ≅ F.obj Y` into an isomorphism `X ≅ Y`. Prove @cor:yon-iso:

```lean
import Mathlib.CategoryTheory.Yoneda
open CategoryTheory

example {C : Type*} [Category C] (X Y : C) (e : yoneda.obj X ≅ yoneda.obj Y) : X ≅ Y :=
  sorry
```

The bijection of @thm:yon-lemma is `yonedaEquiv`, and a representation of a presheaf `F` by `X` is the structure `F.RepresentableBy X`.
:::

::: lean exr:yon-lean-iso
:::

## Talk about it

- Explain to a friend who knows groups why "a group is known by its action on itself" and "an object is known by the morphisms into it" are the same statement.
- Earlier volumes proved that the free group, the polynomial ring and the tensor product are unique up to isomorphism, each in its own way. Discuss what @thm:yon-unique adds to these proofs, and what it does not prove: it does not show that the objects exist.
- The Yoneda lemma replaces an object by a functor, which is a much larger thing. Why is this a gain and not a loss? Use the poset of divisors of $12$ and its down-sets as the example.
- Discuss the claim "a universal property is a terminal object". Which of the examples of @ex:yon-universal are terminal objects and which are initial objects, and of which categories?
- A small project: with the package `yoneda`, find all presheaves on the parallel pair with at most two vertices and two edges, up to isomorphism, and list which of them are representable.
