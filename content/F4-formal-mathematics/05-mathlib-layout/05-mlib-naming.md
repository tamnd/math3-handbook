---
title: The naming conventions
---

No person can learn the names of 270 000 theorems. But in Mathlib, the name of a theorem is made from its statement by fixed rules, so you can often guess a name you have never seen, and read a statement from a name. These rules are the naming conventions.

::: definition def:mlib-naming-convention (Naming convention) {lean="none: a rule for writers and reviewers, not a declaration"}
The **naming conventions** of Mathlib are the rules that give a declaration its name from its kind and its statement. A theorem gets a name in `snake_case` made of the words for the symbols of its conclusion, read from left to right, with `_of_` and the words for its hypotheses after them.
:::

## The case of a name

The case of a name says what kind of thing the declaration is.

- Theorems, and all proofs of propositions, have names in `snake_case`: `mul_comm`, `le_of_lt`.
- Types, propositions, structures and classes have names in `UpperCamelCase`: `Finset`, `LinearMap`, `Module`.
- A function has the case of what it returns. `Nat.Prime` returns a proposition, so it is `UpperCamelCase`. `Nat.succ` and `Finset.card` return numbers, so they are in `lowerCamelCase`.
- A name in `UpperCamelCase` that is part of a theorem name is written in `lowerCamelCase`: `Nat.prime_def_lt` is a theorem about `Nat.Prime`.

## Symbols as words

In the name of a theorem, each symbol of the statement becomes a word. The table gives the common ones.

| Symbol | Word | Symbol | Word | Symbol | Word |
| --- | --- | --- | --- | --- | --- |
| `+` | `add` | `≤` | `le` | `0` | `zero` |
| `*` | `mul` | `<` | `lt` | `1` | `one` |
| `-` (binary) | `sub` | `=` | `eq` | `⊆` | `subset` |
| `-` (unary) | `neg` | `≠` | `ne` | `∣` | `dvd` |
| `/` | `div` | `¬` | `not` | `∈` | `mem` |
| `⁻¹` | `inv` | `↔` | `iff` | `∑` | `sum` |
| `^` | `pow` | `∧`, `∨` | `and`, `or` | `∘` | `comp` |

Some facts about $0$ have their own words: `pos` for `0 < a`, `nonneg` for `0 ≤ a`, `neg` for `a < 0`, `nonpos` for `a ≤ 0`, and `ne_zero` for `a ≠ 0`. Mathlib states facts with `≤` and `<`, not with `≥` and `>`, so a name with `ge` or `gt` is rare: `ne_of_gt` is one, and its hypothesis is `b < a`. Words for laws are short: `comm`, `assoc`, `refl`, `symm`, `trans`, `antisymm`, `cancel`, `inj`.

The words follow the order of the symbols, so `mul_add` is about `a * (b + c)` and `add_mul` about `(a + b) * c`. For an equation, the name often describes only the left side: `zero_add` is `0 + a = a`, and `two_mul` is `2 * n = n + n`.

## Conclusions and hypotheses

The name says the conclusion first. The hypotheses come after `_of_`, in the order in which they appear. @fig:mlib-name-parts cuts two names into their parts.

::: figure fig:mlib-name-parts {fig=f4-mlib-name-parts width=0.65}
Two names of Mathlib cut into words. `Nat.succ_le_iff` is in the namespace `Nat`, and its words are the symbols of its left side, then `iff`. `le_of_lt` names its conclusion `le`, then `of`, then its hypothesis `lt`.
:::

A theorem whose statement is `↔` names its left side and then `iff`, or both sides when the left side is not enough to tell the theorem apart. Many names leave out the hypotheses that are clear from the context. This table gives names from the pin with their statements, as `#check` prints them.

