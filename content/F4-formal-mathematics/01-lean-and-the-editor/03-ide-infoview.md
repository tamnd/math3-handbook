---
title: The infoview
---

When you write a proof on paper, you keep in your head what you know and what is left to prove. Lean keeps this in a list, and shows the list to you at each point of the proof. The **infoview** is the pane of the editor that shows what Lean knows at the cursor. It shows the state of the proof, the answers to `#check` and `#eval`, and the messages for the line. You met it in F1, @sec:paper-to-lean. This section reads it with care.

## The goal

The main thing in the infoview is the goal. F1 described it in words. Here is the definition.

::: definition def:ide-goal (Goal) {lean="none: a goal is a state of the elaborator, printed in the infoview, not a declaration"}
A **goal** is a statement that is left to prove, together with its context. The context is a list of names, each with a type. A name whose type is a kind of object, such as `ℕ` or `Set ℝ`, is a variable. A name whose type is a statement is a hypothesis: a fact that you may use. The statement left to prove is the target. Lean prints a goal as its context, one entry on each line, then the sign `⊢` (the turnstile) and the target.
:::

A tactic acts on the first goal. It closes the goal, or it replaces it with new goals. A proof in tactic mode is complete when no goal is left. The words "goal" and "target" are often used for the same thing, the statement after `⊢`. This book says "goal" for the whole state of @def:ide-goal and "target" for the statement after the turnstile.

@fig:ide-goal-anatomy shows a goal with its parts named. It is the goal of @fig:ide-opening, after the line `use a + b`.

::: figure fig:ide-goal-anatomy {fig=f4-ide-goal-anatomy width=1.0}
A goal with its parts. The first line names the case. Then come the variables `m`, `n`, `a` and `b`, of type `ℕ`, and the hypotheses `ha` and `hb`, which are equations. The line with the turnstile `⊢` holds the target. The brace on the right says what you may use and what you must prove.
:::

Three small things in the figure help you to read a goal fast.

- Names of the same type share one line: `m n a : ℕ` stands for three lines `m : ℕ`, `n : ℕ` and `a : ℕ`.
- The order of the context is the order in which the names came in. Here `a` and `ha` came from one tactic, and `b` and `hb` from the next.
- The first line, `case h`, is the name of the goal. Lean names goals when a tactic makes more than one, or when it fills in one part of a statement. You need the name only when you choose a goal by its name.

## The goal after each line

The proof below is the one of @fig:ide-opening. Type it and put the cursor at the end of each line in turn.

```lean
example (m n : ℕ) (hm : Even m) (hn : Even n) : Even (m + n) := by
  obtain ⟨a, ha⟩ := hm
  obtain ⟨b, hb⟩ := hn
  use a + b
  rw [ha, hb]
  ring
```

At the end of the first line, after `by`, the infoview shows the goal before the first tactic. The variables `m` and `n` and the hypotheses `hm : Even m` and `hn : Even n` are in the context, and the target is `Even (m + n)`. In Mathlib, `Even m` says that there is an `r` with `m = r + r`. The tactic `obtain ⟨a, ha⟩ := hm` takes this apart, as `rcases` did in F1. It removes `hm` and puts in its place a number `a` and the equation `ha`.

```text
m n : ℕ
hn : Even n
a : ℕ
ha : m = a + a
⊢ Even (m + n)
```

@fig:ide-goal-steps shows the rest. Each row is one line of the proof, and on its right is the part of the goal that the line changed.

::: figure fig:ide-goal-steps {fig=f4-ide-goal-steps width=1.0}
One proof, with the goal after each line. The two `obtain` lines each put a number and an equation in the context. The line `use a + b` gives the witness, and the target becomes an equation. The line `rw [ha, hb]` puts `a + a` in place of `m` and `b + b` in place of `n`. The line `ring` closes the goal, and no goal is left.
:::

Read the figure from the top, and say each step in words. "Let $m = a + a$ and $n = b + b$. We take $a + b$ as the witness, so we must prove $m + n = (a + b) + (a + b)$. In terms of $a$ and $b$ this is $(a + a) + (b + b) = (a + b) + (a + b)$, which is true by algebra." This is the proof on paper, and the infoview showed each step of it.

## A goal that holds a new fact

The tactic `have` adds a fact to the context, with its own proof. The goal is the same, but its context is larger.

```lean
example (x : ℝ) (h : 0 < x) : 0 < x ^ 2 + x := by
  have h2 : 0 < x ^ 2 := by positivity
  linarith
```

After the `have` line, the infoview shows the new hypothesis `h2`.

```text
x : ℝ
h : 0 < x
h2 : 0 < x ^ 2
⊢ 0 < x ^ 2 + x
```

Now the target follows from `h` and `h2` by adding them, and `linarith` finds this. The tactic `positivity` proves that an expression is positive (or nonnegative) from its form: here, a square of a number that is not zero. Chapter 7 says more about both tactics.

## Several goals

Some tactics make two goals or more. The tactic `constructor` splits a goal `p ∧ q` into a goal for `p` and a goal for `q`. The infoview then shows all of them, and a tactic acts on the first one.

```lean
example (p q : Prop) (hp : p) (hq : q) : p ∧ q := by
  constructor
  · exact hp
  · exact hq
```

After `constructor`, the infoview shows two goals, with the names `left` and `right`.

```text
case left
p q : Prop
hp : p
hq : q
⊢ p

case right
p q : Prop
hp : p
hq : q
⊢ q
```

The dot `·` (typed `\.`) starts the proof of one goal. The lines after the dot, indented, must close that goal completely, and Lean gives an error if they do not. Use a dot for each goal when a tactic makes more than one. Then the shape of the proof shows the cases, as the words "In the first case" do on paper.

## The expected type and the hover

The infoview shows more than goals. When the cursor is inside a term, the infoview shows the expected type: the type that a term at that place must have. A good way to see it is to write `_` in place of a part of a term. Lean then tells you what the hole must be.

```text
example (x : ℝ) (h : 0 < x) : 0 ≤ x := le_of_lt _
```

The lemma `le_of_lt` turns a proof of `a < b` into a proof of `a ≤ b`. So the hole must be a proof of `0 < x`, and the error message says so: it cannot fill the hole, and it shows the goal of the hole.

```text
don't know how to synthesize placeholder for argument `hab`
context:
x : ℝ
h : 0 < x
⊢ 0 < x
```

Now `h` fills the hole, and `le_of_lt h` is a proof.

The hover is the other help that is always at hand. Hold the mouse over a name, a tactic or a symbol, and a box shows what it is. For a name it shows the type and the docstring, for a tactic the docstring, and for a symbol the abbreviation. A click on a name with Ctrl held (Cmd on a Mac) opens the file where it is defined. Together, the infoview and the hover answer most questions of the form "what is this?".

::: check chk:ide-infoview
1. In the goal `x y : ℝ`, `hx : 0 < x`, `hxy : x < y`, `⊢ 0 < y`, which names are variables and which are hypotheses? What is the target?
2. After `obtain ⟨a, ha⟩ := hm` in the proof above, the hypothesis `hm` is no longer in the context. Why does the proof not need it?
3. A goal is `⊢ p ∧ q ∧ r`. How many goals are there after one `constructor`, and what are their targets?
:::
