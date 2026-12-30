---
title: Exercises
---

::: exercise exr:tmlb-presieve {level=1}
Let `X : C`. The presieve `Presieve.singleton (𝟙 X)` holds only the identity of `X`. When is it a sieve? Which sieve does `Sieve.generate` make from it?
:::

::: exercise exr:tmlb-largest {level=1}
Find the name that Mathlib gives to the largest topology of @ex:gtop-extremes, and its place in the lattice of topologies.
:::

::: exercise exr:tmlb-smallest {level=1}
Find the name that Mathlib gives to the trivial topology of @ex:gtop-extremes. Is it the same word as in this volume?
:::

::: exercise exr:tmlb-intersection {level=1}
Find the lemma of `Sites/Grothendieck.lean` that says that the intersection of two covering sieves covers. Which axioms of a topology does its proof use?
:::

::: exercise exr:tmlb-empty-cover {level=2}
Let the empty sieve cover `X` for `J`. Let `F` be a sheaf with values in a category `A`. Show that `F(X)` is a terminal object of `A`, and find the name of this fact in Mathlib.
:::

::: exercise exr:tmlb-groups {level=2}
Explain why Mathlib needs no new definition for sheaves of abelian groups. State the criterion that reduces them to sheaves of sets, with the hypotheses that the forgetful functor must satisfy.
:::

::: exercise exr:tmlb-space-levels {level=2}
Let `T : Type u` be a topological space. Give the universe levels of the objects and of the arrows of `Opens T`. For which levels `w` does Lean find sheafification for `Sheaf (Opens.grothendieckTopology T) (Type w)`?
:::

::: exercise exr:tmlb-types-classifier {level=2}
Show that the type `ULift Prop` with the map from the one-point type that picks `True` is a subobject classifier of `Type u`. What is the classifying map of a subset of a type? Why does the statement use `ULift Prop` and not `Prop`?
:::

::: exercise exr:tmlb-germs {level=2}
Let $P$ be the presheaf of continuous real functions on $\mathbb{R}$, and let $\Phi$ be the point of the space at $0$ (@ex:tmlb-space-point). Describe the stalk of $P$ at $\Phi$. Give two different functions with the same image in it.
:::

::: exercise exr:tmlb-transport {level=2}
Let `e : C ≌ D` be an equivalence and `J` a topology on `C`. Which topology on `D` has equivalent sheaves, and which Mathlib declaration gives the equivalence?
:::

::: exercise exr:tmlb-cont-not-cocont {level=2}
Find a functor between sites that is continuous and cover-preserving but not cocontinuous. Hint: send the one object of the category with one arrow to the empty open set.
:::

::: exercise exr:tmlb-well-powered {level=2}
Prove in Lean that a category with pullbacks and a classifier is well-powered (@prop:tmlb-classifier-unique, part 2).

```lean
theorem wellPowered_of_classifier {E : Type u} [Category.{v} E] [HasPullbacks E]
    (c : Subobject.Classifier E) : WellPowered.{v} E := by
  sorry
```
:::

::: exercise exr:tmlb-geom-structure {level=3}
Section 12.6 notes that the direct image is fixed by the inverse image. Write a structure `GeometricMorphism'` with the inverse image as its only functor, and list its fields. Then state, without a proof, that the map that forgets the direct image is surjective. Use `sorry` for the proof.
:::

::: exercise exr:tmlb-giraud {level=3}
State Giraud's theorem (@thm:gira-giraud) in Lean for `E : Type (u + 1)` with `[Category.{u} E]`. Write a structure for the conditions (G1) to (G5) with the predicates of Section 12.7, and use `sorry` for the proof.
:::

::: exercise exr:tmlb-points-equiv {level=3}
Use the structure of Section 12.6 for a small site. State @prop:tmlb-point as an equivalence between the geometric morphisms from `Type u` to `Sheaf J (Type u)` and the points. Mind the direction of `Hom`. Use `sorry` for the proof.
:::

## Talk about it

1. *Teach it.* Explain to a friend why Lean writes `g ≫ f` where this book writes $fg$, and how you avoid errors when you move a formula.
2. Mathlib states most results for sites of any size, with universe levels. Is this better than the small sites of Chapter 3?
3. A structure for geometric morphisms is easy to write. Why is a library slow to add it?
4. "Not found" is a claim about a search. How would you make the table of Section 12.7 more reliable?
