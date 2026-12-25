---
title: Categories in Lean
---

This section reads the class `Category` of Mathlib, its notation and its two universe levels. It then gives four categories in Lean: the category of types, the category of a preorder, the category of a monoid and the opposite category.

## The class `Category`

Mathlib keeps its category theory in the namespace `CategoryTheory`, and each Lean line of this chapter starts after `open CategoryTheory Opposite`. Here is the class of categories, from the file `Mathlib/CategoryTheory/Category/Basic.lean`, without its comments.

```lean
class Category (obj : Type u) : Type max u (v + 1) extends CategoryStruct.{v} obj where
  id_comp : ∀ {X Y : obj} (f : X ⟶ Y), 𝟙 X ≫ f = f := by cat_disch
  comp_id : ∀ {X Y : obj} (f : X ⟶ Y), f ≫ 𝟙 Y = f := by cat_disch
  assoc : ∀ {W X Y Z : obj} (f : W ⟶ X) (g : X ⟶ Y) (h : Y ⟶ Z), (f ≫ g) ≫ h = f ≫ g ≫ h := by
    cat_disch
```

The structure `CategoryStruct` holds the data: the morphisms, the identities and the composite. The class adds the three axioms.

::: definition def:ctml-category (Category in Mathlib)
Let `C : Type u` be a type. A [[category|category]] on `C` in Mathlib is an instance of the class `Category.{v} C`. It gives a type `X ⟶ Y : Type v` of morphisms for all objects `X` and `Y`, and an identity `𝟙 X : X ⟶ X`. It also gives a composite `f ≫ g : X ⟶ Z` for `f : X ⟶ Y` and `g : Y ⟶ Z`. The axioms `id_comp`, `comp_id` and `assoc` say that $f \circ 1_X = f$, $1_Y \circ f = f$ and $h \circ (g \circ f) = (h \circ g) \circ f$.
:::

::: lean def:ctml-category
:::

The composite `f ≫ g` is the book's $g \circ f$, written in the order of the arrows: first $f$, then $g$. This is the notation $f \gg g$ of the front matter. The long arrow `⟶` of morphisms differs from the arrow `→` of function types. The composite `≫` associates to the right, so `f ≫ g ≫ h` means `f ≫ (g ≫ h)`. Each axiom has the default proof `by cat_disch`, a tactic of @sec:ctml-automation, so an instance may leave the axioms out when the tactic proves them. @fig:ctml-notation sets the notation of the book against the notation of Lean.

::: figure fig:ctml-notation {fig=f6-ctml-notation width=0.95}
The notation of the book against the notation of Mathlib, for $12$ notions of Chapters 1 to 6. Lean writes the composite of $f$ and $g$ as `f ≫ g`, in the order of the arrows. It writes the value of a functor at an object as `F.obj X` and at a morphism as `F.map f`. A natural transformation in Lean is a morphism of the category of functors, so it has the long arrow of morphisms.
:::

## Universe levels

A type in Lean lives in a universe `Type u`, and `Type u : Type (u + 1)` (@def:stl-universe-level). The class `Category.{v} C` has two [[universe-level|universe levels]], `u` for the objects and `v` for the morphisms: `C : Type u` and `X ⟶ Y : Type v`. Mathlib names two cases.

- A *small category* has `v = u`: `SmallCategory C` for `C : Type u` is an abbreviation (`abbrev`) of `Category.{u} C`.
- A *large category* has objects one universe up: `LargeCategory C` for `C : Type (u + 1)` is an abbreviation of `Category.{u} C`.

The category of types is large. Its objects are the types `X : Type u`, so the type of objects is `Type u`, which lives in `Type (u + 1)`. The morphisms from `X` to `Y` are the functions from `X` to `Y`, and these live in `Type u`. With a single universe level, Mathlib would have to lift each type of functions into `Type (u + 1)`, and every function would carry the lift. Two levels avoid it, and the theorems of Mathlib are stated for all `v` and `u`. @fig:ctml-universes draws three cases: a small category, a large category, and a category whose morphisms live higher than its objects.

::: figure fig:ctml-universes {fig=f6-ctml-universes width=0.95}
Objects in `Type u` and morphisms in `Type v`, in three cases. Left: the category of the preorder $\mathbb{N}$, with objects and morphisms in `Type 0`, so $u = v = 0$. Middle: the category of types, with objects `X : Type 0` and morphisms `X ⟶ Y : Type 0`. The type of objects is `Type 0` itself, which lives in `Type 1`, so $u = 1$ and $v = 0$. Right: the one-object category of a monoid `M : Type 1`, with its object in `Type 0` and its morphisms in `Type 1`, so $u = 0$ and $v = 1$.
:::

