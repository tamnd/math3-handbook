---
title: Errors and how to read them
---

You will see many error messages, and most of them are useful. An error message says where Lean stopped, what it expected and what it found. This section reads the four kinds of error that come most often, and then the one word that turns an error into a warning: `sorry`.

## Where the messages are

The editor marks a problem with a wavy line under the code: red for an error, yellow for a warning, blue for information such as the output of `#eval`. Put the cursor on the line, and the infoview shows the full message under the heading "Messages". The list "Problems" of VS Code (Ctrl+Shift+M, or Cmd+Shift+M on a Mac) collects all messages of all open files.

Two rules make the messages much easier.

- Fix the first error of the file first. When a definition has an error, Lean still adds it, with a gap in place of the bad part. A statement that uses it can then fail in a strange way. The first error is the only one that you can trust to be about its own line.
- Read the whole message, and then read the goal. Many messages end with the goal at the point of failure. Compare it with the goal that you expected.

## Four kinds of error

@fig:ide-error-kinds shows four short files, each with one error, and the message beside the line that causes it.

::: figure fig:ide-error-kinds {fig=f4-ide-error-kinds width=1.0}
Four kinds of error. The faulty part of each line is coloured and underlined, and the message of Lean is on its right. (a) A type mismatch. (b) An unknown identifier. (c) A tactic that failed. (d) Unsolved goals. The messages are cut to their first lines.
:::

*A type mismatch.* Each term has a type, and each place in a statement expects a type. The first file gives `h`, a proof of `0 < x`, where a proof of `0 ≤ x` is expected. The full message says what Lean got and what it expected: `h` has type `0 < x`, but it is expected to have type `0 ≤ x`.

To you, `0 < x` gives `0 ≤ x` at once. To Lean they are two different statements, and a step from one to the other needs a lemma. The fix is `h.le`. The dot gives the lemma `LT.lt.le`, which turns a proof of `a < b` into a proof of `a ≤ b`.

```lean
example (x : ℝ) (h : 0 < x) : 0 ≤ x := h.le
```

*An unknown identifier.* Lean does not know a name. The usual cause is a misspelled name, as `add_com` for `add_comm`. Other causes are a name that is in a namespace that is not open, a file that is not imported, and a name of an older version of Mathlib.

The fix is the right name. If you do not know it, @sec:ide-help and Chapter 6 say how to find it.

```lean
example (a b : ℕ) : a + b = b + a := add_comm a b
```

*A failed tactic.* A tactic can fail when it cannot do its job. Here `rw [h2]` must put `3` in place of `b`, but there is no `b` in the target `a = 3`.

The message names the tactic, says what it looked for, and then shows the whole goal at the point of failure.

```text
Tactic `rewrite` failed: Did not find an occurrence of the pattern
  b
in the target expression
  a = 3

a b : ℕ
h : a = b
h2 : b = 3
⊢ a = 3
```

The goal shows the fix. The target has `a`, and `h` turns `a` into `b`. So rewrite with `h` first, and then with `h2`.

```lean
example (a b : ℕ) (h : a = b) (h2 : b = 3) : a = 3 := by
  rw [h, h2]
```

*Unsolved goals.* All tactics worked, but the proof ended while a goal was still open. Lean puts the red line under the word `by` and lists the goals that are left. Here `constructor` made two goals, and `exact hp` closed only the first.

```text
unsolved goals
case right
p q : Prop
hp : p
hq : q
⊢ q
```

The fix is a proof of the goal that is left. With the dots of @sec:ide-infoview, each goal has its own lines, and a missing case is easy to see.

```lean
example (p q : Prop) (hp : p) (hq : q) : p ∧ q := by
  constructor
  · exact hp
  · exact hq
```

::: pitfall pit:ide-false-claim (A failed tactic does not mean a false claim, and the reverse)
An automatic tactic that fails tells you only that it did not find a proof. The claim can be true, and the tactic too weak. The claim can also be false, and then no tactic can prove it. The file below asks `nlinarith` to prove that $x < y$ gives $x^2 < y^2$ for real numbers.

