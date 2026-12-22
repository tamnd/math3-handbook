---
title: Exercises
---

::: exercise exr:ctml-assoc-check {level=1}
The command `#check @Category.assoc` prints
```lean
@Category.assoc : ∀ {obj : Type u_2} [self : Category.{u_1, u_2} obj] {W X Y Z : obj}
  (f : W ⟶ X) (g : X ⟶ Y) (h : Y ⟶ Z), (f ≫ g) ≫ h = f ≫ g ≫ h
```
Name the implicit arguments, the instance argument and the explicit arguments. Which universe level belongs to the objects and which to the morphisms? Write the equation in the book's notation with $\circ$.
:::

::: exercise exr:ctml-preorder-instance {level=1}
In the category of the preorder `Fin 3`, list the morphisms and count them. Write the morphism `(0 : Fin 3) ⟶ 2` with `homOfLE`. Explain with `leOfHom` why the type `(2 : Fin 3) ⟶ 0` has no element. Do the same count for the subsets of a set with $2$ elements, ordered by $\subseteq$.
:::

::: exercise exr:ctml-op-op {level=1}
For an object `X` of `C`, explain why the equation `op (op X) = X` is not even a well-typed statement in Lean. What do `opOp C` and `opOpEquivalence C` give instead? For a preorder `α`, describe the morphisms of `αᵒᵖ`.
:::

::: exercise exr:ctml-forget-grp {level=1}
Let `G = GrpCat.of (Multiplicative (ZMod 4))` and `H = GrpCat.of (Multiplicative (ZMod 2))`, and let `f : G ⟶ H` be the reduction modulo $2$ of @fig:ctml-bundled. Describe `(forget GrpCat).obj G` and `(forget GrpCat).map f`. Show that `forget GrpCat` is faithful, and give a function between the two carriers that is not the image of a morphism.
:::

::: exercise exr:ctml-double-direct {level=2}
Define the functor `ℕ ⥤ ℕ` with `obj n := 2 * n` directly, with the fields `obj` and `map` and without `Monotone.functor`. Use `leOfHom`, `homOfLE` and `omega` for `map`, and explain why the fields `map_id` and `map_comp` may be left out.
:::

::: exercise exr:ctml-iso-epi {level=2}
Prove in Lean that an isomorphism is an epimorphism. In Mathlib, `Epi f` is a class with the field `left_cancellation : ∀ g h, f ≫ g = f ≫ h → g = h`. The term `inv f` is the inverse of `f` when there is an instance `[IsIso f]`.

```lean
example {C : Type*} [Category C] {X Y : C} (f : X ⟶ Y) [IsIso f] : Epi f := by
  sorry
```
:::

::: exercise exr:ctml-const-nat {level=2}
Let `constNat f J` be the natural transformation of @sec:ctml-automation between the constant functors at `X` and at `Y`. Show that `constNat (𝟙 X) J = 𝟙 _` and that `constNat (f ≫ g) J = constNat f J ≫ constNat g J`. Deduce that `X ↦ (Functor.const J).obj X` is a functor from `C` to `J ⥤ C`, and find that functor in Mathlib.
:::

::: exercise exr:ctml-map-comp {level=2}
Prove that a composite functor preserves composites, that is, `(F ⋙ G).map (f ≫ g) = (F ⋙ G).map f ≫ (F ⋙ G).map g`. Use `simp only` with the two lemmas `Functor.comp_map` and `Functor.map_comp` only. Write the same proof in the book's notation.
:::

::: exercise exr:ctml-reassoc-read {level=2}
The command `#check @NatTrans.naturality_assoc` prints the statement `F.map f ≫ self.app Y ≫ h = self.app X ≫ G.map f ≫ h` for `h : G.obj Y ⟶ Z`. Derive it from `NatTrans.naturality` by hand, and say why `simp` can use it where it cannot use the plain naturality square. Check `square_assoc` of @fig:ctml-reassoc on all $4$ elements of $W$.
:::

::: exercise exr:ctml-floor {level=3}
Prove @thm:ctml-galois-adjunction for the inclusion $\mathbb{Z} \to \mathbb{Q}$ and the floor $\mathbb{Q} \to \mathbb{Z}$: show that $n \le x$ exactly when $n \le \lfloor x \rfloor$, for $n \in \mathbb{Z}$ and $x \in \mathbb{Q}$. Describe the unit and the counit of the adjunction `(Int.gc_coe_floor (α := ℚ)).adjunction`, and say which of them is an isomorphism. Is the floor also a left adjoint of the inclusion?
:::

