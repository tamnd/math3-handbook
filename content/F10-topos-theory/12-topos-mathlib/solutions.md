---
title: Solutions
---

## Check yourself

::: answer chk:tmlb-opening
The term is `S.downward_closed hf g`, where `hf : S f`. The composite `g ≫ f` means "first `g`, then `f`", so it is the composite $fg$ of this book.
:::

::: answer chk:tmlb-topologies
An element is a morphism `E ⟶ P.obj (op X)`, since `coyoneda.obj (op E)` sends `Y` to `E ⟶ Y`. Let $S$ be a covering sieve on $c$. Take maps $x_f \colon E \to P(\operatorname{dom} f)$ for $f \in S$, with $P(g) \circ x_f = x_{fg}$. The condition says that exactly one map $x \colon E \to P(c)$ has $P(f) \circ x = x_f$ for each $f \in S$.
:::

::: answer chk:tmlb-sheafification
Here $u = 2$ and $v = 0$, so $\max(u, v) = 2$. Lean finds the instance for `Type w` with $w \ge 2$. Our test machine compiled it for $w = 2, 3, 5$, and Lean did not find it for $w = 1$.
:::

::: answer chk:tmlb-classifier
It is `c.χ c.truth`, the classifying map of the monomorphism `c.truth` itself. The square with `c.truth` on two sides and identities on the other two is a pullback, so the identity of `c.Ω` classifies `c.truth`. By the field `uniq`, the classifying map is unique, so `c.hom c` is the identity. This is the lemma `Classifier.hom_refl`.
:::

::: answer chk:tmlb-points
A morphism `point x ⟶ point y` has a component from the fiber of `point y` to the fiber of `point x`. At an open set $U$ it is a map from $\{ \ast : y \in U \}$ to $\{ \ast : x \in U \}$. It exists exactly when each open set that contains $y$ also contains $x$, that is, when $x$ specializes to $y$, `x ⤳ y`. Then it is unique. This is `pointGrothendieckTopologyHomEquiv`.
:::

::: answer chk:tmlb-functors
Both answers are yes. Let $V \subseteq U$ be open. A family of open subsets of $V$ that covers $V$ in $U$ also covers $V$ in $X$, so the inclusion preserves covers. Conversely, let $R$ be a covering sieve on $V$ in $X$. Each arrow $W \to V$ of $R$ has $W \subseteq V \subseteq U$, so it is an arrow of the open sets of $U$. So the pullback of $R$ is the same family of open sets, and it covers $V$ in $U$. The inclusion is cocontinuous.
:::

::: answer chk:tmlb-gaps
The theorem says that each Grothendieck topos is an elementary topos. Mathlib has the parts for a topos of sheaves: finite limits, a classifier and function objects. Our search found no class of elementary toposes that collects these parts. So the library has the parts, but not the theorem itself.
:::

::: answer chk:tmlb-outlook
The site `CompHaus.{u}` has objects in `Type (u + 1)` and arrows in `Type u`, and the values sit in `Type (u + 1)`. The site is large, so by Section 12.3 Lean finds sheafification when the values have a level at least $\max(u + 1, u) = u + 1$. With values in `Type u`, the instance of Section 12.3 does not apply.
:::

## Exercises

::: solution exr:tmlb-presieve
A sieve is closed under composition on the right. So the presieve is a sieve exactly when each arrow `g : Z ⟶ X` is in it. This means that the identity is the only arrow into `X`. The sieve that it generates holds `g ≫ 𝟙 X = g` for each `g`, so it is the maximal sieve `⊤`. In Lean, `Sieve.generate_of_contains_isSplitEpi (𝟙 X) (Presieve.singleton_self _)` proves `Sieve.generate (Presieve.singleton (𝟙 X)) = ⊤`.
:::

::: solution exr:tmlb-largest
It is `GrothendieckTopology.discrete C`, and `discrete_eq_top` states that it equals `⊤`, the top of the lattice. Each sieve covers: the proof of `S ∈ (⊤ : GrothendieckTopology C) X` is `trivial`.
:::

::: solution exr:tmlb-smallest
It is `GrothendieckTopology.trivial C`, and `trivial_eq_bot` states that it equals `⊥`. A sieve covers for `⊥` if and only if it is `⊤`. The word "trivial" is the same as in @ex:gtop-extremes. The largest topology has the other name, "discrete", in Mathlib.
:::

