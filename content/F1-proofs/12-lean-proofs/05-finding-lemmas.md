---
title: Finding a lemma
---

Mathlib has a few hundred thousand theorems. A proof of ten lines in Lean often uses five of them, and the hard part is to find them. This section gives four ways: guess the name, ask Lean with `exact?` and `apply?`, read the documentation, and search by the form of the statement. @fig:mathlib-search shows the path from a statement to a lemma.

::: figure fig:mathlib-search {fig=f1-mathlib-search width=1.0}
From a statement to a Mathlib lemma. Start from the statement that you need. Guess its name from the naming rules and test the guess with `#check`. If the guess fails, ask `exact?` in the proof. If that fails, search the documentation by words or by the form of the statement, and then test the lemma that you find.
:::

## The names of lemmas

Mathlib names a lemma after its statement. The name lists the main symbols of the conclusion, from left to right, in words, and then the word `of` and the hypotheses. Some words for symbols:

| Symbol | Word | Symbol | Word |
| --- | --- | --- | --- |
| $+$ | `add` | $\leq$ | `le` |
| $\cdot$ | `mul` | $<$ | `lt` |
| $-$ (binary) | `sub` | $\mid$ | `dvd` |
| $-$ (unary) | `neg` | $0$, $1$ | `zero`, `one` |
| $/$ | `div` | $x^n$ | `pow` |
| $\lvert x \rvert$ | `abs` | $\neq$ | `ne` |

So `Nat.le_of_dvd` says: for natural numbers, $\leq$ follows from $\mid$. Its statement is `0 < n → m ∣ n → m ≤ n`, which is part 4 of @prop:divides-rules for $\mathbb{N}$. The lemma `add_comm` says $a + b = b + a$, `mul_pos` says that a product of positive numbers is positive, and `Nat.Prime.two_le` says that a prime is at least 2. The first part of a name, such as `Nat.` or `Int.`, is the namespace: the type that the lemma is about. A name with a dot after a type, such as `Nat.Prime.two_le`, can be used with dot notation: if `hp : p.Prime`, then `hp.two_le` is a proof of `2 ≤ p`.

Names change. Mathlib renames lemmas when it finds a better name, and it keeps the old name for some months as a deprecated alias, with a warning. If a name in this book gives such a warning, the warning gives the new name.

## Testing a guess

The command `#check` prints the statement of a name. If the name does not exist, Lean says so.

```lean
#check Nat.Prime.two_le
#check @Nat.le_of_dvd
#check @Nat.exists_infinite_primes
```

Lean prints:

```text
Nat.Prime.two_le {p : ℕ} : Nat.Prime p → 2 ≤ p
@Nat.le_of_dvd : ∀ {m n : ℕ}, 0 < n → m ∣ n → m ≤ n
Nat.exists_infinite_primes : ∀ (n : ℕ), ∃ p, n ≤ p ∧ Nat.Prime p
```

The sign `@` shows all the arguments, also those in curly brackets, which Lean finds by itself when the lemma is used. The last line is Mathlib's form of the infinitude of primes: for each $n$ there is a prime $p$ with $n \leq p$.

## exact? and apply?

The tactic `exact?` searches Mathlib for a lemma that closes the goal with the hypotheses in the context. When it finds one, it prints the words `Try this:` and then the line to use.

```lean
example (p : ℕ) (hp : p.Prime) : 2 ≤ p := by exact?
example (a b : ℕ) (h : a ∣ b) (hb : 0 < b) : a ≤ b := by exact?
example (x y : ℝ) : |x + y| ≤ |x| + |y| := by exact?
```

For these three goals, Lean prints:

```text
Try this:
  [apply] exact Nat.Prime.two_le hp
Try this:
  [apply] exact Nat.le_of_dvd hb h
Try this:
  [apply] exact abs_add_le x y
```

The mark `[apply]` is a button in the editor: a click on it puts the line in the file. With the lemmas in place of `exact?`, the lines read:

```lean
example (p : ℕ) (hp : p.Prime) : 2 ≤ p := by exact Nat.Prime.two_le hp
example (a b : ℕ) (h : a ∣ b) (hb : 0 < b) : a ≤ b := by exact Nat.le_of_dvd hb h
example (x y : ℝ) : |x + y| ≤ |x| + |y| := by exact abs_add_le x y
```

Copy the suggested line in place of `exact?`. The search reads the whole of Mathlib, so it can take a minute or more, and much more on a slow computer. When you know the name, `exact` with the name is instant. It finds a lemma only when the goal is exactly an instance of its conclusion. If it fails, change the goal: prove a more general statement, or split it with `constructor` or `have` into parts.

The tactic `apply?` searches for lemmas whose conclusion matches the goal, and it lists them with the goals that each one leaves. Use it when no lemma closes the goal at once.

## The documentation

The Mathlib documentation is a web site with a page for each file of Mathlib and a search box for names [@mathlib2026]. Each page lists the definitions and theorems of the file with their statements. To find a lemma about prime numbers, open the file on primes and read the list of names. This also teaches you what Mathlib already has, which helps the next time.

Two search engines find lemmas by the form of the statement. Loogle takes a pattern, such as `_ ∣ _ → _ ≤ _`, and lists the lemmas whose statement contains it. LeanSearch takes a statement in plain English, such as "a divisor of a positive number is at most the number". Both give a name, which you then test with `#check`.

## When there is no lemma

Sometimes the fact you need is not in Mathlib, or it is there in a form that does not fit. Then prove it yourself, as a `have` in the proof or as a separate `theorem` before it. A separate theorem is better when the fact has its own meaning, since you can then use it again. This is the same rule as on paper: a long proof is easier to read when it is cut into lemmas.

::: check chk:lp-find
1. Guess the name of the lemma $a \cdot b = b \cdot a$, and the name of the lemma "$a < b$ implies $a \leq b$".
2. What does the lemma `Nat.succ_le_of_lt` say?
3. `exact?` fails on your goal. Name three things that you can do next.
:::
