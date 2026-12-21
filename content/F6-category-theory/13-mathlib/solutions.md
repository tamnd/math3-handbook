---
title: Solutions
---

## Check yourself

::: answer chk:ctml-categories
1. The first level is the one of the morphisms, so `X ⟶ Y : Type 2` and `C : Type 3`.
2. `g ≫ h ≫ k`. It means `g ≫ (h ≫ k)`, which is $(k \circ h) \circ g$, equal to $k \circ (h \circ g)$ by associativity.
3. It proves `3 ≤ 5`.
:::

::: answer chk:ctml-bundled
1. `GrpCat.{2} : Type 3`, and its morphisms live in `Type 2`.
2. `f.hom : R →+* S`, a ring homomorphism.
3. The type `R` itself. The equation `(forget RingCat).obj (RingCat.of R) = R` holds by `rfl`.
:::

::: answer chk:ctml-automation
1. `G ⋙ F`, the book's $F \circ G$.
2. `foo_assoc : ∀ {Z'} (l : Z ⟶ Z'), f ≫ g ≫ l = h ≫ l`.
3. Both constant functors send each morphism of `J` to an identity, so the square reads `𝟙 X ≫ f = f ≫ 𝟙 Y`. Both sides equal `f` by `Category.id_comp` and `Category.comp_id`.
:::

::: answer chk:ctml-limits
1. `HasLimit F` and `IsPullback fst snd f g` are propositions. `IsLimit t` is a type of data, with at most one element.
2. A section is one element `x j` of `F.obj j`, and the only condition is `F.map (𝟙 j) (x j) = x j`, which always holds. So the vertex is a copy of `F.obj j`.
3. A proof of `HasLimit F` only says that a limit cone exists. To name one, Lean must take an element out of `Nonempty (LimitCone F)`, and that needs `Classical.choice`.
:::

::: answer chk:ctml-adjunctions
1. `(𝟭 (Type u)).obj α ⟶ (GrpCat.free ⋙ forget GrpCat).obj α`. After unfolding, this is a morphism of types from `α` to `FreeGroup α`, and it sends `a` to the generator `FreeGroup.of a`.
2. `(yoneda.obj X').obj (op X)` is `unop (op X) ⟶ X'`, that is, `X ⟶ X'`.
3. The hypothesis `LocallySmall.{w} D`. The book's categories are locally small by definition. In Mathlib the morphisms of `D` may live in a universe larger than `Type w`, so the hypothesis must be stated.
:::

::: answer chk:ctml-library
1. In the folder `Monad`, with $12$ files.
2. It prints the equation `F.map (f ≫ g) = F.map f ≫ F.map g`. Here `F : C ⥤ D` is a functor, and `f : X ⟶ Y` and `g : Y ⟶ Z` are morphisms of `C`.
3. As the type `X ⟶ Y` for `X Y : GrpCat`. Its terms are structures of type `GrpCat.Hom X Y` that wrap one homomorphism `X →* Y`.
:::

::: answer chk:ctml-project
1. At $j = 5$, the morphism $4 \to 5$, since $2 \lfloor 5/2 \rfloor = 4$. At $j = 6$, the identity of $6$.
2. Yes. Let $o(i) = 2i + 1$. Then $\lfloor j/2 \rfloor \le i$ exactly when $j < 2i + 2$, that is, when $j \le 2i + 1$. So `half` has the upper adjoint $o$, and it is both an upper and a lower adjoint.
3. Each triangle identity equates two morphisms of a preorder with the same source and target, and the type of these morphisms has at most one element, by the instance `Preorder.subsingleton_hom`.
:::

## Exercises

::: solution exr:ctml-assoc-check
The implicit arguments are the type `obj` of objects and the objects `W`, `X`, `Y` and `Z`. The instance argument is `self : Category.{u_1, u_2} obj`, and the explicit arguments are `f`, `g` and `h`. The level `u_2` belongs to the objects, since `obj : Type u_2`, and `u_1` to the morphisms. In the book's notation the equation reads $h \circ (g \circ f) = (h \circ g) \circ f$.
:::

::: solution exr:ctml-preorder-instance
There is one morphism `i ⟶ j` for each pair $i \le j$ in $\{0, 1, 2\}$, so $3$ identities and $3$ more, $6$ in all. The morphism is `homOfLE (by decide) : (0 : Fin 3) ⟶ 2`. A morphism `f : (2 : Fin 3) ⟶ 0` would give `leOfHom f : 2 ≤ 0`, which is false. For the subsets $A \subseteq B$ of $\{a, b\}$, each element lies in neither set, in $B$ only, or in both, so there are $3^2 = 9$ morphisms.
:::

