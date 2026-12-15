---
title: Solutions
---

## Answers to the checks

::: answer chk:ide-install
1. `elan` is the bottom layer itself. `lake build` runs Lake from the toolchain, and it checks your project against Mathlib, so it uses all four layers. `lean --version` runs the toolchain that elan chose, and prints its version.
2. Close the file and open the folder of the project (the folder with `lakefile.toml`) with "Open Folder". Then open `Basic.lean` from the list of files of the folder.
3. For example: choose the version of Lean and Mathlib, keep a project of many files that import each other and build it with `lake build`, and work without a connection to the internet.
:::

::: answer chk:ide-file
1. `#eval (3 : ℕ) - 5 + 5` prints `5`, since in `ℕ` the difference $3 - 5$ is $0$. `#eval (3 : ℤ) - 5 + 5` prints `3`.
2. `def` and `theorem` add a name. `example` checks a statement and its proof but adds no name. `#check`, `#eval` and `#print` only ask a question.
3. `\forall x \in s, x \le 3`, with a space after each abbreviation. The editor turns it into `∀ x ∈ s, x ≤ 3`.
:::

::: answer chk:ide-infoview
1. The variables are `x` and `y`, of type `ℝ`. The hypotheses are `hx` and `hxy`. The target is `0 < y`.
2. The hypothesis `hm` said that there is a number `r` with `m = r + r`. After `obtain`, the context has such a number, `a`, and the equation `ha`. These say all that `hm` said, in a form that `rw` can use.
3. Two goals. Lean reads `p ∧ q ∧ r` as `p ∧ (q ∧ r)`, so the targets are `p` and `q ∧ r`. A second `constructor` on the second goal splits it again.
:::

::: answer chk:ide-errors
1. (i) A type mismatch: `Nat.le_refl 3` proves `3 ≤ 3`, and `2 ≤ 3` is expected. (ii) An unknown identifier, `add_zeroo`; the name is `add_zero`. (iii) Unsolved goals: `left` leaves the goal `p`, and nothing proves it. Add `exact hp` after `left`.
2. Line 12, the first error. A later error can be a result of it, and it can go away when line 12 is fixed.
3. The proof of `main` uses, directly or through other theorems, a declaration that contains `sorry`. Run `#print axioms` on the theorems that `main` uses, and follow the ones that list `sorryAx`, down to the declaration that has the warning. A search of the files of the project for the word `sorry` also finds it.
:::

::: answer chk:ide-project
1. Change the tag `rev` in `lakefile.toml`, and the toolchain in `lean-toolchain`. After `lake update`, Lake writes a new `lake-manifest.json`.
2. `import MyProject.Sets.Basic`.
3. The command `lake exe cache get`, which downloads the compiled files of Mathlib.
:::

::: answer chk:ide-help
1. The documentation shows the newest Mathlib. The lemma can be newer than the version of your project, or it can have a new name that your version does not have yet. (A third reason: the name of the site is in a namespace, and you wrote it without the namespace.)
2. `#help tactic linarith`. The hover over the word `linarith` shows the same docstring.
3. Copy the definition into the example, or replace it with a definition of Mathlib that shows the same problem. The example must work in an empty file with `import Mathlib` and nothing else.
:::

## Solutions

::: hint exr:ide-first-run
Lean computes with natural numbers of any size.
:::

::: solution exr:ide-first-run
The infoview shows the four answers below, one for each line.

```text
4
1267650600228229401496703205376
2 ^ 100 : ℕ
"Lean 4"
```

The number `2 ^ 100` has the type `ℕ`, and Lean stores a natural number with as many digits as it needs. So `#eval` computes the exact value, not a value rounded to a fixed number of digits as a calculator does. The `#check` line gives the type and does not compute. The last line joins three strings.
:::

::: hint exr:ide-type-symbols
The two Greek letters are `\e` (or `\epsilon`) and `\de` (or `\delta`). The inverse `⁻¹` is `\-1`.
:::

::: solution exr:ide-type-symbols
The twelve symbols are `→` (`\to`), `ℝ` (`\R`), `↦` (`\mapsto`), `∀` (`\forall`), `ε` (`\e`), `∃` (`\exists`), `δ` (`\de`), `ℕ` (`\N`), `∩` (`\cap`), `⊆` (`\sub`), `∪` (`\cup`) and `⁻¹` (`\-1`). Lean prints the types of the three lines as below.

```text
fun f a => ∀ ε > 0, ∃ δ > 0, ∀ (x : ℝ), |x - a| < δ → |f x - f a| < ε : (ℝ → ℝ) → ℝ → Prop
∀ (s t : Set ℕ), s ∩ t ⊆ s ∪ t : Prop
fun x => x⁻¹ : ℝ → ℝ
```

