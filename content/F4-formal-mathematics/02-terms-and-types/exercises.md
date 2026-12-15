---
title: Exercises
---

::: exercise exr:typ-check-ten {level=1 lean=true}
Write down the type of each term. Then check your answers with `#check`.

```lean
#check 7
#check (7 : ℤ) - 10
#check (1, (2 : ℝ))
#check [true, false]
#check fun (n : ℕ) => n = 0
#check ∃ n : ℕ, n > 3
#check @Nat.succ
#check (Nat.succ, Nat.pred)
#check ℕ × Bool
#check Fin
```
:::

::: exercise exr:typ-five-funs {level=1 lean=true}
Write each function with `fun`, and check it with `#eval` on two values. (a) The function $x \mapsto 3x + 1$ on `ℤ`. (b) The function that swaps the two parts of a pair in `ℕ × Bool`. (c) The function that takes `f : ℕ → ℕ` and gives `f 0 + f 1`. (d) The composition $g \circ f$ for `f g : ℕ → ℕ`, as a function of `f` and `g`. (e) The function that sends `n` to the list `[n, n, n]`.
:::

::: exercise exr:typ-tautologies {level=1 lean=true}
Prove each statement with a term, with no tactic.

```lean
example (p q : Prop) : p → q → p := sorry
example (p q : Prop) : p ∧ q → p ∨ q := sorry
example (p q r : Prop) : (p → q → r) → (p → q) → p → r := sorry
example (p : Prop) : ¬(p ∧ ¬p) := sorry
example (p q : Prop) : (p ∨ q) ∧ ¬p → q := sorry
```
:::

::: exercise exr:typ-universe-of {level=1 lean=true}
Give the type of each term: `Bool`, `Bool → Prop`, `Prop → Bool`, `Type → Type`, `∀ n : ℕ, n = n`, `List Prop`, `List Type`. For which of them is the type `Prop`, and why?
:::

::: exercise exr:typ-curry {level=2 lean=true}
Prove with a term that `(p ∧ q → r) ↔ (p → q → r)`. Then explain how this equivalence matches the curried form of a function of two arguments in @sec:typ-functions.
:::

::: exercise exr:typ-de-morgan {level=2 lean=true}
Prove the three laws of de Morgan below as terms. The third one needs the excluded middle: start with `(Classical.em p).elim`.

```lean
example (p q : Prop) : ¬(p ∨ q) ↔ ¬p ∧ ¬q := sorry
example (p q : Prop) : ¬p ∨ ¬q → ¬(p ∧ q) := sorry
example (p q : Prop) : ¬(p ∧ q) → ¬p ∨ ¬q := sorry
```
:::

::: exercise exr:typ-exists {level=2 lean=true}
Prove with terms. Then say why the converse of the first statement is false, with an example of `P` and `Q`.

```lean
example (P Q : ℕ → Prop) : (∃ x, P x ∧ Q x) → (∃ x, P x) ∧ (∃ x, Q x) := sorry
example (P : ℕ → Prop) : (¬∃ x, P x) ↔ ∀ x, ¬P x := sorry
```
:::

::: exercise exr:typ-compose {level=2 lean=true}
Define `compose {α β γ : Type} (g : β → γ) (f : α → β) : α → γ`. Find the type of `@compose`, and say which arguments are implicit and why Lean can find them.
:::

::: exercise exr:typ-tree-size {level=2 lean=true}
For the type `BTree` of @sec:typ-inductive, define `BTree.size`, the number of nodes `node`. Prove that `t.mirror.size = t.size` for each tree `t`, by induction on `t`.
:::

::: exercise exr:typ-append {level=2 lean=true}
For the type `MyList` of @sec:typ-inductive, define `append : MyList α → MyList α → MyList α` by recursion on the first list. Prove that `append nil l = l` and that `append l nil = l`. Which of the two proofs is `rfl`, and why?
:::

::: exercise exr:typ-option {level=2 lean=true}
Define `head? : List α → Option α`, which gives the first term of a list, or `none` for the empty list. Then prove that `head? (a :: l) = some a`, and that `head? l = none` exactly when `l = []`.
:::

::: exercise exr:typ-rfl-or-not {level=2 lean=true}
For each equation with `n : ℕ`, say whether `rfl` proves it, and check with Lean: (a) `n + 1 = Nat.succ n`; (b) `1 + n = Nat.succ n`; (c) `n * 0 = 0`; (d) `0 * n = 0`; (e) `n * 1 = n`; (f) `2 * 3 = 6`; (g) `[1, 2] ++ [3] = [1, 2, 3]`. For each one that is not `rfl`, find the lemma of Mathlib that proves it.
:::

::: exercise exr:typ-add-left {level=3 lean=true source=buzzard2023}
Here is the type `MyNat` of F1, @sec:numbers-in-lean with its addition, by recursion on the second argument, and a second addition `add'` by recursion on the first argument.

```lean
inductive MyNat where
  | zero : MyNat
  | succ (n : MyNat) : MyNat

namespace MyNat

def add : MyNat → MyNat → MyNat
  | m, zero => m
  | m, succ n => succ (add m n)

def add' : MyNat → MyNat → MyNat
  | zero, n => n
  | succ m, n => succ (add' m n)

theorem add'_eq_add (m n : MyNat) : add' m n = add m n := sorry

end MyNat
```

Prove `add'_eq_add`. Find first which equations of each function hold by `rfl`.
:::

::: exercise exr:typ-even {level=3 lean=true}
Define the even numbers as an inductive family:

```lean
inductive Ev : ℕ → Prop where
  | zero : Ev 0
  | step (n : ℕ) : Ev n → Ev (n + 2)

theorem ev_iff (n : ℕ) : Ev n ↔ n % 2 = 0 := sorry
```

Prove `ev_iff`. For the direction from left to right, use induction on the proof of `Ev n`. For the other direction, use a strong induction on `n`, or prove `Ev (2 * k)` for each `k` first.
:::

::: exercise exr:typ-btree-rec {level=3 lean=true}
Write the function `BTree.sum` of @sec:typ-inductive with the recursor `BTree.rec` in place of the cases, and prove that the two definitions agree on each tree. Use `#check @F4.BTree.rec` to see the arguments of the recursor.
:::

::: exercise exr:typ-ackermann {level=4 lean=true source=avigad2024tpil}
The Ackermann function is defined by $A(0, n) = n + 1$, $A(m + 1, 0) = A(m, 1)$ and $A(m + 1, n + 1) = A(m, A(m + 1, n))$. Define it in Lean. The last call is not on a smaller second argument, so Lean needs a measure: give `termination_by` with the pair of the two arguments, ordered by the first and then by the second. Explain why this order of pairs has no infinite chain that goes down at each step, and check that each of the three recursive calls goes down in it.
:::

::: exercise exr:typ-girard {level=4 source=hurkens1995}
Explain in words the steps of Girard's paradox in a type theory with `U : U`, after Hurkens. What plays the role of the collection of all well-founded orders, and where does `U : U` enter? Compare with the paradox of Burali-Forti in set theory.
:::

::: exercise exr:typ-go-checker {level=2 compute=true}
Run the type checker `examples/F4/stlc` on ten terms: five that prove tautologies of your own choice, and five that fail. For each failure, predict the message before you run the program. Then add the term for `(p → q) → (p × r) → (q × r)` to the tests.
:::
