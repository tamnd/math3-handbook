---
title: Classes, universes and what Lean adds
---

ZFC and Lean meet the same problem in two ways. Some collections are too large to be objects: the class of all sets in ZFC, and the type of all types in Lean.

## Proper classes and universes

In ZFC, a class is a formula, and a proper class is a class that is not a set (@def:zfc-class). The class $V$ of all sets is proper (@thm:zfc-no-universal-set), and so is the class of all ordinals (@thm:wo-burali-forti). ZFC has no object for a proper class. A statement about $V$ is a statement about a formula, and a proof about all ordinals is a schema of proofs.

Lean replaces the proper classes by the universes of @def:stl-universe-level. The collection of all types of `Type 0` is an object, `Type 0` itself, but it lives one level up, in `Type 1`. The ordinals of `Type 0` form the type `Ordinal.{0}`, also in `Type 1`, and @prop:stl-not-small says that it cannot come down to `Type 0`. In this way the Burali-Forti paradox and the Russell paradox become facts about levels.

```lean
open ZFClass in
example : (Set.univ : ZFClass.{0}) ᶜ∉ Set.univ := ZFClass.univ_notCMem_univ
example : Type 1 := Type 0
example (x : ZFSet.{0}) : ZFClass.{0} := {y | y ∈ x}
example : ¬ Small.{0} Ordinal.{0} := not_small_ordinal
example : Cardinal.IsInaccessible Cardinal.univ.{0, 1} := Cardinal.IsInaccessible.univ
```

The third example makes a class from each set of `ZFSet`, the class of its members, as in ZFC. The last example looks at the cardinal of `Cardinal.{0}`, seen in `Cardinal.{1}`. Mathlib proves that this cardinal is inaccessible, in the sense of @def:cum-inaccessible. By Section 10.5, ZFC does not prove that an inaccessible cardinal exists, if ZFC is consistent. So Lean with Mathlib proves a statement about cardinals that ZFC does not prove. We do not compare the two systems further here, since that needs a careful study of Lean's logic, and this book has no source for it.

## What the types hide and what they show

Types hide some questions of ZFC. In ZFC, $3 \in 4$ is true and $3 \in \pi$ has an answer that depends on the coding of the reals. In Lean, neither question can be written, since `3 : ℕ` and `π : ℝ` are not sets. Most of mathematics does not need these questions, and the types keep them away.

Types also show some structure that ZFC leaves implicit. Each object of Lean carries its type, so a function, a set and a number never get confused. The cardinal of a type is defined for all types at once, by a quotient, while Chapter 6 needed choice to pick an initial ordinal for each set. When a statement does need the sets of ZFC, as in Chapters 1, 2 and 10, the model `ZFSet` of Section 11.5 is there.

The two foundations agree on the mathematics of this volume. Each theorem of Chapters 3 to 9 that the Lean sections stated, from the comparison of well-orders to König's theorem, holds in Mathlib in the form of this chapter.

::: check chk:stl-comparison
1. Which object of Lean plays the part of the proper class of all ordinals of `Type 0`?
2. Why can Lean not form the statement `3 ∈ π`?
3. What does `Cardinal.IsInaccessible.univ` say, in words?
:::
