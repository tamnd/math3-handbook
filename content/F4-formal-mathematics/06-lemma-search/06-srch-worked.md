---
title: A search, worked
---

This section follows one search from the statement to the final proof, with each step and its result as the server gave it. The fact comes from N1, @exr:elem-exp-inequalities: for each real $x > -1$ with $x \ne 0$,
$$
\ln(1 + x) < x .
$$
@fig:srch-worked shows the steps on one line.

::: figure fig:srch-worked {fig=f4-srch-worked width=1.0}
The steps of the search of this section. The first three fail: the guess of the name, `exact?` on the goal, and a Loogle pattern for the goal. The fourth changes the goal to the form $\ln y < y - 1$, and then `exact?` finds the lemma of Section 6.1. The tactic `linarith` finishes the proof.
:::

## Step 1: guess the name

The conclusion is `Real.log (1 + x) < x`. By the conventions, it reads `log`, `one_add`, `lt` and `self`, since the right side is the variable of the left side. So the first guess is `Real.log_one_add_lt_self`.

```text
#check Real.log_one_add_lt_self
```

```text
error: Unknown constant `Real.log_one_add_lt_self`
```

## Step 2: exact?

```text
example (x : ℝ) (hx : -1 < x) (h0 : x ≠ 0) : Real.log (1 + x) < x := by exact?
```

```text
error: `exact?` could not close the goal. Try `apply?` to see partial suggestions.
```

## Step 3: a pattern

The Loogle query `⊢ Real.log (1 + _) < _` found none of the 27 declarations that use its constants. The looser query `Real.log (1 + _)` found 15 lemmas. One of them is `Real.log_one_add_le_self`, which states $\ln(1 + x) \le x$ for $x > -1$. But this is the weak inequality, and at the pin `#check` reports `Unknown constant`: the lemma is newer than the pin, as Section 6.3 warned. So none of the three searches found a lemma for the goal as it is stated.

## Step 4: change the goal

Section 6.1 found the lemma for $\ln y < y - 1$, and it is the same fact. With $y = 1 + x$, the hypotheses $x > -1$ and $x \ne 0$ become $y > 0$ and $y \ne 1$, and the conclusion becomes $\ln(1 + x) < (1 + x) - 1 = x$.

Then why did `exact?` not find it? The conclusion of the lemma is `Real.log ?y < ?y - 1`. To unify it with `Real.log (1 + x) < x`, the search sets `?y` to `1 + x`, and then it must make `1 + x - 1` equal to `x`. These two terms are equal as real numbers, but they are not the same term, and unification does not do algebra on real numbers. A search finds a lemma only for a goal in the form of the library. So put the goal in that form, with the hypotheses for $y$ in the context:

```lean
example (x : ℝ) (hx : -1 < x) (h0 : x ≠ 0) : Real.log (1 + x) < 1 + x - 1 := by
  have h1 : 0 < 1 + x := by linarith
  have h2 : 1 + x ≠ 1 := by
    intro h
    apply h0
    linarith
  exact?
```

```text
Try this:
  [apply] exact Real.log_lt_sub_one_of_pos h1 h2
```

## Step 5: the proof

The rest is arithmetic. The lemma gives $\ln(1 + x) < 1 + x - 1$, and `linarith` turns this into $\ln(1 + x) < x$.

```lean
theorem F4.log_one_add_lt_self {x : ℝ} (hx : -1 < x) (h0 : x ≠ 0) :
    Real.log (1 + x) < x := by
  have h1 : 0 < 1 + x := by linarith
  have h2 : 1 + x ≠ 1 := by
    intro h
    apply h0
    linarith
  have h3 := Real.log_lt_sub_one_of_pos h1 h2
  linarith
```

The two `have` steps prove the hypotheses of the lemma, and `linarith` finishes both of them. The theorem has the name of Step 1, in the namespace `F4`, since Mathlib does not have it at the pin.

## What the search teaches

Count the cost. The three failed steps took less than a minute together, and Step 4 needed one idea: the substitution $y = 1 + x$. This is the usual pattern. The library has the clean form of a fact, here $\ln y < y - 1$, and the goal has a form shifted by a substitution or an algebraic identity. The search does not see through the shift. You do, and then the search does the rest.

N1 proved the same fact from $e^x > 1 + x$, by taking the logarithm of both sides. @exr:srch-worked-exp asks you to follow that route in Lean, with `Real.add_one_lt_exp`.

::: check chk:srch-worked
1. Why did `exact?` fail on `Real.log (1 + x) < x` but succeed on `Real.log (1 + x) < 1 + x - 1`?
2. What does `linarith` use to close the goal at the end of Step 5?
3. The newer Mathlib of Loogle has `Real.log_one_add_le_self`. Why does it not prove the goal of this section?
:::
