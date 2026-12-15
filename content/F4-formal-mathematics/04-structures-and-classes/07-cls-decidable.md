---
title: Decidable propositions
---

A program can branch on a Boolean, but not on a proposition. In Lean, `Prop` and `Bool` are different types: a proposition is a type of proofs, and a Boolean is one of two values. Yet you write `if n % 2 = 0 then ... else ...`, with a proposition after `if`. This section shows the class that makes this work, and what happens when no instance exists.

## The class Decidable

```lean
#check @ite
#print Decidable
```

```text
@ite : {α : Sort u_1} → (c : Prop) → [h : Decidable c] → α → α → α
class Decidable (p : Prop) : Type
number of parameters: 1
fields:
  Decidable.decide : Bool
  Decidable.reflects_decide : (decide p).Reflects p
constructor:
  Decidable.intro {p : Prop} (decide : Bool) (reflects_decide : decide.Reflects p) : Decidable p
```

The function `ite` is the `if` of Lean. Its condition `c` is a proposition, and it takes an instance of `Decidable c`. That instance holds a Boolean `decide`, and a proof that the Boolean reflects `p`: it is `true` when `p` holds and `false` when `p` fails. The `if` branches on the Boolean.

::: definition def:cls-decidable (Decidable proposition) {lean="none: the class Decidable of the core library"}
A proposition $p$ is **decidable** when there is an instance of `Decidable p`: a Boolean, with a proof that the Boolean is `true` exactly when $p$ holds. A predicate is decidable when each of its values is.
:::

The core library and Mathlib have instances for the propositions that a program can test. Equality and order of natural numbers are decidable, and so are the connectives of decidable propositions:

```lean
#synth DecidableEq ℕ
#print instDecidableEqNat
#check @instDecidableAnd
#synth Decidable (3 < 5 ∧ 2 ∣ 8)
#synth Decidable (Nat.Prime 97)
```

```text
instDecidableEqNat
@[instance_reducible] def instDecidableEqNat : DecidableEq ℕ :=
Nat.decEq
@instDecidableAnd : {p q : Prop} → [dp : Decidable p] → [dq : Decidable q] → Decidable (p ∧ q)
instDecidableAnd
Nat.decidablePrime 97
```

`Nat.decEq` is the function that compares two natural numbers, and `instDecidableAnd` makes a decision of $p \land q$ from decisions of $p$ and $q$. Instance search builds the decision of a compound proposition from these rules, as it built the module of Section 4.4. @fig:cls-decidable shows the way from a proposition to a Boolean.

::: figure fig:cls-decidable {fig=f4-cls-decidable width=1.0}
From a proposition to a Boolean. Instance search gives an instance of `Decidable p`, whose field `decide` is a Boolean, and whose second field links the Boolean to `p`. An `if` branches on the Boolean; the tactic `decide` checks that it is `true` and gets a proof of `p`. For `∀ x : ℝ, x = x` the search fails, and neither step is possible.
:::

The function `decide` turns a decidable proposition into a Boolean, and `#eval` does it by itself:

```lean
#eval (10 : ℕ) ∣ 30
#eval decide ((7 : ℕ) < 3)
#eval decide (∃ n, n < 5 ∧ n * n = 9)
#eval decide (∀ n < 20, n * n ≠ 50)
def F4.parity (n : ℕ) : String := if n % 2 = 0 then "even" else "odd"
#eval F4.parity 7
```

```text
true
false
true
true
"odd"
```

The third and the fourth lines have quantifiers. A quantifier over all natural numbers is not decidable in general, but one with a bound is: the instance tests each $n$ below the bound.

## The tactic decide

The tactic `decide` proves a decidable proposition by computing. It evaluates the Boolean of the instance, and if the Boolean is `true`, the field `reflects_decide` gives a proof. With `show_term`, Lean prints the term that the tactic made:

```lean
example : Nat.Prime 97 := by show_term decide
```

```text
Try this:
  [apply] exact of_decide_eq_true (id (Eq.refl true))
```

The proof is `Eq.refl true`, a proof that `true = true`. The kernel accepts it as a proof of `decide (Nat.Prime 97) = true`, since the two sides are equal by computation. The lemma `of_decide_eq_true` then gives `Nat.Prime 97`. So the kernel itself runs the test of primality, with the trial divisions of `Nat.decidablePrime`. This is safe, since the kernel checks each step. It is slow for large numbers; Chapter 3 met `native_decide`, which runs compiled code in place of the kernel and adds an axiom.

## No decision

Equality of real numbers is not decidable by a program. In Mathlib a real number is a class of Cauchy sequences of rational numbers. No program can test whether two such sequences have the same limit, since it would have to look at infinitely many terms. So the search for an instance fails:

```text
#eval ∀ x : ℝ, x = x
```

```text
error: failed to synthesize
  Decidable (∀ (x : ℝ), x = x)

Hint: Additional diagnostic information may be available using the `set_option diagnostics true` command.
```

Still, Mathlib states that each proposition is decidable, by classical logic:

```lean
#check @Classical.propDecidable
```

```text
Classical.propDecidable : (a : Prop) → Decidable a
```

This instance uses the axiom of choice. It gives a value of `Decidable p` with no program in it: the Boolean exists, but nothing computes it. Mathlib makes `Real.decidableEq` from it, so a definition by cases on real numbers type checks, but it cannot run:

```text
def F4.f (x : ℝ) : ℕ := if x = 0 then 0 else 1
```

```text
error: failed to compile definition, consider marking it as 'noncomputable' because it depends on 'Real.decidableEq', which is 'noncomputable'
```

```lean
noncomputable def F4.g (x : ℝ) : ℕ := if x = 0 then 0 else 1
#check F4.g
```

```text
F4.g (x : ℝ) : ℕ
```

The word `noncomputable` tells Lean not to make code for `F4.g`. The definition is still a function, and you can prove facts about it, such as `F4.g 0 = 0`. Most of the analysis of Mathlib is noncomputable in this way. The decidable propositions are the part of mathematics where proof and computation meet, and the tactic `decide` works there.

::: check chk:cls-decidable
1. What are the two fields of an instance of `Decidable p`?
2. Why does `#eval decide (∀ n < 20, n * n ≠ 50)` work, while a quantifier over all of `ℕ` does not?
3. Why does `def F4.f (x : ℝ) : ℕ := if x = 0 then 0 else 1` fail, and what does `noncomputable` change?
:::
