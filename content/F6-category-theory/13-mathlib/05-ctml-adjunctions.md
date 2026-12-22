---
title: Adjunctions, Yoneda and the adjoint functor theorem
---

This section reads the adjunctions of Chapter 6 in Mathlib, with the free group as the main example. It then states the Yoneda lemma of Chapter 4 and the general adjoint functor theorem of Chapter 7 as Mathlib states them.

## Adjunctions

An [[adjunction|adjunction]] $F \dashv G$ (@def:adj-adjunction) is a structure in Mathlib, given by its unit and counit (@thm:adj-unit-counit).

```lean
structure Adjunction (F : C ⥤ D) (G : D ⥤ C) where
  unit : 𝟭 C ⟶ F.comp G
  counit : G.comp F ⟶ 𝟭 D
  left_triangle_components (X : C) :
    dsimp% F.map (unit.app X) ≫ counit.app (F.obj X) = 𝟙 (F.obj X) := by cat_disch
  right_triangle_components (Y : D) :
    dsimp% unit.app (G.obj Y) ≫ G.map (counit.app Y) = 𝟙 (G.obj Y) := by cat_disch
```

The type `F ⊣ G` is `Adjunction F G`, and `F.comp G` is `F ⋙ G`. The two fields after the counit are the triangle identities, one component at a time. In the book's notation they read $\varepsilon_{FX} \circ F(\eta_X) = 1_{FX}$ and $G(\varepsilon_Y) \circ \eta_{GY} = 1_{GY}$. The mark `dsimp%` asks Lean to simplify the statement by definitions first, so that `(F ⋙ G).obj X` appears as `G.obj (F.obj X)`.

The definition of @def:adj-adjunction uses a natural bijection of hom-sets instead. The function `Adjunction.mkOfHomEquiv` turns such a bijection into an adjunction. Its input is a structure with a field `homEquiv X Y : (F.obj X ⟶ Y) ≃ (X ⟶ G.obj Y)` and two naturality equations. From the bijection it builds the unit, as the image of `𝟙 (F.obj X)`, and the counit. A term `adj : F ⊣ G` gives the bijection back as `adj.homEquiv X Y`.

## The free group

The free group on a type `α` is `FreeGroup α`, and its universal property is the bijection `FreeGroup.lift : (α → G) ≃ (FreeGroup α →* G)` for each group `G`. The functor `GrpCat.free : Type u ⥤ GrpCat` sends `α` to `GrpCat.of (FreeGroup α)`.

::: theorem thm:ctml-free-group-adjunction (The free group adjunction in Mathlib)
The functor `GrpCat.free` is left adjoint to the forgetful functor `forget GrpCat`. In Mathlib the adjunction is `GrpCat.adj : GrpCat.free ⊣ forget GrpCat.{u}`.
:::

::: proof
Mathlib applies `Adjunction.mkOfHomEquiv` to a bijection
```lean
(GrpCat.free.obj α ⟶ G) ≃ (α ⟶ (forget GrpCat).obj G)
```
It is built in three steps. A morphism of `GrpCat` becomes a homomorphism `FreeGroup α →* G` by `ConcreteCategory.homEquiv`, a homomorphism becomes a function `α → G` by `FreeGroup.lift.symm`, and a function becomes a morphism of types by `TypeCat.homEquiv.symm`. The naturality in `α` holds because two homomorphisms from a free group that agree on the generators are equal, which is `FreeGroup.ext_hom`. This is the proof of @prop:adj-free-group.
:::

::: lean thm:ctml-free-group-adjunction
:::

Two more free functors of Mathlib have the same form. `AddCommGrpCat.adj` is the adjunction for the free abelian group, and `CommRingCat.adj` is the adjunction for the commutative ring `MvPolynomial α ℤ` of polynomials over $\mathbb{Z}$ in the variables `α`. These are the free objects of @ex:adj-free-three. The triangle identities of an adjunction are fields, so they are available for each of them.

