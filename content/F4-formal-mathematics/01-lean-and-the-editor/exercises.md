---
title: Exercises
---

::: exercise exr:ide-first-run {level=1 lean=true}
Install Lean, VS Code and a project with Mathlib, as in @sec:ide-install, or open the web editor. Type the file below, put the cursor on each line, and write down what the infoview shows.

```lean
#eval 2 + 2
#eval 2 ^ 100
#check 2 ^ 100
#eval "Lean" ++ " " ++ "4"
```

Why is the answer to `2 ^ 100` exact, though it has 31 digits?
:::

::: exercise exr:ide-type-symbols {level=1 lean=true}
Type the three lines below with the abbreviations of @fig:ide-unicode. You need twelve symbols that are not on the keyboard. Look up the two Greek letters by a hover, or guess them from their names.

```lean
#check fun (f : ℝ → ℝ) (a : ℝ) ↦ ∀ ε > 0, ∃ δ > 0, ∀ x, |x - a| < δ → |f x - f a| < ε
#check ∀ s t : Set ℕ, s ∩ t ⊆ s ∪ t
#check fun (x : ℝ) ↦ x⁻¹
```

Then write the first line in words, as a statement about the function $f$ and the point $a$.
:::

::: exercise exr:ide-predict {level=1 lean=true}
Guess what each line prints. Then run the lines and compare.

```lean
#eval (7 : ℕ) / 2
#eval (7 : ℚ) / 2
#eval (7 : ℤ) % 3
#eval (-7 : ℤ) % 3
#eval (2 : ℕ) - 3 + 3
#check (1 : ℚ) < 2
```

For each line where your guess was wrong, say which rule of Lean you did not know.
:::

::: exercise exr:ide-goal-steps {level=1 lean=true}
Write down, on paper, the goal after each line of the proof below. Then type the proof and check each goal in the infoview.

```lean
example (a b c : ℕ) (h1 : a ∣ b) (h2 : b ∣ c) : a ∣ c := by
  obtain ⟨k, hk⟩ := h1
  obtain ⟨l, hl⟩ := h2
  use k * l
  rw [hl, hk]
  ring
```

In Mathlib, `a ∣ b` says that there is a `c` with `b = a * c`.
:::

::: exercise exr:ide-fix-five {level=2 lean=true}
Each file below has one error, and the message of Lean is under the line of dashes. Name the kind of error, and fix the file with the help of the message, before you run it.

1. A proof term.

   ```text
   example (a b : ℝ) (hab : a < b) : a ≤ b := hab
   ---
   Type mismatch
     hab
   has type
     a < b
   but is expected to have type
     a ≤ b
   ```

2. A lemma.

   ```text
   example (a b c : ℕ) : a * (b + c) = a * b + a * c := mul_add_distrib a b c
   ---
   Unknown identifier `mul_add_distrib`
   ```

3. A rewrite.

   ```text
   example (x : ℕ) (h : x + 0 = 5) : x = 5 := by
     rw [h]
   ---
   Tactic `rewrite` failed: Did not find an occurrence of the pattern
     x + 0
   in the target expression
     x = 5
   ```

4. Two goals.

   ```text
   example (p q : Prop) (hp : p) (hq : q) : q ∧ p := by
     constructor
     exact hq
   ---
   unsolved goals
   case right
   p q : Prop
   hp : p
   hq : q
   ⊢ p
   ```

5. A square.

   ```text
   example (x : ℝ) (hx : 2 ≤ x) : 4 ≤ x ^ 2 := by
     linarith
   ---
   linarith failed to find a contradiction
   x : ℝ
   hx : 2 ≤ x
   a✝ : x ^ 2 < 4
   ⊢ False
   failed
   ```
:::

::: exercise exr:ide-sorry-hunt {level=2 lean=true}
The file below has one `sorry`. Before you run it, say which theorems get a warning and which have `sorryAx` in the answer of `#print axioms`. Then run it, and replace the `sorry` by a proof.

```lean
theorem t1 (n : ℕ) : n ≤ n * n := by
  sorry

theorem t2 (n : ℕ) : n ≤ n * n + 1 := le_trans (t1 n) (Nat.le_succ _)

theorem t3 (n : ℕ) : 0 ≤ n := Nat.zero_le n

theorem t4 : 5 ≤ 5 * 5 + 1 := t2 5

#print axioms t2
#print axioms t3
#print axioms t4
```
:::

::: exercise exr:ide-bullets {level=2 lean=true}
The proof below is correct, but it is hard to see which line proves which part. Rewrite it with a dot `·` for each goal, so that the shape of the proof shows the three parts. Check that Lean still accepts it.

```lean
example (p q r : Prop) (hp : p) (hq : q) (hr : r) : p ∧ (q ∧ r) := by
  constructor
  exact hp
  constructor
  exact hq
  exact hr
```
:::

::: exercise exr:ide-mwe {level=2 lean=true}
The file below fails on its last line. Make a minimal working example of the failure: a file of at most four lines that shows the same kind of error, with no definition of your own. Then find a tactic of @sec:ide-errors that proves the statement.

```text
import Mathlib

def u (n : ℕ) : ℕ := 3 * n + 1

theorem u_pos (n : ℕ) : 0 < u n := by
  unfold u
  omega

theorem u_le_sq (n : ℕ) : u n ≤ u n ^ 2 := by
  linarith
```
:::

::: exercise exr:ide-read-docs {level=2 lean=true}
Run the three lines below, and write the statement of each lemma in words. Then find the first lemma in the documentation of Mathlib, and name the file where it is.

```lean
#check @Finset.sum_range_succ
#check @Nat.lt_two_pow_self
#check @Nat.lt_add_one_of_le
```
:::

::: exercise exr:ide-project {level=3 lean=true}
Make a Lake project of your own with Mathlib, at the version of this book: change `lakefile.toml` and `lean-toolchain` if they name another version, and run `lake update` and `lake exe cache get`. Add two files.

1. `MyProject/Odd.lean` holds the definition `oddSum` and the theorem `oddSum_eq` of @sec:ide-file.
2. `MyProject/OddUse.lean` imports `MyProject.Odd` and proves `oddSum 100 = 10000` with `oddSum_eq`, not by computation.

Import both files in `MyProject.lean`, and run `lake build`. What happens when `Odd.lean` also imports `MyProject.OddUse`?
:::

::: exercise exr:ide-twice-sum {level=3 lean=true}
Prove in Lean that twice the sum $0 + 1 + \dots + n$ is $n(n + 1)$. Use the proof of `oddSum_eq` as a model, and read the goal after each line.

```lean
example (n : ℕ) : 2 * ∑ i ∈ Finset.range (n + 1), i = n * (n + 1) := by
  sorry
```

Why is the statement written with the factor 2, and not as a division by 2?
:::

::: exercise exr:ide-source {level=3 lean=true}
Open the source of the lemma `Finset.sum_range_succ` from your project with a click on its name (with Ctrl or Cmd held). In which file of Mathlib is it? The line that the editor shows is about products, not sums. Read the line above it, and guess why. Which theorem comes right before it? Read the docstring at the top of the file, and say in one sentence what the file is about.
:::

::: exercise exr:ide-release-notes {level=4 source=demoura2021}
Lean has release notes for each version, in its language reference at `lean-lang.org`. Choose two versions of Lean a few months apart. Read the notes of each version between them, and list the changes that can break a file that worked before: a renamed name, a tactic that now behaves differently, an option that changed its default. For each change, say how a user finds out that a file is affected, and how the file is fixed. Why can a proof assistant not keep every old name and every old behaviour forever?
:::
