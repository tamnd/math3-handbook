---
title: The subobject classifier
---

A [[subobject-classifier|subobject classifier]] is a mono $\top \colon 1 \to \Omega$ such that each mono is a pullback of $\top$ along exactly one map (@def:pshf-classifier). Mathlib states a slightly different form, and it builds classifiers for presheaves and for sheaves. This section reads the definition, proves that the two forms agree, and lists the instances.

## The structure `Classifier`

```lean
structure Classifier (C : Type u) [Category.{v} C] where
  Ω₀ : C
  Ω : C
  truth : Ω₀ ⟶ Ω
  mono_truth : Mono truth := by infer_instance
  χ₀ (U : C) : U ⟶ Ω₀
  χ {U X : C} (m : U ⟶ X) [Mono m] : X ⟶ Ω
  isPullback {U X : C} (m : U ⟶ X) [Mono m] : IsPullback m (χ₀ U) (χ m) truth
  uniq {U X : C} (m : U ⟶ X) [Mono m] {χ₀' : U ⟶ Ω₀} {χ' : X ⟶ Ω}
    (hχ' : IsPullback m χ₀' χ' truth) : χ' = χ m
```

The structure lives in `Subobject/Classifier/Defs.lean`, in the namespace `CategoryTheory.Subobject`. The field `Ω₀` takes the place of the terminal object $1$, and `truth` is $\top$. The field `χ m` is the classifying map $\chi_m$ of @def:etop-classifier. The field `isPullback` says that the square with sides `m`, `χ₀ U`, `χ m` and `truth` is a pullback. The field `uniq` says that each map with such a square equals `χ m`. The structure does not ask that `Ω₀` is terminal, and it does not ask for finite limits. The class `HasSubobjectClassifier C` is a proposition: it says that a term of `Classifier C` exists.

## The two forms agree

The proposition below says that the structure is the classifier of this volume. Its third part is uniqueness. @prop:pshf-omega-forced proves it for presheaves by hand, and Chapter 5 shows that $\Omega$ represents the functor $\operatorname{Sub}$ (the text after @def:etop-classifier). The new parts are the first, which removes the terminal object from the axioms, and the second, which is about size.

::: proposition prop:tmlb-classifier-unique (The classifier is unique) {lean="none: Mathlib has the parts as CategoryTheory.Subobject.Classifier.isTerminalΩ₀, CategoryTheory.Subobject.Classifier.representableBy and CategoryTheory.Subobject.Classifier.uniqueUpToIso, and this chapter has no Lean ties"}
Let $\mathcal{E}$ be a locally small category with pullbacks.

1. Let $t \colon \Omega_0 \to \Omega$ be a mono with the data and the axioms of `Classifier`. Then $\Omega_0$ is terminal, and $t$ is a subobject classifier in the sense of @def:pshf-classifier. Conversely, each subobject classifier gives a term of `Classifier` with $\Omega_0 = 1$.
2. If $\mathcal{E}$ has a subobject classifier $\top \colon 1 \to \Omega$, then $\operatorname{Sub}(X)$ is in bijection with the set $\mathcal{E}(X, \Omega)$ for each $X$. So $\mathcal{E}$ is [[well-powered-category|well-powered]].
3. Let $\top \colon 1 \to \Omega$ and $\top' \colon 1' \to \Omega'$ be subobject classifiers. There is exactly one isomorphism $h \colon \Omega \to \Omega'$ with $h \top = \top' u$, where $u \colon 1 \to 1'$ is the unique map.
:::

::: proof
Part 1. Let $Y$ be an object and let $f \colon Y \to \Omega_0$ be a map. The identity $1_Y$ is a mono. The square with sides $1_Y$, $f$, $t f$ and $t$ commutes, and it is a pullback since $t$ is a mono. So `uniq` gives $t f = \chi_{1_Y}$. The same holds for `χ₀ Y`, so $t f = t \chi_0(Y)$. Since $t$ is a mono, $f = \chi_0(Y)$. So each $Y$ has exactly one map to $\Omega_0$, and $\Omega_0$ is terminal. Then the fields say that each mono is a pullback of $t$ along exactly one map, which is @def:pshf-classifier. For the converse, take $\Omega_0 = 1$ and $\chi_0(U) = {!}$, the unique map; a map into $1$ is unique, so each $\chi_0'$ in `uniq` equals $\chi_0(U)$.

