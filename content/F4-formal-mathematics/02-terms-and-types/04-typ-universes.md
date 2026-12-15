---
title: Universes
---

Each term has a type, and a type is a term. So a type has a type too. This section says what the types of types are, and why there is not one type of all types.

## Types of types

The answer of `#check ℕ` in @sec:typ-terms was `ℕ : Type`. The type `Type` holds the types of everyday objects: `ℕ`, `ℝ`, `Bool`, `List ℕ`, `ℕ → ℝ`. But `Type` is a term too.

```lean
#check Type
#check Type 1
#check Prop
#check Type → Type
#check List
```

```text
Type : Type 1
Type 1 : Type 2
Prop : Type
Type → Type : Type 1
List.{u} (α : Type u) : Type u
```

::: definition def:typ-universe (Universe) {lean="none: the universes Sort u are primitives of the type theory"}
A **universe** is a type whose terms are types. Lean has the universes `Sort u`, one for each level $u = 0, 1, 2, \dots$, with `Sort u : Sort (u + 1)`. The universe `Sort 0` is written `Prop`, and `Sort (u + 1)` is written `Type u`, so `Type` is `Type 0`, which is `Sort 1`.
:::

@fig:typ-universe-ladder draws the universes as a stack. Each universe is a term of the universe above it. The function type `Type → Type` lives one level up from `Type`, because it is a type of functions that take types. The definition of `List` takes a type `α` in any universe `Type u`, and gives a type in the same universe; the name `u` is a *universe variable*, and `List.{u}` shows it.

::: figure fig:typ-universe-ladder {fig=f4-typ-universe-ladder width=1.0}
The universes of Lean as a stack of bands. Each band is one universe, with its name on the left: `Prop` is `Sort 0`, `Type` is `Sort 1`, and so on. The band `Prop` holds the statements `2 + 2 = 4` and `∀ n : ℕ, n + 0 = n`, with proofs of them below. The band `Type` holds `ℕ`, `ℝ` and `ℕ → ℝ`, with the terms `3` and `2.5` below. A dashed line joins each band name to the band above, which holds that name as a term.
:::

## Prop

The bottom universe, `Prop`, is the **type of propositions**. Its terms are statements, such as `2 + 2 = 4`, `∀ n : ℕ, n + 0 = n` and `False`. A statement is a type, and its terms are its proofs. So there are three levels: a proof `h`, the statement `p` it proves, and `Prop`.

```lean
example : Prop := 2 + 2 = 4
example : 2 + 2 = 4 := rfl
#check (rfl : 2 + 2 = 4)
```

```text
rfl : 2 + 2 = 2 + 2
```

The first line gives a term of `Prop`, the statement. The second line gives a term of the statement, a proof. The third line prints the type of `rfl` as `2 + 2 = 2 + 2`, since `rfl` proves `a = a`; Lean accepts it for `2 + 2 = 4` because `4` and `2 + 2` compute to the same value (@sec:typ-defeq). The next section reads each connective of logic in this way. `Prop` differs from `Type` in two rules. A function type whose values are in `Prop` is in `Prop` again, wherever its argument comes from: `∀ α : Type, α = α` is a statement, though it quantifies over all types. And two proofs of one statement are equal (@prop:typ-proof-irrelevance).

## No type of all types

Why not one universe `Type` with `Type : Type`? Then every type would be in it, and the stack would have one level. Martin-Löf's first type theory of 1971 had this rule. Girard showed in 1972 that the theory is then inconsistent: there is a term of type `False`. The argument follows the paradox of Burali-Forti about the collection of all well orders, a cousin of the paradox of Russell about the set of all sets that are not elements of themselves.

::: proposition prop:typ-no-type-in-type (No type of all types) {lean="none: a fact about type theories, not a statement inside Lean"}
A type theory with dependent function types and a universe `U` with `U : U` is inconsistent: it has a closed term of the empty type.
:::

::: proof
F7 gives the proof. The idea, after Girard and in the short form of Hurkens [@hurkens1995], is the following. With `U : U`, one can form the type of all well-founded orders, order it by the relation "is an initial part of", and show that this order is itself well founded. Then it is a proper initial part of itself, which is impossible in a well-founded order. Each step is a term, and the last step is a term of `False`.
:::

Lean keeps the stack of levels, and Lean has no term `Type : Type`. Try `example : Type := Type`, and you get a type mismatch: `Type` has the type `Type 1`, not `Type`. Russell met the same problem in 1908, and his answer was a hierarchy of types too [@russell1908].

The levels cost little in practice. Most definitions of Mathlib take their types in `Type u` for a universe variable `u`, as `List.{u}` does, so that they work on every level. You seldom write a level yourself.

::: check chk:typ-universes
1. What are the types of `ℕ → Prop`, of `Prop → Prop` and of `Type → Prop`?
2. Is `∀ α : Type, α → α` a term of `Prop` or of `Type 1`? And `(α : Type) → α → α`?
3. Why does Lean reject `example : Type := Type`?
:::
