---
title: A Lean file
---

A Lean file is a text file whose name ends in `.lean`. Lean reads it from the top to the bottom, one command at a time. Each command can use what the commands above it made, and nothing below it. This section goes through one short file, command by command.

## Imports and comments

A file starts with its imports. The line `import Mathlib` makes all of Mathlib available, and the listings of this book start with it. An import must come before every other command of the file.

```lean
import Mathlib

-- A comment runs to the end of the line.
/- A block comment
   can take many lines. -/

/-- The sum of the first `n` odd numbers. -/
def oddSum (n : ℕ) : ℕ := ∑ i ∈ Finset.range n, (2 * i + 1)
```

Lean does not read a comment. A comment that starts with `/--` is different: it is a docstring, and it belongs to the declaration below it. When you hold the mouse over the name `oddSum` anywhere in the file, the editor shows the docstring together with the type. Mathlib gives a docstring to each definition, and the documentation of @sec:ide-help is made from them.

The command `def` makes a definition. Here `oddSum` is a function from `ℕ` to `ℕ`. Its value at `n` is the sum of $2i + 1$ over the numbers $i$ in `Finset.range n`, which is the set $\{0, 1, \dots, n - 1\}$. So `oddSum n` is $1 + 3 + \dots + (2n - 1)$, the sum of the first $n$ odd numbers.

## Asking Lean questions

Four commands start with `#`. They do not add anything to the file. They ask Lean a question, and the answer appears in the infoview when the cursor is on the line.

- `#check e` prints the type of `e`.
- `#eval e` computes the value of `e` and prints it.
- `#print n` prints the definition of the name `n`.
- `#print axioms n` prints the axioms that `n` depends on (@sec:ide-errors).

Below the definition, write the lines below. Before you read the answers that follow, guess each one.

```lean
#check oddSum
#eval oddSum 10
#check (2 : ℝ)
#check 2 + 2 = 4
#eval (7 : ℤ) - 10
#eval (7 : ℕ) - 10
```

Lean answers with one line for each command, as follows.

```text
oddSum (n : ℕ) : ℕ
100
2 : ℝ
2 + 2 = 4 : Prop
-3
0
```

The first line says that `oddSum` takes a natural number `n` and gives a natural number. The second is $1 + 3 + \dots + 19 = 100$. In the third, the notation `(2 : ℝ)` asks for the number 2 as a real number, and the type `ℝ` comes back. The fourth line has a surprise: `2 + 2 = 4` is not true or false here, it has a type, `Prop`. A statement is an object of Lean of type `Prop`, the type of propositions. Chapter 2 makes this idea precise.

The last two lines show a fact that you met in F1, @sec:what-lean-checks. In `ℤ`, $7 - 10 = -3$. In `ℕ` there is no $-3$, and Lean defines $7 - 10$ to be $0$. The two numbers `7` look the same, but they have different types, and so the subtraction is a different function. Always know the type of a number that you subtract or divide.

## Statements and proofs

The commands `example` and `theorem` both state a fact and prove it. A `theorem` has a name, and later commands can use it by its name. An `example` has no name. Use `example` to test an idea and `theorem` for a fact that you need again.

```lean
example : oddSum 4 = 16 := by decide

theorem oddSum_eq (n : ℕ) : oddSum n = n ^ 2 := by
  induction n with
  | zero => simp [oddSum]
  | succ k ih =>
    rw [oddSum, Finset.sum_range_succ, ← oddSum, ih]
    ring
```

The form is the same each time: the name (if any), the variables in parentheses, a colon, the statement, then `:=` and the proof. A proof that starts with `by` is a list of tactics, as in F1. The first proof is one tactic, `decide`, which computes both sides. The second proof is the induction of F1, Chapter 7, line by line. In the step, `Finset.sum_range_succ` splits off the last term of the sum, `← oddSum` folds the rest back into `oddSum k`, and `ih` replaces it by `k ^ 2`. Then `ring` proves $k^2 + (2k + 1) = (k + 1)^2$.

Lean checks each proof when it reads it. If the proof is wrong, the name `oddSum_eq` is still made, but with an error (@sec:ide-errors). Now ask Lean about the results.

```lean
#check oddSum_eq
#check @Nat.add_comm
#print oddSum
```

The answers come below. The first two lines are statements, and the last is the definition as Lean stores it, with `fun n =>` for "the function that takes `n` to".

```text
oddSum_eq (n : ℕ) : oddSum n = n ^ 2
Nat.add_comm : ∀ (n m : ℕ), n + m = m + n
def oddSum : ℕ → ℕ :=
fun n => ∑ i ∈ Finset.range n, (2 * i + 1)
```

The sign `@` before a name asks `#check` to show the statement in full, with each variable after `∀`. The name `Nat.add_comm` is in two parts: `Nat` is a namespace, and `add_comm` is the name inside it. Chapter 5 says how the names of Mathlib are made.

## Typing the symbols

Lean files use many symbols that are not on a keyboard: `ℕ`, `→`, `∀`, `≤`. In VS Code and in the web editor you type a backslash and a short word, and the editor puts the symbol in place of them when you type a space. So `\N` gives `ℕ`, and `\to` gives `→`. @fig:ide-unicode lists the twenty symbols that this book uses most.

::: figure fig:ide-unicode {fig=f4-ide-unicode width=1.0}
Twenty symbols of Lean and the abbreviations that type them, in four groups. Type the backslash, the letters and then a space. Some symbols have more than one abbreviation; the table gives one that is easy to remember.
:::

You do not have to learn the table. Hold the mouse over a symbol in a file, and the editor shows how to type it. Some symbols also have a form in plain letters: `->` for `→`, `<=` for `≤`, and `=>` for `↦` after `fun`. Mathlib itself uses the symbols, and so does this book.

::: example ex:ide-ascii (The same statement in two forms)
The two lines below state the same fact, once with symbols and once with plain letters for the arrow and the order. Lean reads the two lines in the same way.

```lean
example (f : ℕ → ℕ) (h : ∀ n, f n ≤ f (n + 1)) : f 0 ≤ f 1 := h 0
example (f : ℕ -> ℕ) (h : ∀ n, f n <= f (n + 1)) : f 0 <= f 1 := h 0
```

The proof `h 0` is not a tactic proof. It applies the hypothesis `h`, which holds for each `n`, to the number `0`. Chapter 2 explains why this is a proof.
:::

::: check chk:ide-file
1. What does `#eval (3 : ℕ) - 5 + 5` print, and what does `#eval (3 : ℤ) - 5 + 5` print?
2. Which commands of this section add a name to the file, and which only ask a question?
3. How do you type `∀ x ∈ s, x ≤ 3`?
:::