Part 2. By the text after @def:etop-classifier, $A \mapsto \chi_A$ is a bijection from $\operatorname{Sub}(X)$ onto $\mathcal{E}(X, \Omega)$, with inverse $\phi \mapsto \phi^{-1}(\top)$. Since $\mathcal{E}$ is locally small, $\mathcal{E}(X, \Omega)$ is a set. The monos $\phi^{-1}(\top) \rightarrowtail X$, one for each $\phi$, form a set that holds a member of each subobject. This is @def:aft-well-powered.

Part 3. By part 2 and by Chapter 5, $\Omega$ represents the functor $\operatorname{Sub} \colon \mathcal{E}^{\mathrm{op}} \to \mathsf{Set}$, with the universal element $\top \in \operatorname{Sub}(\Omega)$ (@def:yon-universal-element). The same holds for $\top'$. By @thm:yon-unique, there is exactly one $h \colon \Omega \to \Omega'$ with $h^{-1}(\top') = \top$, and $h$ is an isomorphism. The condition $h^{-1}(\top') = \top$ says that the square with sides $\top$, $u$, $h$ and $\top'$ is a pullback. In particular it commutes, so $h \top = \top' u$. Conversely, let $k \colon \Omega \to \Omega'$ be an isomorphism with $k \top = \top' u$. Let $x \colon Z \to \Omega$ and $z \colon Z \to 1'$ with $k x = \top' z$. Then $x = k^{-1} \top' z = \top u^{-1} z$, and the map $u^{-1} z \colon Z \to 1$ is the only map into $1$. So the square of $k$ is a pullback, $k^{-1}(\top') = \top$, and $k = h$.
:::

In Lean, part 1 is the instance `Unique (Y ⟶ c.Ω₀)` and the term `Classifier.isTerminalΩ₀`, with the same proof. The converse is `Classifier.mkOfTerminalΩ₀`. For part 2, Mathlib proves that `c.Ω` represents the functor `Subobject.presheaf C`. The size enters here. The functor has values in `Type (max u v)`, since a subobject is a class of objects of `C` with arrows. A representation is an equivalence `(X ⟶ c.Ω) ≃ Subobject X`, and its left side lives in `Type v`. So a classifier forces each `Subobject X` to be small for `Type v`, which is `WellPowered.{v} C` (@exr:tmlb-well-powered). The converse of part 2 is `hasSubobjectClassifier_iff_isRepresentable`, for a category with a terminal object and pullbacks. For part 3, `Classifier.hom c₁ c₂` is `c₂.χ c₁.truth`, the map $h$ of the proof, and `uniqueUpToIso c₁ c₂` is the isomorphism. The lemma `truth_comp_hom` states $h \top = \top' u$.

## The instances

Chapter 1 builds the presheaf of sieves $\Omega$ for presheaves on a small category (@thm:pshf-classifier). Mathlib builds it on each category `C : Type u` with `[Category.{v} C]`, at the level `max u v` of @sec:tmlb-sheafification.

```lean
def Presheaf.classifier : Subobject.Classifier (Cᵒᵖ ⥤ Type (max u v))

instance [EssentiallySmall.{w} C] : HasSubobjectClassifier (Cᵒᵖ ⥤ Type w)
```

Here `Ω` is the presheaf of sieves, `Functor.sieves C`, and `truth` picks the maximal sieve. Chapter 3 builds the sheaf of closed sieves (@thm:shfs-classifier). Mathlib builds it in the same way, with the same two levels.

```lean
def classifier (J : GrothendieckTopology C) :
    Subobject.Classifier (Sheaf J (Type max u v))

instance [EssentiallySmall.{w} C] : HasSubobjectClassifier (Sheaf J (Type w))
```

The first term is `Sheaf.classifier J`, and it exists for each site. All four declarations are in `Topos/Sheaf.lean`. The instances transport the classifier along an equivalence with a small model of `C`, by `Classifier.ofEquivalence`. At commit `fc4f59e5` Lean did not find `HasSubobjectClassifier (Type u)` on our test machine, although the category of sets is the simplest topos. @exr:tmlb-types-classifier builds it.

::: example ex:tmlb-opens-classifier (The classifier of sheaves on a space)
Let `T : Type u` be a space. The open sets form `Opens T : Type u`, and the type `U ⟶ V` holds the proofs of `U ≤ V`, lifted to `Type u`. So $\max(u, u) = u$, and `Sheaf.classifier (Opens.grothendieckTopology T)` is a classifier of `Sheaf _ (Type u)`, with no size condition. Its `Ω` sends `U` to the closed sieves on `U`. By @ex:shfs-closed-spaces, they correspond to the open subsets of `U`.
:::

::: check chk:tmlb-classifier
Let `c : Subobject.Classifier C`. Which map does `c.hom c` denote, and why is it the identity of `c.Ω`?
:::