The first line, in words: for every $\varepsilon > 0$ there is a $\delta > 0$ such that each $x$ with $|x - a| < \delta$ has $|f(x) - f(a)| < \varepsilon$. This is the statement that $f$ is continuous at $a$. The `#check` gives the type of the function that takes $f$ and $a$ to this statement: a function to `Prop`.
:::

::: solution exr:ide-predict
Lean prints the lines below.

```text
3
7 / 2
1
2
3
1 < 2 : Prop
```

Division in `ℕ` rounds down, so $7 / 2 = 3$. In `ℚ` it is exact, and Lean prints the fraction $7/2$ as `7 / 2`. The sign `%` is the remainder, and in `ℤ` the remainder is never negative: $-7 = 3 \cdot (-3) + 2$. In `ℕ`, $2 - 3 = 0$, so the fifth line is $0 + 3 = 3$. The last line is a statement, so its type is `Prop`.
:::

::: solution exr:ide-goal-steps
The goals change as follows.

1. Before the first line, the context is `a b c : ℕ`, `h1 : a ∣ b` and `h2 : b ∣ c`, and the target is `a ∣ c`.
2. The first `obtain` puts `k : ℕ` and `hk : b = a * k` in place of `h1`.
3. The second `obtain` puts `l : ℕ` and `hl : c = b * l` in place of `h2`.
4. After `use k * l`, the target is `c = a * (k * l)`, and the goal has the name `case h`.
5. After `rw [hl, hk]`, the target is `a * k * l = a * (k * l)`. Then `ring` closes it, and no goal is left.
:::

::: hint exr:ide-fix-five
In 3, the hypothesis is the part that must change. In 5, the tactic is too weak for a square.
:::

::: solution exr:ide-fix-five
1. A type mismatch: `hab` proves `a < b`, and `a ≤ b` is expected. Use `hab.le`.
2. An unknown identifier: the lemma is `mul_add`.
3. A failed tactic: the target `x = 5` has no `x + 0`, which `rw [h]` looks for. Simplify `h` first: `rw [add_zero] at h` turns it into `x = 5`.
4. Unsolved goals: `constructor` made two goals, and `exact hq` closed only the first. Prove the second with `exact hp`.
5. A failed tactic: `linarith` uses only linear facts, and it cannot use $x \geq 2$ to bound $x^2$. The claim is true. The tactic `nlinarith` multiplies hypotheses with each other, and with $(x - 2)(x - 2) \geq 0$ it finds the proof.

```lean
example (a b : ℝ) (hab : a < b) : a ≤ b := hab.le

example (a b c : ℕ) : a * (b + c) = a * b + a * c := mul_add a b c

example (x : ℕ) (h : x + 0 = 5) : x = 5 := by
  rw [add_zero] at h
  exact h

example (p q : Prop) (hp : p) (hq : q) : q ∧ p := by
  constructor
  · exact hq
  · exact hp

example (x : ℝ) (hx : 2 ≤ x) : 4 ≤ x ^ 2 := by
  nlinarith
```
:::

::: solution exr:ide-sorry-hunt
Only `t1` gets a warning, since only `t1` contains the word `sorry`. The theorem `t2` uses `t1`, and `t4` uses `t2`, so both depend on `sorryAx`. The theorem `t3` does not, and its proof uses no axiom at all.

```text
warning: declaration uses `sorry`
't2' depends on axioms: [sorryAx]
't3' does not depend on any axioms
't4' depends on axioms: [sorryAx]
```

Mathlib has the lemma `Nat.le_mul_self`, which `exact?` finds. With it, no `sorryAx` is left.

```lean
theorem t1' (n : ℕ) : n ≤ n * n := Nat.le_mul_self n
```
:::

::: solution exr:ide-bullets
Each `constructor` makes two goals, and each goal gets a dot. The second dot holds the second `constructor` and its two goals, one level deeper.

```lean
example (p q r : Prop) (hp : p) (hq : q) (hr : r) : p ∧ (q ∧ r) := by
  constructor
  · exact hp
  · constructor
    · exact hq
    · exact hr
```
:::

::: solution exr:ide-mwe
The definition `u` and the theorem `u_pos` play no part in the failure. The failure is that `linarith` cannot prove $y \leq y^2$ for a natural number $y$, and `u n` is such a number. So a file of three lines shows the same error with no definition of its own.

The file has the line `import Mathlib`, and under it `example (x : ℕ) : x ≤ x ^ 2 := by linarith`. The message is below.

```text
linarith failed to find a contradiction
x : ℕ
a✝ : x ^ 2 < x
⊢ False
failed
```

