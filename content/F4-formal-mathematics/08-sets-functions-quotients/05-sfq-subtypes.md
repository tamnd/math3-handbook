---
title: Sets as types
---

A set `s : Set α` is a predicate, but many statements need a type: the domain of a function, the type of the terms in an `Equiv`, or the carrier of a structure. Section 4.2 met the subtype `{x : α // p x}` (@def:cls-subtype). This section shows that Mathlib turns each set into such a subtype, and what this means for functions and their proofs.

## The coercion from sets to types

When a set appears where Lean expects a type, Lean inserts the coercion `↥s`. It is the subtype `{x : α // x ∈ s}`, and a term of it is a pair of an element and a proof of membership:

```lean
def F4.nonneg : Set ℝ := {x | 0 ≤ x}

def F4.two : F4.nonneg := ⟨2, by norm_num [F4.nonneg]⟩

#check F4.two
#check (F4.two : ℝ)
```

```text
F4.two : ↑F4.nonneg
↑F4.two : ℝ
```

The type of `F4.two` prints as `↑F4.nonneg`: the arrow marks the coercion of the set to a type. The second line coerces back: from a term of the subtype to its value in `ℝ`, which is `Subtype.val`. For `x : ↥s`, the value is `x.val` or `(x : α)`, and the proof of membership is `x.property` or `x.2`. @fig:sfq-subtype draws the two directions.

::: figure fig:sfq-subtype {fig=f4-sfq-subtype width=1.0}
The subtype `↥s` of the set `s` of nonnegative reals. Each of its terms is a pair of a real number and a proof `h` that the number is in `s`, and `Subtype.val` sends the pair to the number. The number `-1` is a real number, but no term of `↥s` maps to it.
:::

The coercion works for every set. The whole set `Set.univ` becomes a type, and a function can take a set and then an element of it:

```lean
#check ((Set.univ : Set ℕ) : Type)
#check fun (s : Set ℕ) (x : s) => x.val + 1
```

```text
↑Set.univ : Type
fun s x => ↑x + 1 : (s : Set ℕ) → ↑s → ℕ
```

The second type is a dependent function type, as in Chapter 2: the type of the argument `x` depends on the argument `s`.

## Functions on a set

F1 often restricts a function to a part of its domain. Squaring is not injective on `ℝ`, but it is injective on the nonnegative reals. In Lean there are two ways to say this. The first way defines a function on the subtype. Its values must again lie in the subtype, so each value carries a proof:

```lean
def F4.sq : F4.nonneg → F4.nonneg := fun x => ⟨(x : ℝ) ^ 2, by
  show (0 : ℝ) ≤ (x : ℝ) ^ 2
  positivity⟩

example : Function.Injective F4.sq := by
  intro x y h
  have hx : (0 : ℝ) ≤ x := x.2
  have hy : (0 : ℝ) ≤ y := y.2
  have h' : (x : ℝ) ^ 2 = (y : ℝ) ^ 2 := congrArg Subtype.val h
  apply Subtype.ext
  nlinarith [sq_nonneg ((x : ℝ) - y), sq_nonneg ((x : ℝ) + y)]
```

The `show` line unfolds the membership `(x : ℝ) ^ 2 ∈ F4.nonneg` to an inequality that `positivity` proves. In the proof of injectivity, `h` is an equation of pairs. The term `congrArg Subtype.val h` turns it into an equation of the values, and `Subtype.ext` reduces the goal `x = y` to `(x : ℝ) = y` in the same way. Proofs of membership play no part in the equation, by proof irrelevance.

The second way keeps the function on `ℝ` and states injectivity on the set, with `Set.InjOn`:

```lean
example : Set.InjOn (fun x : ℝ => x ^ 2) {x | 0 ≤ x} := by
  intro x hx y hy h
  have hx' : 0 ≤ x := hx
  have hy' : 0 ≤ y := hy
  simp only at h
  nlinarith [sq_nonneg (x - y), sq_nonneg (x + y)]

example : ¬ Function.Injective (fun x : ℝ => x ^ 2) := by
  intro h
  have := @h (-1) 1 (by norm_num)
  norm_num at this
```

The second way is often easier, since no value needs a proof. Mathlib uses it for the statements of analysis: `Set.InjOn f s`, `Set.MapsTo f s t` and `Set.SurjOn f s t`. The first way is necessary when the result must be a type, for example for an `Equiv`. An injective map gives an equivalence onto its range, which is a set turned into a type:

```lean
#check Equiv.ofInjective (fun n : ℕ => 2 * n) (fun a b h => by simpa using h)
```

```text
Equiv.ofInjective (fun n => 2 * n) ⋯ : ℕ ≃ ↑(Set.range fun n => 2 * n)
```

This is the bijection of F1 between the natural numbers and the even numbers, in the form of @def:sfq-equiv.

::: check chk:sfq-subtypes
1. For `x : ↥s` with `s : Set ℝ`, what are `x.val` and `x.2`?
2. Why does the definition of `F4.sq` need a proof, while `fun x : ℝ => x ^ 2` does not?
3. Which statement is true: `Function.Injective (fun x : ℝ => x ^ 2)` or `Set.InjOn (fun x : ℝ => x ^ 2) {x | 0 ≤ x}`?
:::
