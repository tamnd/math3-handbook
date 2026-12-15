---
title: Guess and check
---

The fastest search is a good guess. The naming conventions of Section 5.5 make a name from a statement, so you can write a name, ask Lean whether it exists, and correct it from the answer. Each test costs a second.

## A guess, wrong and then right

Suppose that a proof needs the inequality $\ln x \le x - 1$ for $x > 0$, which is part 4 of @prop:log-rules. In Lean the logarithm is `Real.log`, so the lemma is in the namespace `Real`. The conclusion is `Real.log x ≤ x - 1`, and its words are `log`, `le`, `sub` and `one`. So the first guess is `Real.log_le_sub_one`.

```text
#check Real.log_le_sub_one
```

```text
error: Unknown constant `Real.log_le_sub_one`
```

The guess left out the hypothesis $0 < x$. In Lean, `Real.log x` has a value for each real number $x$: it is $\ln |x|$ for $x \ne 0$, and $0$ for $x = 0$. At $x = -1$ the left side is $0$ and the right side is $-2$, so the inequality is false without the hypothesis. By the conventions, the name of the lemma then ends with `_of_pos`.

```lean
#check Real.log_le_sub_one_of_pos
#check @Real.log_le_sub_one_of_pos
```

```text
Real.log_le_sub_one_of_pos {x : ℝ} (hx : 0 < x) : Real.log x ≤ x - 1
@Real.log_le_sub_one_of_pos : ∀ {x : ℝ}, 0 < x → Real.log x ≤ x - 1
```

The first form prints the statement with the names of the hypotheses. The second, with `@`, prints the type of the constant with all its arguments, also the implicit argument `x` in braces. You need the second form when you want to give the implicit arguments by hand, as in `Real.log_le_sub_one_of_pos (x := 3) three_pos`.

## Names come in families

When one name exists, its neighbours often exist too, with one word changed. The strict inequality $\ln x < x - 1$ holds for $x > 0$ and $x \ne 1$, and the name follows: `lt` in place of `le`, and one more hypothesis.

```lean
#check Real.log_lt_sub_one_of_pos
```

```text
Real.log_lt_sub_one_of_pos {x : ℝ} (hx1 : 0 < x) (hx2 : x ≠ 1) : Real.log x < x - 1
```

The hypotheses come in the order of the statement, so the name reads `_of_pos` and stops there: the second hypothesis $x \ne 1$ is not in the name. Many names leave out the hypotheses that are clear from the context, as Section 5.5 said. So a guess that fails may be right except for its tail. Try the name without the last `_of_` part, and with it.

## The editor helps

The editor gives three more checks, each faster than a `#check` line.

- **Autocompletion.** Type the start of a name, such as `Real.log_le`, and the editor shows a list of the names that contain these letters, each with its type. Press the up and down arrows to read the list. The list comes from the imports of the file, so it shows exactly the names that you can use.
- **The hover.** Put the mouse on a name in the file. A box shows its type and its docstring, the comment that the authors of Mathlib wrote above it.
- **Go to definition.** Press F12 on a name, or click on it while you hold Ctrl down. The editor opens the file of Mathlib that declares it, at the line of the declaration. The lemmas next to it are often the ones you need next.

The third check also tells you the module. The function `F4.moduleOf` of Section 5.2 gives the same answer in the file: `Mathlib.Analysis.SpecialFunctions.Log.Basic`. The file `Mathlib/Analysis/SpecialFunctions/Log/Basic.lean` holds the basic facts on the logarithm. To read it from top to bottom once is a good investment when you work with logarithms.

## When to stop guessing

Guess two or three times, not more. A fourth guess is slower than `exact?`, which tries every name in the library. Also check what a guess says, not only that it exists: the type of the variables, the hypotheses, and the direction of the inequality. Read the statement each time.

::: check chk:srch-guess
1. Guess the name of the lemma $e^{\ln x} = x$ for $x > 0$, and check it with `#check`.
2. Give the implicit argument of `Real.log_le_sub_one_of_pos` by hand to prove $\ln 3 \le 2$, with `(x := 3)`.
3. A guess gives `Unknown constant`. Name two changes to the guess that you try next.
:::