::: exercise exr:ctml-product-types {level=3}
Let `X Y : Type u`. Describe the sections of the functor `pair X Y`, and build a bijection between `(Types.limitCone (pair X Y)).pt` and `X × Y`. Under the bijection, what are the legs of the cone and the lift of a cone with the vertex `W` and the legs `a : W ⟶ X` and `b : W ⟶ Y`?
:::

::: exercise exr:ctml-right-triangle {level=3}
State the right triangle identity of `GrpCat.adj` for a group `G`, in the book's notation and in Lean. Compute both sides on an element $g \in G$. The unit at the carrier of `G` sends $g$ to the generator $g$ of the free group on the set $G$, and the counit multiplies a word out in $G$. Then prove the identity in Lean with the field `right_triangle_components`.
:::

::: exercise exr:ctml-terminal-iso {level=3}
Let `h : IsTerminal T` and `h' : IsTerminal T'`. Write the isomorphism `T ≅ T'` with `IsTerminal.uniqueUpToIso`, and prove with `IsTerminal.hom_ext` that it is the only isomorphism. In `Type u`, give two terminal objects and the isomorphism between them.
:::

::: exercise exr:ctml-yoneda {level=3}
State the Yoneda lemma with `yonedaEquiv` for the presheaf `F = yoneda.obj X'`, and show that the bijection sends a natural transformation `η` to the morphism `η.app (op X) (𝟙 X) : X ⟶ X'`. For the category of the preorder `Fin 3`, with `X = 1` and `X' = 2`, count both sides.
:::

::: exercise exr:ctml-design {level=4 source=mathlib2020}
The Mathlib paper calls a definition of groups *bundled* when a group is one structure with its carrier. It calls it *unbundled* when the carrier and the operation are both parameters, and *semi-bundled* when only the carrier is a parameter, as in `Group G`. Classify the instance `[Group G]`, the object `G : GrpCat` and the morphism type `G →* H` in these terms. The paper prefers bundled morphisms, since a composite of bundled maps needs no type class search for the proof that it is a homomorphism, and since the type of maps can carry structure. Illustrate both reasons with `GrpCat` and with the linear maps `M →ₗ[R] N` of `ModuleCat R`. Why must the objects of `GrpCat` be fully bundled?
:::

::: exercise exr:ctml-gaft {level=4 source=mathlib2026}
Read the proof of `isRightAdjoint_of_preservesLimits_of_solutionSetCondition` in the file `Adjunction/AdjointFunctorTheorems.lean` against the proof of @thm:aft-general. Match each step of the book's proof with a name of Mathlib. Explain why the proof needs `LocallySmall.{w} D`, and where the book uses the same hypothesis without naming it.
:::

::: exercise exr:ctml-compute {level=2 compute=true}
Change the root of the script of @sec:ctml-library to `Mathlib/CategoryTheory/Limits`, and print the number of Lean files at its top and in each of its subfolders. Which three subfolders are the largest, and do the counts add up to the $214$ files of @fig:ctml-folders? Repeat for `Mathlib/Algebra/Category`, which holds the bundled categories of @sec:ctml-bundled. On a later version of Mathlib, the numbers will differ.
:::

::: exercise exr:ctml-lean {level=2 lean=true}
Build the functor `ℕ ⥤ ℕ` with `obj n = 2 * n` by `Monotone.functor`, from a proof that $n \mapsto 2n$ is monotone, and check that it sends $3$ to $6$.

```lean
import Mathlib.CategoryTheory.Category.Preorder
open CategoryTheory

def double : ℕ ⥤ ℕ := Monotone.functor (f := fun n : ℕ => 2 * n) (by sorry)

example : double.obj 3 = 6 := rfl
```
:::

::: lean exr:ctml-lean
:::

## Talk about it

- Lean writes `f ≫ g` for the book's $g \circ f$. Which order reads better in a long diagram chase, and which in a formula with functors applied to arguments?
- The proposition `HasLimit F` and the data `IsLimit t` say "there is a limit" and "this is a limit". Find a theorem of Chapter 5 that needs only the first, and one that needs the second.
- A small project: build the adjunction between the subsets of `Fin 3` and the subsets of `Fin 2` given by the image and the preimage along a map `Fin 3 → Fin 2`. Use `Monotone.functor` and `GaloisConnection.adjunction`, and check the triangle identities.
