---
title: Cardinality in Lean
---

This section shows how Lean and Mathlib state the results of this chapter. As in @sec:functions-in-lean, you can read it without running Lean, and the text explains each line. All the listings were checked with Lean 4 and Mathlib.

## Bijections as data

Mathlib writes a bijection between two types `α` and `β` as an equivalence, of type `α ≃ β`. An equivalence is a package of four things: a function `toFun` from `α` to `β`, a function `invFun` back, and proofs `left_inv` and `right_inv` that the two functions are inverse to each other. This is the form of @thm:bijective-iff-inverse that is most useful in practice: to show that two sets are equinumerous, you give a function and its inverse, and you check two equations.

Here is the bijection of @ex:card-even-numbers. In Lean the even numbers form the subtype `{n : ℕ // Even n}`, whose elements are pairs of a number and a proof that it is even.

```lean
def evenEquiv : ℕ ≃ {n : ℕ // Even n} where
  toFun n := ⟨2 * n, even_two_mul n⟩
  invFun m := m.1 / 2
  left_inv n := by
    show 2 * n / 2 = n
    omega
  right_inv m := by
    obtain ⟨k, hk⟩ := m.2
    ext
    show 2 * (m.1 / 2) = m.1
    omega

#eval (evenEquiv 7).1                    -- 14
#eval evenEquiv.symm ⟨10, by decide⟩     -- 5
```

The function `toFun` sends `n` to the pair of `2 * n` and the Mathlib proof `even_two_mul n` that $2n$ is even. The inverse `invFun` takes the number `m.1` of the pair `m` and halves it. The proof `left_inv` says $2n / 2 = n$, and the tactic `omega` of @sec:functions-in-lean proves it, since it knows the division by 2 of natural numbers. The proof `right_inv` must show that halving and doubling an even number $m$ gives $m$ back. The line `obtain ⟨k, hk⟩ := m.2` unpacks the proof that $m$ is even into a $k$ with `hk : m.1 = k + k`. The line `ext` reduces the equation of pairs to the equation of their numbers, and `omega` finishes with `hk`. The name `evenEquiv.symm` is the inverse equivalence.

Mathlib has many equivalences ready. For example `Equiv.intEquivNat : ℤ ≃ ℕ` is a bijection between the integers and the natural numbers, as in @ex:card-integers.

## The pigeonhole principle

For finite types, Mathlib has the number of elements `Fintype.card α`, and `Fin n` is the type $\{0, 1, \dots, n - 1\}$ of $n$ elements. The pigeonhole principle (@cor:card-pigeonhole) is the lemma `Fintype.exists_ne_map_eq_of_card_lt`:

```lean
example (f : Fin 5 → Fin 4) : ∃ x y, x ≠ y ∧ f x = f y :=
  Fintype.exists_ne_map_eq_of_card_lt f (by simp)
```

The lemma needs the hypothesis `Fintype.card (Fin 4) < Fintype.card (Fin 5)`. The tactic `simp` rewrites both sides to 4 and 5 with the lemma `Fintype.card_fin`, and checks $4 < 5$.

## Countable sets

Mathlib's `Countable α` says that there is an injective function from `α` to `ℕ`, which is form 2 of @prop:countable-iff-injection. For a set `s : Set α` the statement is `s.Countable`. Mathlib knows many countable types, and Lean finds the proof that $\mathbb{Q}$ is countable (@thm:rationals-countable) by itself:

```lean
example : Countable ℚ := inferInstance

example : Countable (ℕ × ℕ) := by
  rw [countable_iff_exists_injective]
  exact ⟨Nat.pairEquiv, Nat.pairEquiv.injective⟩

example {α : Type} (A B : Set α) (hA : A.Countable) (hB : B.Countable) :
    (A ∪ B).Countable :=
  hA.union hB
```

The word `inferInstance` asks Lean to look up the fact in its list of known facts about types. The second proof follows @prop:card-pairing: `countable_iff_exists_injective` turns the goal into "there is an injective function to `ℕ`", and the pairing `Nat.pairEquiv : ℕ × ℕ ≃ ℕ` gives one. The third proof is @prop:card-union-two, with the lemma `Set.Countable.union`.

