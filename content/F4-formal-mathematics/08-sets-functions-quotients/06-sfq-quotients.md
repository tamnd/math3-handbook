---
title: Quotients
---

F1, Section 6.5 built the quotient set $A/{\sim}$ of an equivalence relation (@def:quotient-set), whose elements are the classes. A function on it is well defined when it gives the same value on equivalent elements (@prop:well-defined-quotient-map). In Lean a class is not a set of elements. The quotient is a new type, given by the kernel with four constants. This section shows them, and builds the integers modulo $n$ and the rationals with them.

## Setoids and quotient types

::: definition def:sfq-setoid (Setoid) {lean="none: the class Setoid of Lean core"}
A **setoid** on a type `α` is a term `s : Setoid α`. It holds a relation `s.r : α → α → Prop` and a proof `s.iseqv` that it is an equivalence relation. For `a b : α`, the notation `a ≈ b` means `s.r a b`.
:::

::: definition def:sfq-quotient-type (Quotient type) {lean="none: the constants Quot and Quotient of Lean core"}
For a setoid `s` on `α`, the **quotient type** `Quotient s` is a type with a map `Quotient.mk s : α → Quotient s`. For `a b : α`, the rule `Quotient.sound` gives `Quotient.mk s a = Quotient.mk s b` from `a ≈ b`.
:::

The term `Quotient.mk s a` plays the part of the class $[a]$ of F1, and it is also written `⟦a⟧`. The rule `Quotient.sound` says that equivalent elements give equal classes. Its converse `Quotient.exact` also holds: from `⟦a⟧ = ⟦b⟧` it gives `a ≈ b`. Under the definitions, `Quotient s` is `Quot s.r`, and the type `Quot` is one of the primitives of the kernel:

```lean
#print Quot
#check @Quot.mk
#check @Quot.ind
#print Quot.lift
#check @Quot.sound
```

```text
Quotient primitive Quot.{u} : {α : Sort u} → (α → α → Prop) → Sort u
@Quot.mk : {α : Sort u_1} → (r : α → α → Prop) → α → Quot r
@Quot.ind : ∀ {α : Sort u_1} {r : α → α → Prop} {β : Quot r → Prop}, (∀ (a : α), β (Quot.mk r a)) → ∀ (q : Quot r), β q
Quotient primitive Quot.lift.{u, v} : {α : Sort u} →
  {r : α → α → Prop} → {β : Sort v} → (f : α → β) → (∀ (a b : α), r a b → f a = f b) → Quot r → β
@Quot.sound : ∀ {α : Sort u_1} {r : α → α → Prop} {a b : α}, r a b → Quot.mk r a = Quot.mk r b
```

The first four are constants with a rule of computation, and Lean adds them with the quotient types. The fifth, `Quot.sound`, is an axiom: it is one of the three of Section 3.7 (@def:tac-standard-axioms). `Quot.ind` says that each term of the quotient is a class `Quot.mk r a`, so a property of all classes follows from a property of all elements.

## Functions on a quotient

::: definition def:sfq-quotient-lift (Quotient lift) {lean="none: the constant Quotient.lift of Lean core"}
Let `s` be a setoid on `α`, let `f : α → β`, and let `h` prove `∀ a b, a ≈ b → f a = f b`. The **quotient lift** `Quotient.lift f h : Quotient s → β` is the map with `Quotient.lift f h ⟦a⟧ = f a` for all `a`.
:::

The proof `h` is the condition that `f` is well defined on classes. Lean asks for it before it gives the map, so a function on a quotient that is not well defined cannot be written at all. @fig:sfq-quotient-lift shows the triangle of maps.

::: figure fig:sfq-quotient-lift {fig=f4-sfq-quotient-lift width=1.0}
A function on a quotient. The type `α` is cut into three classes of the setoid `s`, and `Quotient.mk` sends each element to its class. The map `f` is constant on each class. The lift sends each class to the common value, and the triangle commutes: first `Quotient.mk` and then the lift is `f`.
:::

::: theorem thm:sfq-lift (The universal property of the quotient)
Let `f : α → β` be constant on the classes of `s`. Then there is exactly one `g : Quotient s → β` with `g ⟦a⟧ = f a` for all `a : α`.
:::

