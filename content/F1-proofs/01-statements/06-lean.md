---
title: A first look at Lean
---

A proof is written for a reader, who checks each step. A computer can check proofs too, if we write them in a language it can read. Lean is such a language and such a program [@demoura2021]. Mathematicians use it with a large library of checked mathematics, Mathlib [@mathlib2026]. This book shows some proofs in Lean next to the proofs in words. In this section you learn to read the shape of a line of Lean. You do not need to install anything: the web editor at live.lean-lang.org runs Lean in a browser, and you can type the examples there.

## Statements and proofs

Here is a first line of Lean.

```lean
theorem two_plus_two : 2 + 2 = 4 := rfl
```

It has four parts, which @fig:stmt-lean-anatomy marks on a longer line. The word `theorem` starts a claim. Then comes a name, `two_plus_two`, so that later lines can use the result. After the colon comes the statement, `2 + 2 = 4`. After `:=` comes the proof. Here the proof is `rfl`, short for "reflexivity": both sides of the equation compute to the same number, and Lean checks this by computing. When Lean accepts the line, it shows no message. If the statement is false, the proof fails:

```lean
example : 2 + 2 = 5 := rfl
```

Lean answers this line with an error, which says that `rfl` does not prove `2 + 2 = 5`. The word `example` makes a claim without a name. Lean accepts a line only when the proof proves exactly the statement, and it accepts no proof of a false statement.

::: figure fig:stmt-lean-anatomy {fig=f1-lean-anatomy width=1}
The parts of a line of Lean: the keyword, the name of the result, the hypotheses with their names, the statement after the colon, and the proof after `:=`.
:::

## The connectives in Lean

In Lean a statement has the type `Prop`, short for proposition. The connectives of this chapter have the symbols of the table below. In the web editor you type a symbol with a backslash and a word: `\and` gives `∧`, `\or` gives `∨`, `\not` gives `¬`, `\to` gives `→` and `\iff` gives `↔`.

| In this book | In Lean | Typed as |
| --- | --- | --- |
| $\neg p$ | `¬p` | `\not` |
| $p \wedge q$ | `p ∧ q` | `\and` |
| $p \vee q$ | `p ∨ q` | `\or` |
| $p \Rightarrow q$ | `p → q` | `\to` |
| $p \Leftrightarrow q$ | `p ↔ q` | `\iff` |

Lean writes an implication with a thin arrow. A proof of $p \wedge q$ is a pair: a proof of $p$ and a proof of $q$. If `h` is a proof of `p ∧ q`, then `h.1` is a proof of `p` and `h.2` is a proof of `q`. With angle brackets we build a pair. So this line proves that $p \wedge q$ implies $q \wedge p$:

```lean
theorem swap_parts (p q : Prop) (h : p ∧ q) : q ∧ p := ⟨h.2, h.1⟩
```

Read it from left to right. Let `p` and `q` be statements. Suppose that `h` is a proof of `p ∧ q`. Then `q ∧ p` holds, and the proof is the pair of `h.2`, a proof of `q`, and `h.1`, a proof of `p`. The parts in round brackets before the colon are the hypotheses, each with a name.

A proof of $p \Rightarrow q$ works like a machine: give it a proof of $p$, and it gives a proof of $q$. To use the machine, write it before its input. So modus ponens, from @prop:stmt-argument-forms, is one line:

```lean
theorem mp_example (p q : Prop) (hp : p) (hpq : p → q) : q := hpq hp
```

Modus tollens takes one more step. In Lean, a proof of `¬q` is a machine that turns a proof of `q` into a contradiction. To prove `¬p`, we build a machine that takes a proof `hp` of `p` and feeds `hpq hp`, a proof of `q`, to `hnq`:

```lean
theorem mt_example (p q : Prop) (hpq : p → q) (hnq : ¬q) : ¬p :=
  fun hp => hnq (hpq hp)
```

The word `fun` builds a machine: `fun hp => ...` means "given `hp`, return ...". Do not worry if this line looks strange now. Chapter 3 writes proofs in Lean step by step, with the goal in view at each step.

## Laws from the library

Mathlib has the laws of @sec:equivalence under names. The second law of De Morgan is `not_or`, and the first is `not_and_or`. The law of the excluded middle is `Classical.em`. A proof can use a law by its name:

```lean
example (p q : Prop) : ¬(p ∨ q) ↔ ¬p ∧ ¬q := not_or

example (p : Prop) : p ∨ ¬p := Classical.em p
```

The word "classical" is a sign of a choice. Our truth tables assume that each statement is true or false, and so $p \vee \neg p$ is a tautology. Some logicians do not assume this, and Lean keeps the proofs that use it apart from the others. All mathematics in this book is classical, as is most mathematics in use.

Lean checks a proof, but it does not tell you why a statement is true. The proof in words gives the reason, and it is the part of this book that you must read. The Lean lines show that the proof in words leaves no gap, and they show the shape of the argument in a short form.

::: check chk:stmt-lean
1. In the line `theorem mp_example (p q : Prop) (hp : p) (hpq : p → q) : q := hpq hp`, what are the name, the hypotheses, the statement and the proof?
2. Write in symbols of this book the statement that the line `example (p q : Prop) (h : p ∧ q) : p := h.1` proves.
3. Does Lean accept `example : 3 + 4 = 7 := rfl`? And `example : 3 + 4 = 8 := rfl`?
:::