::: solution exr:tmlb-intersection
It is `GrothendieckTopology.intersection_covering`, with the form `intersection_covering_iff` for both directions. The proof uses transitivity for the cover $R$. For $f \in R$, the pullback $f^\ast(R \cap S) = f^\ast R \cap f^\ast S = f^\ast S$, which covers by stability. The direction from $R \cap S$ to $R$ and $S$ uses that a larger sieve covers, `superset_covering`.
:::

::: solution exr:tmlb-empty-cover
By @def:tmlb-sheaf-values, $\mathcal{A}(E, F(-))$ is a sheaf of sets for each object $E$. The empty sieve has exactly one matching family, the empty family. So the sheaf condition gives exactly one amalgamation: there is exactly one map $E \to F(X)$. This holds for each $E$, so $F(X)$ is terminal. In Mathlib this is `Sheaf.isTerminalOfBotCover F X H`.
:::

::: solution exr:tmlb-groups
A sheaf with values in `AddCommGrpCat` is an instance of @def:tmlb-sheaf-values, so `Sheaf J AddCommGrpCat` needs nothing new. The lemma `Presheaf.isSheaf_iff_isSheaf_forget` says that `P` is a sheaf if and only if `P ⋙ s` is a sheaf of types. It asks that `A` has limits, and that `s` preserves limits and reflects isomorphisms. The forgetful functor of abelian groups has these properties. Our test machine compiled the lemma for a small site and `forget AddCommGrpCat.{u}`.
:::

::: solution exr:tmlb-space-levels
`Opens T` is a type in `Type u`, and its arrows `U ⟶ V` are `ULift (PLift (U ≤ V))`, also in `Type u`. So the site is small with $u = v$, and Lean finds sheafification for each $w \ge u$, by the answer to @chk:tmlb-sheafification. The classifier `Sheaf.classifier` lives at `Type u`, as in @ex:tmlb-opens-classifier.
:::

::: solution exr:tmlb-types-classifier
A monomorphism `m : A ⟶ X` in `Type u` is an injective function. Let $\chi(x)$ be the proposition "$x$ is in the image of $m$", lifted to `ULift Prop`. The pullback of `True` along $\chi$ is the subset of the $x$ with $\chi(x)$ true, which is the image of $m$. The map $m$ is a bijection from $A$ onto it. If a second map $\chi'$ has the same pullback, then $\chi'(x)$ is true exactly on the image, so $\chi' = \chi$ by propositional extensionality. So the classifying map of a subset $S$ is its predicate, $x \mapsto (x \in S)$. The type `Prop` lives in `Type 0`, and `ULift` moves it to `Type u`. In Lean, the classifier of presheaves on the category with one object transports along `Classifier.ofEquivalence`, and our test machine compiled this term.
:::

::: solution exr:tmlb-germs
The fiber of $\Phi$ at an open set $U$ has one element if $0 \in U$, and none if not. So the category of elements is the set of open neighborhoods of $0$, ordered by inclusion. The stalk is the colimit of $P(U)$ over these neighborhoods, from large to small. So it is the set of germs at $0$: two functions are equal in the stalk when they agree on some neighborhood of $0$. For example, $0$ and $x \mapsto \max(0, \lvert x \rvert - 1)$ agree on $(-1, 1)$, so they have the same germ.
:::

::: solution exr:tmlb-transport
Take the induced topology `e.inverse.inducedTopology J`: by `mem_inducedTopology_iff_of_isCoverDense`, a sieve on $d$ covers when its image under the inverse covers in $J$. The file `Sites/Equivalence.lean` shows that `e.functor` is then a dense subsite, and `e.sheafCongr J _ A` is the equivalence `Sheaf J A ≌ Sheaf (e.inverse.inducedTopology J) A`. It asks for no condition on `A`. Our test machine compiled it.
:::

::: solution exr:tmlb-cont-not-cocont
Let $\mathcal{C}$ have one object $\ast$ and one arrow, with the trivial topology, and let $u(\ast) = \varnothing$ in the open sets of a space $X$. Each presheaf on $\mathcal{C}$ is a sheaf, since only the maximal sieve covers. So $F u^{\mathrm{op}}$ is a sheaf for each sheaf $F$ on $X$, and $u$ is continuous. The maximal sieve goes to the maximal sieve, so $u$ preserves covers. The empty sieve covers $\varnothing$, since $\varnothing$ has no points. Its pullback is the empty sieve on $\ast$, which does not cover. So $u$ is not cocontinuous.
:::

