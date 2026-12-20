---
title: "ZFSet, a model of ZFC in Lean"
---

The types of Lean are not sets of ZFC. But Lean can build the sets of ZFC as objects, and Mathlib does so. The result is a type `ZFSet`, and its members satisfy the axioms of ZFC. It is the type that the Lean sections of Chapters 1, 2 and 10 used.

## Pre-sets

A set of ZFC is determined by its members, which are sets again. A tree describes such a set: the root is the set, and the children of a node are its members. Mathlib takes this as a definition.

::: definition def:stl-pre-set (Pre-set)
A **pre-set** in universe `u` is `PSet.mk α A`, where `α` is a type in `Type u` and `A : α → PSet` gives a pre-set for each index. The pre-sets `A a` are the members. Two pre-sets `PSet.mk α A` and `PSet.mk β B` are extensionally equal, written $\approx$, when each `A a` is extensionally equal to some `B b`, and each `B b` to some `A a`.
:::

::: lean def:stl-pre-set
:::

The definition of $\approx$ is a recursion on the trees, which is well founded since the trees have no infinite branch downwards. @fig:stl-pset-tree shows two pre-sets that differ as trees but are extensionally equal.

::: figure fig:stl-pset-tree {fig=f3-stl-pset-tree width=0.7}
Pre-sets as trees whose children are indexed by a type. On the left, the index type is `Bool`, and both children are the empty pre-set. On the right, the index type is `Unit`, with one child. The two are extensionally equal, so they give the same `ZFSet`, $\{\emptyset\}$.
:::

```lean
example : PSet.{0} := PSet.mk PEmpty (fun e => e.elim)
example (α : Type) (A : α → PSet.{0}) : PSet.{0} := PSet.mk α A
example (x : PSet) : PSet.mk x.Type x.Func = x := PSet.eta x
example : PSet.{0} := PSet.omega
```

The first example is the empty pre-set: its index type `PEmpty` has no members, so it has no children. The third says that each pre-set is `PSet.mk` of its index type `x.Type` and its family `x.Func`. `PSet.omega` is the pre-set of $\omega$, indexed by the natural numbers.

## The quotient

A pre-set is not yet a set of ZFC, since two pre-sets with the same members can differ, as in @fig:stl-pset-tree. The type `ZFSet` is the quotient of the pre-sets by $\approx$.

```lean
example (α β : Type) (A : α → PSet.{0}) (B : β → PSet.{0}) :
    PSet.Equiv (PSet.mk α A) (PSet.mk β B) ↔
      (∀ a, ∃ b, PSet.Equiv (A a) (B b)) ∧ (∀ b, ∃ a, PSet.Equiv (A a) (B b)) := Iff.rfl
example : Type 1 := ZFSet.{0}
example (x y : PSet) : ZFSet.mk x = ZFSet.mk y ↔ PSet.Equiv x y := ZFSet.eq

example : ZFSet.mk (PSet.mk Bool (fun _ => ∅)) = ZFSet.mk (PSet.mk Unit (fun _ => ∅)) :=
  ZFSet.sound ⟨fun _ => ⟨(), PSet.Equiv.rfl⟩, fun _ => ⟨true, PSet.Equiv.rfl⟩⟩
```

`PSet.Equiv` is the relation $\approx$, and the first example is its definition. `ZFSet.mk` sends a pre-set to its class. The last example is @fig:stl-pset-tree in Lean. The proof gives, for each child on one side, a child on the other side with the same value.

## The axioms as theorems

::: theorem thm:stl-zfset-axioms (ZFSet is a model of ZFC)
With the membership that pre-sets give, the type `ZFSet.{u}` satisfies each axiom of ZFC (@def:zfc-zfc). Mathlib proves each axiom as a theorem about `ZFSet`.
:::

