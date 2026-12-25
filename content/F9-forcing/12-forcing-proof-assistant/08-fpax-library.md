---
title: A small library in Lean 4
---

You can check a piece of this volume yourself. This section has four short pieces of Lean 4 about posets, finite functions, Δ-systems and names. Together with the listings in the solutions they form one file. Lean 4 with Mathlib, version 4.36.0, accepted it, and `#print axioms` names only the three usual axioms of Lean for its theorems. After each piece there is a question for you, and @chk:fpax-library collects the four questions.

You can read the pieces without Lean. Look at the statements first. The lines after `by` are commands for the program, and one reads them slowly or not at all.

## Posets and generic filters

```lean
import Mathlib.Order.Ideal
import Mathlib.Order.Zorn
import Mathlib.Data.Set.Countable
import Mathlib.Data.Set.Pairwise.Lattice
import Mathlib.SetTheory.ZFC.Basic

namespace Forcing

section Posets

open Order OrderDual

variable {P : Type*} [Preorder P]

/-- Smaller conditions know more. -/
def IsDense (D : Set P) : Prop := ∀ p, ∃ d ∈ D, d ≤ p

structure IsFilter (G : Set P) : Prop where
  nonempty : G.Nonempty
  up : ∀ q ∈ G, ∀ r, q ≤ r → r ∈ G
  common : ∀ q ∈ G, ∀ r ∈ G, ∃ s ∈ G, s ≤ q ∧ s ≤ r

theorem exists_generic {ι : Type*} [Countable ι] (p : P) (D : ι → Set P)
    (hD : ∀ i, IsDense (D i)) :
    ∃ G : Set P, IsFilter G ∧ p ∈ G ∧ ∀ i, ∃ d ∈ D i, d ∈ G := by
  have := Encodable.ofCountable ι
  let C (i : ι) : Cofinal Pᵒᵈ := ⟨ofDual ⁻¹' D i, fun q => hD i (ofDual q)⟩
  let I := idealOfCofinals (toDual p) C
  have hp : toDual p ∈ I := mem_idealOfCofinals _ C
  refine ⟨toDual ⁻¹' I, ⟨⟨p, hp⟩, ?_, ?_⟩, hp, ?_⟩
  · exact fun q hq r hqr => I.lower (toDual_le_toDual.2 hqr) hq
  · exact fun q hq r hr => I.directed (toDual q) hq (toDual r) hr
  · exact fun i => cofinal_meets_idealOfCofinals _ C i

end Posets
```

This is @lem:fpos-rasiowa-sikorski. The family of dense sets has a countable index type `ι`, and `p` is in the filter. The countable model of @cor:fpos-generic-exists enters only through this hypothesis. Mathlib has the lemma in the language of ideals, where larger elements know more, so the proof turns the order around with `toDual`.

*Your turn.* Two dense sets need not meet. Prove in Lean that `D ∩ E` is dense if `D` and `E` are dense and `D` is open, that is, closed under stronger conditions.

## Finite partial functions

A condition is a finite set of pairs that is a function. Mathlib's `Finset` makes "finite" a part of the type.

```lean
structure Fn (I J : Type*) where
  graph : Finset (I × J)
  func : ∀ i j k, (i, j) ∈ graph → (i, k) ∈ graph → j = k

namespace Fn

variable {I J : Type*}

instance : Preorder (Fn I J) where
  le q p := p.graph ⊆ q.graph
  le_refl _ := Finset.Subset.refl _
  le_trans _ _ _ h₁ h₂ := Finset.Subset.trans h₂ h₁

open Classical in
/-- The condition `p` with one more pair `(i, j)`, for a new `i`. -/
noncomputable def add (p : Fn I J) (i : I) (j : J) (h : ∀ k, (i, k) ∉ p.graph) : Fn I J where
  graph := insert (i, j) p.graph
  func a b c hb hc := by
    simp only [Finset.mem_insert, Prod.mk.injEq] at hb hc
    rcases hb with ⟨rfl, rfl⟩ | hb <;> rcases hc with ⟨h', rfl⟩ | hc
    · rfl
    · exact absurd hc (h c)
    · exact absurd (h' ▸ hb) (h b)
    · exact p.func a b c hb hc

theorem mem_add (p : Fn I J) (i : I) (j : J) (h) : (i, j) ∈ (p.add i j h).graph := by
  simp [add]

open Classical in
theorem add_le (p : Fn I J) (i : I) (j : J) (h) : p.add i j h ≤ p :=
  Finset.subset_insert _ _

theorem dense_dom [Nonempty J] (i : I) :
    IsDense {p : Fn I J | ∃ j, (i, j) ∈ p.graph} := by
  intro p
  by_cases h : ∃ j, (i, j) ∈ p.graph
  · exact ⟨p, h, le_refl p⟩
  · obtain ⟨j⟩ := ‹Nonempty J›
    exact ⟨p.add i j (not_exists.1 h), ⟨j, mem_add ..⟩, add_le ..⟩

end Fn
```

The definition `add` contains a proof, because a condition does: with one more pair it must still be a function. The four lines with a dot are the four cases, "both pairs new", "one new" twice and "both old". On paper this is the half sentence "since $i \notin \operatorname{dom}(p)$". The last theorem is the density of @prop:fpos-generic-function. If $I$ is countable, then `exists_generic` gives a filter that meets all these sets, so its union is a function from all of $I$ to $J$.

