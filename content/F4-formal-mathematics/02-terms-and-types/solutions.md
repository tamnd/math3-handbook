---
title: Solutions
---

## Answers to the checks

::: answer chk:typ-terms
1. `1 / 3 : ℚ` and `[1, 2] : List ℝ`. In the list, the type of the first entry fixes the type of the second.
2. `ℕ` is a type, not a set, and `3 : ℕ` is a judgement about the term, not a statement. The sign `∈` needs a term of `Set ℕ` on its right, and `{n : ℕ | n < 5}` is one, so `3 ∈ {n : ℕ | n < 5}` is a statement of `Prop`.
3. At `a` and `b`: the statement is `↑a - ↑b < 0`, with both numbers cast to `ℤ` before the subtraction.
:::

::: answer chk:typ-functions
1. `ℕ → Bool → ℕ`.
2. `f a b + c` is `((f a) b) + c`: application groups to the left and binds more tightly than `+`. `α → β → γ` is `α → (β → γ)`.
3. `7`. The term applies `fun x => x + 3` twice to `1`.
:::

::: answer chk:typ-dependent
1. `(n : ℕ) → Fin (n + 1)`. It is a dependent function type: the type of the value at `n` is `Fin (n + 1)`, which depends on `n`.
2. `(x : ℝ) → 0 ≤ x ^ 2`.
3. The first argument is `ℕ`, the type `α`. Without `@`, Lean finds it by unification: the function `fun n => n + 3` and the number `10` must have the types `α → α` and `α`, and `10` is a natural number.
:::

::: answer chk:typ-universes
1. `ℕ → Prop : Type`, `Prop → Prop : Type` and `Type → Prop : Type 1`.
2. Both are in `Type 1`, and they are the same term. The values `α → α` are types in `Type`, not statements, so the rule for `Prop` does not apply; the argument ranges over `Type`, which is in `Type 1`.
3. The term `Type` has the type `Type 1`. A rule `Type : Type` would make the theory inconsistent (@prop:typ-no-type-in-type).
:::

::: answer chk:typ-propositions
1. `fun hpq hnq hp => hnq (hpq hp)`.
2. `p ∧ q → p`.
3. A statement `P h₁` about a proof `h₁ : p` can be rewritten with `proof_irrel h₁ h₂` to give `P h₂`. So each statement that holds for one proof holds for every proof of `p`.
:::

::: answer chk:typ-inductive
1. Three: `a`, `b` and `c`. Different constructors give different terms, and there are no other terms.
2. The constructors are `none` and `some`. The terms are `none`, `some false` and `some true`.
3. A definition by cases needs one case for each constructor, and `False` has none. So the list of cases is empty, and the definition is complete.
:::

::: answer chk:typ-recursion
1. On `l` and `r`, the arguments of type `BTree`. The number `a` has the type `ℕ`, not `BTree`.
2. The motive is `fun _ => ℕ`, the value at `0` is `1`, and the step is `fun _ r => 2 * r`.
3. Otherwise a definition such as `f n = f n + 1` would be accepted. Then `f 0 = f 0 + 1`, which gives `0 = 1`, a proof of `False`.
:::

::: answer chk:typ-defeq
1. Only `3 * 1 = 3`. In `1 * n` the second argument is the variable `n`, so the computation stops. In `n * 1`, one step gives `n * 0 + n` and then `0 + n`, where it stops as in @sec:typ-defeq.
2. Computation on `0 + n` looks at the second argument, `n`, which is no constructor. The statement holds for each value of `n`, but the proof needs induction on `n`.
3. No. `decide` needs an algorithm that decides the statement, and Lean has none for a statement about all natural numbers. It reports that it cannot find a `Decidable` instance.
:::

## Solutions

::: solution exr:typ-check-ten
Lean answers as below.

```text
7 : ℕ
7 - 10 : ℤ
(1, 2) : ℕ × ℝ
[true, false] : List Bool
fun n => n = 0 : ℕ → Prop
∃ n, n > 3 : Prop
Nat.succ : ℕ → ℕ
(Nat.succ, Nat.pred) : (ℕ → ℕ) × (ℕ → ℕ)
ℕ × Bool : Type
Fin (n : ℕ) : Type
```

The numeral `7` gets the type `ℕ` when nothing else fixes it. `Fin` is a function from `ℕ` to types, so it is in `ℕ → Type`; Lean prints it with its argument named, as `Fin (n : ℕ) : Type`.
:::

::: solution exr:typ-five-funs
For example, with one value each:

```lean
#eval (fun (x : ℤ) => 3 * x + 1) (-2)
#eval (fun (p : ℕ × Bool) => (p.2, p.1)) (3, true)
#eval (fun (f : ℕ → ℕ) => f 0 + f 1) (fun n => n + 10)
#eval (fun (g f : ℕ → ℕ) => g ∘ f) (· + 1) (2 * ·) 5
#eval (fun (n : ℕ) => [n, n, n]) 4
```

