---
title: "Inductive families and structures"
---

A vector records its length in its type: `Vec α 3` is the type of the lists of length 3, and `cons` takes a vector in `Vec α n` to one in `Vec α (n + 1)`. The types `Vec α n` for all `n` are declared at once, with the length as an index.

::: definition def:indt-family (Inductive family)
An **inductive family** is a declaration `inductive T (p⃗ : P⃗) : (ı⃗ : I⃗) → Sort u` whose constructors return $T\,\vec{p}\,\vec{e}$ for index terms $\vec{e}$ that may differ from constructor to constructor. The parameters $\vec{p}$ are the same in each constructor and in each recursive argument. The indices $\vec{\imath}$ may take any values there, and $T$ does not occur in them.
:::

::: lean def:indt-family
:::

A parameter is fixed for the whole declaration, and an index is part of what the constructors build: in `Vec α n` the type `α` is a parameter and `n` is an index. @def:indt-positive already allows indices, and the recipe of @def:indt-recursor changes in two places. The motive takes the indices, $\mathrm{motive} : (\vec{\imath} : \vec{I}) \to T\,\vec{p}\,\vec{\imath} \to \mathrm{Sort}\,v$, and each case ends in $\mathrm{motive}\,\vec{e}\,(c\,\vec{a})$, with the indices that the constructor gives. For `Vec` the case of `cons` is `(a : α) → {n : Nat} → (v : Vec α n) → motive n v → motive (n + 1) (Vec.cons a v)`, in the program and in `#check @Vec.rec` alike. @fig:indt-families draws the family.

::: figure fig:indt-families {fig=f7-indt-families width=1.0}
`Vec α n` as a family of types over ℕ. Above each number $n$ sits the type `Vec α n`; `nil` lands in `Vec α 0`, and `cons a` takes each type to the type above the next number.
:::

Beside `Vec`, the chapter uses two families. `Fin n` holds the numbers below `n`: `zero` lies in `Fin (n + 1)`, and `succ` takes `Fin n` to `Fin (n + 1)`, so `Fin 0` is empty. The evenness predicate `Ev n` is a family of propositions, with a proof of `Ev 0` and a step from `Ev n` to `Ev (n + 2)`. Lean's own `Vector` is a structure over arrays and Mathlib's `Even n` is defined as `∃ r, n = r + r`, so the chapter declares its own:

```lean
inductive Vec (α : Type) : Nat → Type where
  | nil : Vec α 0
  | cons (a : α) {n : Nat} (v : Vec α n) : Vec α (n + 1)
def Vec.head {α : Type} {n : Nat} : Vec α (n + 1) → α
  | .cons a _ => a

inductive Fin' : Nat → Type where
  | zero {n : Nat} : Fin' (n + 1)
  | succ {n : Nat} (i : Fin' n) : Fin' (n + 1)
example : Fin' 0 → False := fun i => nomatch i

inductive Ev : Nat → Prop where
  | zero : Ev 0
  | add_two (n : Nat) (h : Ev n) : Ev (n + 2)
example : Ev 4 := .add_two 2 (.add_two 0 .zero)
theorem not_ev_one : ¬ Ev 1 := fun h => nomatch h
```

The function `Vec.head` has no case for `nil`, since `nil` has the index `0` and the argument has the index `n + 1`. The proofs by `nomatch` work the same way: no constructor of `Fin'` gives the index 0, and none of `Ev` gives the index 1. Behind each one is the recursor with a motive that fails at the impossible index: `Ev.rec` with the motive `fun k _ => k ≠ 1` needs $0 \ne 1$ for `zero` and $n + 2 \ne 1$ for `add_two n h`. The recursor of `Ev` into `Prop` is the rule induction of logic.

## Structures

A structure is an inductive type with one constructor and no recursive argument, whose arguments are the fields.

::: proposition prop:indt-projection (Projections) {lean="none: this library has only the case of two components, not the general number of components"}
Let `S` have one constructor $\mathrm{mk} : (a_1 : A_1) \to \cdots \to (a_m : A_m) \to S$ with no recursive argument. Define, for $j = 1, \dots, m$ in turn,
$$ \mathrm{proj}_j = \lambda s.\,S.\mathrm{rec}\,(\lambda a_1 \cdots a_m.\,a_j)\,s : (s : S) \to A_j[a_1 := \mathrm{proj}_1\,s, \dots, a_{j-1} := \mathrm{proj}_{j-1}\,s], $$
with the motive $\lambda s.\,A_j[a_i := \mathrm{proj}_i\,s]$. Then the definition has a type, $\mathrm{proj}_j\,(\mathrm{mk}\,\vec{a}) \to_\iota a_j$, and $\mathrm{mk}\,(\mathrm{proj}_1\,s) \cdots (\mathrm{proj}_m\,s) = s$ for every $s : S$.
:::

::: proof
By induction on $j$. The case $\lambda \vec{a}.\,a_j$ has the type $(\vec{a} : \vec{A}) \to A_j$, and the recursor asks for $(\vec{a} : \vec{A}) \to A_j[a_i := \mathrm{proj}_i\,(\mathrm{mk}\,\vec{a})]$. For $i < j$, the earlier step gives $\mathrm{proj}_i\,(\mathrm{mk}\,\vec{a}) \to_\iota a_i$, so the two types are equal by definition and $\mathrm{proj}_j$ has its type. Its ι-step is $S.\mathrm{rec}\,(\lambda \vec{a}.\,a_j)\,(\mathrm{mk}\,\vec{a}) \to (\lambda \vec{a}.\,a_j)\,\vec{a} \to_\beta a_j$. For the last claim, use the recursor into propositions with the motive $\lambda s.\,\mathrm{mk}\,(\mathrm{proj}_1\,s) \cdots (\mathrm{proj}_m\,s) = s$. At $s = \mathrm{mk}\,\vec{a}$ the left side reduces to $\mathrm{mk}\,\vec{a}$ by the ι-steps, so the case is a proof of $\mathrm{mk}\,\vec{a} = \mathrm{mk}\,\vec{a}$ by reflexivity.
:::

The structure types of F4 ([[structure-type|structure types]]) are these types. Lean makes the projections primitive: `#print Point.x` shows `fun self => self.1`, and the kernel reduces `(Point.mk x y).1` to `x`, as the ι-step above does. The last claim of @prop:indt-projection holds in Lean by definition, a rule called eta for structures:

```lean
structure Point where
  x : Nat
  y : Nat
example (p : Point) : Point.mk p.x p.y = p := rfl
```