::: proof
Existence: `g = Quotient.lift f h`, and `g ⟦a⟧ = f a` holds by the rule of computation of the lift. Uniqueness: let `g` have the property. By function extensionality it is enough to show that `g q` and the lift agree at each `q`, and by `Quot.ind` it is enough to show it at each `⟦a⟧`. There both are `f a`. ∎
:::

::: lean thm:sfq-lift
:::

The proof of uniqueness in Lean is three lines:

```lean
theorem F4.lift_unique {α β : Type} (s : Setoid α) (f : α → β)
    (h : ∀ a b, a ≈ b → f a = f b) (g : Quotient s → β)
    (hg : ∀ a, g (Quotient.mk s a) = f a) : g = Quotient.lift f h := by
  funext q
  induction q using Quotient.ind with
  | _ a => exact hg a
```

`#print axioms F4.lift_unique` reports `[Quot.sound]`. The axiom comes from `funext`, as Section 8.7 explains.

## The integers modulo n

Here is @ex:rel-integers-mod-n of F1 in Lean. The relation is equality of remainders, which is congruence by @prop:pc-same-remainder:

```lean
def F4.modRel (n : ℤ) : Setoid ℤ where
  r a b := a % n = b % n
  iseqv := ⟨fun _ => rfl, fun h => h.symm, fun h1 h2 => h1.trans h2⟩

def F4.Mod (n : ℤ) : Type := Quotient (F4.modRel n)

def F4.Mod.mk (n : ℤ) (a : ℤ) : F4.Mod n := Quotient.mk (F4.modRel n) a
```

The proof `iseqv` gives reflexivity, symmetry and transitivity, each from the same property of `=`. @fig:sfq-zmod draws the classes for $n = 5$.

::: figure fig:sfq-zmod {fig=f4-sfq-zmod width=0.6}
The integers from $-5$ to $9$ on a spiral that turns once for each five numbers. The numbers on one ray have the same remainder modulo 5, so each ray is a class of `F4.modRel 5`. The class `⟦2⟧` holds $-3$, $2$ and $7$.
:::

The negation of a class is the class of the negation. To lift `fun a => F4.Mod.mk n (-a)`, prove that congruent numbers have congruent negations:

```lean
def F4.Mod.neg {n : ℤ} : F4.Mod n → F4.Mod n :=
  Quotient.lift (fun a => F4.Mod.mk n (-a)) (by
    intro a b h
    apply Quotient.sound
    exact Int.ModEq.neg h)

example : F4.Mod.neg (F4.Mod.mk 5 2) = F4.Mod.mk 5 3 := Quotient.sound rfl
example (n a : ℤ) : F4.Mod.neg (F4.Mod.mk n a) = F4.Mod.mk n (-a) := rfl
```

After `apply Quotient.sound`, the goal is `-a ≈ -b`, that is, `-a % n = -b % n`. This is `Int.ModEq n (-a) (-b)` by the definition of `Int.ModEq`, so the lemma `Int.ModEq.neg` closes it. The first example needs `Quotient.sound`, since `⟦-2⟧` and `⟦3⟧` are equal only by the relation. The second holds by `rfl`: the lift computes on a class. For a function of two classes, such as the addition, Lean has `Quotient.lift₂`, and @exr:sfq-mod-add asks for it.

Not every function is well defined. The map `fun a => a` on `ℤ` is not constant on the classes, and the proof that `Quotient.lift` needs would be a proof of `a % n = b % n → a = b`, which is false. This is the situation of @ex:rel-not-well-defined of F1. A map that picks an element of each class must pick the same element for all members of the class. The remainder `fun a => a % n` does this, and it lifts.

Mathlib does not define the integers modulo $n$ in this way. It defines `ZMod n` by cases:

```lean
#print ZMod
```

```text
def ZMod : ℕ → Type :=
fun x =>
  match x with
  | 0 => ℤ
  | n.succ => Fin (n + 1)
```

So `ZMod 5` is `Fin 5` with the arithmetic modulo 5, and it computes: `#eval (3 : ZMod 5) + 4` prints `2`. The quotient construction and the type `ZMod n` are linked by an equivalence: Mathlib has `Int.quotientZMultiplesNatEquivZMod`, which identifies the quotient of `ℤ` by the multiples of $n$ with `ZMod n`. The map from our quotient to `ZMod n` is a lift too:

