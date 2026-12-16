---
title: Cost in Lean
---

Lean does not know the word RAM, and Mathlib has no notion of the running time of a program. The usual way around this is to write the count of steps as a function next to the algorithm, and to prove facts about that function. This section does this for Euclid's algorithm and for the binary counter, and then checks the sum of the copies of the dynamic array. The listings compile with Lean 4.36.0 and Mathlib. The potential method and the bounds of this chapter are not in Mathlib.

## A step counter

The function `euclidSteps a b` counts the passes of the loop of @alg:euclid. It calls itself on $(b, a \bmod b)$, as the loop does. Lean accepts the recursion only with a measure that falls at each call, and this is the variant of @prop:amz-euclid-variant. The line `termination_by b` names the variant, and `decreasing_by` proves that $a \bmod b < b$ when $b \neq 0$.

```lean
/-- The number of passes of Euclid's loop on `(a, b)`. -/
def euclidSteps (a b : ℕ) : ℕ :=
  if h : b = 0 then 0 else 1 + euclidSteps b (a % b)
termination_by b
decreasing_by exact Nat.mod_lt a (Nat.pos_of_ne_zero h)

#eval euclidSteps 89 55   -- 9

theorem euclidSteps_le (a b : ℕ) : euclidSteps a b ≤ b := by
  induction b using Nat.strong_induction_on generalizing a with
  | _ b ih =>
    rw [euclidSteps]
    split_ifs with h
    · omega
    · have hr := Nat.mod_lt a (Nat.pos_of_ne_zero h)
      have := ih (a % b) hr b
      omega
```

The pair (89, 55) of consecutive Fibonacci numbers takes 9 passes. The theorem is the first bound of @prop:amz-euclid-variant, at most $b$ passes, proved by strong induction (@thm:strong-induction) on $b$. The tactic `rw [euclidSteps]` opens one step of the definition, and `split_ifs` gives the two cases $b = 0$ and $b \neq 0$. In the second case the induction hypothesis at $a \bmod b < b$ gives at most $a \bmod b$ passes after the first one, and `omega` adds 1. The bound $2 \lfloor \log_2 b \rfloor + 2$ needs @prop:div-euclid-halving and an induction over two passes at a time.

## The counter

The counter is a list of bits, lowest bit first. The function `incr` returns the new list and the number of flipped bits, and `run n` returns the bits after $n$ increments and the total number of flips.

```lean
/-- One increment of a binary counter, lowest bit first.
It returns the new bits and the number of bits flipped. -/
def incr : List Bool → List Bool × ℕ
  | [] => ([true], 1)
  | false :: bs => (true :: bs, 1)
  | true :: bs => (false :: (incr bs).1, (incr bs).2 + 1)

/-- The bits after `n` increments from zero, and the total number of flips. -/
def run : ℕ → List Bool × ℕ
  | 0 => ([], 0)
  | n + 1 => ((incr (run n).1).1, (run n).2 + (incr (run n).1).2)

#eval run 16   -- ([false, false, false, false, true], 31)

example : ∀ n < 65, (run n).2 + (run n).1.count true = 2 * n := by decide
```

The output says that 16 increments leave the bits 10000 and flip 31 bits, as in @fig:amz-counter. The last line is @thm:amz-counter in the form $\text{flips} + s(n) = 2n$, where `count true` is the number of ones $s(n)$. The tactic `decide` evaluates the statement for each $n < 65$ and so checks 65 cases. This is a test, not a proof for all $n$. A proof for all $n$ would follow the potential argument of @ex:amz-counter-potential, with the number of ones as $\Phi$.

## Logarithms and the copies of the array

Mathlib has two binary logarithms on the natural numbers. `Nat.log 2 n` is $\lfloor \log_2 n \rfloor$, and `Nat.clog 2 n` is $\lceil \log_2 n \rceil$. The proof of @thm:amz-dynamic-array adds the copies $1 + 2 + \dots + 2^j$ with $2^j \le n - 1$, and the next listing checks that this sum is less than $2n$.

```lean
/-- 1 + 2 + 4 + ⋯ + 2^(k-1) = 2^k - 1. -/
theorem sum_pow_two (k : ℕ) : ∑ j ∈ Finset.range k, 2 ^ j + 1 = 2 ^ k := by
  induction k with
  | zero => simp
  | succ k ih => rw [Finset.sum_range_succ, pow_succ]; omega

/-- The doubling array copies 2^j items for each 2^j ≤ n - 1: fewer than 2n in all. -/
theorem copies_lt (n : ℕ) (hn : 2 ≤ n) :
    ∑ j ∈ Finset.range (Nat.log 2 (n - 1) + 1), 2 ^ j < 2 * n := by
  have h1 : ∑ j ∈ Finset.range (Nat.log 2 (n - 1) + 1), 2 ^ j < 2 ^ (Nat.log 2 (n - 1) + 1) :=
    Nat.geomSum_lt le_rfl (fun k hk => Finset.mem_range.mp hk)
  have h2 : 2 ^ Nat.log 2 (n - 1) ≤ n - 1 := Nat.pow_log_le_self 2 (by omega)
  rw [pow_succ] at h1
  omega

example (n : ℕ) : n < 2 ^ (Nat.log 2 n + 1) := Nat.lt_pow_succ_log_self (by norm_num) n
example (n : ℕ) : n ≤ 2 ^ Nat.clog 2 n := Nat.le_pow_clog (by norm_num) n

#eval (Nat.log 2 1000, Nat.clog 2 1000)   -- (9, 10)
```

The first theorem is the geometric sum, by induction with `Finset.sum_range_succ`. The second does not use it. It takes the bound `Nat.geomSum_lt`, which says that a sum of distinct powers $2^j$ with $j < k$ is less than $2^k$, and the fact `Nat.pow_log_le_self` that $2^{\lfloor \log_2 m \rfloor} \le m$. Then `omega` finishes, since $2^{j+1} = 2 \cdot 2^j \le 2(n - 1)$ for the largest $j$. The two examples are the definitions of the floor and the ceiling in Mathlib's words, and the last line shows $2^9 \le 1000 \le 2^{10}$.