```text
example (x y : ℝ) (h : x < y) : x ^ 2 < y ^ 2 := by
  nlinarith
```

```text
linarith failed to find a contradiction
x y : ℝ
h : x < y
a✝ : y ^ 2 ≤ x ^ 2
⊢ False
failed
```

The message shows how the tactic worked. It added the negation of the target as a hypothesis, and tried to derive `False`. The name `a✝` with a dagger is a name that Lean made and that you cannot use. The tactic failed because the claim is false: $x = -3$ and $y = 1$ is a counterexample, the "missing case" of F1. When an automatic tactic fails, test the claim on small numbers before you look for a better tactic.
:::

## Leaving a gap with sorry

A long proof is written in parts. While you work on one part, you want Lean to accept the other parts for now. The word `sorry` does this.

::: definition def:ide-sorry (sorry) {lean="none: sorry is a word of the language; it elaborates to the axiom sorryAx"}
A **sorry placeholder** is the word `sorry` written in place of a proof or of a term. Lean accepts it as a proof of any statement and as a term of any type, and it gives a warning at each declaration that contains it.
:::

Below, the proof that $n < 2^n$ is left for later. The second theorem uses the first.

```lean
theorem later (n : ℕ) : n < 2 ^ n := by
  sorry

theorem uses_later : 3 < 2 ^ 3 := later 3

#print axioms later
#print axioms uses_later
```

Lean accepts the file. It gives one warning, at the name `later`, and the two `#print axioms` lines give one answer each.

```text
warning: declaration uses `sorry`
'later' depends on axioms: [propext, sorryAx]
'uses_later' depends on axioms: [propext, sorryAx]
```

There is no warning at `uses_later`, though its proof is no better than the proof of `later`. This is the reason for `#print axioms`. It follows every name that a proof uses, and the names that those use, down to the axioms. The axiom `propext` is one of the three axioms of Mathlib, and Chapter 3 says what it states. The axiom `sorryAx` is the trace of `sorry`.

::: proposition prop:ide-sorry-warning (sorry is found by `#print axioms`)
Suppose a declaration contains `sorry`. Then Lean accepts the file, with a warning at that declaration. For each declaration whose proof uses it, directly or through other declarations, `#print axioms` lists `sorryAx`.
:::

::: proof
Lean reads the word `sorry` as a term made from the constant `sorryAx`, with the expected type. The constant is declared as an axiom: for each type `α` it gives a term of `α`. So the term with `sorry` in it has the right type, and Lean accepts the declaration. When it adds a declaration whose own term contains `sorryAx` from the word `sorry`, Lean gives the warning. A declaration that uses `later` contains only the name `later`, so it gets no warning. The command `#print axioms d` collects the constants in the term of `d`, then the constants in their terms, and so on. It lists those of the constants that are axioms. Since `later` has `sorryAx` in its term, each declaration that leads to `later` gets `sorryAx` in its list.
:::

When the proof is found, put it in place of `sorry`. Mathlib has the lemma `Nat.lt_two_pow_self` for this statement.

```lean
theorem later_done (n : ℕ) : n < 2 ^ n := Nat.lt_two_pow_self

#print axioms later_done
```

Now Lean answers `'later_done' depends on axioms: [propext]`, and the axiom `sorryAx` is gone. A file that you hand in, or that goes into Mathlib, has no `sorry`, and `#print axioms` of its main theorem does not list `sorryAx`. Each theorem of this book that has a Lean proof passes this test.

::: check chk:ide-errors
1. Which kind of error does each line give? (i) `example : (2 : ℕ) ≤ 3 := Nat.le_refl 3`. (ii) `example (a : ℕ) : a + 0 = a := add_zeroo a`. (iii) `example (p q : Prop) (hp : p) : p ∨ q := by left`.
2. A file has errors at lines 12, 30 and 31. Which do you look at first, and why?
3. A theorem `main` has no warning, but `#print axioms main` lists `sorryAx`. What does this tell you, and how do you find the cause?
:::