Mathlib's pairing `Nat.pair` is not the Cantor pairing of @sec:countable-sets. It fills the grid in square shells instead of diagonals: `Nat.pair 3 4` is 19, and `Nat.unpair 100` is `(0, 10)`. Both are bijections, and the lemma `Nat.unpair_pair` says that `Nat.unpair` undoes `Nat.pair`.

## The diagonal argument and Cantor's theorem

A sequence of 0s and 1s is a function `ℕ → Bool`, with `false` and `true` for 0 and 1, and a list of such sequences is a function `f : ℕ → ℕ → Bool`. Here is @thm:cantor-diagonal:

```lean
theorem diagonal (f : ℕ → ℕ → Bool) : ¬ Function.Surjective f := by
  intro hf
  obtain ⟨k, hk⟩ := hf (fun n => !f n n)
  have h := congrFun hk k
  simp at h
```

The proof is the proof of the text. To prove a negation, `intro hf` assumes that `f` is surjective, and the goal becomes `False`. The sequence `fun n => !f n n` is $d$: the symbol `!` flips `true` and `false`, so its term $n$ is the flipped diagonal entry $f(n)_n$. Since `f` is surjective, `obtain` gives a `k` with `hk : f k = fun n => !f n n`. Applying both sides to `k`, the lemma `congrFun` gives `h : f k k = !f k k`. No Boolean value equals its flip, and `simp` finds this contradiction.

Cantor's theorem (@thm:cantor-power-set) is in Mathlib as `Function.cantor_surjective`. Here is a proof by hand, case by case, as in the text:

```lean
theorem cantor {α : Type} (f : α → Set α) : ¬ Function.Surjective f := by
  intro hf
  obtain ⟨a, ha⟩ := hf {x | x ∉ f x}
  by_cases h : a ∈ f a
  · have h' : a ∉ f a := by
      rw [ha] at h
      exact h
    exact h' h
  · have h' : a ∈ f a := by
      rw [ha]
      exact h
    exact h h'
```

Read it line by line.

- `obtain ⟨a, ha⟩ := hf {x | x ∉ f x}` gives an element $a$ with `ha : f a = {x | x ∉ f x}`, that is, $f(a) = D$.
- `by_cases h : a ∈ f a` splits the proof into the two cases of the text. Each case starts with a dot.
- In the first case, `rw [ha] at h` turns `h : a ∈ f a` into `a ∈ {x | x ∉ f x}`, which means $a \notin f(a)$. So we have both $a \in f(a)$ and $a \notin f(a)$, and `exact h' h` applies the negation to the statement, which proves `False`.
- In the second case, `h` says $a \notin f(a)$. Then `rw [ha]` turns the goal `a ∈ f a` into `a ∈ {x | x ∉ f x}`, which is `h`. Again we have a statement and its negation.

With Mathlib's lemma the proof is one line, and it gives the uncountability of $\mathcal{P}(\mathbb{N})$ (@cor:card-power-nat-uncountable) with the list form of countable sets:

```lean
example {α : Type} (f : α → Set α) : ¬ Function.Surjective f :=
  Function.cantor_surjective f

example : ¬ Countable (Set ℕ) := by
  intro h
  obtain ⟨f, hf⟩ := (countable_iff_exists_surjective).mp h
  exact Function.cantor_surjective f hf
```

## The Schröder-Bernstein theorem

Mathlib proves @thm:schroeder-bernstein as `Function.Embedding.schroeder_bernstein`:

```lean
example {α β : Type} (f : α → β) (g : β → α)
    (hf : Function.Injective f) (hg : Function.Injective g) :
    ∃ h : α → β, Function.Bijective h :=
  Function.Embedding.schroeder_bernstein hf hg
```

Mathlib's proof finds the set $C$ as a fixed point of a map on sets, not as the union of the sets $C_n$. The set and the bijection are the same: $f$ on $C$ and the inverse of $g$ on the rest. Mathlib also has the cardinal numbers of @sec:continuum-choice, as the type `Cardinal`. There, Cantor's theorem is `Cardinal.cantor`, which says $\kappa < 2^\kappa$ for each cardinal $\kappa$.

::: check chk:card-lean
1. In `evenEquiv`, what is the value of `evenEquiv.symm ⟨10, by decide⟩`, and which line of the definition computes it?
2. In the proof `diagonal`, what is the term `n` of the sequence `fun n => !f n n`, in the notation of the text?
3. What goal remains after `intro hf` in the proof `cantor`?
:::
