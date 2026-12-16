---
title: Recursion in Lean
---

This section shows induction, recursion and fixed points in Lean and Mathlib. As before, you can read it without running Lean, and the text explains each line. All the listings were checked with Lean 4 and Mathlib.

## Induction

Mathlib states that a relation `r : α → α → Prop` on a type `α` is well-founded as `WellFounded r`. The definition says that each element is accessible: you cannot go down from it forever. Mathlib proves that this is the same as @def:tfr-well-founded, a minimal element in each nonempty set.

```lean
example {α : Type} (r : α → α → Prop) (hr : WellFounded r) (P : α → Prop)
    (h : ∀ x, (∀ y, r y x → P y) → P x) (a : α) : P a :=
  hr.induction a h

example (P : Ordinal → Prop) (h : ∀ o, (∀ o' < o, P o') → P o) (o : Ordinal) : P o :=
  WellFoundedLT.induction o h

example : WellFounded (fun x y : ZFSet => x ∈ y) :=
  ZFSet.mem_wf
```

The first example is @prop:tfr-well-founded-induction, with a property `P` in place of the set $X$. The hypothesis `h` says: if `P` holds at each predecessor `y` of `x`, then it holds at `x`. The second example is part 2 of @thm:tfr-induction for Mathlib's ordinals. The name says that `<` on `Ordinal` is well-founded, and `WellFoundedLT.induction` is induction on it. The third example is part 1 of @prop:tfr-epsilon-well-founded: membership on the sets of Mathlib's model of ZFC is well-founded.

## Recursion

The recursion theorem is `WellFounded.fix`. It takes the rule `G`, which gives the value at `x` from `x` and the values at the predecessors of `x`, and it returns the function $F$ of @thm:tfr-recursion-wf.

```lean
example {α β : Type} (r : α → α → Prop) (hr : WellFounded r)
    (G : ∀ x, (∀ y, r y x → β) → β) (x : α) :
    WellFounded.fix (C := fun _ => β) hr G x
      = G x (fun y _ => WellFounded.fix (C := fun _ => β) hr G y) :=
  WellFounded.fix_eq hr G x
```

The lemma `WellFounded.fix_eq` is the equation of the theorem: the value at `x` is `G` applied to `x` and to the function that sends each predecessor `y` to its value. The values lie in a type `β`. The second argument of `G` takes a proof that `y` is a predecessor of `x`, so it is the restriction $F \restriction \operatorname{pred}_R(x)$. The argument `(C := fun _ => β)` says that the type of the values does not depend on `x`.

## Three cases

For the ordinals, Mathlib gives the recursion with three cases of @prop:tfr-three-cases as `Ordinal.limitRecOn`. The listing defines the iterates of @ex:tfr-iterates with it, and checks the three rules.

```lean
noncomputable def iter (f : Ordinal → Ordinal) (a o : Ordinal) : Ordinal :=
  Ordinal.limitRecOn o a (fun _ b => f b) (fun o _ g => ⨆ x : Set.Iio o, g x.1 x.2)

example (f : Ordinal → Ordinal) (a : Ordinal) : iter f a 0 = a :=
  Ordinal.limitRecOn_zero ..

example (f : Ordinal → Ordinal) (a o : Ordinal) : iter f a (o + 1) = f (iter f a o) :=
  Ordinal.limitRecOn_add_one ..

example (f : Ordinal → Ordinal) (a o : Ordinal) (h : Order.IsSuccLimit o) :
    iter f a o = ⨆ x : Set.Iio o, iter f a x.1 :=
  Ordinal.limitRecOn_limit _ _ _ _ h
```

The definition `iter f a o` is $F(o)$ for $F(0) = a$, $F(\beta + 1) = f(F(\beta))$ and the supremum at limits. Its three arguments after `o` are the three cases. The value at `0` is `a`. The rule for successors takes the earlier value `b` to `f b`. The rule for a limit `o` takes the function `g`, which gives the value at each ordinal below `o`. It returns the supremum `⨆` of these values over the set `Set.Iio o` of the ordinals below `o`. The word `noncomputable` says that Lean cannot run this definition as a program, since the ordinals are not finite objects. The three examples state the three rules of @prop:tfr-three-cases, and `Order.IsSuccLimit o` says that `o` is a limit.

## Normal functions and fixed points

```lean
example (a : Ordinal) : Order.IsNormal (a + ·) :=
  Ordinal.isNormal_add_right a

example (f : Ordinal → Ordinal) (hf : Order.IsNormal f) (a : Ordinal) :
    f (Ordinal.nfp f a) = Ordinal.nfp f a :=
  Ordinal.nfp_fp hf a

example (f : Ordinal → Ordinal) (a : Ordinal) (n : ℕ) : f^[n] a ≤ Ordinal.nfp f a :=
  Ordinal.iterate_le_nfp f a n

example : Ordinal.nfp (Ordinal.omega0 + ·) 0 = Ordinal.omega0 * Ordinal.omega0 :=
  Ordinal.nfp_add_zero Ordinal.omega0

example (f : Ordinal → Ordinal) (hf : Order.IsNormal f) (a : Ordinal) : a ≤ f a :=
  hf.strictMono.le_apply
```

`Order.IsNormal f` is @def:tfr-normal, and the first example is part 1 of @ex:tfr-normal-examples. Mathlib's `Ordinal.nfp f a`, the next fixed point, is $\sup_n f^n(a)$, written with `f^[n] a` for $f^n(a)$. The second and third examples are part 1 of @thm:tfr-fixed-point: it is a fixed point, and it lies above each iterate. The fourth example is @sec:tfr-normal: the first fixed point of $\alpha \mapsto \omega + \alpha$ is $\omega \cdot \omega = \omega^2$, where `Ordinal.omega0` is $\omega$. The last example is @ex:tfr-increasing for a normal function.

## No Mostowski collapse

Mathlib has no Mostowski collapse, and we give no listing for @thm:tfr-mostowski. What it has is the case of a well-order in @ex:tfr-collapse-well-order: `Ordinal.type` sends a well-order to its ordinal. `Ordinal.typein` sends a point to the ordinal of the segment below it, as in @sec:wo-lean. For membership, `ZFSet.mem_wf` and the recursion `WellFounded.fix` give all the parts that the proof uses.

::: check chk:tfr-lean
1. In the listing for `WellFounded.fix`, what is the type of the second argument of `G`, and which set of the chapter does it stand for?
2. Which of the three cases of `iter` uses the supremum, and over which set?
3. What does `f^[n] a` mean? What is `Ordinal.nfp f a` when `f a = a`?
:::
