---
title: Topologies and sheaves
---

This section reads [[grothendieck-topology|Grothendieck topologies]], [[matching-family|matching families]] and sheaves in Mathlib. Then it reads the sheaf condition for presheaves with values in a category, which the volume has used only for sets.

## Grothendieck topologies

A Grothendieck topology assigns to each object a set of [[covering-sieve|covering sieves]], with three axioms (@def:gtop-topology). Mathlib states the axioms as fields.

```lean
structure GrothendieckTopology where
  sieves : ∀ X : C, Set (Sieve X)
  top_mem' : ∀ X, ⊤ ∈ sieves X
  pullback_stable' : ∀ ⦃X Y : C⦄ ⦃S : Sieve X⦄ (f : Y ⟶ X), S ∈ sieves X → S.pullback f ∈ sieves Y
  transitive' :
    ∀ ⦃X⦄ ⦃S : Sieve X⦄ (_ : S ∈ sieves X) (R : Sieve X),
      (∀ ⦃Y⦄ ⦃f : Y ⟶ X⦄, S f → R.pullback f ∈ sieves Y) → R ∈ sieves X
```

The three fields are maximality, stability and transitivity, in this order. You write `S ∈ J X` for a covering sieve. The file `Sites/Grothendieck.lean` derives the other rules of @prop:gtop-saturation, and it orders the topologies by inclusion of the covering sieves, as a complete lattice. The smallest topology has the same name as in @ex:gtop-extremes, and the largest has a name of its own. @exr:tmlb-largest and @exr:tmlb-smallest ask you to find both names. A basis (@def:gtop-pretopology) is the structure `Pretopology C`. It needs the instance `[HasPullbacks C]`, since its stability field takes pullbacks of the arrows of a family, and `Pretopology.toGrothendieck` sends a basis to its topology. The open cover topology of @ex:gtop-open-cover is `Opens.grothendieckTopology T` in `Sites/Spaces.lean`. A sieve on `U` covers when each point of `U` lies in some open set `V` with an arrow `V ⟶ U` in the sieve.

## Matching families and sheaves of types

Mathlib states the sheaf condition for a presieve, not only for a sieve. A family of elements gives an element of `P(Y)` for each arrow `f : Y ⟶ X` of the presieve.

```lean
def FamilyOfElements (P : Cᵒᵖ ⥤ Type w) (R : Presieve X) :=
  ∀ ⦃Y : C⦄ (f : Y ⟶ X), R f → P.obj (op Y)

def FamilyOfElements.Compatible (x : FamilyOfElements P R) : Prop :=
  ∀ ⦃Y₁ Y₂ Z⦄ (g₁ : Z ⟶ Y₁) (g₂ : Z ⟶ Y₂) ⦃f₁ : Y₁ ⟶ X⦄ ⦃f₂ : Y₂ ⟶ X⦄ (h₁ : R f₁) (h₂ : R f₂),
    g₁ ≫ f₁ = g₂ ≫ f₂ → P.map g₁.op (x f₁ h₁) = P.map g₂.op (x f₂ h₂)

def FamilyOfElements.IsAmalgamation (x : FamilyOfElements P R) (t : P.obj (op X)) : Prop :=
  ∀ ⦃Y : C⦄ (f : Y ⟶ X) (h : R f), P.map f.op t = x f h

def IsSheafFor (P : Cᵒᵖ ⥤ Type w) (R : Presieve X) : Prop :=
  ∀ x : FamilyOfElements P R, x.Compatible → ∃! t, x.IsAmalgamation t
```

In the notation of this book, `P.map g.op x` is $x \cdot g$. The condition `Compatible` says that $x_{f_1} \cdot g_1 = x_{f_2} \cdot g_2$ whenever $f_1 g_1 = f_2 g_2$. For a sieve, the lemma `compatible_iff_sieveCompatible` reduces it to the rule $x_f \cdot g = x_{fg}$ of @def:gtop-matching. So for a sieve, a compatible family is a matching family, and `IsSheafFor` is the condition "sheaf for $S$" of @def:gtop-sheaf. A presieve and the sieve that it generates (@def:gtop-generated-sieve) give the same condition, by `Presieve.isSheafFor_iff_generate`. A sheaf of types for $J$ is a sheaf for each covering sieve.

```lean
def IsSheaf (P : Cᵒᵖ ⥤ Type w) : Prop :=
  ∀ ⦃X⦄ (S : Sieve X), S ∈ J X → IsSheafFor P (S : Presieve X)
```

This is `Presieve.IsSheaf J P`, the sheaves of @def:gtop-sheaf.