The tactic `nlinarith` of @pit:ide-false-claim proves it, and so does the lemma `Nat.le_self_pow`, which says that $a \leq a^n$ for $n \neq 0$.

```lean
example (x : ℕ) : x ≤ x ^ 2 := by
  nlinarith

example (x : ℕ) : x ≤ x ^ 2 := Nat.le_self_pow two_ne_zero x
```
:::

::: solution exr:ide-read-docs
Lean prints the three statements below.

```text
@Finset.sum_range_succ : ∀ {M : Type u_1} [inst : AddCommMonoid M] (f : ℕ → M) (n : ℕ),
  ∑ x ∈ Finset.range (n + 1), f x = ∑ x ∈ Finset.range n, f x + f n
@Nat.lt_two_pow_self : ∀ {n : ℕ}, n < 2 ^ n
@Nat.lt_add_one_of_le : ∀ {n m : ℕ}, n ≤ m → n < m + 1
```

In words: the sum of $f(x)$ over $x$ in $\{0, \dots, n\}$ is the sum over $\{0, \dots, n - 1\}$ plus $f(n)$. Each natural number $n$ is less than $2^n$. If $a \leq b$, then $a < b + 1$. The first lemma is in the module `Mathlib.Algebra.BigOperators.Group.Finset.Basic`, the file `Mathlib/Algebra/BigOperators/Group/Finset/Basic.lean`.
:::

::: solution exr:ide-project
The file `MyProject/Odd.lean`:

```lean
def oddSum (n : ℕ) : ℕ := ∑ i ∈ Finset.range n, (2 * i + 1)

theorem oddSum_eq (n : ℕ) : oddSum n = n ^ 2 := by
  induction n with
  | zero => simp [oddSum]
  | succ k ih =>
    rw [oddSum, Finset.sum_range_succ, ← oddSum, ih]
    ring
```

It starts with `import Mathlib`. The file `MyProject/OddUse.lean` starts with `import MyProject.Odd` and holds the theorem below.

```lean
theorem oddSum_hundred : oddSum 100 = 10000 := by
  rw [oddSum_eq]
  norm_num
```

The file `MyProject.lean` has the lines `import MyProject.Odd` and `import MyProject.OddUse`. If `Odd.lean` also imports `MyProject.OddUse`, the two files import each other, and Lake stops with an error that names the cycle of imports. A file can only use what was checked before it, so the imports must have an order.
:::

::: hint exr:ide-twice-sum
Induction on `n`. In the step, `Finset.sum_range_succ` splits off the last term, `mul_add` multiplies it out, and then `ih` and `ring` finish.
:::

::: solution exr:ide-twice-sum
```lean
example (n : ℕ) : 2 * ∑ i ∈ Finset.range (n + 1), i = n * (n + 1) := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, mul_add, ih]
    ring
```

The statement has the factor 2 because division in `ℕ` rounds down. The form with $n(n + 1) / 2$ is true too, since $n(n + 1)$ is even, but each step of its proof must deal with the rounding. The form with the factor 2 needs only `ring`.
:::

::: solution exr:ide-source
The lemma is in the file `Mathlib/Algebra/BigOperators/Group/Finset/Basic.lean`. The editor shows the theorem `prod_range_succ`, which says that the product over $\{0, \dots, n\}$ is the product over $\{0, \dots, n - 1\}$ times $f(n)$. The line above it is `@[to_additive]`. This attribute makes a second theorem from the first, with each product turned into a sum and each `*` into `+`, and that theorem is `Finset.sum_range_succ`. So the sum version has no source of its own, and the click goes to the product version. Chapter 5 says more about `to_additive`.

The theorem before it is `prod_range_succ_comm`, the same statement with $f(n)$ in front of the product. The docstring at the top of the file has the title "Big operators", and it says that the file proves theorems about products and sums indexed by a `Finset`.
:::

::: solution exr:ide-release-notes
The answer depends on the versions that you choose. For each item of the notes, ask whether a file that worked before can now fail. Four kinds of item can break a file. They are a declaration that was renamed or removed, a tactic whose result changed (as in the lemmas that `simp` uses), an option whose default changed, and a change of syntax. A new feature by itself breaks nothing.

A user finds out with `lake build` on the new version. A renamed declaration often has a deprecated alias first, whose warning names the new name. A changed tactic gives a failed tactic or unsolved goals at the line that used it.

Old names and old behaviours cost work to keep, and they stop the design from getting better. Lean 4 did not keep the syntax of Lean 3 [@demoura2021], and all of Mathlib had to move. So the community makes each change visible, with a deprecation and a note, and each project chooses when to move.
:::
