---
title: Number systems in Lean
---

This section builds a copy of the natural numbers in Lean, defines addition on it by recursion, and proves two rules of @sec:nat-arithmetic. Then it shows how Mathlib stores the rational numbers, and it states and proves the gap of @prop:rationals-gap. As in @sec:cardinality-in-lean, you can read the section without running Lean. All the listings were checked with Lean 4 and Mathlib.

## A Peano system as an inductive type

Lean has its own natural numbers, the type `ℕ` of @sec:induction-in-lean. To see the axioms at work, we make a copy of this type under a new name, and we use nothing that Lean knows about `ℕ`:

```lean
inductive MyNat where
  | zero : MyNat
  | succ (n : MyNat) : MyNat
  deriving Repr
```

The word `inductive` says that the elements of `MyNat` are exactly the ones that the two lines build: `zero`, and `succ n` for each element `n`. So the elements are `zero`, `succ zero`, `succ (succ zero)`, and so on. The line `deriving Repr` lets Lean print the elements.

The type `MyNat` with the start `zero` and the step `succ` is a Peano system (@def:peano-system), and Lean proves the three axioms from the definition. Two different constructors give different elements, so `succ n ≠ zero`: this is axiom 2. Each constructor is injective, and Lean names the lemma `MyNat.succ.inj`: this is axiom 1. And Lean makes an induction principle `MyNat.rec`, which the tactic `induction` uses: this is axiom 3. In Lean the axioms are not assumed. They come with the definition of the type.

## Definitions by recursion

The recursion theorem (@thm:recursion-theorem) is also built in. A function on `MyNat` may be defined by one line for `zero` and one line for `succ n` that uses the value at `n`. Here is addition, with the two rules of @eq:nq-add:

```lean
namespace MyNat

def add : MyNat → MyNat → MyNat
  | m, zero => m
  | m, succ n => succ (add m n)

def toNat : MyNat → Nat
  | zero => 0
  | succ n => toNat n + 1

#eval add (succ (succ zero)) (succ zero)
-- MyNat.succ (MyNat.succ (MyNat.succ (MyNat.zero)))
#eval toNat (add (succ (succ zero)) (succ zero))   -- 3
```

The line `namespace MyNat` puts the names that follow under `MyNat`, so that `add` is the full name `MyNat.add`, and it does not clash with Lean's own addition. The function `toNat` turns an element of `MyNat` into a usual number, so that we can read the result: $2 + 1 = 3$. Lean checks that each recursive call is on a smaller argument, here `n` instead of `succ n`. Then it turns the two lines into one use of `MyNat.rec`, which plays the role of the recursion theorem.

## Proofs by induction

The rules of @eq:nq-add hold by definition, so Lean proves them with `rfl`, which checks that both sides compute to the same thing. The rules of @lem:nq-add-left and @prop:nat-add-comm need induction:

```lean
theorem add_zero (m : MyNat) : add m zero = m := rfl

theorem add_succ (m n : MyNat) : add m (succ n) = succ (add m n) := rfl

theorem zero_add (n : MyNat) : add zero n = n := by
  induction n with
  | zero => rfl
  | succ k ih => rw [add_succ, ih]

theorem succ_add (m n : MyNat) : add (succ m) n = succ (add m n) := by
  induction n with
  | zero => rfl
  | succ k ih => rw [add_succ, ih, add_succ]

theorem add_comm (m n : MyNat) : add m n = add n m := by
  induction n with
  | zero => rw [add_zero, zero_add]
  | succ k ih => rw [add_succ, succ_add, ih]
```

Each proof is the proof of the text. The tactic `induction n with` splits the goal into the base case `zero` and the step `succ k`, where `ih` is the induction hypothesis for `k`. The tactic `rw` rewrites the goal with an equation, from left to right. In `zero_add`, the step has the goal `add zero (succ k) = succ k`. The rewrite with `add_succ` turns it into `succ (add zero k) = succ k`, and the rewrite with `ih : add zero k = k` turns it into `succ k = succ k`, which `rw` closes by itself. In `add_comm`, the step uses @eq:nq-add, part 2 of @lem:nq-add-left and the induction hypothesis, in the order of the proof of @prop:nat-add-comm.

Multiplication follows in the same way, with the rules of @eq:nq-mul:

```lean
def mul : MyNat → MyNat → MyNat
  | _, zero => zero
  | m, succ n => add (mul m n) m

theorem zero_mul (n : MyNat) : mul zero n = zero := by
  induction n with
  | zero => rfl
  | succ k ih =>
    show add (mul zero k) zero = zero
    rw [ih]
    rfl

end MyNat
```

The line `show` writes the goal in the form that the definition of `mul` gives, so that the rewrite with `ih` can find `mul zero k`. The exercises continue with associativity, the rule $s(m) \cdot n = mn + n$, and cancellation. The Natural Number Game proves all the rules of @sec:nat-arithmetic in this way, one level at a time [@buzzard2023].

## The rational numbers in Mathlib

