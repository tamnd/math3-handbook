---
title: Functors, natural transformations and automation
---

This section writes functors and natural transformations in Lean. Their axioms are equations of morphisms, and Mathlib proves most of them by automation. The section shows the tactic that does it, the `simp` lemmas it uses, and the attribute `reassoc`.

## Functors

A [[functor|functor]] (@def:fnt-functor) is a structure.

```lean
structure Functor (C : Type u₁) [Category.{v₁} C] (D : Type u₂) [Category.{v₂} D] :
    Type max v₁ v₂ u₁ u₂ where
  obj : C → D
  map : ∀ {X Y : C}, (X ⟶ Y) → ((obj X) ⟶ (obj Y))
  map_id : ∀ X : C, map (𝟙 X) = 𝟙 (obj X) := by cat_disch
  map_comp : ∀ {X Y Z : C} (f : X ⟶ Y) (g : Y ⟶ Z), map (f ≫ g) = map f ≫ map g := by cat_disch
```

The type of functors is written `C ⥤ D`. The book's $F(X)$ and $F(f)$ are `F.obj X` and `F.map f`, the composite $G \circ F$ is `F ⋙ G`, in the order of the arrows again, and `𝟭 C` is the identity functor. Here are three functors.

1. *Option.* The type `Option X` adds one new element `none` to `X`, and `Option.map f` applies `f` to the other elements. Only the data need to be given:
   ```lean
   def optionF : Type u ⥤ Type u where
     obj X := Option X
     map f := ↾(Option.map f)
   ```
   The fields `map_id` and `map_comp` are left out, so Lean proves them by `cat_disch`. Mathlib has the same functor as `ofTypeFunctor Option`, whose proofs of the two fields are written by hand.
2. *Successor.* The map $n \mapsto n + 1$ is monotone on $\mathbb{N}$, so it is a functor `ℕ ⥤ ℕ` of the preorder category. @sec:ctml-project builds it by `Monotone.functor`.
3. *Forgetting.* The functor `forget GrpCat : GrpCat ⥤ Type u` of @sec:ctml-bundled sends a group to its carrier.

## Natural transformations

A [[natural-transformation|natural transformation]] (@def:fnt-natural) is a structure too.

```lean
structure NatTrans (F G : C ⥤ D) : Type max u₁ v₂ where
  app (X : C) : F.obj X ⟶ G.obj X
  naturality ⦃X Y : C⦄ (f : X ⟶ Y) : F.map f ≫ app Y = app X ≫ G.map f := by cat_disch
```

The functors `C ⥤ D` form a category, and its morphisms `F ⟶ G` are the natural transformations. The component $\alpha_X$ is `α.app X`. The naturality square has the default proof `cat_disch`, so a transformation that is visibly natural needs only its components. Let `f : X ⟶ Y` be a morphism of `C`. The constant functors `(Functor.const J).obj X` and `(Functor.const J).obj Y` send each object of `J` to `X` and to `Y`, and each morphism to an identity. The morphism `f` gives a transformation between them, with each component `f`.

```lean
def constNat {C : Type*} [Category C] {X Y : C} (f : X ⟶ Y) (J : Type*) [Category J] :
    (Functor.const J).obj X ⟶ (Functor.const J).obj Y where
  app _ := f
```

The naturality square reads `𝟙 X ≫ f = f ≫ 𝟙 Y`, and `cat_disch` proves it. Two more instances are the identity `𝟙 F` of a functor and the inclusions `X → Option X`, which form a transformation from `𝟭 (Type u)` to `optionF`. Two natural transformations are equal when their components are equal. For morphisms `F ⟶ G` of the category of functors, the lemma `NatTrans.ext'` with the attribute `@[ext]` makes this the rule of the tactic `ext`.

```lean
example {C D : Type*} [Category C] [Category D] {F G : C ⥤ D} (a b : F ⟶ G)
    (h : ∀ X, a.app X = b.app X) : a = b := by
  ext X
  exact h X
```

## Automation

The tactic `cat_disch` proves the easy equations of category theory. At the pin of the book, it runs `aesop_cat` by default: a search by the tactic `aesop` with a set of rules for categories, which applies `simp` and the extensionality lemmas. When the option `mathlib.tactic.category.grind` is on, it runs the tactic `grind` instead, and $9$ files of Mathlib turn that option on. Earlier versions of Mathlib wrote `aesop_cat` in the default proofs, and the tactic is still there.

The `simp` lemmas carry most of the work. Some of them are the axioms themselves: `Category.id_comp`, `Category.comp_id` and `Category.assoc`. The last one rewrites `(f ≫ g) ≫ h` to `f ≫ g ≫ h`, so `simp` moves all brackets to the right. The functor axioms `Functor.map_id` and `Functor.map_comp` are `simp` lemmas as well, and so is `Functor.comp_map`, which says that `(F ⋙ G).map f = G.map (F.map f)`. With them, `simp` proves that a composite functor preserves composites.

```lean
example {C D E : Type*} [Category C] [Category D] [Category E] (F : C ⥤ D) (G : D ⥤ E)
    {X Y Z : C} (f : X ⟶ Y) (g : Y ⟶ Z) :
    (F ⋙ G).map (f ≫ g) = (F ⋙ G).map f ≫ (F ⋙ G).map g := by simp
```

The tactic `simp` puts all brackets to the right. So an equation `f ≫ g = h ≫ k` no longer matches inside a longer composite `f ≫ g ≫ l`, which means `f ≫ (g ≫ l)`. The attribute `@[reassoc]` repairs this. On a lemma `square` with the conclusion `f ≫ g = h ≫ k`, it adds a second lemma `square_assoc`:
```lean
square_assoc : ∀ {Z'} (l : Z ⟶ Z'), f ≫ g ≫ l = h ≫ k ≫ l
```
The new lemma states the same square with one more arrow after it, in the bracketing that `simp` produces. Mathlib tags its naturality squares this way, so `NatTrans.naturality_assoc` exists next to `NatTrans.naturality`. @fig:ctml-reassoc draws a square and its `reassoc` form, and checks both on maps of finite sets.

::: figure fig:ctml-reassoc {fig=f6-ctml-reassoc width=0.95}
An equation and its `reassoc` form, checked on maps of finite sets. Left: the square `f ≫ g = h ≫ k`, with $W = \{0, 1, 2, 3\}$, $X = \{0, 1\}$, $Y = \{0, \dots, 9\}$ and $Z = \{0, 1, 2\}$. The maps are $f(w) = w \bmod 2$, $g(x) = 2x$, $h(w) = 3w$ and $k(y) = 2 (y \bmod 2)$, and both paths send $0, 1, 2, 3$ to $0, 2, 0, 2$. Right: the lemma `square_assoc` adds a map $l \colon Z \to \{0, 1\}$ after the square, with $l(0) = 0$ and $l(1) = l(2) = 1$. Both paths followed by $l$ send $0, 1, 2, 3$ to $0, 1, 0, 1$.
:::

The lemma `square_assoc` applies to `f ≫ g ≫ l` as `simp` leaves it, and rewrites it to `h ≫ k ≫ l`. Without it, the proof would first have to rebracket the composite by hand.

::: check chk:ctml-automation
1. In the notation of Lean, what is the composite functor that first applies `G` and then `F`?
2. Which lemma does `@[reassoc]` add for a lemma `foo : f ≫ g = h`?
3. Why is the naturality square of `constNat` true for every `f`?
:::
