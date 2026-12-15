---
title: Type classes
---

You write `a + b` for natural numbers, integers, real numbers, vectors and matrices, and each time the addition is another function. Lean picks the right one from the types of `a` and `b`. The mechanism is the type class: a structure whose values Lean finds by itself.

## Classes and instances

```lean
namespace F4
class Double (α : Type) where
  double : α → α
instance : Double ℕ where
  double n := 2 * n
instance : Double String where
  double s := s ++ s
#eval Double.double 21
#eval Double.double "ab"
end F4
```

```text
42
"abab"
```

::: definition def:cls-type-class (Type class) {lean="none: a command of Lean that declares a structure"}
A **type class** is a structure declared with `class` in the place of `structure`. Its projections take the value of the structure as an instance argument, written in square brackets, which Lean fills by itself.
:::

::: definition def:cls-instance (Instance) {lean="none: a command of Lean that declares a value"}
An **instance** of a class `C` is a value of type `C α` that is declared with `instance`. Lean keeps the instances in a table, and searches the table to fill each instance argument.
:::

The projection `Double.double` has the class value as an argument in square brackets:

```lean
namespace F4
#check @Double.double
def quad {α : Type} [Double α] (a : α) : α := Double.double (Double.double a)
#eval quad 5
end F4
```

```text
@Double.double : {α : Type} → [self : Double α] → α → α
20
```

A function such as `quad` works for each type that has an instance. The argument `[Double α]` says: the caller does not give it, and Lean finds it. For `quad 5`, Lean sees that `α` is `ℕ`, and it looks for a value of `Double ℕ` in the table. When there is none, it reports an error:

```text
error: failed to synthesize instance of type class
  Double Float

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.
```

A class can hold proofs too. Most classes of Mathlib hold operations and the axioms about them, as the structures of Section 4.1 did. The only change from a structure is that Lean finds the value.

## Notation through classes

The `+` of Lean is notation for a function of a class. With `pp.notation false` Lean shows it, and with `pp.explicit true` it shows the instances:

```lean
set_option pp.notation false in
#check fun a b : ℕ => a + b
set_option pp.explicit true in
#check fun a b : ℕ => a + b
```

```text
fun a b => HAdd.hAdd a b : Nat → Nat → Nat
fun a b => @HAdd.hAdd Nat Nat Nat (@instHAdd Nat instAddNat) a b : Nat → Nat → Nat
```

@fig:cls-notation follows `a + b` down to the addition of natural numbers. `HAdd α β γ` is the class of an addition of an `α` and a `β` with a result in `γ`; it allows sums of two types, such as a point and a vector. The instance `instHAdd` makes an `HAdd α α α` from an `Add α`, and `instAddNat` is the `Add ℕ` of the core library, whose field is the function `Nat.add` of Chapter 2.

::: figure fig:cls-notation {fig=f4-cls-notation width=1.0}
The way from `a + b` to `Nat.add a b`. The notation gives `HAdd.hAdd a b`. Instance search fills the argument of `HAdd ℕ ℕ ℕ` with `instHAdd`, which needs an `Add ℕ`, and the table gives `instAddNat`. Unfolding the instances gives the function of Chapter 2.
:::

So you give your own type a `+` by an instance of `Add`. Here it is for the points of Section 4.1:

```lean
namespace F4
structure Point where
  x : ℝ
  y : ℝ
instance : Add Point where
  add p q := ⟨p.x + q.x, p.y + q.y⟩
instance : Zero Point where
  zero := ⟨0, 0⟩
example (p q : Point) : (p + q).x = p.x + q.x := rfl
end F4
```

The proof is `rfl`: `p + q` unfolds through the instances to the anonymous constructor, and its projection `x` is `p.x + q.x`.

## Numerals and default instances

A numeral is notation too. `(2 : ℝ)` is `OfNat.ofNat 2`, with an instance of the class `OfNat ℝ 2`:

```lean
set_option pp.explicit true in
#check (2 : ℝ)
```

```text
@OfNat.ofNat Real (nat_lit 2) (@instOfNatAtLeastTwo Real (nat_lit 2) Real.instNatCast ⋯) : Real
```

When nothing fixes the type of a numeral, Lean uses a default instance, and the default for numerals is `ℕ`:

```lean
#check 2
#check 2 + 2
#check fun n => n + 1
#check (1 : ℝ) + 2
```

```text
2 : ℕ
2 + 2 : ℕ
fun n => n + 1 : ℕ → ℕ
1 + 2 : ℝ
```

In the last line, the type of `1` is fixed, and the `2` gets the same type through `HAdd`. A numeral without a type is a common cause of a surprise. In the statement below, the numbers are natural numbers, and the statement is true, because subtraction on `ℕ` stops at `0`:

```lean
example : 2 - 3 = 0 := rfl
```

::: check chk:cls-classes
1. In `def quad {α : Type} [Double α] (a : α)`, which arguments does the caller give, and which does Lean find?
2. What does Lean report for `#eval F4.quad (1.5 : Float)`, and why?
3. What is the type of `x` in `fun x => x * 3 + 1`, if nothing else fixes it?
:::
