---
title: Recurrences in Lean
---

## Fibonacci numbers in Mathlib {#sec:dyp-lean-link link=F4}

This section links the chapter to F4, and the rest of the book does not depend on it. Mathlib defines `Nat.fib` by a loop that passes a pair of numbers, much as `FibTable` does, and proves the recurrence `Nat.fib_add_two`. The listing writes the pair version again as `fibPair` and proves that it computes `Nat.fib`. The proof is an induction on $n$, and the step is the recurrence.

```lean
def fibPair : ℕ → ℕ × ℕ
  | 0 => (0, 1)
  | n + 1 => ((fibPair n).2, (fibPair n).1 + (fibPair n).2)

def fastFib (n : ℕ) : ℕ := (fibPair n).1

theorem fibPair_eq (n : ℕ) : fibPair n = (Nat.fib n, Nat.fib (n + 1)) := by
  induction n with
  | zero => simp [fibPair]
  | succ n ih => simp [fibPair, ih, Nat.fib_add_two]

theorem fastFib_eq (n : ℕ) : fastFib n = Nat.fib n := by
  simp [fastFib, fibPair_eq]

#eval fastFib 90
-- 2880067194370816120
```

The theorem `fibPair_eq` is the invariant of the loop in @sec:dyp-subproblems: after $n$ steps the pair holds $(F_n, F_{n+1})$. Each call of `fibPair` in the second line has the same argument $n$. The compiled code evaluates the pair once for each $n$, so `#eval fastFib 90` returns at once.

## Pascal's triangle and the Catalan numbers

A row of Pascal's triangle is a table computed from the row above it. The function `pascalRow` adds the row to itself shifted by one place. The first example checks row 6 against `Nat.choose` by `decide`. The second is the recurrence `Nat.choose_succ_succ`, which is the rule that fills this table. The third is the recurrence `catalan_succ` of the Catalan numbers, which counts the orders of a matrix chain in @sec:dyp-chains.

```lean
def pascalRow : ℕ → List ℕ
  | 0 => [1]
  | n + 1 => List.zipWith (· + ·) (0 :: pascalRow n) (pascalRow n ++ [0])

#eval pascalRow 6
-- [1, 6, 15, 20, 15, 6, 1]

example : pascalRow 6 = (List.range 7).map (Nat.choose 6) := by decide

example (n k : ℕ) : (n + 1).choose (k + 1) = n.choose k + n.choose (k + 1) :=
  Nat.choose_succ_succ n k

example (n : ℕ) : catalan (n + 1) = ∑ i : Fin n.succ, catalan i * catalan (n - i) :=
  catalan_succ n

#eval (List.range 8).map catalan
-- [1, 1, 2, 5, 14, 42, 132, 429]
```

## Common subsequences by brute force

The definition `lcsLength` follows @def:dyp-lcs directly. It lists all $2^m$ subsequences of `xs` with `List.sublists`, keeps those that are subsequences of `ys`, and takes the largest length. This is the exponential search that @thm:dyp-lcs avoids, but for words of length 7 it is enough to check the example of @fig:dyp-lcs-table.

```lean
def lcsLength (xs ys : List Char) : ℕ :=
  ((xs.sublists.filter (fun s => decide (s.Sublist ys))).map List.length).foldr max 0

def x : List Char := ['A', 'L', 'G', 'E', 'B', 'R', 'A']
def y : List Char := ['L', 'I', 'B', 'R', 'A', 'R', 'Y']

#eval lcsLength x y
-- 4

example : ['L', 'B', 'R', 'A'].Sublist x ∧ ['L', 'B', 'R', 'A'].Sublist y := by decide

example : ∀ s ∈ x.sublists, s.Sublist y → s.length ≤ 4 := by decide +kernel

example (s : List Char) : s ∈ x.sublists ↔ s.Sublist x := List.mem_sublists
```

Mathlib writes `List.Sublist s x` for "$s$ is a subsequence of $x$", and `List.mem_sublists` says that `x.sublists` lists exactly these. The first example shows that LBRA is common to ALGEBRA and LIBRARY. The second checks all 128 subsequences of ALGEBRA and shows that none longer than 4 is a subsequence of LIBRARY. So $\operatorname{lcs}(\text{ALGEBRA}, \text{LIBRARY}) = 4$, as in @fig:dyp-lcs-table. The option `decide +kernel` lets the kernel evaluate the decision procedure directly, which is faster for this search.