```text
-5
(true, 3)
21
11
[4, 4, 4]
```
:::

::: hint exr:typ-tautologies
Start each term with `fun` and one name for each hypothesis. For `¬`, recall that `¬p` is `p → False`.
:::

::: solution exr:typ-tautologies
```lean
example (p q : Prop) : p → q → p := fun hp _ => hp
example (p q : Prop) : p ∧ q → p ∨ q := fun h => Or.inl h.1
example (p q r : Prop) : (p → q → r) → (p → q) → p → r :=
  fun f g hp => f hp (g hp)
example (p : Prop) : ¬(p ∧ ¬p) := fun h => h.2 h.1
example (p q : Prop) : (p ∨ q) ∧ ¬p → q :=
  fun h => h.1.elim (fun hp => (h.2 hp).elim) (fun hq => hq)
```

The third term is the rule S of combinatory logic. In the last term, the case `p` gives `False`, and `False.elim` turns it into `q`.
:::

::: solution exr:typ-universe-of
```lean
#check Bool
#check Bool → Prop
#check Prop → Bool
#check Type → Type
#check ∀ n : ℕ, n = n
#check List Prop
#check List Type
```

```text
Bool : Type
Bool → Prop : Type
Prop → Bool : Type
Type → Type : Type 1
∀ (n : ℕ), n = n : Prop
List Prop : Type
List Type : Type 1
```

Only `∀ n : ℕ, n = n` is in `Prop`. It is a dependent function type whose values are statements, so it is a statement. The type `Bool → Prop` is a type of functions whose values are statements; the function type is in `Type`, since `Prop` is a term of `Type`.
:::

::: solution exr:typ-curry
```lean
example (p q r : Prop) : (p ∧ q → r) ↔ (p → q → r) :=
  ⟨fun h hp hq => h ⟨hp, hq⟩, fun h hpq => h hpq.1 hpq.2⟩
```

A function of a pair, `α × β → γ`, matches a function that takes the two parts one at a time, `α → β → γ`. The equivalence is this match for the types `p ∧ q` and `p → q → r`: the first direction curries, and the second uncurries.
:::

::: hint exr:typ-de-morgan
In the third law, if `p` holds, then `q` must fail, so prove `¬q`.
:::

::: solution exr:typ-de-morgan
```lean
example (p q : Prop) : ¬(p ∨ q) ↔ ¬p ∧ ¬q :=
  ⟨fun h => ⟨fun hp => h (Or.inl hp), fun hq => h (Or.inr hq)⟩,
   fun h hpq => hpq.elim h.1 h.2⟩
example (p q : Prop) : ¬p ∨ ¬q → ¬(p ∧ q) :=
  fun h hpq => h.elim (fun hnp => hnp hpq.1) (fun hnq => hnq hpq.2)
example (p q : Prop) : ¬(p ∧ q) → ¬p ∨ ¬q :=
  fun h => (Classical.em p).elim
    (fun hp => Or.inr (fun hq => h ⟨hp, hq⟩))
    (fun hnp => Or.inl hnp)
```

The first two laws need no axiom. In the third, the term must choose between `¬p` and `¬q`, and only the excluded middle tells which.
:::

::: solution exr:typ-exists
```lean
example (P Q : ℕ → Prop) : (∃ x, P x ∧ Q x) → (∃ x, P x) ∧ (∃ x, Q x) :=
  fun ⟨x, hp, hq⟩ => ⟨⟨x, hp⟩, ⟨x, hq⟩⟩
example (P : ℕ → Prop) : (¬∃ x, P x) ↔ ∀ x, ¬P x :=
  ⟨fun h x hx => h ⟨x, hx⟩, fun h ⟨x, hx⟩ => h x hx⟩
```

The converse of the first statement fails for `P x := x = 0` and `Q x := x = 1`. Each has a witness, but no number is both `0` and `1`.
:::

::: solution exr:typ-compose
```lean
def compose {α β γ : Type} (g : β → γ) (f : α → β) : α → γ :=
  fun x => g (f x)
#check @compose
#eval compose (· + 1) (2 * ·) 5
```

```text
@compose : {α β γ : Type} → (β → γ) → (α → β) → α → γ
11
```

The three types are implicit. Lean finds them from the types of `g` and `f`: `f : α → β` fixes `α` and `β`, and `g : β → γ` fixes `γ`.
:::

::: hint exr:typ-tree-size
In the case `node l a r`, the two induction hypotheses are about `l` and `r`. After `simp only` with the definitions and the hypotheses, the goal is an equation of sums.
:::

