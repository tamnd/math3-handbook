---
title: A sieve in Lean
---

This section fixes the conventions of the chapter and names the files of Mathlib that it reads. Then it reads the first definition of the subject, the sieve, and its pullback.

## The commit and the notation

The library changes each week, and a name can move or change. So each fact in this chapter carries a version: Mathlib at the commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, dated 16 November 2026, with Lean 4.36.0 [@mathlib2026]. Each listing quotes the source at that commit, without its comments and attributes, or it is a test that our test machine compiled against it. The listings of Section 12.4 also omit the bodies of four declarations. Each test needs the line `open CategoryTheory` and the names of its universes, such as `universe u v`, and the listings leave these lines out. A path such as `Sites/Sheaf.lean` is relative to the folder `Mathlib/CategoryTheory`.

From F6 Chapter 13 you need the notation of Mathlib for categories (@sec:ctml-categories). Volume F4 teaches the Lean language itself. A [[category]] is a type `C : Type u` with an instance `[Category.{v} C]`. So the objects live in the universe `u`, and each type of morphisms `X ⟶ Y` lives in `v`. The identity is `𝟙 X`, a functor is `F : C ⥤ D`, and the opposite category is `Cᵒᵖ`. A [[presheaf]] of types is a [[functor]] `Cᵒᵖ ⥤ Type w`. Composition is the one point where the two notations differ. Mathlib writes `f ≫ g` for "first `f`, then `g`". This volume writes $fg$ for "first $g$, then $f$" (@sec:pshf-varying-sets). So the composite $fg$ of this book is `g ≫ f` in Lean. Each formula of this chapter reverses the order when it moves from paper to Lean.

## The files

@fig:tmlb-import-graph shows the files that this chapter reads. An arrow from one file to another means that the second file imports the first, directly or through other files. The sieves come first, and the topologies and the sheaves follow. Sheafification needs the sheaves. The classifier of sheaves, in `Topos/Sheaf.lean`, needs most of the other files.

::: figure fig:tmlb-import-graph {fig=f10-tmlb-import-graph width=0.95}
The files of Mathlib that this chapter reads. The paths are relative to `Mathlib/CategoryTheory/Sites`, but the two files in color are relative to `Mathlib/CategoryTheory`. An arrow goes from a file to a file that depends on it. The figure shows only the arrows that do not follow from other arrows. The file of the subobject classifier does not depend on the sites. The file `Topos/Sheaf.lean` joins the two lines.
:::

## Presieves and sieves

A [[sieve]] on $c$ is a set of arrows into $c$ that is closed under composition on the right (@def:pshf-sieve). Mathlib builds this notion in two steps. A presieve is a predicate on the arrows into `X`: for each object `Y`, a proposition for each arrow `Y ⟶ X`.

```lean
def Presieve (X : C) :=
  ∀ ⦃Y⦄, (Y ⟶ X) → Prop
deriving CompleteLattice, Inhabited
```

A presieve is a family of arrows into `X` with no closure condition, such as a covering family of a basis (@def:gtop-pretopology). The arrows of `Y ⟶ X` form a type, and a predicate on a type is the same as a subset. So a presieve on `X` is a set of arrows into `X`. The order is inclusion, and `deriving CompleteLattice` gives intersections and unions of each family of presieves. A sieve adds the closure condition.

```lean
structure Sieve {C : Type u₁} [Category.{v₁} C] (X : C) where
  arrows : Presieve X
  downward_closed : ∀ {Y Z f} (_ : arrows f) (g : Z ⟶ Y), arrows (g ≫ f)
```

The field `downward_closed` says: if `f : Y ⟶ X` is in the sieve and `g : Z ⟶ Y`, then `g ≫ f` is in the sieve. In the notation of this book, $f \in S$ gives $fg \in S$. This is the condition of @def:pshf-sieve, with the composite in the order of Lean. A coercion lets you write `S f` for `S.arrows f`. Two sieves with the same arrows are equal, since the second field is a proof, and two proofs of a proposition are equal. So a term of `Sieve X` is the same as a sieve on `X` in the sense of Chapter 1.

Mathlib does not ask for a [[small-category|small category]] here. The sieves on `X` form a type in the universe `max u₁ v₁`, and this does not change the definition. The size enters later, when a construction takes a colimit over the covering sieves (Section 12.3).

## The pullback

For $f \colon d \to c$, the pullback of a sieve $S$ on $c$ is $f^* S = \{ g : fg \in S \}$ (@def:pshf-sieve). In Lean the condition $fg \in S$ reads `S (g ≫ f)`.

```lean
def pullback (h : Y ⟶ X) (S : Sieve X) : Sieve Y where
  arrows _ sl := S (sl ≫ h)
  downward_closed g := by simp [g]
```

The membership in `S.pullback h` unfolds to the membership in `S`, with no proof step. Lean accepts `Iff.rfl` as the proof of `S.pullback f g ↔ S (g ≫ f)`, and so the two sides are equal by definition. The second field calls `simp`, which uses the associativity `(k ≫ g) ≫ h = k ≫ (g ≫ h)` and then the closure of `S`.

The pullback of the maximal sieve is maximal (@sec:pshf-sieves). The proof in Mathlib is one line.

```lean
theorem pullback_top {f : Y ⟶ X} : (⊤ : Sieve X).pullback f = ⊤ :=
  top_unique fun _ _ => id
```

The lemma `top_unique` holds in each partial order with a top element: from `⊤ ≤ a` it gives `a = ⊤`. So the proof must give `⊤ ≤ (⊤ : Sieve X).pullback f`. This says: for each `Y`, each arrow `g` into the domain of `f`, and each proof of `⊤ g`, a proof of `(⊤.pullback f) g`. By the definition of `pullback`, the second proposition is `⊤ (g ≫ f)`. Both are the proposition `True`, so the identity function `id` turns the first proof into the second. The proof is short because Lean unfolds the definitions itself. Mathlib also has `pullback_id` and `pullback_comp`, which are the rules $1^* S = S$ and $(fg)^* S = g^* (f^* S)$ of @prop:gtop-sieve-pullback.

::: example ex:tmlb-pullback (The pullback in five lines)
You can write the pullback yourself and compare it with the library. The test below defines `pull` and proves that it is `Sieve.pullback`, by `rfl`.

```lean
def pull {X Y : C} (f : Y ⟶ X) (S : Sieve X) : Sieve Y where
  arrows _ g := S.arrows (g ≫ f)
  downward_closed {_ _ g} h k := by
    simpa using S.downward_closed h k

example {X Y : C} (f : Y ⟶ X) (S : Sieve X) : pull f S = S.pullback f := rfl
```

The closure proof receives `h`, a proof that `g ≫ f` is in `S`, and an arrow `k`. The field of `S` gives `k ≫ (g ≫ f)` in `S`, and `simpa` moves the brackets to `(k ≫ g) ≫ f`. Lean accepts `rfl` because the two definitions have the same arrows, and the second fields are proofs.
:::

::: check chk:tmlb-opening
Let `S : Sieve X`, `f : Y ⟶ X` with `S f`, and `g : Z ⟶ Y`. Write the term that proves `S (g ≫ f)`. Which composite of this book does `g ≫ f` denote?
:::