::: solution exr:ctml-op-op
The term `op (op X)` has the type `Cᵒᵖᵒᵖ` and `X` has the type `C`. An equation in Lean compares two terms of one type, so the statement is rejected before any proof. The functor `opOp C : C ⥤ Cᵒᵖᵒᵖ` sends `X` to `op (op X)` and `f` to `f.op.op`, and `opOpEquivalence C : Cᵒᵖᵒᵖ ≌ C` says that the two categories are equivalent. In `αᵒᵖ` a morphism `op a ⟶ op b` is a morphism `b ⟶ a` of `α`, so it exists exactly when `b ≤ a`: the category of the reversed order.
:::

::: solution exr:ctml-forget-grp
The object is the carrier of `G`, a type with $4$ elements, and the morphism is the function that sends the residues $0, 1, 2, 3$ to $0, 1, 0, 1$. If two morphisms `f f' : G ⟶ H` have the same function, then `f.hom = f'.hom` by extensionality of homomorphisms, and `f = f'` since `GrpCat.ofHom` undoes `hom`. So the functor is faithful. The constant function with the value $1$ of `ZMod 2` is not a homomorphism, since a homomorphism sends the identity $0$ to the identity $0$.
:::

::: solution exr:ctml-double-direct
```lean
def double2 : ℕ ⥤ ℕ where
  obj n := 2 * n
  map {m n} f := homOfLE (show 2 * m ≤ 2 * n by have := leOfHom f; omega)
```
For `f : m ⟶ n`, `leOfHom f` proves `m ≤ n`, the tactic `omega` proves `2 * m ≤ 2 * n`, and `homOfLE` turns it into a morphism. The fields `map_id` and `map_comp` are equations between morphisms of the preorder ℕ with the same source and target. These are equal by @prop:ctml-preorder-thin, and `cat_disch` proves it.
:::

::: solution exr:ctml-iso-epi
```lean
example {C : Type*} [Category C] {X Y : C} (f : X ⟶ Y) [IsIso f] : Epi f :=
  ⟨fun g h w => by simpa using congrArg (inv f ≫ ·) w⟩
```
From `w : f ≫ g = f ≫ h`, composing with `inv f` on the left gives `inv f ≫ f ≫ g = inv f ≫ f ≫ h`. The `simp` lemma `IsIso.inv_hom_id_assoc` cancels `inv f ≫ f`, which leaves `g = h`. Mathlib also has this as an instance, so `inferInstance` proves it too.
:::

::: solution exr:ctml-const-nat
Two natural transformations are equal when their components are equal. The components of `constNat (𝟙 X) J` and of `𝟙 _` are all `𝟙 X`. The components of `constNat (f ≫ g) J` and of `constNat f J ≫ constNat g J` are all `f ≫ g`. So `ext` proves both equations. They are the two axioms of a functor `C ⥤ (J ⥤ C)` that sends `X` to the constant functor at `X` and `f` to `constNat f J`. This is the functor `Functor.const J` of Mathlib, whose objects the definition of `constNat` already uses.
:::

::: solution exr:ctml-map-comp
```lean
example {C D E : Type*} [Category C] [Category D] [Category E] (F : C ⥤ D) (G : D ⥤ E)
    {X Y Z : C} (f : X ⟶ Y) (g : Y ⟶ Z) :
    (F ⋙ G).map (f ≫ g) = (F ⋙ G).map f ≫ (F ⋙ G).map g := by
  simp only [Functor.comp_map, Functor.map_comp]
```
In the book's notation: $(G \circ F)(g \circ f) = G(F(g \circ f)) = G(F(g) \circ F(f)) = G(F(g)) \circ G(F(f)) = (G \circ F)(g) \circ (G \circ F)(f)$.
:::

::: solution exr:ctml-reassoc-read
Compose both sides of `F.map f ≫ α.app Y = α.app X ≫ G.map f` with `h` on the right, and move the brackets to the right by `Category.assoc`. A term in `simp` normal form contains `F.map f ≫ (α.app Y ≫ h)`, in which `F.map f ≫ α.app Y` is not a subterm. So the plain square does not match, and the `_assoc` form does. On $W$: the path $f, g, l$ sends $0, 1, 2, 3$ through $0, 1, 0, 1$ and $0, 2, 0, 2$ to $0, 1, 0, 1$. The path $h, k, l$ sends them through $0, 3, 6, 9$ and $0, 2, 0, 2$ to $0, 1, 0, 1$.
:::

::: solution exr:ctml-floor
The floor $\lfloor x \rfloor$ is the largest integer at most $x$. If $n \le \lfloor x \rfloor$, then $n \le \lfloor x \rfloor \le x$. If $n \le x$, then $n$ is an integer at most $x$, so $n \le \lfloor x \rfloor$. In Mathlib this is `Int.gc_coe_floor`, and the adjunction is `(Int.gc_coe_floor (α := ℚ)).adjunction`. The unit at $n$ is $n \le \lfloor n \rfloor = n$, an identity, so it is an isomorphism. The counit at $x$ is $\lfloor x \rfloor \le x$, an isomorphism exactly when $x$ is an integer. The floor is not a left adjoint of the inclusion: $\lfloor 1/2 \rfloor \le 0$ while $1/2 \not\le 0$. The ceiling is.
:::

