---
title: Data structures in Lean
---

## Maps in Lean {#sec:dst-lean-link link=F4}

This section links the chapter to F4, and the rest of the book does not depend on it. Lean's standard library has a hash table and a balanced search tree, with lemmas about what their operations do. `Std.HashMap α β` is a dictionary from keys of type `α` to values of type `β`, stored in a hash table. `Std.TreeMap α β` is a dictionary stored in a balanced search tree, ordered by a comparison of the keys.

```lean
def ages : Std.HashMap String ℕ :=
  ((∅ : Std.HashMap String ℕ).insert "ada" 36).insert "alan" 41 |>.insert "ada" 37

#eval ages["ada"]?    -- some 37
#eval ages["kurt"]?   -- none
#eval ages.size       -- 2

example (m : Std.HashMap String ℕ) (a b : String) (v : ℕ) (h : a ≠ b) :
    (m.insert a v)[b]? = m[b]? := by
  rw [Std.HashMap.getElem?_insert]
  simp [h]

def years : Std.TreeMap ℕ String :=
  Std.TreeMap.ofList [(1962, "AVL"), (1972, "B-tree"), (1959, "Dijkstra"), (1978, "red-black")]

#eval years.toList
-- [(1959, "Dijkstra"), (1962, "AVL"), (1972, "B-tree"), (1978, "red-black")]
#eval years.minKey?   -- some 1959
```

The map `ages` gets three insertions, and the second insertion of `"ada"` replaces the value 36, as Insert of @def:dst-dictionary does. The lookup `m[k]?` is Search: it gives `some v` or `none`. The library lemma `Std.HashMap.getElem?_insert` says that `(m.insert k v)[a]?` is `some v` if `k == a`, and `m[a]?` otherwise. The `example` uses it for two different keys: an insertion does not change the value at another key. The tree map lists its pairs in the order of the keys, as @prop:dst-inorder predicts, and it finds the smallest key.

## Heaps

The library Batteries, which Mathlib uses, has a binary max-heap in an array and the binomial heaps of @sec:dst-priority-queues:

```lean
#eval #[5, 2, 8, 1, 9, 3].heapSort   -- #[1, 2, 3, 5, 8, 9]

def h1 : Batteries.BinaryHeap ℕ := #[5, 2, 8, 1, 9, 3].toBinaryHeap
#eval h1.max                -- some 9
#eval h1.popMax.max         -- some 8
#eval (h1.insert 11).max    -- some 11
#eval h1.size               -- 6

def b1 : Batteries.BinomialHeap ℕ (· ≤ ·) :=
  Batteries.BinomialHeap.ofList (· ≤ ·) [12, 7, 25, 15, 28, 33, 41]
def b2 : Batteries.BinomialHeap ℕ (· ≤ ·) :=
  Batteries.BinomialHeap.ofList (· ≤ ·) [18, 3, 37, 10, 8, 29]
#eval (b1.merge b2).head?   -- some 3
#eval (b1.merge b2).size    -- 13
#eval ((b1.merge b2).deleteMin.map fun p => p.2.head?)   -- some (some 7)
#eval (b1.merge b2).toList
-- [3, 7, 8, 10, 12, 15, 18, 25, 28, 29, 33, 37, 41]
```

`Array.heapSort` sorts an array with a heap. `Batteries.BinaryHeap` is a max-heap with `insert`, `max` and `popMax`, which removes the largest key. `Batteries.BinomialHeap` takes the order `le` as a parameter, so with `≤` it is a min-heap. The two heaps `b1` and `b2` hold the keys of @fig:dst-binomial-heap. `merge` is Union, `head?` is Min, and `deleteMin` is ExtractMin, which returns the smallest key and the rest of the heap. After the removal of 3, the smallest key is 7. These are computations on one input. Batteries has no type of binary heaps with DecreaseKey, and the library states no bounds on the steps of these operations.

## The Fibonacci bound of AVL trees

The proof of @thm:dst-avl-height has an arithmetic part, which we can check in Lean. The function `minAVL h` is the least size $N(h)$ of an AVL tree of height $h$, defined by the recurrence of @sec:dst-avl:

