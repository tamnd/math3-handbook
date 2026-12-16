---
title: Flows in Lean
---

## Networks on Fin n {#sec:flw-lean-link link=F4}

This section links the chapter to F4, and the rest of the book does not depend on it. Mathlib has no network flows at the time of writing. A network on `Fin n` has the capacities and the flow as functions on pairs of vertices. The listing uses integer values, which suits the networks of @thm:flw-integrality. The sums are `Finset.sum`, written `∑ u ∈ S, ...`, and `Sᶜ` is the complement of a finite set `S` in `Fin n`.

```lean
open Finset

structure Network (n : ℕ) where
  cap : Fin n → Fin n → ℤ
  s : Fin n
  t : Fin n

def IsFlow {n : ℕ} (N : Network n) (f : Fin n → Fin n → ℤ) : Prop :=
  (∀ u v, 0 ≤ f u v ∧ f u v ≤ N.cap u v) ∧
    ∀ v, v ≠ N.s → v ≠ N.t → ∑ u, f u v = ∑ w, f v w

def value {n : ℕ} (N : Network n) (f : Fin n → Fin n → ℤ) : ℤ :=
  ∑ v, (f N.s v - f v N.s)

def netFlow {n : ℕ} (f : Fin n → Fin n → ℤ) (S : Finset (Fin n)) : ℤ :=
  ∑ u ∈ S, ∑ v ∈ Sᶜ, (f u v - f v u)

def capacity {n : ℕ} (N : Network n) (S : Finset (Fin n)) : ℤ :=
  ∑ u ∈ S, ∑ v ∈ Sᶜ, N.cap u v
```

`IsFlow` is @def:flw-flow, with the capacity condition and conservation, and `value` is $|f|$. For a set `S`, `netFlow f S` is $f(S, T) - f(T, S)$ with $T = S^c$, and `capacity N S` is $c(S, T)$ of @def:flw-cut.

## The net flow across a cut

The proof of @lem:flw-cut-flow has two steps. The sum over $S \times S$ cancels, and the sum over $S \times V$ splits into the parts over $S$ and over $T$. The listing proves both steps for any function `f`.

```lean
theorem inside_zero {n : ℕ} (f : Fin n → Fin n → ℤ) (S : Finset (Fin n)) :
    ∑ u ∈ S, ∑ v ∈ S, (f u v - f v u) = 0 := by
  simp only [Finset.sum_sub_distrib]
  rw [Finset.sum_comm]
  exact sub_self _

theorem out_minus_in {n : ℕ} (f : Fin n → Fin n → ℤ) (S : Finset (Fin n)) :
    ∑ u ∈ S, ∑ v, (f u v - f v u) = netFlow f S := by
  have h : ∀ u, ∑ v, (f u v - f v u) =
      ∑ v ∈ S, (f u v - f v u) + ∑ v ∈ Sᶜ, (f u v - f v u) :=
    fun u => (Finset.sum_add_sum_compl S _).symm
  rw [Finset.sum_congr rfl (fun u _ => h u), Finset.sum_add_distrib, inside_zero, zero_add]
  rfl

def ex : Network 4 :=
  { cap := fun u v => match u.val, v.val with
      | 0, 1 => 3 | 0, 2 => 2 | 1, 2 => 1 | 1, 3 => 2 | 2, 3 => 3 | _, _ => 0
    s := 0, t := 3 }

def exFlow : Fin 4 → Fin 4 → ℤ := fun u v => match u.val, v.val with
  | 0, 1 => 3 | 0, 2 => 2 | 1, 2 => 1 | 1, 3 => 2 | 2, 3 => 3 | _, _ => 0

#eval (value ex exFlow, netFlow exFlow {0}, netFlow exFlow {0, 1}, netFlow exFlow {0, 2},
  capacity ex {0}, capacity ex {0, 1}, capacity ex {0, 2})
-- (5, 5, 5, 5, 5, 5, 6)

example : IsFlow ex exFlow := by
  refine ⟨fun u v => ?_, fun v hs ht => ?_⟩
  · fin_cases u <;> fin_cases v <;> decide
  · fin_cases v <;> simp_all [ex, exFlow, Fin.sum_univ_four]
```

In `inside_zero`, the lemma `Finset.sum_sub_distrib` splits the sum of differences into a difference of two double sums. The lemma `Finset.sum_comm` swaps the order of summation in the first, and then the two sums agree. In `out_minus_in`, `Finset.sum_add_sum_compl` splits each inner sum over `Fin n` into the parts over `S` and `Sᶜ`, and `Finset.sum_add_distrib` collects the parts. With conservation, the left side of `out_minus_in` is $|f|$, and this gives @lem:flw-cut-flow.

The network `ex` has the vertices $0, 1, 2, 3$, the source 0 and the sink 3, and five arcs. The flow `exFlow` fills each arc and has the value 5. The `#eval` shows the net flow 5 across three cuts, as the lemma says. The capacities are 5, 5 and 6, so the first two cuts are minimum cuts and the flow is maximum by @prop:flw-weak-duality. The last `example` proves that `exFlow` is a flow, by `fin_cases` over all pairs and `decide`. The definitions and the two theorems are new. @thm:flw-max-flow-min-cut and @thm:flw-integrality are not in Mathlib at the time of writing, and we do not prove them here.

## Hall's theorem in Mathlib

Mathlib proves Hall's theorem in two forms. The first is for a family of finite sets `t : ι → Finset α`. The condition `#s ≤ #(s.biUnion t)` says that each subfamily `s` covers at least `#s` elements, and an injective `f` with `f x ∈ t x` is a system of distinct representatives. The second form is for a bipartite `SimpleGraph` and gives a perfect matching.

```lean
example {ι α : Type*} [DecidableEq α] (t : ι → Finset α) :
    (∀ s : Finset ι, #s ≤ #(s.biUnion t)) ↔
      ∃ f : ι → α, Function.Injective f ∧ ∀ x, f x ∈ t x :=
  Finset.all_card_le_biUnion_card_iff_exists_injective t

example {V : Type*} {G : SimpleGraph V} [G.LocallyFinite] {p₁ p₂ : Set V}
    (h₁ : G.IsBipartiteWith p₁ p₂) (h₂ : ∀ s : Set V, s.ncard ≤ (⋃ x ∈ s, G.neighborSet x).ncard) :
    ∃ M : G.Subgraph, M.IsPerfectMatching :=
  SimpleGraph.exists_isPerfectMatching_of_forall_ncard_le h₁ h₂
```

The first example is @prop:flw-hall with $U = \iota$, $W = \alpha$ and $N(\{x\}) =$ `t x`. Mathlib proves it by induction on the size of the family, not by flows. In the second example the condition asks $|N(X)| \ge |X|$ for all sets $X$ of vertices, on both sides, and the conclusion is a perfect matching.