*Your turn.* Let $I$ be infinite, let $J$ have two elements, and let $g: I \to J$ be a function. Prove that the conditions that differ from $g$ at some place are dense.

## Δ-systems

The statement `delta_system` stands in @ex:fpax-three-languages. Its proof in Lean has 60 lines, and you find them in the solutions. The steps are those of a proof on paper. Some $n$ is the size of uncountably many members, so we can suppose that all members have $n$ elements. Then we use induction on $n$.

1. Some point $x$ is in uncountably many members. Take these members, and remove $x$ from each. The hypothesis for $n - 1$ gives a Δ-system with a root $R$. Put $x$ back. The new root is $R \cup \{x\}$.
2. Each point is in countably many members only. By Zorn's lemma there is a maximal family $D$ of pairwise disjoint members. If $D$ were countable, then only countably many members would meet a member of $D$. So some member would be disjoint from all of them, and $D$ would not be maximal. So $D$ is uncountable, with the root $\emptyset$.

Here is the start of case 2 in Lean. The hypothesis `h` says that each point is in countably many members.

```lean
      obtain ⟨D, hD⟩ := zorn_subset {D | D ⊆ F ∧ D.PairwiseDisjoint id} fun c hc hch =>
        ⟨⋃₀ c, ⟨Set.sUnion_subset fun s hs => (hc hs).1,
          (Set.pairwiseDisjoint_sUnion hch.directedOn).2 fun s hs => (hc hs).2⟩,
          fun s => Set.subset_sUnion_of_mem⟩
```

On paper one writes "by Zorn's lemma". Here the union of a chain appears, with its two properties: it is a subfamily of `F`, and its members are pairwise disjoint.

*Your turn.* Use `delta_system` to show that an uncountable family of finite sets has three different members $A, B, C$ with $A \cap B = A \cap C$.

## Names and their values

The last piece computes. A name has finitely many entries, and `G` tells which conditions are in the filter.

```lean
/-- A name with finitely many entries `(name i, cond i)`. -/
inductive Name (P : Type) : Type
  | mk (n : ℕ) (name : Fin n → Name P) (cond : Fin n → P)

namespace Name

variable {P : Type}

noncomputable def value (G : P → Bool) : Name P → ZFSet.{0}
  | mk _ s p => ZFSet.range fun i : {i // G (p i)} => (s i.1).value G

def same (G : P → Bool) : Name P → Name P → Bool
  | mk _ s p, mk _ t q =>
    decide ((∀ i, G (p i) → ∃ j, G (q j) ∧ (s i).same G (t j)) ∧
      ∀ j, G (q j) → ∃ i, G (p i) ∧ (s i).same G (t j))

theorem same_iff (G : P → Bool) : ∀ σ τ : Name P, σ.same G τ ↔ σ.value G = τ.value G
  | mk _ s p, mk _ t q => by
    simp only [same, value, decide_eq_true_eq, same_iff G (s _) (t _)]
    constructor
    · rintro ⟨h₁, h₂⟩
      ext z
      simp only [ZFSet.mem_range, Subtype.exists]
      constructor
      · rintro ⟨i, hi, rfl⟩
        obtain ⟨j, hj, e⟩ := h₁ i hi
        exact ⟨j, hj, e.symm⟩
      · rintro ⟨j, hj, rfl⟩
        obtain ⟨i, hi, e⟩ := h₂ j hj
        exact ⟨i, hi, e⟩
    · intro h
      simp only [ZFSet.ext_iff, ZFSet.mem_range, Subtype.exists] at h
      refine ⟨fun i hi => ?_, fun j hj => ?_⟩
      · obtain ⟨j, hj, e⟩ := (h _).1 ⟨i, hi, fun _ => .rfl⟩
        exact ⟨j, hj, ZFSet.ext fun z => (e z).symm⟩
      · obtain ⟨i, hi, e⟩ := (h _).2 ⟨j, hj, fun _ => .rfl⟩
        exact ⟨i, hi, ZFSet.ext e⟩

end Name

inductive Cond
  | one | a | b

def Ga : Cond → Bool
  | .b => false
  | _ => true

def zero : Name Cond := ⟨0, Fin.elim0, Fin.elim0⟩

def ofConds {n : ℕ} (p : Fin n → Cond) : Name Cond := ⟨n, fun _ => zero, p⟩

example : (ofConds ![.a, .b]).value Ga = (ofConds ![.one]).value Ga :=
  (Name.same_iff _ _ _).1 (by decide)
```

The definition `value` is that of @def:fnam-value, and its result is a set of Section 12.2. Such a set cannot be printed. The function `same` gives `true` or `false`, and `same_iff` proves that its answer is right. So the last lines prove an equation between sets by a calculation. The poset is that of Section 5.1, the filter contains the conditions $\mathbb{1}$ and $a$, and the names are $\{(\emptyset, a), (\emptyset, b)\}$ and $\{(\emptyset, \mathbb{1})\}$.

*Your turn.* Write a function `isIn` for $\sigma \in \tau$, and prove that it is right.

::: check chk:fpax-library
1. Prove `IsDense (D ∩ E)` for an open `D`. On paper first: from $p$ go to $d \in D$, and then where?
2. Prove that the conditions that differ from `g` are dense.
3. Find the three members `A`, `B` and `C`.
4. Write `isIn`, and prove the statement `isIn_iff`.
:::
