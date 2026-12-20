---
title: Dependent types in Lean
---

Lean writes $\Pi x{:}A.B$ as `(x : A) → B` or `∀ x : A, B`, and $\Sigma x{:}A.B$ as `(x : A) × B`, notation for `Sigma (fun x : A => B)`.

```lean
#check @Vector.append
example : ((n : Nat) → Vector Nat n) = (∀ n : Nat, Vector Nat n) := rfl
example : ((n : Nat) × Fin (n + 1)) = Sigma (fun n : Nat => Fin (n + 1)) := rfl
#check ((n : Nat) ×' n > 2)
#check {n : Nat // n > 2}
```

The first line prints the type of the function of @fig:dept-opening:

```text
@Vector.append : {α : Type u_1} → {n m : Nat} → Vector α n → Vector α m → Vector α (n + m)
```

## Implicit arguments

The binders of `Vector.append` in braces are implicit: Lean finds them from the types of the vectors. This is a service of elaboration (@def:tac-elaboration), not a change to the type theory: the kernel (@def:tac-proof-kernel) checks a term with all five arguments.

@fig:dept-elaboration follows one use. For `Vector.append v w` with `v : Vector Nat 2` and `w : Vector Nat 3`, the elaborator makes metavariables ${?}\alpha$, ${?}n$ and ${?}m$. The problem `Vector Nat 2 =?= Vector ?α ?n` gives ${?}\alpha := \mathrm{Nat}$ and ${?}n := 2$, and the second vector gives ${?}m := 3$. The kernel checks `@Vector.append Nat 2 3 v w`, where `@` turns off the implicit binders:

```lean
def v : Vector Nat 2 := #v[1, 2]
def w : Vector Nat 3 := #v[3, 4, 5]
#check Vector.append v w
#check @Vector.append Nat 2 3 v w
example : Vector Nat 5 := Vector.append v w
```

Both `#check` lines print `v.append w : Vector Nat (2 + 3)`. The last line passes by the conversion rule, since `2 + 3` computes to `5`.

::: figure fig:dept-elaboration {fig=f7-dept-elaboration width=1.0}
Elaboration of `Vector.append v w`: a metavariable for each implicit argument, unification against the types of `v` and `w`, and the full term passed to the kernel, which checks it again.
:::

The kernel decides definitional equality in a different way from @sec:dept-checking. It reduces both sides only until their heads can be compared, unfolds definitions only when it must, and adds rules such as η and proof irrelevance.

## Conversion at work

A vector type of our own shows where the conversion rule helps and where not. Addition on `Nat` is defined by recursion on its second argument, so `n + 0` computes to `n`, but `0 + n` does not compute when `n` is a variable.

```lean
namespace Dept
inductive Vec (α : Type) : Nat → Type where
  | nil : Vec α 0
  | cons {n : Nat} : α → Vec α n → Vec α (n + 1)

def Vec.append {α : Type} {m : Nat} : {n : Nat} → Vec α n → Vec α m → Vec α (m + n)
  | _, .nil, w => w
  | _, .cons a v, w => .cons a (Vec.append v w)

example {α : Type} {n : Nat} (v : Vec α n) : Vec α (n + 0) := v
example {α : Type} {n : Nat} (v : Vec α n) : Vec α (0 + n) := by
  rw [Nat.zero_add]; exact v
end Dept
```

The cases of `Vec.append` need `Vec α m` against `Vec α (m + 0)`, and `(m + n) + 1` against `m + (n + 1)`, and both hold by computation. With the result type `Vec α (n + m)` the cases need `0 + m` and `n + 1 + m`, which do not compute. Lean rejects both cases, and the message for the second is

```text
Type mismatch
  cons a (append v w)
has type
  Vec α (n✝ + m + 1)
but is expected to have type
  Vec α (n✝ + 1 + m)
```

The two types are equal for each number, but only by induction, which the conversion rule does not do. The last example shows the remedy: the rewrite by `Nat.zero_add` changes the goal along a proof of `0 + n = n`, an identity type, the subject of Chapter 11.

::: check chk:dept-lean
1. Write the type of `Vector.append` with all binders explicit, as a term of @def:dept-pi.
2. What does the elaborator solve for in `Vector.append v w`, and what checks the result?
3. Does `example {n : Nat} (v : Dept.Vec Nat n) : Dept.Vec Nat (n + 1 + 0) := Dept.Vec.cons 0 v` type check?
:::
