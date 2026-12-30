---
title: Points and fibers
---

A [[point-of-topos|point]] of a topos is a geometric morphism from $\mathsf{Set}$ (@def:gmor-point). Our search found no geometric morphisms in Mathlib, and the library defines a point of a site by the functor that Chapter 7 attaches to it. This section reads the definition, proves that it gives the points of Chapter 7, and reads the conservative families of points.

## The structure `Point`

The file `Sites/Point/Basic.lean` defines a point of a site `(C, J)` with values in `Type w`.

```lean
structure Point where
  fiber : C ⥤ Type w
  isCofiltered : IsCofiltered fiber.Elements := by infer_instance
  initiallySmall : InitiallySmall.{w} fiber.Elements := by infer_instance
  jointly_surjective {X : C} (R : Sieve X) (h : R ∈ J X) (x : fiber.obj X) :
    ∃ (Y : C) (f : Y ⟶ X) (_ : R f) (y : fiber.obj Y), fiber.map f y = x
```

The field `fiber` is a covariant functor $A \colon \mathcal{C} \to \mathsf{Set}$. The type `fiber.Elements` is its category of elements $\operatorname{el}(A)$ (@sec:gmor-flat), with the objects $(c, a)$, $a \in A(c)$. The class `IsCofiltered` asks three things. First, $\operatorname{el}(A)$ is not empty. Second, two objects have a common object above them with arrows to both. Third, two parallel arrows have an arrow that equalizes them. This is the condition "$\operatorname{el}(A)^{\mathrm{op}}$ is filtered" of Chapter 7. The last field says that each element of $A(X)$ comes from an element of $A(Y)$ along some arrow $f \colon Y \to X$ of each covering sieve. The field `initiallySmall` is about size. It asks for a category in `Type w` with an initial functor into $\operatorname{el}(A)$.

A morphism of points goes the other way. The file `Sites/Point/Category.lean` defines `Hom Φ₁ Φ₂` as a natural transformation `Φ₂.fiber ⟶ Φ₁.fiber`.

## The points of Chapter 7

::: proposition prop:tmlb-point (Points of a small site) {lean="none: Mathlib has the structure as CategoryTheory.GrothendieckTopology.Point, and our search found no comparison with geometric morphisms, and this chapter has no Lean ties"}
Let `C : Type w` with `[SmallCategory C]`, let $J$ be a topology on `C`, and let $A \colon \mathcal{C} \to \mathsf{Set}$ be a functor with values in `Type w`.

1. The class `IsCofiltered A.Elements` holds if and only if $A$ is a [[flat-functor|flat functor]] (@def:gmor-flat).
2. The field `jointly_surjective` holds if and only if $A$ is continuous in the sense of Section 7.5.
3. The class `InitiallySmall.{w} A.Elements` holds for each $A$.

So the points `Point.{w} J` are the continuous flat functors $\mathcal{C} \to \mathsf{Set}$, and the category `Point.{w} J` is the opposite of $\mathsf{Flat}_J(\mathcal{C}, \mathsf{Set})$. By @thm:gmor-continuous, it is equivalent to $\mathsf{Pt}(\mathsf{Sh}(\mathcal{C}, J))^{\mathrm{op}}$.
:::

::: proof
Part 1. By @thm:gmor-filtering, $A$ is flat if and only if $\operatorname{el}(A)$ is cofiltered. The category `A.Elements` has the objects $(c, a)$ and the arrows $f \colon c \to d$ with $A(f) a = b$, as in Section 7.3. The three conditions of `IsCofiltered` are those of a filtered category for $\operatorname{el}(A)^{\mathrm{op}}$, read in the reverse direction.

Part 2. Let $S \in J(c)$. Continuity asks that the maps $A(g) \colon A(\operatorname{dom} g) \to A(c)$, for $g \in S$, are jointly epic. In $\mathsf{Set}$, a family of maps into $Z$ is jointly epic exactly when each element of $Z$ lies in some image. Let $z$ lie in no image. Then the map $Z \to \{0, 1\}$ that is $1$ only at $z$ and the constant map $0$ agree after each map of the family, but they differ. The converse is clear. So continuity says: for each $x \in A(c)$ there are $g \colon d \to c$ in $S$ and $y \in A(d)$ with $A(g) y = x$. This is `jointly_surjective` for $R = S$.

