---
title: Bundled categories
---

This section builds the categories of groups, rings, modules and spaces in Mathlib. Each object packs a type with its structure, and each morphism wraps a homomorphism. The section then shows what the wrapping costs in a proof.

## Bundled objects

Most of Mathlib states facts about groups in the *semi-bundled* form: a type `G` with an instance `[Group G]`, and a homomorphism `φ : G →* H`. The objects of a category are the terms of one type, so a category of groups needs one type whose terms are groups. Mathlib packs each group into a structure.

```lean
structure GrpCat : Type (u + 1) where
  (carrier : Type u)
  [str : Group carrier]

structure GrpCat.Hom (A B : GrpCat.{u}) where
  hom' : A →* B
```

The square brackets around `str` make the group structure an instance, so Lean finds it by itself. An object `G : GrpCat` is used as a type, its carrier, and `GrpCat.of M` packs a type `M` with an instance `[Group M]`. A morphism `f : G ⟶ H` is a structure with one field. The function `f.hom` gives the homomorphism `G →* H`, and `GrpCat.ofHom φ` wraps a homomorphism `φ : M →* N` as a morphism `GrpCat.of M ⟶ GrpCat.of N`.

::: definition def:ctml-bundled (Bundled category)
Let a class of structures on types be given, such as groups, rings or topological spaces, with its homomorphisms. A **bundled category** for the class has as objects the structures that pack a type with an instance of the class, and as morphisms the structures that wrap one homomorphism of the class.
:::

::: lean def:ctml-bundled
:::

The type `GrpCat.{u}` lives in `Type (u + 1)` and its morphisms in `Type u`, so `GrpCat` is a large category, like `Type u`. Mathlib also has a general structure `Bundled c`, with a type `α` and an instance `str : c α`, for any class `c`. The categories of this section repeat that pattern, each with a structure of its own. @fig:ctml-bundled draws an object and a morphism of `GrpCat`.

::: figure fig:ctml-bundled {fig=f6-ctml-bundled width=0.95}
The bundled category `GrpCat`. Left: the object `GrpCat.of (Multiplicative (ZMod 4))`, a structure that holds the type of the $4$ residues modulo $4$ and the instance of `Group` on it. Right: a morphism from it to `GrpCat.of (Multiplicative (ZMod 2))`, a structure that holds the homomorphism that reduces modulo $2$. The homomorphism sends the residues $0, 1, 2, 3$ to $0, 1, 0, 1$, and it respects the operation on all $16$ pairs.
:::

The same pattern gives the categories of Chapters 1 and 2.

| Category | Objects | The field of a morphism |
| --- | --- | --- |
| `GrpCat` | groups | `hom' : A →* B` |
| `AddCommGrpCat` | abelian groups, written with `+` | `hom' : A →+ B` |
| `RingCat` | rings | `hom' : R →+* S` |
| `ModuleCat R` | modules over a ring `R` | `hom' : M →ₗ[R] N` |
| `TopCat` | topological spaces | `hom' : C(X, Y)` |

So the abelian groups form the category `AddCommGrpCat`, the rings `RingCat` and the spaces `TopCat`, with the continuous maps `C(X, Y)` as the homomorphisms of spaces. Here are three facts read off the field `hom'`.

```lean
example (G H : GrpCat) (f : G ⟶ H) : G →* H := f.hom
example (R S : RingCat) (f : R ⟶ S) : R →+* S := f.hom
example (X Y : TopCat) (f : X ⟶ Y) : Continuous f := f.hom.continuous
```

## Concrete categories and the forgetful functor

Each of these categories is a [[concrete-category|concrete category]] (@def:fnt-concrete): its objects have elements and its morphisms are functions. Mathlib records this by a class.

```lean
class ConcreteCategory (C : Type u) [Category.{v} C]
    (FC : outParam <| C → C → Type*) {CC : outParam <| C → Type w}
    [outParam <| ∀ X Y, FunLike (FC X Y) (CC X) (CC Y)] where
  (hom : ∀ {X Y}, (X ⟶ Y) → FC X Y)
  (ofHom : ∀ {X Y}, FC X Y → (X ⟶ Y))
```

The rest of the class, cut here, says that `hom` and `ofHom` are inverse to each other and that `hom` sends identities and composites to identities and composites of functions. Here `FC X Y` is the type of the homomorphisms, `X →* Y` for groups, and `FunLike` says that a homomorphism applies to elements. The instance `ConcreteCategory GrpCat (· →* ·)` takes `hom f` to be `f.hom`. The [[forgetful-functor|forgetful functor]] is then one definition for all concrete categories.

```lean
abbrev forget : C ⥤ Type w where
  obj X := ToType X
  map f := ↾f
```

The object `ToType X` is the type of the elements of `X`, and the morphism `↾f` is the function of `f`. So `forget GrpCat : GrpCat ⥤ Type u` sends a group to its carrier and a morphism to its function. The same definition gives `forget RingCat` and `forget TopCat`.

## The cost of the wrappers

For a morphism `f : G ⟶ H` of groups and `x y : G`, the expression `f x` passes through three layers. The group `G` stands for its carrier, `f` stands for the homomorphism `f.hom`, and the homomorphism stands for its function. Lean inserts the three conversions by itself, and the next lines check that `f` respects products.

```lean
example (G H : GrpCat) (f : G ⟶ H) (x y : G) : f (x * y) = f x * f y := by simp
example (G H : GrpCat) (f : G ⟶ H) (x y : G) : f (x * y) = f x * f y := map_mul f.hom x y
example (G H : GrpCat) (f : G ⟶ H) (x : G) : (forget GrpCat).map f x = f x := rfl
```

The tactic `simp` unfolds the conversions and uses the lemma `map_mul`. The second proof names `f.hom` itself, since `map_mul` is a lemma about homomorphisms, not about morphisms of `GrpCat`. The third line shows that the forgetful functor changes nothing: it gives back the same function. The cost appears when a lemma of the unbundled library meets a morphism of a category. The proof must pass through `f.hom`, or rely on `simp` to do it. For the same reason a composite `f ≫ g` applies as `(f ≫ g) x = g (f x)` by the `simp` lemma `comp_apply`, proved from the field `ConcreteCategory.comp_apply`.

::: check chk:ctml-bundled
1. What is the type of `GrpCat.{2}`, and in which universe do its morphisms live?
2. For `f : R ⟶ S` in `RingCat`, what is the type of `f.hom`?
3. For a ring `R`, what does `(forget RingCat).obj (RingCat.of R)` give?
:::