::: solution exr:ctml-product-types
The shape of `pair X Y` is the discrete category on two objects, `left` and `right`, with only identities. A section is a family with one element of `X` at `left` and one element of `Y` at `right`, and the compatibility condition holds for identities. The bijection sends a section `x` to the pair of its two entries, and a pair back to the family. Under it the legs of the cone are the two projections, and the lift of the cone with legs `a` and `b` sends `w` to the pair $(a(w), b(w))$.
:::

::: solution exr:ctml-right-triangle
Write $U$ for `forget GrpCat`. The identity reads $U(\varepsilon_G) \circ \eta_{UG} = 1_{UG}$, and in Lean:
```lean
example (G : GrpCat.{u}) :
    GrpCat.adj.unit.app ((forget GrpCat).obj G) ≫ (forget GrpCat).map (GrpCat.adj.counit.app G)
      = 𝟙 _ :=
  GrpCat.adj.right_triangle_components G
```
On an element: $\eta_{UG}$ sends $g$ to the word $g$ of length $1$ in the free group on the set $G$, and $\varepsilon_G$ multiplies the letters of a word in $G$. So it sends that word back to $g$. The composite is the identity of the carrier.
:::

::: solution exr:ctml-terminal-iso
The isomorphism is `IsTerminal.uniqueUpToIso h h' : T ≅ T'`. If `e e' : T ≅ T'` are two isomorphisms, then `e.hom = e'.hom` by `h'.hom_ext`, since both are morphisms into `T'`, and two isomorphisms with the same `hom` are equal. In `Type 0`, the types `Unit` and `Fin 1` each have one element, so each type has exactly one map into them, and the isomorphism sends the one element to the other.
:::

::: solution exr:ctml-yoneda
For `F = yoneda.obj X'`, the theorem gives `(yoneda.obj X ⟶ yoneda.obj X') ≃ (X ⟶ X')`. The map is `η ↦ η.app (op X) (𝟙 X)`, with `𝟙 X : unop (op X) ⟶ X`. For `Fin 3` with `X = 1` and `X' = 2`, the right side `1 ⟶ 2` has one element. On the left, a natural transformation has one component at each `op W`, a map from `W ⟶ 1` to `W ⟶ 2`. For `W ≤ 1` both types have one element, and for `W = 2` the first is empty, so there is exactly one transformation. Both sides have one element.
:::

::: solution exr:ctml-design
The instance `[Group G]` is semi-bundled: the carrier `G` is a parameter, and the operation lives in the instance. The object `G : GrpCat` is bundled: one term holds the carrier and the instance. The type `G →* H` is a bundled morphism: one structure holds the function and the proofs that it respects the operation. A composite of bundled maps is a new structure, `g.comp f`, built with its proof, so no class search has to prove that $g \circ f$ is a homomorphism. The linear maps `M →ₗ[R] N` form an abelian group under addition, so the hom-types of `ModuleCat R` carry the structure that the preadditive categories of Chapter 9 need. The objects of a category are the terms of one type, and a semi-bundled group is two things, a type and an instance, so a category of groups needs the bundled form.
:::

::: solution exr:ctml-gaft
In the book's proof, the comma category $(X \downarrow G)$ is `StructuredArrow X G` in Mathlib, and its completeness comes from the limits of `D` that `G` preserves. Step 2, a weakly initial object from a solution set and a product, is `has_weakly_initial_of_weakly_initial_set_and_hasProducts`. Steps 3 and 4, an initial object from the joint equalizer of all endomorphisms, are `hasInitial_of_weakly_initial_and_hasWideEqualizers`. An initial object of each comma category is a universal arrow, and `isRightAdjointOfStructuredArrowInitials` turns these into the left adjoint. The wide equalizer is indexed by the endomorphisms of the weakly initial object, and `HasLimitsOfSize.{w, w} D` gives only limits of diagrams whose shapes live in `Type w`. So the proof needs these endomorphisms to correspond to a type of `Type w`, and `LocallySmall.{w} D` provides it. The book uses the same hypothesis in step 1, where its comma category is complete and locally small, since its categories are locally small by definition.
:::

::: solution exr:ctml-compute
At the pin of the book the script prints $42$ files at the top of `Limits` and $12$ subfolders. The largest are `Shapes` with $75$ files, `Preserves` with $32$ and `Types` with $18$, and all the counts add up to $214$. The folder `Mathlib/Algebra/Category` has $154$ files, and its largest subfolders are `ModuleCat` with $76$, `Grp` with $27$ and `Ring` with $17$.
:::

::: solution exr:ctml-lean
The proof of monotonicity takes $m \le n$ to $2m \le 2n$. The `show` states the goal with the function `fun n => 2 * n` applied to its arguments, and `omega` proves the inequality.

```lean
def double : ℕ ⥤ ℕ :=
  Monotone.functor (f := fun n : ℕ => 2 * n) (fun a b h => show 2 * a ≤ 2 * b by omega)

example : double.obj 3 = 6 := rfl
```
:::
