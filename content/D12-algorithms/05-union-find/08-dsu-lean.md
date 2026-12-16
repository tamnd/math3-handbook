---
title: Union-find in Lean
---

## Disjoint sets and Ackermann's function in Lean {#sec:dsu-lean-link link=F4}

This section links the chapter to F4, and the rest of the book does not depend on it. The library Batteries has a disjoint-set forest with union by rank and path compression, and Mathlib has a form of Ackermann's function. The listings below compile as one file with the header `import Mathlib` and `set_option autoImplicit false`, under Lean 4.36.0. The bounds $O(m \log^{*} n)$ and $O(m \, \alpha(n))$ are not in the libraries.

## The structure of Batteries

`Batteries.UnionFind` keeps an array of nodes, each with a parent and a rank. The structure also holds two proofs: each parent is an index of the array, and each rank is less than the rank of the parent. The second proof is property 1 of @prop:dsu-rank-properties. The operations have these types:

```lean
UnionFind.union : (self : UnionFind) → Fin self.size → Fin self.size → UnionFind
UnionFind.find : (self : UnionFind) → Fin self.size → (s : UnionFind) × { _root // s.size = self.size }
UnionFind.Equiv : UnionFind → ℕ → ℕ → Prop
```

The arguments of type `Fin self.size` are indices with a proof that they are in range. A find returns a new structure, the old one after path compression, together with the root. Lean has no mutable state here, so each operation returns the changed structure. The relation `Equiv u a b` says that `a` and `b` have the same root. It is the equivalence relation whose classes are the sets.

```lean
open Batteries

/-- Six sets {0}, {1}, ..., {5}. -/
def six : UnionFind := (List.replicate 6 ()).foldl (fun u _ => u.push) {}

/-- The unions of {0, 1}, {2, 3} and then {1, 3}. -/
def joined : UnionFind := ((six.union! 0 1).union! 2 3).union! 1 3

#eval (joined.rootD 0, joined.rootD 3, joined.rootD 4)          -- (3, 3, 4)
#eval ((joined.checkEquivD 0 3).2, (joined.checkEquivD 0 4).2)  -- (true, false)
#eval (joined.rank 0, joined.rank 1, joined.rank 2)             -- (0, 1, 0)

/-- After `union x y`, the elements `x` and `y` are equivalent. -/
example (u : UnionFind) (x y : Fin u.size) : (u.union x y).Equiv x y :=
  UnionFind.equiv_union.2 (Or.inr (Or.inl ⟨UnionFind.Equiv.rfl, UnionFind.Equiv.rfl⟩))

/-- Ranks grow from a node to its parent. -/
example (u : UnionFind) (i : ℕ) (h : u.parent i ≠ i) : u.rank i < u.rank (u.parent i) :=
  UnionFind.rank_lt h
```

`push` adds a new set of one element, and `union!` takes natural numbers and checks the range when it runs. The output shows that 0 and 3 have the root 3, and 4 is still in a set of its own. `rootD` follows the parents without a change, and `checkEquivD` compares two roots. The lemma `equiv_union` describes the relation after a union: `a` and `b` are equivalent when they were before, or when one was equivalent to `x` and the other to `y`.

## Ackermann's function

The next listing defines $A_k(j)$ as in @def:dsu-ackermann. The notation `f^[i]` is the $i$-th iterate of `f`. It proves the formulas for $A_1$ and $A_2$ of @prop:dsu-ackermann-values, and computes $\alpha(n)$ for the values of @sec:dsu-ackermann.

```lean
/-- Ackermann's function in the form of the chapter. -/
def A : ℕ → ℕ → ℕ
  | 0, j => j + 1
  | k + 1, j => (A k)^[j + 1] j

theorem A_zero : A 0 = Nat.succ := funext fun _ => rfl

theorem A_one (j : ℕ) : A 1 j = 2 * j + 1 := by
  rw [A, A_zero, Nat.succ_iterate]; omega

theorem A_one_iterate (i j : ℕ) : (A 1)^[i] j + 1 = 2 ^ i * (j + 1) := by
  induction i with
  | zero => simp
  | succ i ih => rw [Function.iterate_succ_apply', A_one, pow_succ, mul_comm (2 ^ i) 2, mul_assoc, ← ih]; ring

theorem A_two (j : ℕ) : A 2 j + 1 = 2 ^ (j + 1) * (j + 1) := by
  rw [A]; exact A_one_iterate (j + 1) j

#eval (List.range 4).map (fun k => A k 1)   -- [2, 3, 7, 2047]

/-- The inverse α(n), the least k with n ≤ A k 1; it gives 4 for all n ≤ A 4 1. -/
def alpha (n : ℕ) : ℕ := ((List.range 4).find? (fun k => n ≤ A k 1)).getD 4

#eval [1, 2, 3, 4, 7, 8, 2047, 2048].map alpha   -- [0, 0, 1, 2, 2, 3, 3, 4]
```

`Nat.succ_iterate` says that $j + 1$ applied $i$ times gives $j + i$. The proof of `A_one_iterate` is the induction of @prop:dsu-ackermann-values, with the identity $A_1^{(i)}(j) + 1 = 2^i(j + 1)$ that avoids subtraction. The function `alpha` does not compute $A_4(1)$, which no computer could hold.

## The function of Mathlib

Mathlib's `ack` has two arguments: `ack 0 n = n + 1`, `ack (m + 1) 0 = ack m 1` and `ack (m + 1) (n + 1) = ack m (ack (m + 1) n)`. Its rows grow like those of $A_k$, with other values.

```lean
#check (ack_three : ∀ n, ack 3 n = 2 ^ (n + 3) - 3)
#check (ack_strictMono_left : ∀ n, StrictMono fun m => ack m n)
#check (not_primrec₂_ack : ¬Primrec₂ ack)
#eval (ack 3 5, ack 4 0)   -- (253, 13)
```

`ack_three` gives the row 3 in closed form, and `ack_strictMono_left` says that each column grows strictly with the row, like property 2 of @prop:dsu-ackermann-values for $j \ge 1$. `not_primrec₂_ack` is the theorem of @sec:dsu-ackermann: `ack` is not a primitive recursive function of two arguments. Its proof in Mathlib shows that each primitive recursive function lies below some row of `ack`.
