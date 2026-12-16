---
title: Pairs, functions and omega in Lean
---

Section 1.8 showed the axioms as theorems about the type `ZFSet` of Mathlib. This section shows the constructions of this chapter there: the Kuratowski pair, the product, the set of functions, and the natural numbers as von Neumann ordinals. As before, you can read the section without running Lean. All the listings were checked with Lean 4 and Mathlib.

## Pairs and products

```lean
example (a b : ZFSet) : ZFSet.pair a b = {{a}, {a, b}} :=
  rfl

example (a b c d : ZFSet) : ZFSet.pair a b = ZFSet.pair c d ↔ a = c ∧ b = d :=
  ZFSet.pair_inj

example (A B z : ZFSet) : z ∈ ZFSet.prod A B ↔ ∃ a ∈ A, ∃ b ∈ B, z = ZFSet.pair a b :=
  ZFSet.mem_prod

example (A B : ZFSet) :
    ZFSet.prod A B = ZFSet.pairSep (fun _ _ => True) A B :=
  rfl
```

The first line says that Mathlib's pair is the Kuratowski pair of @def:zrel-kuratowski-pair. The proof `rfl` means that the two sides are equal by the definition, with nothing to prove. The second line is @thm:zrel-pair, and the third says that the elements of `ZFSet.prod A B` are the pairs with first coordinate in `A` and second coordinate in `B`, as in @def:zrel-product.

The last line shows how Mathlib builds the product. The set `ZFSet.pairSep p A B` is $\{(a, b) : a \in A, b \in B, p(a, b)\}$, and Mathlib defines it by separation from `ZFSet.powerset (ZFSet.powerset (A ∪ B))`, which is $\mathcal{P}(\mathcal{P}(A \cup B))$. This is the proof of @prop:zrel-product-set. The product is the case in which the property `p` always holds.

## Functions

```lean
example (A B f : ZFSet) :
    f ∈ ZFSet.funs A B ↔ f ⊆ ZFSet.prod A B ∧ ∀ z ∈ A, ∃! w, ZFSet.pair z w ∈ f :=
  ZFSet.mem_funs

example (A B : ZFSet) : ZFSet.funs A B = ZFSet.sep (ZFSet.IsFunc A B) (ZFSet.powerset (ZFSet.prod A B)) :=
  rfl

example (B : ZFSet) : (∅ : ZFSet) ∈ ZFSet.funs ∅ B := by
  rw [ZFSet.mem_funs]
  constructor
  · intro z hz
    exact absurd hz (ZFSet.notMem_empty z)
  · intro z hz
    exact absurd hz (ZFSet.notMem_empty z)
```

The set `ZFSet.funs A B` is $B^A$. The first listing says that its elements are the subsets `f` of $A \times B$ in which each `z ∈ A` has exactly one `w` with $(z, w) \in f$. This is @def:zrel-function, with the domain and the codomain named. The property is `ZFSet.IsFunc A B f`, and the second line shows that `ZFSet.funs A B` is cut out of $\mathcal{P}(A \times B)$ by separation with it, as in the proof of @prop:zrel-functions-set.

The third listing is part 2 of @ex:zrel-small-exponents: the empty set is a function from $\emptyset$ to $B$. The proof is a short tactic proof. The tactic `rw` replaces the membership by the property `IsFunc`, and `constructor` splits it into its two parts. Each part is a statement about the elements `z` of $\emptyset$, and `ZFSet.notMem_empty z` says that there are none.

## The natural numbers

Mathlib has a type `Ordinal` of ordinals, which Chapter 3 studies, and a map `Ordinal.toZFSet` that sends each ordinal to its von Neumann set. On the natural numbers it gives the sets of Section 2.4.

```lean
example : Ordinal.toZFSet 0 = ∅ :=
  Ordinal.toZFSet_zero

example : Ordinal.toZFSet 1 = {∅} := by
  rw [show (1 : Ordinal) = 0 + 1 by simp, Ordinal.toZFSet_add_one, Ordinal.toZFSet_zero]
  rfl

example (o : Ordinal) : Ordinal.toZFSet (o + 1) = insert o.toZFSet o.toZFSet :=
  Ordinal.toZFSet_add_one o

example (a b : Ordinal) : a.toZFSet ∈ b.toZFSet ↔ a < b :=
  Ordinal.toZFSet_mem_toZFSet_iff

example : ZFSet.IsOrdinal (Ordinal.toZFSet 3) :=
  ZFSet.isOrdinal_toZFSet 3

example : (Ordinal.toZFSet 3).IsTransitive :=
  (ZFSet.isOrdinal_toZFSet 3).isTransitive
```

The first three lines are the definition of the naturals: $0 = \emptyset$, $1 = \{\emptyset\}$, and the set of $o + 1$ is `insert o o`, which is $o \cup \{o\} = S(o)$. The proof for $1$ rewrites $1$ as $0 + 1$ and then uses the two lines before it. The fourth line is part 1 of @prop:zrel-order-membership, for all ordinals: $a < b$ if and only if the set of $a$ is an element of the set of $b$.

The last two lines say that the set $3 = \{0, 1, 2\}$ is an ordinal in the sense of Mathlib's `ZFSet.IsOrdinal`, and so it is transitive, as @prop:zrel-nat-transitive says. Chapter 3 defines ordinals, and its Lean section shows `ZFSet.IsOrdinal` in full. The set `ZFSet.omega` of Section 1.8 is $\omega$, the set of these naturals.

::: check chk:zrel-lean
1. Write the Lean statement that $(a, b) \in A \times B$ if and only if $a \in A$ and $b \in B$. Mathlib proves it as `ZFSet.pair_mem_prod`.
2. Which axiom of Chapter 1 does the definition of `ZFSet.funs` use, apart from power set?
3. What does `Ordinal.toZFSet 2` equal, written with `∅` and braces?
:::
