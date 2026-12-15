---
title: Exercises
---

::: exercise exr:tac-ten-facts {level=1 lean=true}
Prove each fact of F1, Chapter 1 twice: once in tactic mode, and once as a term with no `by`.

```lean
example (p q : Prop) (hp : p) (hq : q) : q ∧ p := sorry
example (p q : Prop) (h : p ∧ q) : p := sorry
example (p q : Prop) (hp : p) : p ∨ q := sorry
example (p q : Prop) (h : p ∨ q) : q ∨ p := sorry
example (p q r : Prop) (h : p → q) (h' : q → r) : p → r := sorry
example (p q : Prop) (h : p → q) (hnq : ¬q) : ¬p := sorry
example (p : Prop) (hp : p) : ¬¬p := sorry
example (p q : Prop) : p ∧ q ↔ q ∧ p := sorry
example (P : ℕ → Prop) (h : ∀ n, P n) : P 5 := sorry
example (P Q : ℕ → Prop) (h : ∃ n, P n ∧ Q n) : ∃ n, Q n := sorry
```
:::

::: exercise exr:tac-read-state {level=1}
Here is a tactic state.

```text
case succ
k : ℕ
ih : 2 ∣ k * (k + 1)
⊢ 2 ∣ (k + 1) * (k + 1 + 1)
```

(a) Which tactic made this goal, and what was the statement? (b) What is the type of `ih`, and why is it there? (c) How many goals are there? (d) What does `exact ih` do here?
:::

::: exercise exr:tac-intro-apply {level=1 lean=true}
Prove each statement with `intro`, `apply` and `exact` only. Then print the term with `#print`, and match each part of it to a tactic.

```lean
theorem F4.ex_s (p q r : Prop) : (p → q → r) → (p → q) → p → r := sorry
theorem F4.ex_all (P Q : ℕ → Prop) (h : ∀ n, P n → Q n) (hP : ∀ n, P n) : ∀ n, Q n := sorry
theorem F4.ex_neg (p q : Prop) (h : p → ¬q) : q → ¬p := sorry
```
:::

::: exercise exr:tac-rcases {level=1 lean=true}
Prove each statement with one `obtain` and a few more tactics.

```lean
example (P Q : ℕ → Prop) (h : ∃ x, P x ∧ Q x) : ∃ x, Q x ∧ P x := sorry
example (p q r : Prop) (h : (p ∧ q) ∨ (p ∧ r)) : p := sorry
example (h : ∃ n : ℕ, 0 < n ∧ n < 1) : False := sorry
```
:::

::: exercise exr:tac-show-term {level=2 lean=true}
Put `show_term` in front of each tactic block, and read the term that it prints. For each, say which part of the term each tactic wrote.

```lean
example (p q : Prop) (h : p ∧ q) : q ∧ p := by
  obtain ⟨hp, hq⟩ := h
  exact ⟨hq, hp⟩
example (p q : Prop) (hq : q) : p → q := by
  intro _
  exact hq
example (p q : Prop) (h : p ∨ q) (hp : ¬p) : q := by
  rcases h with h1 | h2
  · exact absurd h1 hp
  · exact h2
example (n : ℕ) : n + 0 = n := by
  rfl
example (a b : ℕ) (h : a = b) : b = a := by
  rw [h]
```
:::

::: exercise exr:tac-calc {level=2 lean=true}
Prove each inequality with a `calc` chain. Give each step its own proof.

```lean
example (a b : ℝ) : (a + b) ^ 2 ≤ 2 * (a ^ 2 + b ^ 2) := sorry
example (a b : ℝ) (ha : 0 ≤ a) (h : a ≤ b) : a ^ 3 ≤ b ^ 3 := sorry
```
:::

::: exercise exr:tac-ext {level=2 lean=true}
Prove the statement of F1, Chapter 5 that the preimage of an intersection is the intersection of the preimages. Start with `ext x`, and use `constructor` and `rintro`.

```lean
example (f : ℕ → ℕ) (A B : Set ℕ) : f ⁻¹' (A ∩ B) = f ⁻¹' A ∩ f ⁻¹' B := sorry
```
:::

::: exercise exr:tac-rw-term {level=2 lean=true}
Prove the statement below with a term that uses `Eq.mpr` and `congrArg`, and no tactic. Then prove it with `rw [h]`, and compare your term with the term that `show_term` prints.

