---
title: Finite sets
---

A term of `Set α` is a predicate, and Lean cannot count the elements of a predicate. To count and to sum, Mathlib uses a second notion of a set: a finite set given by its elements. This section shows that notion, the type class of finite types, and the principle of the pigeonhole of F1, @cor:card-pigeonhole.

## Finset

::: definition def:sfq-finset (Finset) {lean="none: the structure Finset of Mathlib, printed below"}
For a type `α`, a **finset** `s : Finset α` is a multiset of elements of `α` with no element twice. A multiset is a list up to the order of its entries.
:::

```lean
#print Finset
#print Multiset
```

```text
structure Finset.{u_3} (α : Type u_3) : Type u_3
number of parameters: 1
fields:
  Finset.val : Multiset α
  Finset.nodup : self.val.Nodup
constructor:
  Finset.mk.{u_3} {α : Type u_3} (val : Multiset α) (nodup : val.Nodup) : Finset α
def Multiset.{u} : Type u → Type u :=
fun α => Quotient (List.isSetoid α)
```

So a finset is built in two steps. A list such as `[3, 1, 4]` has an order. The type `Multiset α` is a quotient of the lists: two lists give the same multiset when one is a permutation of the other. Section 8.6 explains quotients. Then a finset is a multiset with a proof that it has no repetition. @fig:sfq-finset shows the two steps.

::: figure fig:sfq-finset {fig=f4-sfq-finset width=1.0}
From lists to a finset. The lists `[3, 1, 4]`, `[1, 4, 3]` and `[4, 3, 1]` are permutations of each other, so they give one multiset and one finset `{3, 1, 4}`. The list `[3, 1, 3]` repeats an entry and gives no finset. Bottom: a sum over the finset is a fold through any of the lists, and all orders give 8.
:::

A finset is data, so Lean computes with it:

```lean
#eval ({1, 2, 2, 3} : Finset ℕ)
#eval ({1, 2, 2, 3} : Finset ℕ).card
#eval Finset.range 5
#eval ∑ i ∈ Finset.range 5, i
#eval (Finset.range 10).filter (fun n => n % 3 = 0)
```

```text
{1, 2, 3}
3
{0, 1, 2, 3, 4}
10
{0, 3, 6, 9}
```

The notation `{1, 2, 2, 3}` inserts the elements one at a time, and the second `2` changes nothing. `Finset.range n` holds `0`, ..., `n - 1`. The sum `∑ i ∈ s, f i` is a fold of `+` through the elements, and the result does not depend on the order since `+` is associative and commutative. Equality of finsets is decidable when equality in `α` is:

```lean
example : ({1, 2, 3} : Finset ℕ) = {3, 2, 1} := by decide
example : (2 : ℕ) ∈ ({1, 2, 3} : Finset ℕ) := by decide
```

## Sums by induction

The lemma `Finset.sum_range_succ` splits off the last term of a sum over `range (n + 1)`. With it, induction proves formulas for sums, as in F1, Chapter 7. Here is the sum of $0 + 1 + \dots + n$ in a form without division:

```lean
open Finset in
theorem F4.gauss (n : ℕ) : 2 * ∑ i ∈ range (n + 1), i = n * (n + 1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, mul_add, ih]
    ring
```

The rewrite turns the goal into `n * (n + 1) + 2 * (n + 1) = (n + 1) * (n + 1 + 1)`, and `ring` proves it. The factor 2 keeps the statement in `ℕ` free of division, where `/` rounds down.

## Finite types and finite sets

A type with finitely many terms is an instance of the class `Fintype`. The instance holds a finset `Finset.univ` of all terms, with a proof that each term is in it. Then `Fintype.card α` is the size of that finset:

```lean
#eval (Finset.univ : Finset Bool)
example : Fintype.card Bool = 2 := rfl
example (n : ℕ) : Fintype.card (Fin n) = n := Fintype.card_fin n
```

```text
{true, false}
```

For a term `s : Set α`, the statement `s.Finite` says that `s` has finitely many elements, without a list of them. A proof of `s.Finite` gives a finset by `Set.Finite.toFinset`, and then the size:

```lean
example : (Set.finite_lt_nat 10).toFinset = Finset.range 10 := by
  ext
  simp
example : (Set.finite_lt_nat 10).toFinset.card = 10 := by simp
example : (Set.univ : Set ℕ).Infinite := Set.infinite_univ
```

So Mathlib has three notions that F1 calls a finite set: a finset, which is data; a finite type, which is a class with data; and a set with a proof of `Set.Finite`. Use a finset to compute and to sum, and use `Set.Finite` for a statement about a set that is already a predicate. @def:finite-set of F1 says that a set is finite when it is in bijection with $\{1, \dots, n\}$; in Mathlib the same fact for a type is an `Equiv` with `Fin n`.

## The pigeonhole principle

::: proposition prop:sfq-pigeonhole (Pigeonhole for finsets)
Let `s : Finset α` and `t : Finset β` with `t.card < s.card`, and let `f : α → β` send each element of `s` into `t`. Then there are `x ≠ y` in `s` with `f x = f y`.
:::

::: proof
If `f` were injective on `s`, then the image of `s` would have `s.card` elements, all in `t`, so `s.card ≤ t.card`. This is @cor:card-pigeonhole of F1. In Mathlib the statement is `Finset.exists_ne_map_eq_of_card_lt_of_maps_to`. ∎
:::

::: lean prop:sfq-pigeonhole
:::

Here is the use for remainders. Among five natural numbers, two have the same remainder modulo 4, since there are four remainders:

```lean
open Finset in
example (s : Finset ℕ) (hs : s.card = 5) :
    ∃ x ∈ s, ∃ y ∈ s, x ≠ y ∧ x % 4 = y % 4 := by
  have hc : (range 4).card < s.card := by simp [hs]
  have hmap : ∀ a ∈ s, a % 4 ∈ range 4 := by
    intro a _
    exact mem_range.2 (Nat.mod_lt a (by norm_num))
  exact exists_ne_map_eq_of_card_lt_of_maps_to hc hmap
```

The proof gives the two facts that the lemma needs: the finset of holes, `range 4`, is smaller than `s`, and each element of `s` goes into a hole. For finite types there is the form `Fintype.exists_ne_map_eq_of_card_lt`. It needs no finset, since the whole types are the pigeons and the holes:

```lean
example (f : Fin 5 → Fin 4) : ∃ x y, x ≠ y ∧ f x = f y :=
  Fintype.exists_ne_map_eq_of_card_lt f (by simp)
```

::: check chk:sfq-finite
1. What does `#eval ({3, 1, 3} : Finset ℕ).card` print, and why?
2. Why is the sum over a finset well defined, though the finset has no order?
3. Which of `Finset ℕ`, `Fintype ℕ` and `Set.Finite s` is data, and which is a proposition?
:::