```lean
example {C D : Type*} [Category C] [Category D] {F : C ⥤ D} {G : D ⥤ C} (adj : F ⊣ G) (Y : D) :
    adj.unit.app (G.obj Y) ≫ G.map (adj.counit.app Y) = 𝟙 (G.obj Y) :=
  adj.right_triangle_components Y
```

## The Yoneda lemma

The Yoneda embedding (@def:yon-embedding) is `yoneda : C ⥤ Cᵒᵖ ⥤ Type v₁`, for a category `C` with morphisms in `Type v₁`. It sends `X` to the presheaf `yoneda.obj X` with the values `unop Y ⟶ X`. Since the morphisms of `C` live in `Type v₁`, the presheaf takes values in `Type v₁`, and the condition that `C` is locally small holds by the universe levels.

::: theorem thm:ctml-yoneda (The Yoneda lemma in Mathlib)
For an object `X` of `C` and a presheaf `F : Cᵒᵖ ⥤ Type v₁`, Mathlib has the bijection
```lean
yonedaEquiv : (yoneda.obj X ⟶ F) ≃ F.obj (op X)
```
that sends a natural transformation `η` to `η.app (op X) (𝟙 X)`. Its inverse sends `ξ` to the transformation with the components `f ↦ F.map f.op ξ`.
:::

::: proof
This is part 1 of @thm:yon-lemma, with $\alpha \mapsto \alpha_X(1_X)$ and its inverse $\alpha^x_Y(f) = F(f)(x)$. In Mathlib, the proof that the two maps are inverse to each other is `ext` followed by `simp`, with the naturality of `η` in the form `NatTrans.naturality_apply`.
:::

::: lean thm:ctml-yoneda
:::

The book's $\operatorname{Hom}(-, X)$ is `yoneda.obj X`, the book's $F(X)$ is `F.obj (op X)`, and the morphism $f \colon Y \to X$ of the book appears in `Cᵒᵖ` as `f.op`. Three examples of the lemma: for `F = yoneda.obj X'` it gives the bijection between natural transformations of the representable presheaves and morphisms `X ⟶ X'`, the Yoneda embedding of @thm:yon-embedding. For the presheaf of a preorder it says that `U ≤ V` exactly when each `W ≤ U` has `W ≤ V`. For the one-object category of a monoid it says that the maps of right $M$-sets from $M$ to a right $M$-set $S$ correspond to the elements of $S$.

## The general adjoint functor theorem

The general adjoint functor theorem (@thm:aft-general) is in the file `Adjunction/AdjointFunctorTheorems.lean`. The solution set condition (@def:aft-solution-set) is a definition, `SolutionSetCondition G`, in which the index type `ι` of the solution set lives in a fixed universe `Type w`. The theorem reads as follows.

```lean
lemma isRightAdjoint_of_preservesLimits_of_solutionSetCondition [HasLimitsOfSize.{w, w} D]
    [PreservesLimitsOfSize.{w, w} G] (hG : SolutionSetCondition.{w} G)
    [LocallySmall.{w} D] : G.IsRightAdjoint
```

The book's "complete" is `HasLimitsOfSize.{w, w} D`, the limits of the diagrams whose shapes are small in `Type w`. The book's sets are the types of `Type w`, and `LocallySmall.{w} D` asks that each hom-type of `D` is equivalent to a type of `Type w`. The conclusion `G.IsRightAdjoint` is a proposition: it says that a left adjoint exists, and `G.leftAdjoint` picks one by choice. The converse direction of @thm:aft-general is in the same file as `solutionSetCondition_of_isRightAdjoint`, and the fact that right adjoints preserve limits (@thm:adj-preserves-limits) is `Adjunction.rightAdjoint_preservesLimits`, in the file `Adjunction/Limits.lean`. The proof in Mathlib follows the book's proof: a weakly initial object from the solution set and products, then an initial object from it and wide equalizers, in each comma category.

::: check chk:ctml-adjunctions
1. What is the type of `GrpCat.adj.unit.app α`, for a type `α`?
2. For `F = yoneda.obj X'`, what is the type `F.obj (op X)` of @thm:ctml-yoneda?
3. Which hypothesis of the general adjoint functor theorem in Mathlib has no counterpart in the book's statement, and why?
:::