::: solution exr:tmlb-well-powered
The classifier represents the functor of subobjects, so `X ⟶ c.Ω` is equivalent to `Subobject X`, and `X ⟶ c.Ω` lives in `Type v`. Our test machine compiled this proof.

```lean
theorem wellPowered_of_classifier {E : Type u} [Category.{v} E] [HasPullbacks E]
    (c : Subobject.Classifier E) : WellPowered.{v} E :=
  ⟨fun X => ⟨⟨X ⟶ c.Ω, ⟨(c.representableBy.homEquiv (X := X)).symm⟩⟩⟩⟩
```
:::

::: solution exr:tmlb-geom-structure
The fields are the inverse image, a proof that it is a left adjoint, and a proof that it preserves finite limits. The statement has `sorry` in place of its proof, as the exercise asks. Our test machine compiled it with the structure `GeometricMorphism` of Section 12.6.

```lean
structure GeometricMorphism' (F : Type u₁) [Category.{v₁} F]
    (E : Type u₂) [Category.{v₂} E] where
  inverseImage : E ⥤ F
  isLeftAdjoint : inverseImage.IsLeftAdjoint
  lex : PreservesFiniteLimits inverseImage

def GeometricMorphism.forget {F : Type u₁} [Category.{v₁} F] {E : Type u₂} [Category.{v₂} E]
    (f : GeometricMorphism F E) : GeometricMorphism' F E :=
  ⟨f.inverseImage, f.adj.isLeftAdjoint, f.lex⟩

theorem forget_surjective (F : Type u₁) [Category.{v₁} F] (E : Type u₂) [Category.{v₂} E] :
    Function.Surjective (GeometricMorphism.forget (F := F) (E := E)) := by
  sorry
```

The map is surjective, since a left adjoint has a right adjoint and an adjunction. It is not injective in general: two choices of the right adjoint are isomorphic but need not be equal. This is the second decision of Section 12.6.
:::

::: solution exr:tmlb-giraud
Each condition has a predicate in Section 12.7. The statement has `sorry` in place of its proof, as the exercise asks, and our test machine compiled it.

```lean
structure GiraudConditions (E : Type (u + 1)) [Category.{u} E] : Prop where
  g1 : HasFiniteLimits E
  g2_exists : HasCoproducts.{u} E
  g2_disjoint : ∀ ι : Type u, CoproductsOfShapeDisjoint E ι
  g2_stable : ∀ (ι : Type u) (X : ι → E) (c : Cofan X), IsColimit c → IsUniversalColimit c
  g3 : ∀ {R A : E} (p₁ p₂ : R ⟶ A), IsEquivalenceRelation p₁ p₂ →
    IsEffectiveEquivalenceRelation p₁ p₂
  g4_effective : ∀ {X Y : E} (f : X ⟶ Y), Epi f → EffectiveEpi f
  g4_stable : (MorphismProperty.epimorphisms E).IsStableUnderBaseChange
  g5 : ∃ P : ObjectProperty E, ObjectProperty.Small.{u} P ∧ P.IsSeparating

theorem giraud (E : Type (u + 1)) [Category.{u} E] :
    (∃ (C : Type u) (_ : SmallCategory C) (J : GrothendieckTopology C),
      Nonempty (E ≌ Sheaf J (Type u))) ↔ GiraudConditions E := by
  sorry
```

The levels make $\mathcal{E}$ locally small, and the site small. A separating family is a generating set in the sense of (G5).
:::

::: solution exr:tmlb-points-equiv
A transformation of geometric morphisms is a transformation of inverse images. So it goes from the fiber of the first point to the fiber of the second. A morphism `Φ₁ ⟶ Φ₂` of points goes from the fiber of `Φ₂` to the fiber of `Φ₁`. So the equivalence goes to the opposite category of points. The statement has `sorry` in place of its proof, as the exercise asks. Our test machine compiled it with the instance `Category (GeometricMorphism F E)` of Section 12.6.

```lean
theorem points_equiv {C : Type u} [SmallCategory C] (J : GrothendieckTopology C) :
    Nonempty (GeometricMorphism (Type u) (Sheaf J (Type u)) ≌
      (GrothendieckTopology.Point.{u} J)ᵒᵖ) := by
  sorry
```
:::
