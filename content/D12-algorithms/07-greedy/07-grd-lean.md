---
title: Matroids in Lean
---

## The axioms in Mathlib {#sec:grd-lean-link link=F4}

This section links the chapter to F4, and the rest of the book does not depend on it. Mathlib has a structure `Matroid α` on a type `α`. It has a ground set `M.E : Set α` and a predicate `M.Indep : Set α → Prop`, and `M.IsBase B` says that `B` is a base. The ground set may be infinite, so Mathlib states the exchange axiom with `Set.encard`, the size of a set as a number in $\mathbb{N} \cup \{\infty\}$. The listing states the facts of @def:grd-matroid and @def:grd-matroid-base, and each proof is one lemma of Mathlib.

```lean
example {α : Type*} (M : Matroid α) : M.Indep ∅ :=
  M.empty_indep

example {α : Type*} (M : Matroid α) {I J : Set α} (hJ : M.Indep J) (hIJ : I ⊆ J) :
    M.Indep I :=
  hJ.subset hIJ

example {α : Type*} (M : Matroid α) {I J : Set α} (hI : M.Indep I) (hJ : M.Indep J)
    (h : I.encard < J.encard) : ∃ e ∈ J \ I, M.Indep (insert e I) :=
  hI.exists_insert_of_encard_lt hJ h

example {α : Type*} (M : Matroid α) {I : Set α} (hI : M.Indep I) :
    ∃ B, M.IsBase B ∧ I ⊆ B :=
  hI.exists_isBase_superset

example {α : Type*} (M : Matroid α) {B₁ B₂ : Set α} (h₁ : M.IsBase B₁) (h₂ : M.IsBase B₂) :
    B₁.encard = B₂.encard :=
  h₁.encard_eq_encard_of_isBase h₂
```

The first three examples are the three properties of @def:grd-matroid. The lemma `Matroid.Indep.exists_insert_of_encard_lt` is the exchange axiom. The fourth example says that each independent set lies in a base, and the fifth that all bases have the same size. Mathlib does not define a matroid by these three properties. For an infinite ground set they are not enough, and `Matroid` asks for an axiom about maximal independent sets as well.

## A matroid from its independent sets

For a finite matroid, the three properties suffice. The function `IndepMatroid.ofFinset` builds a matroid from a predicate on finite sets and proofs of the three properties, and `.matroid` turns the result into a `Matroid`. The listing builds the uniform matroid $U_{k,n}$ on `Fin n`.

```lean
def uniform (k n : ℕ) : IndepMatroid (Fin n) :=
  IndepMatroid.ofFinset Set.univ (fun I => I.card ≤ k)
    (by simp)
    (fun _ _ hJ hIJ => (Finset.card_le_card hIJ).trans hJ)
    (fun I J _ hJ hlt => by
      obtain ⟨e, heJ, heI⟩ := Finset.exists_mem_notMem_of_card_lt_card hlt
      exact ⟨e, heJ, heI, by rw [Finset.card_insert_of_notMem heI]; omega⟩)
    (fun _ _ => Set.subset_univ _)

theorem uniform_indep {k n : ℕ} (I : Finset (Fin n)) : (uniform k n).Indep I ↔ I.card ≤ k :=
  IndepMatroid.ofFinset_indep _ _ _ _ _ _

example : (uniform 2 5).Indep (({1, 3} : Finset (Fin 5)) : Set (Fin 5)) :=
  (uniform_indep _).2 (by decide)

example : ¬ (uniform 2 5).Indep (({0, 1, 3} : Finset (Fin 5)) : Set (Fin 5)) := by
  rw [uniform_indep]; decide

#check (uniform 2 5).matroid
-- (uniform 2 5).matroid : Matroid (Fin 5)
```

The proof of the exchange axiom is the argument of @sec:grd-matroids. If $|I| < |J|$, the lemma `Finset.exists_mem_notMem_of_card_lt_card` gives an element $e \in J \setminus I$. Then $|I \cup \{e\}| = |I| + 1 \le |J| \le k$, and `omega` finishes the count. The set $\{1, 3\}$ is the base that the greedy algorithm finds for $U_{2,5}$ with the weights $3, 9, 1, 7, 5$. The definition `uniform` and the theorem `uniform_indep` are new, since Mathlib has no uniform matroid at the time of writing.

## Forests and a greedy schedule

Mathlib has trees and acyclic graphs for a `SimpleGraph`, but at the time of writing no graphic matroid. The first example below is the count of edges of a tree from D1. The function `schedule` is @alg:grd-interval-scheduling. It sorts the intervals by finish time with `List.mergeSort`, and a fold keeps each interval that starts at or after the last finish.

```lean
example {V : Type*} [Fintype V] (G : SimpleGraph V) [Fintype G.edgeSet] (h : G.IsTree) :
    G.edgeFinset.card + 1 = Fintype.card V :=
  h.card_edgeFinset

example {V : Type*} : (⊥ : SimpleGraph V).IsAcyclic :=
  SimpleGraph.isAcyclic_bot

def schedule (iv : List (ℕ × ℕ)) : List (ℕ × ℕ) :=
  ((iv.mergeSort (fun a b => a.2 ≤ b.2)).foldl
    (fun acc x => if acc.2 ≤ x.1 then (acc.1 ++ [x], x.2) else acc) ([], 0)).1

#eval schedule [(0, 4), (1, 3), (2, 7), (3, 5), (4, 8), (5, 7), (6, 10), (8, 11), (9, 13),
  (11, 14), (12, 17), (14, 16)]
-- [(1, 3), (3, 5), (5, 7), (8, 11), (11, 14), (14, 16)]
```

`SimpleGraph.IsAcyclic` says that the graph has no cycle, so its edge set is independent in the graphic matroid. The empty graph `⊥` is acyclic, as the empty set is independent. On the twelve intervals of @fig:grd-opening, `schedule` returns the six intervals of the figure. The function is new, and this is a computation, not a proof. The optimality of greedy, @thm:grd-interval-scheduling, @thm:grd-huffman and @thm:grd-rado-edmonds are not stated in Lean here.
