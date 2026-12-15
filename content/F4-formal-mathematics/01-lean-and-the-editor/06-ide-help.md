---
title: Where help is
---

Sooner or later you are stuck: you do not know the name of a lemma, a tactic does not do what you expect, or an error message makes no sense to you. This section lists the places to look, from the nearest to the farthest. The notes at the end of the chapter name books and courses. Chapter 6 comes back to the search for lemmas in depth.

## In the editor

The first help is in the file. The hover and the infoview of @sec:ide-infoview say what each name is. A click on a name with Ctrl (Cmd on a Mac) opens its source. Three commands give more.

- `#check` with a guessed name tests the guess. If the name is wrong, the error is short and fast.
- `#help tactic` with the name of a tactic prints its documentation.
- `exact?` searches Mathlib for a lemma that closes the goal.

The first lines of `#help tactic omega` are below. The full answer goes on to say which hypotheses the tactic uses, and lists its options.

```lean
#help tactic omega
```

```text
syntax "omega"... [Lean.Parser.Tactic.omega]
  The `omega` tactic, for resolving integer and natural linear arithmetic problems.
```

The tactic `exact?` replaces itself with a proof, if it finds one. Below, the goal is $a < b + 1$ for natural numbers with $a \leq b$.

```lean
example (a b : ℕ) (h : a ≤ b) : a < b + 1 := by
  exact?
```

```text
Try this:
  [apply] exact Order.lt_add_one_iff.mpr h
```

The lemma that it found is about any order with a successor, not only `ℕ`: `Order.lt_add_one_iff` says that `x < y + 1 ↔ x ≤ y`, and `.mpr` uses it from right to left. A click on the suggestion in the infoview puts it in the file in place of `exact?`. Keep the suggestion, not the search: the search can take seconds, and the line that it found is fast to check. When `exact?` finds nothing, the lemma may not exist in this form. Then split the goal into smaller steps and search for each one.

## The documentation

The documentation of Mathlib is a web site at `leanprover-community.github.io/mathlib4_docs`. It has a page for each file of Mathlib. On a page, each declaration has its full statement, its docstring and a link "source" to its line in the source. A search box at the top finds declarations by their names, or by parts of their names.

Two facts help you to use the site well. First, the site shows the newest version of Mathlib, which can be newer than the version of your project. If a name of the site is unknown in your project, the name may be new, or it may be an old name that moved (@ex:ide-renamed). Second, almost every file of Mathlib starts with a docstring that says what the file is about, its main definitions and its main theorems. Read this part first when you come to a new area of the library.

The source itself is in your project, in the folder `.lake/packages/mathlib`. The lemmas near a lemma are often what you need next. For example, a lemma about `≤` often has a twin for `<` a few lines away.

## The Zulip chat

The Lean community talks on a chat with the name Zulip, at `leanprover.zulipchat.com`. You can read it without an account. To write, you make an account, and the community asks you to use your real name. The channel "new members" is the place for a first question. People there do not expect that you know much about Lean. Before you ask, search the chat: many questions have answers there already.

A question gets a good answer fast when it has a minimal working example. The community web site defines it as a piece of code that you can copy into an empty Lean file, and that shows the problem [@leancommunity2026]. It has all the imports, all the definitions it needs, and nothing more.

::: example ex:ide-mwe (A minimal working example)
You work on a file of 300 lines about sequences. On line 280, the tactic `rw [h2]` fails. Your first try at a question is the whole file and the words "rw does not work". No one can run that question without your project, and no one can see the failure in 300 lines.

So cut the file down. Keep `import Mathlib`. Keep only the theorem that fails, and put `sorry` in place of each part of its proof that is not about the failure. Make the objects simpler while the error stays: a sequence becomes a number, a long hypothesis becomes a short one. After some cuts, you have the file below, which shows the same error in the web editor.

```text
import Mathlib

example (a b : ℕ) (h : a = b) (h2 : b = 3) : a = 3 := by
  rw [h2]
```

Under the code, write the error message and what you expected. For example: "I expected `rw [h2]` to put `3` in place of `b`." Often you find the answer while you cut, as here: the target has no `b`. If not, the question is now one that anyone can answer.
:::

::: check chk:ide-help
1. The documentation shows a lemma whose name is unknown in your project. Give two reasons why this can happen.
2. Which command tells you what the tactic `linarith` does?
3. Your minimal working example uses a definition of your own project. What must you do with it before you post the example?
:::
