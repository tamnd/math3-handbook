---
title: Terms and their types
---

In set theory, an object can be an element of many sets: the number 3 is in $\mathbb{N}$, in $\mathbb{Z}$, in $\mathbb{R}$ and in $\{1, 2, 3\}$. Lean works in another way. Each object has exactly one type, fixed when the object is written, and Lean knows it without a proof. This section says what that means, and how Lean finds the type.

## Terms and types

An expression of Lean is a term. Numbers, functions, statements, proofs and types are all terms.

::: definition def:typ-typed-term (Typed term) {lean="none: typing is a judgement of the system, not a declaration"}
A **typed term** is a term $t$ together with its type $T$, written $t : T$ and read "$t$ has type $T$". In Lean each term has exactly one type. Lean computes it from the term and from the context, and it rejects a term to which it cannot give a type.
:::

The command `#check` prints a term and its type.

```lean
#check 3
#check (3 : ℝ)
#check true
#check "three"
#check [1, 2, 3]
#check (1, true)
#check ℕ
#check 2 + 2 = 4
```

```text
3 : ℕ
3 : ℝ
Bool.true : Bool
"three" : String
[1, 2, 3] : List ℕ
(1, true) : ℕ × Bool
ℕ : Type
2 + 2 = 4 : Prop
```

Each line is a judgement $t : T$. The type `List ℕ` is the type of lists of natural numbers, and `ℕ × Bool` is the type of pairs whose first entry is in `ℕ` and second in `Bool`. Two lines need a comment. The type `ℕ` is itself a term, of type `Type`; @sec:typ-universes says what `Type` is. The statement `2 + 2 = 4` is a term of type `Prop`, the type of propositions; @sec:typ-propositions says what its terms are.

A type is not a set. You cannot ask whether `3` is in `ℝ`: the judgement `3 : ℕ` is a fact about how the term was written, not a statement that Lean proves. So there is no term `3 ∈ ℕ` to prove. A *set* in Mathlib is a different thing, a predicate on a type: `{n : ℕ | n < 5}` has the type `Set ℕ`, and `3 ∈ {n : ℕ | n < 5}` is a statement with a proof. Chapter 8 comes back to sets.

## Numerals

The term `3` on its own has the type `ℕ`. The term `(3 : ℝ)` has the type `ℝ`. They are different terms, and Lean stores them in different ways. When Lean reads a numeral, it looks for the type that the place asks for, and if there is none, it takes `ℕ`.

```lean
#check (2 : ℕ) + 3
#check (2 : ℝ) + 3
#check 2 + (3 : ℤ)
#eval (7 : ℕ) / 2
#eval (7 : ℚ) / 2
```

```text
2 + 3 : ℕ
2 + 3 : ℝ
2 + 3 : ℤ
3
7 / 2
```

The sum `2 + 3` has one type, so both numerals get the type of the one that is fixed. In the second line, Lean makes the `3` a real number. In the third line, the `2` on the left becomes an integer, though Lean meets it first: Lean collects what it knows about the whole term before it fixes the types. Division shows why the type matters: in `ℕ`, $7 / 2$ is $3$, and in `ℚ` it is the fraction $7/2$. Lean does not compute with `ℝ` by `#eval`, since a real number is not data that a computer can store.

Behind the numeral is a function. A numeral `n` of a type `α` is the term `OfNat.ofNat n`, which a type gets from an *instance* of `OfNat`. Chapter 4 says what an instance is. For now it is enough that `ℕ`, `ℤ`, `ℚ`, `ℝ` and `ℂ` each have their own numerals.

## Coercion

A natural number is not a real number in Lean, since each term has one type. When a natural number stands where a real number is expected, Lean puts in a function that sends it to `ℝ`. This function is a *coercion*, and Lean prints it as an arrow `↑`.

```lean
example (n : ℕ) (x : ℝ) : ℝ := n + x
#check fun (n : ℕ) (x : ℝ) => n + x
```

```text
fun n x => ↑n + x : ℕ → ℝ → ℝ
```

The arrow `↑n` is the image of `n` in `ℝ`. Most of the time you do not see it, but it changes proofs: a fact about `n` in `ℕ` is not a fact about `↑n` in `ℝ` until a lemma moves it across. The tactic `push_cast` moves the arrows down to the variables, and `norm_cast` uses facts on both sides. Chapter 7 shows both.

::: example ex:typ-sub (The same subtraction in two types)
In `ℕ` there is no $-1$, and Lean defines $a - b$ to be $0$ when $a < b$. So the claim $(n - 1) + 1 = n$ is false for $n = 0$ in `ℕ`, and true for each integer.

```lean
example : ((0 : ℕ) - 1) + 1 = 1 := rfl
example (n : ℤ) : (n - 1) + 1 = n := by ring
```

The first line says that in `ℕ`, $(0 - 1) + 1 = 1$, not $0$. The tactic `ring` proves the second line for all integers. It does not prove the claim for `ℕ`, because the claim is false there. A proof about subtraction in `ℕ` needs the hypothesis $1 \le n$, and a tactic such as `omega` that knows the rule of `ℕ`.

```lean
example (n : ℕ) (h : 1 ≤ n) : (n - 1) + 1 = n := by omega
```
:::

::: check chk:typ-terms
1. What does Lean answer to `#check (1 : ℚ) / 3` and to `#check [(1 : ℝ), 2]`?
2. Why is `3 ∈ ℕ` not a statement in Lean, while `3 ∈ {n : ℕ | n < 5}` is one?
3. In `example (a b : ℕ) (h : a < b) : (a : ℤ) - b < 0`, where does Lean put a coercion?
:::
