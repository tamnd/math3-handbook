---
title: Summary
---

- A category in Mathlib is an instance of `Category.{v} C` for `C : Type u`, with morphisms `X ⟶ Y : Type v` (@def:ctml-category). It has identities `𝟙 X` and composites `f ≫ g`, written in the order of the arrows. Small categories have `v = u`, and large ones, such as `Type u`, have objects one universe up.
- A preorder is a thin category, by `homOfLE` and `leOfHom` (@prop:ctml-preorder-thin). A monoid gives `SingleObj M`, and the opposite category is `Cᵒᵖ`, with `op` and `unop`.
- Groups, rings, modules and spaces form bundled categories such as `GrpCat`, `RingCat`, `ModuleCat R` and `TopCat`, whose objects pack a type with an instance and whose morphisms wrap a homomorphism (@def:ctml-bundled). The class `ConcreteCategory` gives `f.hom` and the functor `forget`.
- Functors and natural transformations are structures. The tactic `cat_disch` proves their axioms by default, with the `simp` lemmas `Category.assoc`, `Functor.map_comp` and the `_assoc` lemmas made by `@[reassoc]`.
- A limit cone carries the data `IsLimit`, while `HasLimit F` is a proposition, from which `limit F` is chosen (@def:ctml-has-limit). Limits of types are the types of sections, by `Types.limitCone` (@prop:ctml-types-limits).
- An adjunction is a structure with a unit, a counit and the triangle identities. The free group adjunction is `GrpCat.adj` (@thm:ctml-free-group-adjunction), the Yoneda lemma is `yonedaEquiv` (@thm:ctml-yoneda), and the general adjoint functor theorem asks in addition that `D` be locally small.
- The folder `Mathlib/CategoryTheory` holds $1140$ files at the pin of the book. The names of Chapters 8 to 12 are in `Monad`, `Preadditive`, `Abelian`, `Monoidal`, `Functor/KanExtension`, `Sites` and `Mathlib/Topology/Sheaves`.
- A monotone map is a functor by `Monotone.functor` (@prop:ctml-functor-monotone), and a Galois connection is an adjunction by `GaloisConnection.adjunction` (@thm:ctml-galois-adjunction). Its triangle identities hold by `Subsingleton.elim`.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $f \gg g$ | the composite of two morphisms of a category in the order of the arrows, first the left one and then the right one | @sec:ctml-categories |