::: example ex:tmlb-two-opens (The cover by two open sets in both forms)
Let `U V : Opens T` be open sets of a space. The presieve with the two inclusions into `U ⊔ V` is `Presieve.ofArrows (fun b : Bool => cond b U V) _`. Our test machine compiled a proof that the sieve that it generates covers `U ⊔ V`, and the instance of `Presieve.isSheafFor_iff_generate` for it. In the form of presieves, a compatible family is a pair $x_U \in P(U)$, $x_V \in P(V)$. For each open set $W$ with arrows $W \to U$ and $W \to V$, the two restrictions to $W$ agree. Each such $W$ lies in $U \cap V$, so the condition is $x_U|_{U \cap V} = x_V|_{U \cap V}$. In the form of sieves, a matching family has an element $x_W$ for each open set $W$ inside $U$ or inside $V$. The pair $(x_U, x_V)$ fixes it, since $x_W$ is the restriction of $x_U$ or of $x_V$. Both forms ask for exactly one section on $U \cup V$.
:::

## Sheaves with values in a category

The volume defines sheaves of sets. Algebra needs sheaves of groups, of rings and of modules. Mathlib defines all of them at once, by one condition for each object of the category of values.

::: definition def:tmlb-sheaf-values (Sheaf with values in a category) {lean="none: Mathlib has this notion as CategoryTheory.Presheaf.IsSheaf, and this chapter has no Lean ties"}
Let $(\mathcal{C}, J)$ be a [[site]] and let $\mathcal{A}$ be a [[locally-small-category|locally small category]]. A functor $P \colon \mathcal{C}^{\mathrm{op}} \to \mathcal{A}$ is a **sheaf with values in a category**, here $\mathcal{A}$, if, for each object $E$, the presheaf $\operatorname{Hom}_{\mathcal{A}}(E, P(-))$ is a [[sheaf]] for $J$ (@def:gtop-sheaf). The sheaves form the full subcategory $\mathsf{Sh}(\mathcal{C}, J; \mathcal{A})$ of the category of functors $\mathcal{C}^{\mathrm{op}} \to \mathcal{A}$.
:::

In Lean the presheaf $\operatorname{Hom}(E, P(-))$ is `P ⋙ coyoneda.obj (op E)`, and the definition reads as follows.

```lean
def IsSheaf (P : Cᵒᵖ ⥤ A) : Prop :=
  ∀ E : A, Presieve.IsSheaf J (P ⋙ coyoneda.obj (op E))
```

This is `Presheaf.IsSheaf J P`, and `Sheaf J A` is the full subcategory of the functors with this property. A term `F : Sheaf J A` has two fields, the functor `F.obj` and the proof `F.property`. A matching family for $\operatorname{Hom}(E, P(-))$ on $S$ is a family of morphisms $y_f \colon E \to P(d)$, one for each $f \colon d \to c$ in $S$, with $P(g) \circ y_f = y_{fg}$. The condition asks for exactly one $y \colon E \to P(c)$ with $P(f) \circ y = y_f$ for each $f$. The next proposition gives two other forms of the condition.

::: proposition prop:tmlb-values (Three forms of the sheaf condition) {lean="none: Mathlib has the three parts as CategoryTheory.isSheaf_iff_isSheaf_of_type, CategoryTheory.Presheaf.isSheaf_iff_isSheaf' and CategoryTheory.Presheaf.isSheaf_iff_isSheaf_forget, and this chapter has no Lean ties"}
Let $(\mathcal{C}, J)$ be a site, and let $M$ be the set of the pairs $(f, g)$ of arrows of $\mathcal{C}$ with $fg$ defined.

1. A presheaf of sets is a sheaf in the sense of @def:tmlb-sheaf-values if and only if it is a sheaf in the sense of @def:gtop-sheaf.
2. Let $\mathcal{A}$ have the [[categorical-limit|products]] of each family indexed by a set that is not larger than $M$. For a sieve $S$ on $c$, let $M_S$ be the set of $(f, g) \in M$ with $f \in S$. Let $s, t \colon \prod_{f \in S} P(\operatorname{dom} f) \to \prod_{(f, g) \in M_S} P(\operatorname{dom} g)$ be the morphisms with $\pi_{(f,g)} s = \pi_{fg}$ and $\pi_{(f,g)} t = P(g) \pi_f$. Let $e \colon P(c) \to \prod_{f \in S} P(\operatorname{dom} f)$ have the components $P(f)$. Then $P$ is a sheaf with values in $\mathcal{A}$ exactly when $e$ is an equalizer of $s$ and $t$ for each covering sieve $S$.
3. Let $P$ be a presheaf of groups, and let $U \colon \mathsf{Grp} \to \mathsf{Set}$ be the forgetful functor. Then $P$ is a sheaf with values in $\mathsf{Grp}$ if and only if $U \circ P$ is a sheaf of sets.
:::