## The category of types

The instance `CategoryTheory.types` makes `Type u` a category.

```lean
example : Category.{u} (Type u) := inferInstance
example : LargeCategory (Type u) := inferInstance
example (X Y : Type u) (f : X → Y) : X ⟶ Y := ↾f
```

The term `inferInstance` asks Lean to find the instance, as the tactic `infer_instance` does, and the first two lines say the same thing. At the pin of the book, a morphism `X ⟶ Y` of types is not the function type `X → Y` itself. It is a structure `TypeCat.Hom` around `TypeCat.Fun`, a one-field structure that holds the function. The notation `↾f`, typed `\upr`, turns a function `f : X → Y` into a morphism, and a morphism `f : X ⟶ Y` still applies to `x : X` as `f x`. The bijection between the two types is `TypeCat.homEquiv : (X ⟶ Y) ≃ (X → Y)`. This wrapper makes `Type u` behave like the bundled categories of @sec:ctml-bundled.

## Preorders, monoids and opposites

A preorder is a category with at most one morphism between two objects (@ex:cat-preorder-category). In Mathlib, the instance `Preorder.smallCategory` gives each preorder `α` a small category, with
```lean
Hom U V := ULift (PLift (U ≤ V))
```
The proposition `U ≤ V` lives in `Prop`, so `PLift` turns it into a type, and `ULift` lifts that type to the universe of `α`. The functions `homOfLE` and `leOfHom` pass between the proofs of `U ≤ V` and the morphisms `U ⟶ V`.

::: proposition prop:ctml-preorder-thin (Preorders are thin categories)
Let `α` be a preorder. In the category `Preorder.smallCategory α`, there is a morphism `U ⟶ V` exactly when `U ≤ V`, and any two morphisms `U ⟶ V` are equal.
:::

::: proof
The function `homOfLE` sends a proof of `U ≤ V` to a morphism, and `leOfHom` sends a morphism to a proof. A morphism is a proof of `U ≤ V` inside two wrappers. Two proofs of a proposition are equal in Lean, so two morphisms are equal, and Mathlib records this as the instance `Preorder.subsingleton_hom`.
:::

::: lean prop:ctml-preorder-thin
:::

```lean
example (m n : ℕ) (h : m ≤ n) : m ⟶ n := homOfLE h
example (m n : ℕ) (f : m ⟶ n) : m ≤ n := leOfHom f
example (m n : ℕ) (f g : m ⟶ n) : f = g := Subsingleton.elim f g
```

The proposition applies to the natural numbers with `≤`, to the sets `Set X` of a type with `⊆`, and to `Fin n`, the numbers below $n$. The project of @sec:ctml-project uses `Fin 4` and `Fin 8`.

A monoid $M$ is a category $\mathsf{B}M$ with one object (@ex:cat-monoid-category). Mathlib calls it `SingleObj M`, with the object `SingleObj.star M` and the elements of $M$ as morphisms. The lemma `SingleObj.comp_as_mul` says that `f ≫ g = g * f`, the book's rule $g \circ f = gf$ in the order of Lean. The type `SingleObj M` has one element, so its objects live in `Type 0`, while the morphisms live in the universe of $M$. For the additive monoid $\mathbb{N}$, Lean writes `SingleObj (Multiplicative ℕ)`, since `SingleObj` uses the product `*`. Two more instances are the cyclic group `Multiplicative (ZMod 3)` and the monoid `Function.End X` of the maps `X → X`.

The opposite category $\mathcal{C}^{\mathrm{op}}$ (@def:cat-opposite) is `Cᵒᵖ`. Its objects are a copy of the objects of `C`: the structure `Opposite C` wraps an object `X` as `op X`, and `unop` unwraps it. A morphism `f : X ⟶ Y` gives `f.op : op Y ⟶ op X`.

```lean
example (C : Type u) [Category.{v} C] (X : C) : unop (op X) = X := rfl
example (C : Type u) [Category.{v} C] {X Y : C} (f : X ⟶ Y) : op Y ⟶ op X := f.op
```

The proof `rfl` means that both sides are equal by definition. The opposite of the opposite is a copy of a copy: `op (op X)` is an object of `Cᵒᵖᵒᵖ`, not of `C`. The functor `opOp C : C ⥤ Cᵒᵖᵒᵖ` and the equivalence `opOpEquivalence C` relate the two categories.

::: check chk:ctml-categories
1. In which universes do the objects and the morphisms of `Category.{2, 3} C` live?
2. Write $k \circ (h \circ g)$ in the notation of Lean, with the fewest brackets.
3. For `f : (3 : ℕ) ⟶ 5` in the category of the preorder $\mathbb{N}$, what does `leOfHom f` prove?
:::
