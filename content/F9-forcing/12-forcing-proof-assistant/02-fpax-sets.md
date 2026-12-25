---
title: Sets in type theory
---

Draw the set $2 = \{0, \{0\}\}$ as a tree. The root is the set, and below it stands one point for each element. The element $0$ is empty, so its point has nothing below it. The element $\{0\}$ has one point below it. This is the left tree in @fig:fpax-tree-set.

The right tree is much larger. The root has a point for each natural number. The point $0$ is empty, and each other point has one point below it. If we ask only which elements occur, then we see again $0$ and $\{0\}$. So the two trees show the same set.

::: figure fig:fpax-tree-set {fig=f9-fpax-tree-set width=0.95}
Two trees for the set $\{0, \{0\}\}$. In the left tree the branches at the root have the names of the two truth values. In the right tree they have the names of the natural numbers. All branches except the branch 0 give the same element.
:::

## Trees with an index type

In a type theory a tree is a good start, because the program lets us define a type by a recursion of this kind. The definition is in F3 (@def:stl-pre-set). We repeat it with the universe in view.

::: definition def:fpax-pset (Sets as trees)
Let $\mathcal{U}$ be a universe of types. The view of **sets as trees** has three parts. A *tree* over $\mathcal{U}$ is a type $\alpha$ in $\mathcal{U}$ together with a tree $x_i$ for each $i : \alpha$. We write it $(x_i)_{i : \alpha}$. By recursion on trees, $(x_i)_{i : \alpha}$ and $(y_j)_{j : \beta}$ are *equal as sets* if

- for each $i$ there is a $j$ such that $x_i$ and $y_j$ are equal as sets, and
- for each $j$ there is an $i$ such that $x_i$ and $y_j$ are equal as sets.

A *set* over $\mathcal{U}$ is a class of trees that are equal as sets. The set of a tree $x$ is an element of the set of $(y_j)_{j : \beta}$ if there is a $j$ such that $x$ and $y_j$ are equal as sets.
:::

The equality ignores the order of the branches and repetitions, as it must. In Mathlib the trees over the universe `Type u` form the type `PSet.{u}`, with the fields `Type` and `Func`. The equality is `PSet.Equiv`, and the type of sets is `ZFSet.{u}`.

::: example ex:fpax-two-trees (One set, two trees)
Here are the two trees of the figure in Lean 4, and the proof that they are the same set.

```lean
def tree₁ : PSet.{0} := ⟨Bool, fun b => cond b {∅} ∅⟩

def tree₂ : PSet.{0} := ⟨ℕ, fun n => if n = 0 then ∅ else {∅}⟩

theorem trees_equiv : PSet.Equiv tree₁ tree₂ := by
  refine PSet.equiv_iff.2 ⟨fun b => ?_, fun n => ?_⟩
  · cases b
    · exact ⟨Nat.zero, .refl _⟩
    · exact ⟨Nat.succ .zero, .refl _⟩
  · cases n with
    | zero => exact ⟨false, .refl _⟩
    | succ n => exact ⟨true, .refl _⟩

theorem same_set : ZFSet.mk tree₁ = ZFSet.mk tree₂ := ZFSet.sound trees_equiv
```

In words: for `false` choose $0$, and for `true` choose $1$. In the other direction choose `false` for $0$ and `true` for each other number. The proof is the table of these choices. The last line says that equal trees give *the same* object of the type of sets. From there on, "equal" is the equality of the program, and we can replace one by the other everywhere.
:::

## Which axioms hold?

All of them: @thm:stl-zfset-axioms says that the sets over each universe satisfy ZFC, and its proof gives the tree for each axiom. For example, the power set of $(x_i)_{i : \alpha}$ has one branch for each subset of the type $\alpha$. Foundation holds because a tree has no infinite path downward. The person who builds the model has two worries only: does the new index type stay in $\mathcal{U}$, and does the construction respect the equality?

The second worry is where replacement needs care. Let $f$ be a function from sets to sets, and let $x$ be the set of $(x_i)_{i : \alpha}$. The image of $x$ should be the set of a tree with the same index type $\alpha$, whose branch $i$ is a tree for $f(x_i)$. But $f(x_i)$ is a class of trees. Which tree of the class do we take? For infinitely many $i$ this is a choice.

There are two answers.

- *The function is given on trees.* Suppose that $f$ comes from a function $F$ from trees to trees that respects the equality. Then we take $F(x_i)$, and there is nothing to choose. In Mathlib a function $f$ together with such an $F$ is an instance of `ZFSet.Definable₁ f`. The functions of daily work, like $x \mapsto \{x\}$ or $x \mapsto \bigcup x$, are of this kind.
- *The function is arbitrary.* Then we use the axiom of choice of the type theory. In Mathlib this is `Classical.allZFSetDefinable`: with choice, each function between sets has such an $F$. The exercise with four stars at the end of the chapter looks at the two cases again.

With the second answer the model satisfies more than ZFC asks for. ZFC has replacement only for functions that are given by a formula. The sets over $\mathcal{U}$ satisfy it for *all* functions of the type theory.

::: pitfall
The word `Definable` in Mathlib does not say "defined by a formula of set theory". It says that the function can be computed on trees. With choice, every function has the property.
:::

## Universes and inaccessible cardinals

The type of all trees over $\mathcal{U}$ is not in $\mathcal{U}$. If it were, then we could take it as an index type and make a tree of all trees, a set that contains all sets. In Lean the universes are `Type 0`, `Type 1`, `Type 2` and so on. The type `ZFSet.{0}` is in `Type 1`, and in the next universe it is an index type like the others. So there is a *set* over `Type 1` whose elements are copies of all the sets over `Type 0` (@fig:fpax-universes).

::: figure fig:fpax-universes {fig=f9-fpax-universes width=0.9}
The sets over two universes. The large cone is `ZFSet.{1}`. The shaded cone in it is a copy of `ZFSet.{0}`, and it is one element of the large cone. Its height is `univ.{0,1}`, the number of types in `Type 0`, and it is an inaccessible cardinal of the large cone.
:::

In set theory we know this picture. If $\kappa$ is inaccessible, then $V_\kappa$ is a set in which all axioms of ZFC hold (@thm:cum-inaccessible-model). A universe plays the role of such a $V_\kappa$. Mathlib has the exact statement. Let `univ.{0,1}` be the cardinal number of the type `Type 0`, counted in `Type 1`.

```lean
open Cardinal in
example : (univ.{0, 1}).IsInaccessible := IsInaccessible.univ
```

It says that the number is uncountable, regular and a strong limit. Two of the reasons are easy to see. The type `Set α` stays in `Type 0` if $\alpha$ is there, so the number is a strong limit. A sum of types in `Type 0`, with an index type in `Type 0`, is in `Type 0` too, so the number is regular.

This is the place where the strength of Section 12.1 comes from. In `Type 1` the program has a set model of ZFC, so it can prove that ZFC is consistent. The model does not help with CH. The question whether CH holds in `ZFSet.{0}` is the question whether CH holds for the types of the program, and nobody can answer it there. We need a model that we can change.

::: check chk:fpax-sets
1. How many trees with the index type `Bool` have only the empty tree and the tree of $\{0\}$ as branches? How many different sets do they give?
2. A student defines a function on trees: "the number of the branches at the root, if it is finite". Is this a function on sets?
3. Where does the proof that `ZFSet.{0}` satisfies the power set axiom use that `Set α` is in the same universe as `α`?
:::