::: proof
We describe the constructions; the listings below give the names of the theorems. Extensionality holds since `ZFSet` is a quotient by extensional equality. The empty set is the empty pre-set. The pair of $x$ and $y$ is indexed by a type with two members, and the union of `PSet.mk α A` is indexed by the pairs of an index of `A` and an index of its member. The power set of `PSet.mk α A` is indexed by `Set α`: each subset of the indices gives a pre-set. Separation keeps the indices whose member has the property. Infinity holds for `ZFSet.omega`. For replacement, the image of a set under a function $f$ is indexed by the indices of the set. Mathlib states it for each function $f$ that it can transport to pre-sets, and with choice that is each function. Foundation follows from induction on the trees. Choice follows from `Classical.choice`.
:::

::: lean thm:stl-zfset-axioms
:::

```lean
example (x y : ZFSet) (h : ∀ z : ZFSet, z ∈ x ↔ z ∈ y) : x = y := ZFSet.ext h
example (x : ZFSet) : x ∉ (∅ : ZFSet) := ZFSet.notMem_empty x
example (a b z : ZFSet) : z ∈ ({a, b} : ZFSet) ↔ z = a ∨ z = b := ZFSet.mem_pair
example (A y : ZFSet) : y ∈ A.sUnion ↔ ∃ z ∈ A, y ∈ z := ZFSet.mem_sUnion
example (A y : ZFSet) : y ∈ A.powerset ↔ y ⊆ A := ZFSet.mem_powerset
example (A y : ZFSet) (p : ZFSet → Prop) : y ∈ ZFSet.sep p A ↔ y ∈ A ∧ p y := ZFSet.mem_sep
```

These are extensionality, the empty set, pairing, union, power set and separation, in the order of Chapter 1. They are the listings of Section 1.8 again.

```lean
example : ∅ ∈ ZFSet.omega := ZFSet.omega_zero
example (n : ZFSet) (h : n ∈ ZFSet.omega) : insert n n ∈ ZFSet.omega := ZFSet.omega_succ h
example (f : ZFSet → ZFSet) [ZFSet.Definable₁ f] (x y : ZFSet) :
    y ∈ ZFSet.image f x ↔ ∃ z ∈ x, f z = y := ZFSet.mem_image
example (x : ZFSet) (h : x ≠ ∅) : ∃ y ∈ x, x ∩ y = ∅ := ZFSet.regularity x h
example (x : ZFSet) (h : ∅ ∉ x) : ZFSet.IsFunc x x.sUnion (ZFSet.choice x) :=
  ZFSet.choice_isFunc x h
```

The first two examples say that `ZFSet.omega` is inductive (@def:zfc-inductive), which is infinity. The third is replacement; the instance `Definable₁ f` says that `f` comes from a function on pre-sets. The fourth is foundation, and the fifth is choice: if no member of $x$ is empty, `ZFSet.choice x` is a function from $x$ to $\bigcup x$ that picks a member of each member.

## Classes and ordinals

```lean
example : ZFClass.{0} = Set ZFSet.{0} := rfl
open ZFClass in
example : (Set.univ : ZFClass.{0}) ᶜ∉ Set.univ := ZFClass.univ_notCMem_univ
example (o : Ordinal) : o.toZFSet.IsOrdinal := ZFSet.isOrdinal_toZFSet o
example (a b : Ordinal) : a.toZFSet ∈ b.toZFSet ↔ a < b := Ordinal.toZFSet_mem_toZFSet_iff
```

A class of ZFC is a collection of sets given by a formula (@def:zfc-class). Mathlib takes all of them: `ZFClass` is `Set ZFSet`. A class is a member of a class, written `A ᶜ∈ B`, when `A` is the class of members of a set that is in `B`. The second example says that the class of all sets is not a member of itself. The map `Ordinal.toZFSet` sends each ordinal of Section 11.3 to its von Neumann set in `ZFSet`. The last two examples say that the result is an ordinal in the sense of Chapter 3, and that it turns the order of the ordinals into membership. So the two definitions of ordinal agree.

::: check chk:stl-zfset
1. Draw two pre-sets, as trees, that give the `ZFSet` $\{\emptyset, \{\emptyset\}\}$.
2. Why is `ZFSet` a quotient and not the type of pre-sets itself?
3. Which axiom of ZFC does `ZFSet.regularity` give?
:::