::: solution exr:typ-tree-size
```lean
namespace F4

inductive BTree where
  | leaf : BTree
  | node (l : BTree) (a : ℕ) (r : BTree) : BTree

def BTree.mirror : BTree → BTree
  | leaf => leaf
  | node l a r => node r.mirror a l.mirror

def BTree.size : BTree → ℕ
  | leaf => 0
  | node l _ r => l.size + 1 + r.size

theorem BTree.size_mirror (t : BTree) : t.mirror.size = t.size := by
  induction t with
  | leaf => rfl
  | node l a r ihl ihr =>
    simp only [BTree.mirror, BTree.size, ihl, ihr]
    omega

end F4
```

The case `leaf` holds by computation. In the case `node`, the goal becomes `r.size + 1 + l.size = l.size + 1 + r.size`, and `omega` proves it.
:::

::: solution exr:typ-append
```lean
namespace F4

inductive MyList (α : Type) where
  | nil : MyList α
  | cons (a : α) (l : MyList α) : MyList α

def MyList.append {α : Type} : MyList α → MyList α → MyList α
  | nil, l => l
  | cons a k, l => cons a (append k l)

theorem MyList.nil_append {α : Type} (l : MyList α) :
    append nil l = l := rfl

theorem MyList.append_nil {α : Type} (l : MyList α) :
    append l nil = l := by
  induction l with
  | nil => rfl
  | cons a k ih => rw [MyList.append, ih]

end F4
```

`append nil l = l` is the first case of the definition, so `rfl` proves it. In `append l nil` the recursion is on `l`, a variable, so the computation stops, and the proof needs induction on `l`, as `0 + n = n` did in @sec:typ-defeq.
:::

::: solution exr:typ-option
```lean
def F4.head? {α : Type} : List α → Option α
  | [] => none
  | a :: _ => some a

example {α : Type} (a : α) (l : List α) : F4.head? (a :: l) = some a := rfl

example {α : Type} (l : List α) : F4.head? l = none ↔ l = [] := by
  cases l with
  | nil => simp [F4.head?]
  | cons a k => simp [F4.head?]
```

The first fact is a case of the definition. For the second, split on the two constructors of `List`. For `[]` both sides are true; for `a :: k` both are false, since `some a ≠ none` and `a :: k ≠ []`.
:::

::: solution exr:typ-rfl-or-not
`rfl` proves (a), (c), (f) and (g). Each of the others has the variable `n` where the definition looks, the second argument, and needs a lemma.

```lean
example (n : ℕ) : n + 1 = Nat.succ n := rfl
example (n : ℕ) : 1 + n = Nat.succ n := Nat.one_add n
example (n : ℕ) : n * 0 = 0 := rfl
example (n : ℕ) : 0 * n = 0 := Nat.zero_mul n
example (n : ℕ) : n * 1 = n := Nat.mul_one n
example : 2 * 3 = 6 := rfl
example : [1, 2] ++ [3] = [1, 2, 3] := rfl
```

In (e), one step of computation gives `n * 0 + n`, then `0 + n`, and there it stops. So `Nat.mul_one` is in the end the lemma `Nat.zero_add`.
:::

::: hint exr:typ-add-left
Prove `add zero n = n` and `add (succ m) n = succ (add m n)` first, by induction on `n`. Then prove the main statement by induction on `m`.
:::

::: solution exr:typ-add-left
By `rfl`: `add m zero = m`, `add m (succ n) = succ (add m n)`, `add' zero n = n` and `add' (succ m) n = succ (add' m n)`. The two lemmas of the hint move `zero` and `succ` across in the first argument of `add`.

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