| Name | Statement | Reading |
| ------------------------ | ---------------------------------- | ------------------------------------ |
| `le_of_lt` | `a < b → a ≤ b` | `le`, from `lt` |
| `lt_of_le_of_lt` | `a ≤ b → b < c → a < c` | `lt`, from `le` and `lt` |
| `mul_pos` | `0 < a → 0 < b → 0 < a * b` | `a * b` is positive |
| `sq_nonneg` | `0 ≤ a ^ 2` | a square is not negative |
| `ne_of_gt` | `b < a → a ≠ b` | `ne`, from `gt` |
| `Nat.succ_le_iff` | `m.succ ≤ n ↔ m < n` | the left side, then `iff` |
| `not_lt` | `¬a < b ↔ b ≤ a` | the left side, then nothing |
| `lt_iff_le_and_ne` | `a < b ↔ a ≤ b ∧ a ≠ b` | both sides |
| `Nat.pos_of_ne_zero` | `n ≠ 0 → 0 < n` | `pos`, from `ne_zero` |
| `Finset.card_le_card` | `s ⊆ t → s.card ≤ t.card` | the conclusion only |
| `Nat.Prime.two_le` | `Nat.Prime p → 2 ≤ p` | in the namespace of the hypothesis |
| `Odd.add_odd` | `Odd a → Odd b → Even (a + b)` | in the namespace of the first hypothesis |

The last two rows show names made for dot notation: the theorem is in the namespace of the type of its first hypothesis, so that `hp.two_le` works for `hp : p.Prime`, as in Section 5.4.

With these rules you can write a proof from a guess, and Lean tells you at once if the guess is wrong:

```lean
example (a b : ℝ) (ha : 0 < a) (hb : 0 < b) : 0 < a * b := mul_pos ha hb
example (a : ℝ) : 0 ≤ a ^ 2 := sq_nonneg a
example (m n : ℕ) (h : m < n) : m.succ ≤ n := Nat.succ_le_iff.mpr h
example (a b : ℤ) (h : a < b) : a ≤ b := le_of_lt h
example (a b c : ℝ) (hc : 0 < c) (h : a * c ≤ b) : a ≤ b / c := (le_div_iff₀ hc).mpr h
```

## Left, right, primes and subscripts

When two theorems differ only in the side of a term, the words `left` and `right` say which side. The two cancel laws of subtraction:

```lean
#check add_sub_cancel_left
#check add_sub_cancel_right
```

```text
add_sub_cancel_left.{u_3} {G : Type u_3} [AddCommGroup G] (a b : G) : a + b - a = b
add_sub_cancel_right.{u_1} {G : Type u_1} [AddGroup G] (a b : G) : a + b - b = a
```

Which term the word refers to is a choice that differs from one family of theorems to the next, and a choice can change. At the end of 2023, `add_le_add_left` stated `b ≤ c → a + b ≤ a + c`, with the fixed term `a` on the left. At the pin, it states the other form:

```lean
#check add_le_add_left
```

```text
add_le_add_left.{u_1} {α : Type u_1} {b c : α} [Add α] [LE α] [i : AddRightMono α] (bc : b ≤ c) (a : α) :
  b + a ≤ c + a
```

So check a name with `left` or `right` before you use it. The prime `'` marks a variant of a theorem that has the name without the prime, often with other hypotheses or a weaker class. The subscript `₀` marks a version for a structure with a zero, as a field or a group with zero: `le_div_iff₀` needs `0 < c`, and it is stated for any `GroupWithZero` with an order.

## Finding a name

When the rules give a name that does not exist, Lean says `Unknown identifier`. Then the tactic `exact?` of Section 1.6 searches the library for a theorem that closes the goal. Chapter 6 gives this search and the others: by the form of a statement, and by a statement in words.

::: check chk:mlib-naming
1. Guess the name of the theorem `a * b = b * a`, and of the theorem `0 ≤ a → 0 ≤ b → 0 ≤ a + b`.
2. Read the statement of `Nat.lt_succ_iff`.
3. What does `div_self` say, and which hypothesis must it have?
:::
