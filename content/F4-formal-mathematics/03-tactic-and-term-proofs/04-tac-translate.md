---
title: From one form to the other
---

This section uses two tools: `show_term` turns tactics into a term, and `exact?` searches Mathlib for a term that closes a goal.

## The term of a tactic block

The tactic `show_term tac` runs `tac` and then prints the term that `tac` built, as a suggestion "Try this". The block can be one tactic or several lines, indented under `show_term`.

```lean
example (p q r : Prop) (hpq : p → q) (hqr : q → r) : p → r := by
  show_term
    intro hp
    apply hqr
    apply hpq
    exact hp
example (p q : Prop) (hp : p) (hq : q) : p ∧ q := by
  show_term constructor <;> assumption
```

```text
Try this:
  [apply] exact fun hp => hqr (hpq hp)
Try this:
  [apply] exact ⟨hp, hq⟩
```

The first term is the one of @fig:tac-opening. The second line uses the combinator `<;>` of Section 3.6: it runs `assumption` on each goal that `constructor` made. The search that `assumption` does leaves no trace in the term, which is the pair `⟨hp, hq⟩`. In the editor, a click on the suggestion puts `exact ⟨hp, hq⟩` in the place of the `show_term` line.

So the term of a tactic proof can be much shorter than its search, and much longer than its source. The term of `rw` uses `Eq.mpr` and `congrArg`, which Section 3.5 explains. Read terms like these to learn what a tactic does, but do not paste them into a file: the tactic is the clearer source.

## Searching the library

Most small goals in a proof are facts that Mathlib has already. The tactic `exact?` searches the library for a term that closes the goal: a lemma, applied to the hypotheses and variables of the goal. The tactic `apply?` also returns lemmas whose conclusion matches the goal and which leave new goals.

```lean
example (n : ℕ) : n ≤ n + 1 := by
  exact?
example (a b : ℕ) : a + b = b + a := by
  exact?
example (x : ℝ) : 0 ≤ x ^ 2 := by
  apply?
```

```text
Try this:
  [apply] exact Nat.le_add_right n 1
Try this:
  [apply] exact Nat.add_comm a b
Try this:
  [apply] exact sq_nonneg x
```

Each suggestion names a lemma, and that name is the useful output. `Nat.le_add_right` says that $n \le n + k$ for all $n$ and $k$. `sq_nonneg` says that a square in an ordered ring is not negative. Put the suggestion in the file in the place of `exact?`. A search takes time, and Lean would do it again each time it checks the file.

When the search finds nothing, `exact?` reports an error. This can mean that the fact is not in Mathlib in this form, or that the goal is false, or that it needs a hypothesis that the context does not have. F1, @sec:finding-lemmas gives the other ways to find a lemma: its name by the naming rules, and the search pages of Mathlib.

## A term in the middle of a tactic proof

The two forms mix at each step, through `exact`, `refine` and `have`. So the choice between terms and tactics is made line by line, not once for a whole proof.

```lean
example (p q r : Prop) (hp : p) (hqr : q ∧ r) : (p ∧ q) ∧ r := by
  refine ⟨⟨hp, ?_⟩, ?_⟩
  · exact hqr.1
  · exact hqr.2
```

Here the term `⟨⟨hp, ?_⟩, ?_⟩` fixes the shape of the proof and gives the part that is known. The two holes are the goals `q` and `r`, in this order, and each is closed by a projection. A good proof often has this form: a term gives the outline, and tactics fill the holes that need work.

::: check chk:tac-translate
1. `show_term` prints `exact ⟨hp, hq⟩` for `constructor <;> assumption`. Where in the term did the search of `assumption` go?
2. Why do you put the suggestion of `exact?` in the file in the place of `exact?`?
3. The goal is `p ∧ q ∧ r`, and `hq : q` is a hypothesis. After `refine ⟨?_, hq, ?_⟩`, which goals are left?
:::