theorem add_succ (m n : MyNat) : add m (succ n) = succ (add m n) := rfl
theorem add'_zero (n : MyNat) : add' zero n = n := rfl
theorem add'_succ (m n : MyNat) : add' (succ m) n = succ (add' m n) := rfl

theorem zero_add (n : MyNat) : add zero n = n := by
  induction n with
  | zero => rfl
  | succ k ih => rw [add_succ, ih]

theorem succ_add (m n : MyNat) : add (succ m) n = succ (add m n) := by
  induction n with
  | zero => rfl
  | succ k ih => rw [add_succ, ih, add_succ]

theorem add'_eq_add (m n : MyNat) : add' m n = add m n := by
  induction m with
  | zero => rw [add'_zero, zero_add]
  | succ k ih => rw [add'_succ, ih, succ_add]

end MyNat
```
:::

::: hint exr:typ-even
From left to right, the case `step` gives `n % 2 = 0` and asks for `(n + 2) % 2 = 0`, which `omega` proves. From right to left, write `n = 2 * k` and use induction on `k`.
:::

::: solution exr:typ-even
```lean
inductive Ev : ℕ → Prop where
  | zero : Ev 0
  | step (n : ℕ) : Ev n → Ev (n + 2)

theorem ev_iff (n : ℕ) : Ev n ↔ n % 2 = 0 := by
  constructor
  · intro h
    induction h with
    | zero => rfl
    | step k _ ih => omega
  · intro h
    obtain ⟨k, rfl⟩ : ∃ k, n = 2 * k := ⟨n / 2, by omega⟩
    clear h
    induction k with
    | zero => exact Ev.zero
    | succ j ih =>
      have e : 2 * (j + 1) = 2 * j + 2 := by ring
      rw [e]
      exact Ev.step _ ih
```

The first direction is an induction on the proof `h`, which is a term of an inductive family: its cases are the two constructors of `Ev`.
:::

::: solution exr:typ-btree-rec
The recursor takes the motive, a value for `leaf`, and for `node l a r` a function of `l`, `a`, `r` and the two values at `l` and `r`.

```lean
namespace F4

def BTree.sum : BTree → ℕ
  | leaf => 0
  | node l a r => l.sum + a + r.sum

#check @BTree.rec

noncomputable def BTree.sum' (t : BTree) : ℕ :=
  BTree.rec (motive := fun _ => ℕ) 0 (fun _ a _ sl sr => sl + a + sr) t

theorem BTree.sum'_eq (t : BTree) : t.sum' = t.sum := by
  induction t with
  | leaf => rfl
  | node l a r ihl ihr =>
    show l.sum' + a + r.sum' = l.sum + a + r.sum
    rw [ihl, ihr]

end F4
```

```text
@BTree.rec : {motive : BTree → Sort u_1} →
  motive BTree.leaf →
    ((l : BTree) → (a : ℕ) → (r : BTree) → motive l → motive r → motive (l.node a r)) → (t : BTree) → motive t
```

The word `noncomputable` is needed because the code generator of Lean does not support the recursor `BTree.rec`. The kernel still computes with it, which is what `show` uses.
:::

::: hint exr:typ-ackermann
Write `termination_by m n => (m, n)`. Lean orders pairs by the first part, and then by the second.
:::

::: solution exr:typ-ackermann
```lean
def F4.ack : ℕ → ℕ → ℕ
  | 0, n => n + 1
  | m + 1, 0 => F4.ack m 1
  | m + 1, n + 1 => F4.ack m (F4.ack (m + 1) n)
termination_by m n => (m, n)

#eval F4.ack 2 3
```

```text
9
```

The calls `F4.ack m 1` and `F4.ack m (...)` go down in the first part, from `m + 1` to `m`, whatever the second part is. The call `F4.ack (m + 1) n` keeps the first part and goes down in the second. In this order, a chain that goes down at each step can go down in the second part only finitely often before the first part goes down. The first part can go down only finitely often. So each chain is finite, and the recursion stops. Lean proves the three decreases by itself, once it has the measure. The values grow fast: $A(4, 2) = 2^{65536} - 3$ has 19 729 digits.
:::

::: solution exr:typ-girard
The argument of Hurkens [@hurkens1995] follows Girard. With `U : U`, the type of all "orders" (a type in `U` with a well-founded relation on it) is itself a term of `U`. So it can be ordered too: put one order below another when it is isomorphic to a proper initial part of the other. This relation is well founded, so the collection of all orders, with it, is one of the orders. Then it is below itself, which a well-founded relation does not allow. Each step is a term, and the last step is a term of `False`.

The rule `U : U` enters at the point where the type of all orders, which quantifies over `U`, is put back into `U`. In set theory, Burali-Forti's paradox has the same form: the ordinals are well ordered, so the collection of all ordinals would be an ordinal greater than each ordinal, itself among them. The set theory of Zermelo avoids it because the ordinals form no set; Lean avoids it by its stack of universes, which puts the type of all orders one level up from `U`.
:::

::: solution exr:typ-go-checker
The checker in `examples/F4/stlc` takes terms built with `Var`, `Fun`, `App`, `Pair`, `Fst`, `Snd`, `Inl`, `Inr` and `Case`. For the failures, the three rules of @alg:typ-type-check give the messages: an unknown variable, an application of a term that is not a function, and an argument of the wrong type. The term for the last part applies `f` to the first part of the pair and keeps the second.

```go file=examples/F4/stlc/stlc_test.go region=pair-map
term := Fun("f", Arrow(p, q), Fun("h", Prod(p, r),
    Pair(App(Var("f"), Fst(Var("h"))), Snd(Var("h")))))
want := Arrow(Arrow(p, q), Arrow(Prod(p, r), Prod(q, r)))
```

The test `TestPairMap` checks that the type of `term` is `want`.
:::
