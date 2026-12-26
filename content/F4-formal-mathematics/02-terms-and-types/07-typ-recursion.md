---
title: Recursion and induction
---

A function on `ℕ` defined by one case for `0` and one for `n + 1` is a recursion: the case for `n + 1` uses the value at `n`. F1 proved that such a definition gives exactly one function (@thm:recursion-theorem). In Lean the theorem is built into each inductive type, as its recursor. This section shows the recursor, and finds induction in it.

## Structural recursion

The factorial has one case for each constructor of `ℕ`.

```lean
def F4.fact : ℕ → ℕ
  | 0 => 1
  | n + 1 => (n + 1) * F4.fact n

#eval F4.fact 4
```

```text
24
```

The call `F4.fact n` in the second case is on `n`, the argument of the constructor `succ` in the pattern `n + 1`. A recursion in which each call is on an argument of the constructor of the pattern is a **structural recursion**. It always stops, since each call goes one constructor down the tree of the argument, and the tree is finite. @fig:typ-recursor-flow follows the computation of `F4.fact 4`.

::: figure fig:typ-recursor-flow {fig=f4-typ-recursor-flow width=1.0}
The computation of `F4.fact 4`. Going down, each step uses the case `n + 1` and asks for the value at `n`, until the case `0` gives `1`. Going up, each step multiplies: `1`, `1`, `2`, `6`, `24`.
:::

The functions `BTree.sum` and `BTree.mirror` of @sec:typ-inductive are structural too: each calls itself on the subtrees `l` and `r`, which are arguments of the constructor `node`.

## The recursor

For each inductive type, Lean makes one function, the recursor, from which every structural recursion on the type is built. For `ℕ` it is `Nat.rec`.

```lean
#check @Nat.rec
```

```text
@Nat.rec : {motive : ℕ → Sort u_1} → motive Nat.zero → ((n : ℕ) → motive n → motive n.succ) → (t : ℕ) → motive t
```

::: definition def:typ-recursor (Recursor) {lean="none: Lean makes a recursor for each inductive type, and no one declaration defines the notion"}
The **recursor** of an inductive type $T$ takes a family of types `motive : T → Sort u`, and a function for each constructor. The function for a constructor gives a value of the motive at a term built by that constructor, from the values at its arguments in $T$. It returns a dependent function `(t : T) → motive t`. On a term built by a constructor, it computes by the function given for that constructor.
:::

For `ℕ`, the recursor takes a value `z` at `0` and a step `s`, and returns the function `f` with `f 0 = z` and `f (n + 1) = s n (f n)`. These two equations hold by computation. When the motive does not depend on `n`, it is a type `α`, and this is the recursion theorem of F1, with a step that may also see `n`.

::: theorem thm:typ-nat-rec (The recursor of ℕ)
Let `α` be a type, `z : α` and `s : ℕ → α → α`. The function `f = Nat.rec z s` satisfies `f 0 = z` and `f (n + 1) = s n (f n)` for each `n`. Each function `g : ℕ → α` with `g 0 = z` and `g (n + 1) = s n (g n)` for each `n` is equal to `f`.
:::

::: proof
The two equations hold by computation, so `rfl` proves them. For the uniqueness, show `g n = f n` for each `n` by induction on `n`. At `0` both sides are `z`. If `g k = f k`, then `g (k + 1) = s k (g k) = s k (f k) = f (k + 1)`. Then `funext` turns the equality at each `n` into the equality of the functions.

```lean
theorem F4.nat_rec_unique {α : Type} (z : α) (s : ℕ → α → α)
    (g : ℕ → α) (h0 : g 0 = z) (hs : ∀ n, g (n + 1) = s n (g n)) :
    g = fun n => Nat.rec (motive := fun _ => α) z s n := by
  funext n
  induction n with
  | zero => exact h0
  | succ k ih => exact (hs k).trans (congrArg (s k) ih)
```
:::

::: lean thm:typ-nat-rec
:::

The factorial is `Nat.rec 1 (fun n r => (n + 1) * r)`. Lean builds the definition of `F4.fact` from the two cases, by the recursor, with a few steps between. A definition by recursor is short to state, but hard to read; the equations are easy to read. That is why you write the cases, and Lean writes the recursor.

## Induction is recursion into Prop

Take a motive whose values are statements: `motive = P` with `P : ℕ → Prop`. Then `Nat.rec` takes a proof of `P 0` and, for each `n`, a function from a proof of `P n` to a proof of `P (n + 1)`. It returns a proof of `P n` for each `n`. That is the principle of induction of F1, Chapter 7.

```lean
theorem F4.induction (P : ℕ → Prop) (h0 : P 0)
    (hs : ∀ n, P n → P (n + 1)) : ∀ n, P n :=
  fun n => Nat.rec (motive := P) h0 hs n
```

So a proof by induction is a recursion whose values are proofs. The tactic `induction` of F1 builds this term: its case `zero` gives the first argument, and its case `succ` gives the step, with `ih` as the value at `k`. Each inductive type has its own induction principle in the same way. The recursor of `BTree` is an induction over trees. It has a case for `leaf`, and a case for `node` with two hypotheses, one for each subtree.

## Recursion by a measure

Not every recursion goes down one constructor. Euclid's algorithm calls itself on `n % m`, which is smaller than `m` but not a part of it. Lean then asks for a measure, a natural number that decreases at each call, and for a proof that it decreases.

```lean
def F4.gcd : ℕ → ℕ → ℕ
  | 0, n => n
  | m + 1, n => F4.gcd (n % (m + 1)) (m + 1)
termination_by m _ => m
decreasing_by exact Nat.mod_lt _ (Nat.succ_pos m)

#eval F4.gcd 84 36
```

```text
12
```

The line `termination_by` names the measure, the first argument. The line `decreasing_by` proves that the first argument of the call, `n % (m + 1)`, is less than `m + 1`. Lean then builds the function by a recursion on the measure, a structural recursion in the end. Without a measure that Lean finds or that you give, Lean rejects the definition: a function of Lean must stop on every argument, or it could prove `False`. @exr:typ-ackermann needs a measure of two numbers, ordered by the first and then by the second.

::: check chk:typ-recursion
1. Which arguments of `BTree.node l a r` may a structural recursion on `BTree` call itself on?
2. Write the motive and the two arguments of `Nat.rec` for the function $n \mapsto 2^n$.
3. Why must each function of Lean stop on every argument?
:::
