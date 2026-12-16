---
title: Sorting in Lean
---

## Sorted lists in Lean {#sec:srt-lean-link link=F4}

This section links the chapter to F4, and the rest of the book does not depend on it. Lean's library has insertion sort and merge sort on lists, with proofs that they are correct. A sort is correct when its result is sorted and is a permutation of its input, and Lean states both parts. The relation `l₁.Perm l₂` says that the list `l₁` is a permutation of `l₂`. The relation `l.Pairwise (· ≤ ·)` says that each entry of `l` is at most every later entry, and `l.SortedLE` says the same thing for merge sort.

```lean
#eval [5, 2, 4, 6, 1, 3].insertionSort (· ≤ ·)   -- [1, 2, 3, 4, 5, 6]
#eval [5, 2, 4, 6, 1, 3].mergeSort               -- [1, 2, 3, 4, 5, 6]

example (l : List ℕ) : (l.insertionSort (· ≤ ·)).Perm l :=
  List.perm_insertionSort _ l

example (l : List ℕ) : (l.insertionSort (· ≤ ·)).Pairwise (· ≤ ·) :=
  List.pairwise_insertionSort _ l

example (l : List ℕ) : l.mergeSort.Perm l :=
  List.mergeSort_perm l _

example (l : List ℕ) : l.mergeSort.SortedLE :=
  List.sortedLE_mergeSort
```

The names `List.perm_insertionSort`, `List.pairwise_insertionSort`, `List.mergeSort_perm` and `List.sortedLE_mergeSort` are the library theorems. They prove @prop:asy-insertion-correct and @thm:merge-sort-correct of D1 for lists of natural numbers. The function `List.mergeSort` takes the order as a Boolean function, with `≤` as the default. The library theorem `List.pair_sublist_mergeSort` says that it is stable: if `a` comes before `b` in the input and `a ≤ b`, then `a` comes before `b` in the result.

## Inversions

The library says nothing about the number of comparisons. We can define the number of inversions of @def:srt-inversion and prove a first fact about it ourselves:

```lean
def inversions : List ℕ → ℕ
  | [] => 0
  | x :: xs => (xs.filter (· < x)).length + inversions xs

#eval inversions [5, 2, 4, 6, 1, 3]   -- 9

theorem inversions_eq_zero (l : List ℕ) (h : l.Pairwise (· ≤ ·)) :
    inversions l = 0 := by
  induction l with
  | nil => rfl
  | cons x xs ih =>
    rw [List.pairwise_cons] at h
    have hf : xs.filter (· < x) = [] := by
      rw [List.filter_eq_nil_iff]
      intro y hy
      have := h.1 y hy
      simp only [decide_eq_true_eq, not_lt]
      exact this
    simp [inversions, hf, ih h.2]

#eval ((List.range 4).permutations.map inversions).sum   -- 72
```

The definition counts, for the head `x` of the list, the later entries that are less than `x`, and adds the count for the tail. The theorem says that a sorted list has no inversions. In the step, `List.pairwise_cons` splits the hypothesis into the fact that `x` is at most each later entry and the fact that the tail is sorted. So no later entry is less than `x`, and the filter gives the empty list. The last line adds the inversions of the $4! = 24$ permutations of $0, 1, 2, 3$. The sum 72 is $24 \cdot 4 \cdot 3/4$, as @prop:srt-insertion-inversions and its average predict. This line is a computation for one $n$, not a proof.

## Decision trees

The lower bound of @sec:srt-lower-bound rests on one fact about trees: a binary tree of height $h$ has at most $2^h$ leaves. We define binary trees as an inductive type and prove this fact. A sorting method for $n$ keys gives a tree with at least $n!$ leaves, so its height is at least $\log_2 n!$:

```lean
inductive DTree
  | leaf : DTree
  | node : DTree → DTree → DTree

namespace DTree

def leaves : DTree → ℕ
  | leaf => 1
  | node l r => l.leaves + r.leaves

def height : DTree → ℕ
  | leaf => 0
  | node l r => max l.height r.height + 1

theorem leaves_le (t : DTree) : t.leaves ≤ 2 ^ t.height := by
  induction t with
  | leaf => simp [leaves, height]
  | node l r ihl ihr =>
    have hl : 2 ^ l.height ≤ 2 ^ max l.height r.height :=
      Nat.pow_le_pow_right (by norm_num) (le_max_left _ _)
    have hr : 2 ^ r.height ≤ 2 ^ max l.height r.height :=
      Nat.pow_le_pow_right (by norm_num) (le_max_right _ _)
    simp only [leaves, height, pow_succ]
    omega

theorem factorial_le (t : DTree) (n : ℕ) (h : n.factorial ≤ t.leaves) :
    n.factorial ≤ 2 ^ t.height :=
  h.trans t.leaves_le

end DTree

example : ¬ (Nat.factorial 5 ≤ 2 ^ 6) := by decide

#eval (List.range 13).map fun n => Nat.clog 2 n.factorial
-- [0, 0, 1, 3, 5, 7, 10, 13, 16, 19, 22, 26, 29]
```

In the step of `leaves_le`, the two subtrees have at most $2^{h_l}$ and $2^{h_r}$ leaves, and both powers are at most $2^{\max(h_l, h_r)}$. The tactic `omega` then adds the two bounds. The `example` checks that 6 comparisons cannot sort 5 keys, since $5! = 120 > 64$. `Nat.clog 2 m` is $\lceil \log_2 m \rceil$, and the last line gives the lower bounds $\lceil \log_2 n! \rceil$ of @sec:srt-lower-bound for $n \le 12$.

The type `DTree` has no keys and no comparisons in it. To prove @thm:comparison-lower-bound in Lean, we would define a comparison method as a tree whose nodes hold pairs of positions, and prove that its leaves must give different answers for different permutations. The library does not state the bounds of this chapter on the numbers of comparisons, so a Lean proof of them would be new work. The functions `inversions` and `DTree` above are new too, and are not in the library.
