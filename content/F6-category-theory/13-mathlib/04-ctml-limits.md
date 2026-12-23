---
title: Limits in Mathlib
---

This section reads the limits of Chapter 5 in Mathlib. Mathlib separates a limit that is given, as data, from the fact that a limit exists, as a proposition. The section shows both, the limits of types, and pullback squares.

## Cones and limit cones

The names of this section live in the namespace `CategoryTheory.Limits`. A diagram of shape `J` in `C` is a functor `F : J ⥤ C`, and a [[cone-over-diagram|cone]] (@def:lim-cone) is a structure with a vertex and a natural transformation.

```lean
structure Cone (F : J ⥤ C) where
  pt : C
  π : (Functor.const J).obj pt ⟶ F
```

The vertex is `t.pt`, and the leg to `F.obj j` is `t.π.app j`. A limit cone (@def:lim-limit) is a cone with the universal property, and Mathlib stores the universal property as data.

```lean
structure IsLimit (t : Cone F) where
  lift : ∀ s : Cone F, s.pt ⟶ t.pt
  fac : ∀ (s : Cone F) (j : J), lift s ≫ t.π.app j = s.π.app j := by cat_disch
  uniq : ∀ (s : Cone F) (m : s.pt ⟶ t.pt) (_ : ∀ j : J, m ≫ t.π.app j = s.π.app j), m = lift s := by
    cat_disch
```

A term `h : IsLimit t` holds a morphism `h.lift s` for each cone `s`, the proof `fac` that it commutes with the legs, and the proof `uniq` that it is the only one. Since `uniq` fixes `lift`, two terms of `IsLimit t` are equal, and Mathlib has the instance `Subsingleton (IsLimit t)`. The same holds for terminal objects: `IsTerminal T` is a limit of the empty diagram, and `IsTerminal.uniqueUpToIso` gives the isomorphism between two terminal objects of @prop:lim-terminal-unique.

## The proposition `HasLimit`

The existence of a limit is a proposition.

::: definition def:ctml-has-limit (HasLimit)
For a functor `F : J ⥤ C`, the proposition `HasLimit F` says that there is a limit cone of `F`. Its field is `exists_limit : Nonempty (LimitCone F)`, where a `LimitCone F` is a cone with a term of `IsLimit`.
:::

::: lean def:ctml-has-limit
:::

A proof of a proposition carries no data, so a proof of `HasLimit F` does not tell which limit. Mathlib then picks one by the axiom of choice: `getLimitCone F` is `Classical.choice HasLimit.exists_limit`. The vertex of the chosen cone is `limit F`, and its legs are `limit.π F j`. The morphism to it from a cone `c` is `limit.lift F c : c.pt ⟶ limit F`. The lemma `limit.hom_ext` says that two morphisms `f f' : X ⟶ limit F` are equal when `f ≫ limit.π F j = f' ≫ limit.π F j` for each `j`. It is the uniqueness part of the universal property of @def:lim-limit, in the form that a proof uses. @fig:ctml-limits sets the two forms side by side.

::: figure fig:ctml-limits {fig=f6-ctml-limits width=0.95}
The data `IsLimit` against the proposition `HasLimit`, for the product of $X = \{0, 1\}$ and $Y = \{0, 1, 2\}$ in the category of types. Left: a term of `IsLimit t` for the cone $t$ with the vertex $X \times Y$. It holds the lift of each cone $s$, shown for the cone with the vertex $\{0, 1, 2, 3\}$ and the legs $n \mapsto n \bmod 2$ and $n \mapsto n \bmod 3$. The lift sends $0, 1, 2, 3$ to $(0, 0), (1, 1), (0, 2), (1, 0)$, the only map that commutes with the legs. Right: a proof of `HasLimit F` holds no data, and `limit F` is the vertex of a cone chosen by `Classical.choice`.
:::

The two forms serve two purposes. A construction that names its limit, such as the limit of types below, gives `IsLimit`, and it computes. A theorem that needs only some limit assumes `HasLimit`, and then works with `limit F`, `limit.lift` and `limit.hom_ext`. A category has all limits of a size by the class `HasLimitsOfSize.{v₁, u₁} C`. It asks for `HasLimit F` for every `F : J ⥤ C` with `J : Type u₁` and morphisms in `Type v₁`. The class `HasLimits C` is the case where `J` and its morphisms live in the universe of the morphisms of `C`.

## Limits of types

By @prop:lim-set, the limit of a diagram of sets is its set of compatible families. Mathlib builds this limit for types.

::: proposition prop:ctml-types-limits (Limits of types)
Let `J : Type v` be a category, and let `F : J ⥤ Type (max v u)` be a functor. The vertex of the cone `Types.limitCone F` is the type `F.sections` of the families `x` with `x j : F.obj j`. Such a family satisfies `F.map f (x j) = x j'` for each `f : j ⟶ j'`. Its legs are the maps `x ↦ x j`. It is a limit cone, by `Types.limitConeIsLimit F`.
:::

::: proof
For a cone `s` and an element `v` of its vertex, the lift sends `v` to the family `j ↦ s.π.app j v`. The family is compatible by the naturality of `s.π`, and the lift commutes with the legs by its definition. A morphism `m` that commutes with the legs has `(m v) j = s.π.app j v` for each `j`, so `m` is the lift. This is the proof of @prop:lim-set, and the definition of `Types.limitConeIsLimit` follows it.
:::

::: lean prop:ctml-types-limits
:::

The universe `max v u` lets the shape `J` live in a lower universe than the types of the diagram. With an instance in the same file, the category `Type u` has all limits, and the line `example : HasLimits (Type u) := inferInstance` checks it. Here are three limits of types.

1. *Products.* For `X Y : Type u`, the functor `pair X Y` has the discrete category on two objects as its shape. A section is an element of `X` and an element of `Y`, so `(Types.limitCone (pair X Y)).pt` is a product of `X` and `Y`.
2. *A terminal type.* The empty diagram has one section, the empty family, so its limit is a type with one element, a terminal object of `Type u`.
3. *Pullbacks.* For maps `f : X ⟶ Z` and `g : Y ⟶ Z`, the sections of the cospan are the triples $(x, y, z)$ with $f(x) = z = g(y)$, the pullback of @ex:lim-pullbacks.

## Pullback squares

For pullbacks, Mathlib also has a proposition about a square that is already drawn.

```lean
structure IsPullback {P X Y Z : C} (fst : P ⟶ X) (snd : P ⟶ Y) (f : X ⟶ Z) (g : Y ⟶ Z) : Prop
    extends CommSq fst snd f g where
  isLimit' : Nonempty (IsLimit (PullbackCone.mk _ _ w))
```

The statement `IsPullback fst snd f g` says that the square commutes, by `CommSq`, and that its cone is a limit. The field `isLimit'` wraps the data `IsLimit` in `Nonempty`, so that `IsPullback` is a proposition. Such a statement can be passed around and combined, as in the pasting lemma (@prop:lim-pasting), without the choices that the data carry.

::: check chk:ctml-limits
1. Which of `IsLimit t`, `HasLimit F` and `IsPullback fst snd f g` are propositions?
2. In the category of types, what is the vertex of `Types.limitCone F` when `J` has one object and only its identity?
3. Why does `limit F` need the axiom of choice?
:::