```lean
example (a b : ℕ) (h : a = b) : a * 2 = b * 2 := sorry
```
:::

::: exercise exr:tac-structure {level=2 lean=true}
The proof below is correct, but its structure is not visible. Rewrite it with focus dots. Then write it as a term with `match`.

```lean
example (p q r : Prop) (h : p ∧ (q ∨ r)) : (p ∧ q) ∨ (p ∧ r) := by
  obtain ⟨hp, hq | hr⟩ := h
  left
  exact ⟨hp, hq⟩
  right
  exact ⟨hp, hr⟩
```
:::

::: exercise exr:tac-term-or-tactic {level=2 lean=true}
Write the first proof in tactic mode and the second as a term. Which form is clearer for each, and why?

```lean
example (p q r : Prop) : (p ∧ q → r) → p → q → r :=
  fun h hp hq => h ⟨hp, hq⟩
example (P : ℕ → Prop) (h : ∀ n, P n → P (n + 1)) (h0 : P 0) : P 2 := by
  apply h
  apply h
  exact h0
```
:::

::: exercise exr:tac-push-neg {level=3 lean=true}
Prove with `by_contra` and `push Not`: a real number $x$ that is at most $y + \varepsilon$ for each $\varepsilon > 0$ is at most $y$. Write the proof on paper first, as in F1.

```lean
example (x y : ℝ) (h : ∀ ε > 0, x ≤ y + ε) : x ≤ y := sorry
```
:::

::: exercise exr:tac-odd-sum {level=3 lean=true}
Prove the formula of F1, Chapter 7 for the sum of the first $n$ odd numbers, by induction. Draw the tree of goals of your proof, as in @fig:tac-goal-tree.

```lean
theorem F4.odd_sum (n : ℕ) : ∑ i ∈ Finset.range n, (2 * i + 1) = n ^ 2 := sorry
```
:::

::: exercise exr:tac-bernoulli {level=3 lean=true}
Prove Bernoulli's inequality $1 + nx \le (1 + x)^n$ for $x \ge -1$ by induction on $n$. Write the step of induction as a `calc` chain.

```lean
theorem F4.bernoulli (x : ℝ) (hx : -1 ≤ x) (n : ℕ) : 1 + n * x ≤ (1 + x) ^ n := sorry
```
:::

::: exercise exr:tac-axioms {level=3 lean=true}
Run `#print axioms` on these five theorems of Lean and Mathlib. For each, say which axioms it uses, and give a reason why a proof of it needs them or not.

```lean
#print axioms Nat.mul_comm
#print axioms Finset.sum_range_succ
#print axioms Nat.exists_infinite_primes
#print axioms funext
#print axioms Set.ext
```
:::

::: exercise exr:tac-diaconescu {level=4 lean=true source=diaconescu1975}
Prove the excluded middle from the axioms of Lean, by Diaconescu's argument. Let `U x` be `x = True ∨ p` and `V x` be `x = False ∨ p`, for `x : Prop`. Both are true of some `x`, so `Classical.choose` picks a `u` with `U u` and a `v` with `V v`. (a) Show `u ≠ v ∨ p` from the two facts. (b) Show that `p` gives `U = V` by `funext` and `propext`, and so `u = v`. (c) Conclude `p ∨ ¬p`. Check with `#print axioms` that your proof uses the three axioms.

```lean
theorem F4.em' (p : Prop) : p ∨ ¬p := sorry
```
:::

::: exercise exr:tac-native-decide {level=4 lean=true source=demoura2021}
Prove `Nat.Prime 1000003` with `native_decide` and with `norm_num`, and compare the output of `#print axioms` for the two proofs. Then try `decide`. Explain what goes wrong with `decide`, and why the kernel cannot check the proof by `native_decide` itself. What must you trust to accept the proof by `native_decide`?
:::

::: exercise exr:tac-goal-engine {level=2 compute=true}
The engine of `examples/F4/goals` has the tactics `Intro`, `Apply`, `Split` and `Exact`. Add a tactic `Assumption` that closes the first goal with a hypothesis whose type is the target, and fails when there is none. Use it to prove $(p \times q) \to p \to p$, and check the term with `stlc.Check`. Why does the engine not need a proof that `Assumption` is correct?
:::