::: proof
Part 1. Let $P$ be a sheaf of sets in the sense of @def:gtop-sheaf, and let $E$ be a set. A matching family of maps $y_f \colon E \to P(d)$ is, for each $z \in E$, a matching family $(y_f(z))_f$ of elements. Each of these has exactly one amalgamation $y(z)$, so $z \mapsto y(z)$ is the only map that glues the family. Conversely, take $E = \{\ast\}$. A map $\{\ast\} \to P(d)$ is an element of $P(d)$, so $\operatorname{Hom}(\{\ast\}, P(-)) \cong P$ is a sheaf.

Part 2. The products exist, since $M_S \subseteq M$ and $f \mapsto (f, 1)$ maps $S$ into $M$ without repetition. The two composites $s e$ and $t e$ have the components $P(fg)$ and $P(g) P(f)$, which are equal, so $e$ is a fork. By the universal property of the products, a morphism $E \to \prod_{f \in S} P(\operatorname{dom} f)$ is a family $(y_f)_{f \in S}$ of morphisms $y_f \colon E \to P(\operatorname{dom} f)$. It equalizes $s$ and $t$ exactly when $y_{fg} = P(g) y_f$ for each $(f, g) \in M_S$, that is, when it is a matching family for $\operatorname{Hom}(E, P(-))$ on $S$. A morphism $y \colon E \to P(c)$ has $e y = (P(f) y)_f$, so $y$ glues the family exactly when $e y = (y_f)_f$. Now $e$ is an equalizer when each fork from each object $E$ factors through $e$ in exactly one way. By the two remarks, this says that each matching family for $\operatorname{Hom}(E, P(-))$ on $S$ has exactly one amalgamation, for each $E$.

Part 3. Let $\mathbb{Z}$ be the group of the integers. A homomorphism $\mathbb{Z} \to G$ is fixed by the image of $1$, and each element of $G$ is such an image, so $\operatorname{Hom}(\mathbb{Z}, G) \cong U(G)$, naturally in $G$. If $P$ is a sheaf with values in $\mathsf{Grp}$, take $E = \mathbb{Z}$: then $\operatorname{Hom}(\mathbb{Z}, P(-)) \cong U \circ P$ is a sheaf. Conversely, let $U \circ P$ be a sheaf, let $E$ be a group, and let $(y_f)$ be a matching family of homomorphisms $y_f \colon E \to P(d)$. As in part 1, there is exactly one map of sets $y \colon E \to P(c)$ with $P(f) y = y_f$ for each $f$. For $z, z' \in E$, the element $y(z) y(z')$ restricts along $f$ to $y_f(z) y_f(z') = y_f(z z')$, since $P(f)$ and $y_f$ are homomorphisms. So $y(z) y(z')$ and $y(z z')$ are two amalgamations of the family $(y_f(z z'))_f$, and they are equal. So $y$ is a homomorphism, and it is the only one.
:::

Part 3 holds for each category of algebras with a representable forgetful functor, such as rings. The polynomial ring in one variable then takes the place of $\mathbb{Z}$. Mathlib proves a more general form. The theorem `Presheaf.isSheaf_iff_isSheaf_forget` takes a functor `s : A' ⥤ Type (max v₁ u₁)` that preserves limits and reflects isomorphisms, on a complete category `A'`. Then `P'` is a sheaf if and only if `P' ⋙ s` is one. The docstring of the theorem warns that topological spaces do not qualify. Their forgetful functor does not reflect isomorphisms, since a continuous bijection need not be a homeomorphism. Part 2 is `Presheaf.IsSheaf'` in `Sites/Sheaf.lean`. It takes a presieve `R` that generates a covering sieve and products in the universe `max u₁ v₁`. The pullbacks of `C` take the place of the pairs $(f, g)$. The theorem `isSheaf_iff_isSheaf'` proves the equivalence when the morphisms of the category of values also live in `max v₁ u₁`.

::: check chk:tmlb-topologies
Let `A` be a category, `P : Cᵒᵖ ⥤ A`, and `E : A`. What is an element of `(P ⋙ coyoneda.obj (op E)).obj (op X)`? Which condition on morphisms $E \to P(c)$ does `Presheaf.IsSheaf J P` state for one covering sieve?
:::
