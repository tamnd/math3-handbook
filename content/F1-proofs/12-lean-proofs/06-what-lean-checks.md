---
title: What Lean checks
---

When Lean accepts a proof, each step of it follows from the rules of logic, the definitions and the axioms. No step is skipped, and no case is forgotten. This is much more than a reader can check by hand. But Lean checks the proof of the statement that you wrote. It does not check that the statement says what you meant. This section shows what Lean checks, and four ways in which a correct proof proves the wrong thing.

## The axioms behind a proof

The command `#print axioms` lists the axioms that a theorem uses, through all the lemmas that its proof uses. Here it is applied to `exists_prime_gt`, the theorem of @exr:pc-lean-euclid: for each $n$ there is a prime $p$ with $n < p$. Its full proof is in the solutions of Chapter 9.

```lean
#print axioms exists_prime_gt
```

```text
'exists_prime_gt' depends on axioms: [propext, Classical.choice, Quot.sound]
```

These are the three standard axioms of Mathlib. The axiom `propext` says that two equivalent statements are equal, `Classical.choice` is the axiom of choice, and `Quot.sound` is the rule for quotient sets, which Chapter 6 built from equivalence classes. Mathlib uses them everywhere, and a proof with only these three is complete.

A proof that uses `sorry` is not complete. Lean accepts the file with a warning, and `#print axioms` shows the gap:

```lean
theorem bad_sorry (n : ℕ) : n * n = n + n := by sorry
#print axioms bad_sorry
```

```text
'bad_sorry' depends on axioms: [sorryAx]
```

The axiom `sorryAx` proves every statement, also false ones: the statement above is false for $n = 1$. So the first check of a Lean proof is that it has no `sorry` and no warning about one.

## A statement that says less than its name

The name of a theorem is only a name. Lean does not read it.

```lean
theorem infinitely_many_primes : ∃ p : ℕ, p.Prime := ⟨2, Nat.prime_two⟩
```

Lean accepts this, since 2 is a prime. But the statement says only that a prime exists. A statement of the infinitude of primes must say that for each $n$ there is a prime above $n$, as `exists_prime_gt` does, or that the set of primes is infinite. @fig:statement-intent puts the two statements side by side.

::: figure fig:statement-intent {fig=f1-statement-intent width=1.0}
Two statements that Lean accepts. (a) The theorem named `infinitely_many_primes` states only $\exists p$, $p$ prime, and the prime 2 is a proof. (b) The theorem `exists_prime_gt` states $\forall n \; \exists p$, $n < p$ and $p$ prime. Only (b) says that there are infinitely many primes.
:::

## Hypotheses that cannot hold

A theorem with contradictory hypotheses proves anything.

```lean
theorem odd_bad (n : ℕ) (h1 : n < 3) (h2 : 5 < n) : n = 100 := by
  omega
```

No natural number is less than 3 and greater than 5, so the theorem holds for each $n$, in the way that "if $P$ then $Q$" is true when $P$ is false (Chapter 1). Such a theorem is true and useless. The fault is often less clear, for example a hypothesis `0 < x` together with `x < 0` hidden in a definition. When a proof of a hard statement is suspiciously short, check that its hypotheses can hold, by giving an example that satisfies them all.

## Operations that differ from the paper

In Lean each function is defined for all inputs. So subtraction on $\mathbb{N}$ and division must give some value in the cases where the paper says "not defined".

```lean
#eval (2 : ℕ) - 5      -- 0
#eval (7 : ℕ) / 2      -- 3
#eval (1 : ℚ) / 0      -- 0
```

Subtraction on $\mathbb{N}$ stops at 0, division on $\mathbb{N}$ drops the remainder, and division by 0 gives 0. These are definitions, not faults, and they make many lemmas simpler to state. But a statement can be true in Lean and false on paper, or the reverse. For example, `a - b + b = a` is false in $\mathbb{N}$ for $a = 2$ and $b = 5$, and it is true with the hypothesis `b ≤ a`:

```lean
theorem sub_add_cancel' (a b : ℕ) (h : b ≤ a) : a - b + b = a := by
  omega
```

When a statement has a subtraction or a division, check the cases where the paper would not allow it.

## Definitions that differ from the intent

A definition can be wrong in the same way as a statement. Here is a definition of a prime that copies the words "its only divisors are 1 and itself":

```lean
def MyPrime (p : ℕ) : Prop := ∀ d, d ∣ p → d = 1 ∨ d = p

example : MyPrime 1 := by
  intro d hd
  left
  exact Nat.dvd_one.mp hd
```

The number 1 satisfies the definition, but 1 is not a prime. The words forgot the condition $p \geq 2$: a prime is a natural number $p \geq 2$ whose only positive divisors are 1 and $p$ (@def:prime). Each theorem about `MyPrime` is now a theorem about a different set of numbers. A test of a definition is to prove that it agrees with Mathlib's definition, or to check it on small cases: 0, 1, 2, 4.

::: check chk:lp-checks
1. Is `∀ n : ℕ, n - 1 < n` true in Lean? If not, give a counterexample, and fix the statement.
2. Write a statement in Lean, with its name, that Lean proves at once and that says less than its name.
3. Which number does `MyPrime` accept that is not prime? Is 0 accepted?
:::