```lean
def minAVL : ℕ → ℕ
  | 0 => 1
  | 1 => 2
  | h + 2 => minAVL (h + 1) + minAVL h + 1

#eval (List.range 10).map minAVL   -- [1, 2, 4, 7, 12, 20, 33, 54, 88, 143]

theorem minAVL_add_one : ∀ h, minAVL h + 1 = Nat.fib (h + 3)
  | 0 => rfl
  | 1 => rfl
  | h + 2 => by
    have h1 : minAVL (h + 1) + 1 = Nat.fib (h + 4) := minAVL_add_one (h + 1)
    have h0 : minAVL h + 1 = Nat.fib (h + 3) := minAVL_add_one h
    have e : Nat.fib (h + 5) = Nat.fib (h + 3) + Nat.fib (h + 4) := Nat.fib_add_two
    show minAVL (h + 1) + minAVL h + 1 + 1 = Nat.fib (h + 5)
    omega

theorem gold_pow_le_fib : ∀ n, Real.goldenRatio ^ n ≤ Nat.fib (n + 2)
  | 0 => by simp
  | 1 => by
    have h3 : Nat.fib 3 = 2 := by decide
    rw [h3]
    have := Real.goldenRatio_lt_two
    simp only [pow_one, Nat.cast_ofNat]
    linarith
  | n + 2 => by
    have h1 : Real.goldenRatio ^ (n + 1) ≤ Nat.fib (n + 3) := gold_pow_le_fib (n + 1)
    have h0 : Real.goldenRatio ^ n ≤ Nat.fib (n + 2) := gold_pow_le_fib n
    have e : Nat.fib (n + 4) = Nat.fib (n + 2) + Nat.fib (n + 3) := Nat.fib_add_two
    have s : Real.goldenRatio ^ (n + 2) =
        Real.goldenRatio ^ (n + 1) + Real.goldenRatio ^ n := by
      rw [pow_add, Real.goldenRatio_sq]; ring
    show Real.goldenRatio ^ (n + 2) ≤ ((Nat.fib (n + 4) : ℕ) : ℝ)
    rw [e, s]
    push_cast
    linarith

theorem avl_size (h n : ℕ) (hn : minAVL h ≤ n) : Real.goldenRatio ^ (h + 1) ≤ n + 1 := by
  have a : Real.goldenRatio ^ (h + 1) ≤ Nat.fib (h + 3) := gold_pow_le_fib (h + 1)
  have b : (minAVL h : ℝ) + 1 = Nat.fib (h + 3) := by exact_mod_cast minAVL_add_one h
  have c : (minAVL h : ℝ) ≤ n := by exact_mod_cast hn
  linarith
```

The theorem `minAVL_add_one` is the first claim of @thm:dst-avl-height, $N(h) + 1 = F_{h+3}$. Its proof follows the recursion of `minAVL`. The two cases $h = 0$ and $h = 1$ hold by computation, and the step uses the theorem for $h + 1$ and $h$, the library lemma `Nat.fib_add_two`, $F_{k+2} = F_k + F_{k+1}$, and `omega` for the linear arithmetic. The theorem `gold_pow_le_fib` replaces Binet's formula by the bound $\phi^n \le F_{n+2}$. Its step uses `Real.goldenRatio_sq`, $\phi^2 = \phi + 1$, so that $\phi^{n+2} = \phi^{n+1} + \phi^n$, and adds the two bounds for $n + 1$ and $n$. The case $n = 1$ uses `Real.goldenRatio_lt_two`. The theorem `avl_size` puts the two together: a tree of height $h$ with $n \ge N(h)$ nodes has $\phi^{h+1} \le n + 1$, that is $h \le \log_\phi(n + 1) - 1 < 1.441 \log_2(n + 1)$.

The function `minAVL` and the three theorems are new and are not in the library. They prove only the arithmetic. Mathlib has no AVL trees, so the claim that a smallest AVL tree of height $h$ has $N(h)$ nodes is not stated in Lean. Neither are the bounds on the height of red-black trees, nor the bounds of hashing in @thm:dst-chaining, @thm:dst-universal and @thm:dst-open-addressing. A Lean proof of these would be new work.
