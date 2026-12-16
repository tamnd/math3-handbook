---
title: The axioms in Lean
---

Mathlib has a type `ZFSet` whose elements behave as the sets of ZFC. This section shows the axioms of this chapter as facts about `ZFSet`. As in F1, Section 10.9, you can read it without running Lean, and the text explains each line. All the listings were checked with Lean 4 and Mathlib.

## The type ZFSet

In Lean each object has a type, and a set in the sense of `Set α` is a set of objects of one type `α`. Such a set cannot contain itself, since its elements and the set have different types. This is Russell's way out of Section 1.1. To study the sets of Zermelo, Mathlib builds one type `ZFSet` whose objects are sets of objects of the same type, with a membership relation `x ∈ y` between them. Chapter 11 shows how `ZFSet` is built from trees. Here we use only its axioms, which Mathlib proves as theorems.

```lean
example (x y : ZFSet) (h : ∀ z : ZFSet, z ∈ x ↔ z ∈ y) : x = y :=
  ZFSet.ext h

example (x : ZFSet) : x ∉ (∅ : ZFSet) :=
  ZFSet.notMem_empty x
```

The first listing is the axiom of extensionality: from the hypothesis `h`, which says that `x` and `y` have the same elements, the theorem `ZFSet.ext` gives `x = y`. The second says that the empty set `∅` of `ZFSet` has no element. The word `example` states a fact and proves it without a name, and the term after `:=` is the proof.

## The axioms that make sets

```lean
example (a b z : ZFSet) : z ∈ ({a, b} : ZFSet) ↔ z = a ∨ z = b :=
  ZFSet.mem_pair

example (A y : ZFSet) : y ∈ A.sUnion ↔ ∃ z ∈ A, y ∈ z :=
  ZFSet.mem_sUnion

example (A y : ZFSet) : y ∈ A.powerset ↔ y ⊆ A :=
  ZFSet.mem_powerset

example (A y : ZFSet) (p : ZFSet → Prop) : y ∈ ZFSet.sep p A ↔ y ∈ A ∧ p y :=
  ZFSet.mem_sep
```

Each line has the form "$y$ is in the new set if and only if a condition holds", which is the strong form of an axiom of Sections 1.3 and 1.4. The pair `{a, b}` has the elements `a` and `b`. The union `A.sUnion`, written $\bigcup A$ in the text, has the elements of the elements of `A`. The power set `A.powerset` has the subsets of `A`. The set `ZFSet.sep p A` is $\{y \in A : p(y)\}$. Here `p` is any property of sets, of type `ZFSet → Prop`, and not only a formula of Section 1.2. Lean can quantify over properties, so one theorem `ZFSet.mem_sep` takes the place of the whole schema of separation.

Replacement has the same form. For a function `f` from sets to sets, `ZFSet.image f A` is the set $f[A]$, and `ZFSet.mem_image` says that `y ∈ ZFSet.image f A` if and only if `f z = y` for some `z ∈ A`. Mathlib asks that `f` be definable, in the sense of a class instance `ZFSet.Definable₁ f`. For the functions of this book Lean finds this instance itself, as in `ZFSet.image (fun x => ({x} : ZFSet)) A`.

## Infinity and foundation

```lean
example : (∅ : ZFSet) ∈ ZFSet.omega :=
  ZFSet.omega_zero

example (n : ZFSet) (h : n ∈ ZFSet.omega) : insert n n ∈ ZFSet.omega :=
  ZFSet.omega_succ h

example (x : ZFSet) (h : x ≠ ∅) : ∃ y ∈ x, x ∩ y = ∅ :=
  ZFSet.regularity x h

example (x : ZFSet) : x ∉ x :=
  ZFSet.mem_irrefl x
```

The set `ZFSet.omega` is $\omega$. The first two lines say that it is inductive: it contains `∅`, and with each `n` it contains `insert n n`, which is $n \cup \{n\} = S(n)$. The third line is the axiom of foundation in the form of @def:zfc-foundation: each nonempty `x` has an element `y` with $x \cap y = \emptyset$. The last line is part 1 of @thm:zfc-no-self-member.

## Russell's argument

The proof of Russell's paradox in Section 1.1 uses only the logic of a relation. So we can state it for any relation `mem` on any type `α`, and prove it with two cases.

```lean
theorem no_russell_set {α : Type} (mem : α → α → Prop) :
    ¬ ∃ r, ∀ x, mem x r ↔ ¬ mem x x := by
  rintro ⟨r, hr⟩
  by_cases hrr : mem r r
  · exact (hr r).mp hrr hrr
  · exact hrr ((hr r).mpr hrr)

theorem no_universal_set (U : ZFSet) : ∃ x, x ∉ U := by
  let r := ZFSet.sep (fun x => x ∉ x) U
  refine ⟨r, fun hU => ?_⟩
  by_cases h : r ∈ r
  · exact (ZFSet.mem_sep.mp h).2 h
  · exact h (ZFSet.mem_sep.mpr ⟨hU, h⟩)
```

In `no_russell_set`, the line `rintro ⟨r, hr⟩` takes an `r` and the fact `hr`, which says that `mem x r` if and only if not `mem x x`, for each `x`. The two cases are the two cases of @fig:zfc-russell. If `mem r r`, then `(hr r).mp` turns it into `¬ mem r r`, which applied to `hrr` gives a contradiction. If not, then `(hr r).mpr` gives `mem r r`.

The theorem `no_universal_set` is @thm:zfc-no-universal-set. The set `r` is $\{x \in U : x \notin x\}$, and the goal after `refine` is to derive a contradiction from `hU : r ∈ U`. If `r ∈ r`, then `ZFSet.mem_sep` says that `r ∉ r`. If `r ∉ r`, then `r` is in `U` and satisfies $x \notin x$, so `ZFSet.mem_sep` puts it in `r`. Mathlib also has classes, as the type `ZFClass`, and it proves that the class of all sets is not a member of itself as `ZFClass.univ_notCMem_univ`.

::: check chk:zfc-lean
1. Which theorem of this section is the schema of separation, and why is one theorem enough in Lean?
2. In `ZFSet.omega_succ`, what does `insert n n` stand for in the notation of Section 1.5?
3. In `no_universal_set`, which hypothesis does the second case use to show `r ∈ r`?
:::