```lean
def F4.Mod.toZMod (n : ℕ) : F4.Mod n → ZMod n :=
  Quotient.lift (fun a => (a : ZMod n)) (by
    intro a b h
    exact (ZMod.intCast_eq_intCast_iff' a b n).2 h)
```

## The rationals

F1 built the rationals as classes of pairs (@def:rat-pair). In Lean a pair with a nonzero second entry is a structure, and the relation is the cross product:

```lean
structure F4.Frac where
  num : ℤ
  den : ℤ
  den_ne : den ≠ 0

def F4.fracRel : Setoid F4.Frac where
  r p q := p.num * q.den = q.num * p.den
  iseqv := by
    refine ⟨fun p => rfl, fun h => h.symm, ?_⟩
    intro p q r h1 h2
    have hq := q.den_ne
    have : (p.num * r.den) * q.den = (r.num * p.den) * q.den := by
      linear_combination r.den * h1 + p.den * h2
    exact mul_right_cancel₀ hq this

def F4.Q : Type := Quotient F4.fracRel
```

The proof of transitivity is the proof of F1: multiply, combine, and cancel the nonzero `q.den` with `mul_right_cancel₀`. The step "combine" is one `linear_combination` (Section 7.3). @fig:sfq-rationals shows the classes as lines.

::: figure fig:sfq-rationals {fig=f4-sfq-rationals width=0.6}
The pairs `⟨a, b, _⟩` of `F4.Frac`, drawn at the points $(b, a)$. Two pairs are related by `F4.fracRel` when their points lie on one line through the origin, so each line is a class of `F4.Q`. The lines of $1/2$, $2$ and $-1$ are drawn. No pair lies on the dashed vertical axis, since `den_ne` excludes $b = 0$.
:::

The value of a fraction as a rational number of Mathlib is well defined, and the proof clears the denominators:

```lean
def F4.Q.toRat : F4.Q → ℚ :=
  Quotient.lift (fun p => (p.num : ℚ) / p.den) (by
    intro p q h
    have h' : p.num * q.den = q.num * p.den := h
    have hp : (p.den : ℚ) ≠ 0 := by exact_mod_cast p.den_ne
    have hq : (q.den : ℚ) ≠ 0 := by exact_mod_cast q.den_ne
    rw [div_eq_div_iff hp hq]
    exact_mod_cast h')
```

The numerator is not well defined. The pairs $(1, 2)$ and $(2, 4)$ are related, and their numerators differ:

```lean
example : ¬ ∀ p q : F4.Frac, F4.fracRel.r p q → p.num = q.num := by
  intro h
  have := h ⟨1, 2, by norm_num⟩ ⟨2, 4, by norm_num⟩
    (by show (1 : ℤ) * 4 = 2 * 2; norm_num)
  norm_num at this
```

The type `ℚ` of Mathlib is not this quotient. It is a structure that holds a fraction in lowest terms, with a positive denominator, so each rational number has exactly one representation (@prop:nq-lowest-terms of F1). Equality on such a type is equality of the fields, which a program can test. A quotient is the right tool for a proof that a construction exists, and a normal form is often better for computation.

## Multisets

Section 8.4 printed the definition of `Multiset α` as `Quotient (List.isSetoid α)`: the relation is `List.Perm`, "is a permutation of". So a function on multisets is a function on lists that does not depend on the order. The sum is one:

```lean
def F4.msum : Multiset ℕ → ℕ :=
  Quotient.lift (fun l : List ℕ => l.sum) (by
    intro l₁ l₂ h
    exact List.Perm.sum_eq h)

example : F4.msum ([3, 1, 4] : Multiset ℕ) = 8 := rfl
example : ([3, 1, 4] : Multiset ℕ) = [4, 3, 1] := by decide
```

The proof `List.Perm.sum_eq` says that a permutation does not change the sum. The first example computes by `rfl`, since the lift computes on a class. The second is decidable, since Mathlib decides whether two lists are permutations of each other.

::: check chk:sfq-quotients
1. What is the difference between `Quotient.sound` and `Quotient.exact`?
2. Why does `Quotient.lift (fun a => a)` give no map `F4.Mod 5 → ℤ`? Which map `ℤ → ℤ` lifts and sends each class to one of its elements?
3. Is the denominator `fun p : F4.Frac => p.den` well defined on `F4.Q`? Give a reason.
:::
