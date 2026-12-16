---
title: Complexity in Lean
---

## Problems and verifiers in Lean {#sec:npc-lean-link link=F4}

This section links the chapter to F4, and the rest of the book does not depend on it. A decision problem on binary strings is a predicate on lists of booleans. The listing defines `Problem` in this way and gives the palindromes of @ex:npc-palindromes as an example. A `DecidablePred` instance lets `decide` compute the answer, so Lean can evaluate it.

```lean
def Problem := List Bool → Prop

def Palindrome : Problem := fun w => w = w.reverse

instance : DecidablePred Palindrome := fun w => inferInstanceAs (Decidable (w = w.reverse))

#eval decide (Palindrome [true, false, false, true])
-- true
#eval ((List.range 16).filter fun n =>
    decide (Palindrome ((Nat.toDigits 2 n).map (· == '1')))).length
-- 7
```

The second evaluation writes $0, \dots, 15$ in binary and counts the palindromes among them: 0, 1, 11, 101, 111, 1001 and 1111.

The next listing builds a graph on five vertices with `SimpleGraph.fromRel`, which makes a relation symmetric and removes the loops. Two vertices are adjacent when their sum is odd, and 0 and 2 are also adjacent. The function `verifyClique` is @alg:npc-verify-clique for this graph: it tests the length, that the entries are distinct, and that all pairs are adjacent.

```lean
def G : SimpleGraph (Fin 5) :=
  SimpleGraph.fromRel fun i j => (i.val + j.val) % 2 = 1 ∨ (i.val = 0 ∧ j.val = 2)

instance : DecidableRel G.Adj := fun i j =>
  decidable_of_iff _ (SimpleGraph.fromRel_adj _ i j).symm

def verifyClique (k : ℕ) (c : List (Fin 5)) : Bool :=
  c.length == k && c.Nodup && c.all fun u => c.all fun v => u == v || decide (G.Adj u v)

#eval verifyClique 3 [0, 1, 2]
-- true
#eval verifyClique 3 [0, 1, 3]
-- false

theorem verifyClique_sound (k : ℕ) (c : List (Fin 5)) (h : verifyClique k c = true) :
    G.IsNClique k c.toFinset := by
  simp only [verifyClique, Bool.and_eq_true, beq_iff_eq, decide_eq_true_eq, List.all_eq_true,
    Bool.or_eq_true] at h
  obtain ⟨⟨hk, hd⟩, ha⟩ := h
  refine ⟨fun u hu v hv huv => ?_, by rw [List.toFinset_card_of_nodup hd, hk]⟩
  rcases ha u (by simpa using hu) v (by simpa using hv) with h | h
  · exact absurd h huv
  · exact h

example : ¬ ∃ s : Finset (Fin 5), G.IsNClique 4 s := by decide
```

The theorem `verifyClique_sound` proves that the verifier never accepts a false certificate: if it returns `true`, the entries form a clique of $k$ vertices in the sense of Mathlib's `SimpleGraph.IsNClique`. The last line asks `decide` to check all 32 subsets of the vertices, and it proves that the graph has no clique of 4 vertices. This is the search through all certificates of @thm:npc-np-in-exp, done by the kernel.

## Polynomial time and reductions in Mathlib

Mathlib has Turing machines in several forms. `Turing.TM0.Machine` is a one-tape machine close to @def:npc-turing-machine, and `Turing.TM2ComputableInPolyTime` says that a machine with several stacks computes a function within a polynomial bound on the length of the encoded input. Encodings of a type by strings over a finite alphabet are `Computability.Encoding`, formerly `Computability.FinEncoding`. The classes P and NP and the polynomial-time reductions are not yet in Mathlib. The listing defines the reductions of @def:npc-reduction on top of `TM2ComputableInPolyTime` and proves that every problem reduces to itself.

```lean
def PolyReducible (A B : Problem) : Prop :=
  ∃ f : List Bool → List Bool,
    Nonempty (Turing.TM2ComputableInPolyTime (fun w : List Bool => w) (fun w => w) f) ∧
    ∀ w, A w ↔ B (f w)

theorem PolyReducible.refl (A : Problem) : PolyReducible A A :=
  ⟨id, ⟨Turing.idComputableInPolyTime _⟩, fun _ => Iff.rfl⟩

example {p q r : ℕ → Prop} (h₁ : ManyOneReducible p q) (h₂ : ManyOneReducible q r) :
    ManyOneReducible p r :=
  h₁.trans h₂
```

The proof of `PolyReducible.refl` uses `Turing.idComputableInPolyTime`, Mathlib's machine for the identity. The proof of @thm:npc-reduction-transitive needs the composition of two machines, which is more work. Mathlib has it for the many-one reductions of computability theory, which allow any computable function: `ManyOneReducible.trans` composes them, as the last example shows.

The graph facts of @sec:npc-reductions are in Mathlib. `SimpleGraph.isClique_compl` is @prop:npc-independent-clique for sets of vertices, and `SimpleGraph.Walk.IsHamiltonianCycle` is the Hamiltonian cycle of @def:hamiltonian-cycle, as a closed walk.

```lean
example {V : Type} (H : SimpleGraph V) (s : Set V) : Hᶜ.IsClique s ↔ H.IsIndepSet s :=
  SimpleGraph.isClique_compl H

example {V : Type} [DecidableEq V] (H : SimpleGraph V) (a : V) (p : H.Walk a a) :
    p.IsHamiltonianCycle → p.IsCycle :=
  fun h => h.isCycle
```

With these pieces, a proof in Lean that a problem is in NP would give a verifier, a machine for it, and a bound on its steps. The machines make such proofs long, and Mathlib does not have them yet.