Part 3. The objects of `A.Elements` are pairs `(c, a)` with `c : C` and `a : A.obj c`, so they form a type in `Type w`. The arrows from $(c, a)$ to $(d, b)$ are arrows $c \to d$ with a property, so they form a type in `Type w`. So the category itself is small for `Type w`, and its identity functor is initial. This is the lemma `initiallySmall_of_essentiallySmall`.

The last claim follows from the three parts. A morphism `Φ₁ ⟶ Φ₂` is a transformation $A_2 \Rightarrow A_1$ of the fibers, so `Point.{w} J` is the opposite of $\mathsf{Flat}_J(\mathcal{C}, \mathsf{Set})$. @thm:gmor-continuous with $\mathcal{E} = \mathsf{Set}$ gives $\mathsf{Pt}(\mathsf{Sh}(\mathcal{C}, J)) \simeq \mathsf{Flat}_J(\mathcal{C}, \mathsf{Set})$.
:::

Part 3 holds, but Lean does not find it by itself. On our test machine the default `by infer_instance` of the field failed for a small site, and the term `initiallySmall_of_essentiallySmall _` filled it. On a large site the field carries content. The stalk of a presheaf $P$ at the point is the colimit of $P(c)$ over $\operatorname{el}(A)^{\mathrm{op}}$, `Φ.presheafFiber`. If $\operatorname{el}(A)$ has a small initial subcategory, this colimit exists in each category with colimits of size `w`. So the field replaces "the site is small" by a weaker condition that is enough for the stalk.

::: example ex:tmlb-space-point (The point of a space at an element)
Let `X : Type u` be a space and `x : X`. The file `Topology/Sheaves/Points.lean` defines `Opens.pointGrothendieckTopology x`. Its fiber sends an open set $U$ to a one-element set if $x \in U$, and to the empty set if not. If $U$ is covered by a family and $x \in U$, then $x$ lies in a member $U_1$ of the family. The element of the fiber at $U$ comes from the element at $U_1$ (@fig:tmlb-point). The cofiltered condition holds since $x \in U \cap V$ when $x \in U$ and $x \in V$. The stalk at this point is the usual stalk at $x$.
:::

::: figure fig:tmlb-point {fig=f10-tmlb-point width=0.9}
The point of a space at an element $p$. Left: the open interval $U = (0, 3)$, the cover by $U_1 = (0, 2)$ and $U_2 = (1, 3)$, and $p = 1/2$. Right: the fiber $F$ is a one-element set at $U$ and $U_1$, which hold $p$, and empty at $U_2$. The element $\ast$ of $F(U)$ comes from $F(U_1)$, as the field `jointly_surjective` asks. The program checks the cover and the lift.
:::

## Conservative families

A class of points separates maps if two maps with the same stalks at each point are equal. The topos has [[enough-points|enough points]] if all points separate maps (@def:gmor-enough-points). Mathlib uses isomorphisms instead of maps. A family `P` of points is conservative, `IsConservativeFamilyOfPoints P`, if the stalk functors `Φ.sheafFiber` on `Sheaf J (Type w)`, for `Φ` in `P`, jointly reflect isomorphisms. The class `HasEnoughPoints.{w} J` asks for a conservative family that is small for `Type w`.

The two forms agree. Chapter 7 proves that a separating class reflects isomorphisms. Conversely, let a class reflect isomorphisms, and let $f, g \colon X \to Y$ have equal stalks. Let $e$ be their equalizer. Each stalk functor preserves equalizers, so the stalk of $e$ is the equalizer of two equal maps, an isomorphism. So $e$ is an isomorphism, and $f = g$. The size condition is @cor:gmor-set-of-points: for a small site, a set of points suffices. Mathlib has the instance `HasEnoughPoints` for three topologies. For `⊥` on a small category it uses the points `pointBot X` of @prop:gmor-points-presheaf. For the topology of a space it uses the points of @ex:tmlb-space-point, and for the small étale site of a scheme it uses the geometric points. The file `Sites/Point/Over.lean` passes enough points from `J` to each slice `J.over X`.

::: check chk:tmlb-points
For a space `X`, which elements `x` and `y` give a morphism `pointGrothendieckTopology x ⟶ pointGrothendieckTopology y`? Use the direction of `Hom`.
:::