Mathlib does not build `ℚ` as a quotient set. It uses @prop:nq-lowest-terms instead: a rational number is a structure with a numerator `num : ℤ`, a denominator `den : ℕ`, a proof that `den ≠ 0`, and a proof that `num` and `den` have no common factor. Each class of pairs of @def:rat-pair has exactly one such representative, so the two descriptions give the same numbers. The reduced form makes equality easy to test: two rationals are equal when their numerators and their denominators are equal. The price is that each operation must reduce its result:

```lean
#eval (1 : ℚ) / 3 + 1 / 6      -- 1 / 2
#eval ((6 : ℚ) / 8).num        -- 3
#eval ((6 : ℚ) / 8).den        -- 4

example : (2 : ℚ) / 4 = 1 / 2 := by norm_num
```

The tactic `norm_num` computes with numerals and proves the equation. Mathlib does build the real numbers as a quotient: a real number is a class of Cauchy sequences of rationals, as in @sec:reals-preview.

## The gap in Lean

Here is @prop:rationals-gap in Lean. The statement `IsLUB S b` says that `b` is a least upper bound of the set `S`. The first theorem is @thm:no-rational-square-two, taken from Mathlib's `irrational_sqrt_two`.

```lean
theorem no_rat_sq_two (q : ℚ) : q * q ≠ 2 := by
  intro h
  apply irrational_sqrt_two
  refine ⟨|q|, ?_⟩
  have h2 : (q : ℝ) * q = 2 := by exact_mod_cast h
  rw [Rat.cast_abs, ← Real.sqrt_mul_self_eq_abs, h2]

theorem rationals_gap : ¬ ∃ b : ℚ, IsLUB {q : ℚ | q * q < 2} b := by
  rintro ⟨b, hub, hlub⟩
  have h1 : (1 : ℚ) ≤ b := hub (show (1 : ℚ) * 1 < 2 by norm_num)
  have hb : 0 < b := by linarith
  rcases lt_trichotomy (b * b) 2 with h | h | h
  · -- b is in the set, and 4b/(b^2+2) is a larger element
    have hd : 0 < b * b + 2 := by positivity
    have hp : 4 * b / (b * b + 2) * (4 * b / (b * b + 2)) < 2 := by
      rw [div_mul_div_comm, div_lt_iff₀ (by positivity)]
      nlinarith [mul_pos (sub_pos.mpr h) (sub_pos.mpr h)]
    have hle := hub hp
    rw [div_le_iff₀ hd] at hle
    nlinarith [mul_pos hb (sub_pos.mpr h)]
  · exact no_rat_sq_two b h
  · -- (b^2+2)/(2b) is a smaller upper bound
    have hc0 : 0 < (b * b + 2) / (2 * b) := by positivity
    have hc2 : 2 < (b * b + 2) / (2 * b) * ((b * b + 2) / (2 * b)) := by
      rw [div_mul_div_comm, lt_div_iff₀ (by positivity)]
      nlinarith [mul_pos (sub_pos.mpr h) (sub_pos.mpr h)]
    have hc : (b * b + 2) / (2 * b) ∈ upperBounds {q : ℚ | q * q < 2} := by
      intro q hq
      simp only [Set.mem_ofPred_eq] at hq
      by_contra hqc
      push Not at hqc
      have := mul_lt_mul'' hqc hqc hc0.le hc0.le
      linarith
    have hbc := hlub hc
    rw [le_div_iff₀ (by positivity)] at hbc
    nlinarith
```

The proof `no_rat_sq_two` turns a rational $q$ with $q^2 = 2$ into the statement that $\sqrt2 = \lvert q \rvert$ is rational, which Mathlib refutes. The proof `rationals_gap` follows the proof of the text. It assumes a least upper bound `b`, with `hub` saying that `b` is an upper bound and `hlub` saying that it is the least one. Since $1$ is in the set, $b \geq 1 > 0$. The tactic `rcases lt_trichotomy` splits into the three cases $b^2 < 2$, $b^2 = 2$ and $b^2 > 2$.

- If $b^2 < 2$, the number $\frac{4b}{b^2 + 2}$ of part 2 is in the set, so it is at most $b$, and `nlinarith` finds the contradiction with $b^2 < 2$.
- The case $b^2 = 2$ is excluded by `no_rat_sq_two`.
- If $b^2 > 2$, the number $c = N(b) = \frac{b^2 + 2}{2b}$ of part 3 is an upper bound, so $b \leq c$ by `hlub`, and `nlinarith` finds the contradiction with $c < b$.

The tactics `positivity`, `linarith` and `nlinarith` prove the steps of algebra: `positivity` shows that an expression is positive, `linarith` combines linear inequalities, and `nlinarith` also multiplies the hypotheses together. The lemmas `div_lt_iff₀` and its relatives clear the denominators. The work that the text does by hand with @eq:nq-newton, the tactics do by search.

::: check chk:nq-lean
1. Which of the three Peano axioms does the lemma `MyNat.succ.inj` express?
2. In the proof `succ_add`, what is the goal in the step `succ k` before the first rewrite?
3. What does `#eval ((10 : ℚ) / (-4)).den` print, and why is it not $-4$?
:::
