---
title: Namespaces and dot notation
---

The full names of Mathlib are long: `LinearMap.finrank_range_add_finrank_ker`, `Nat.Prime.two_le`. The first parts of such a name say what the declaration is about, and Lean has three tools that let you leave them out: namespaces, the command `open`, and dot notation.

## Namespaces

::: definition def:mlib-namespace (Namespace) {lean="none: a part of the names of Lean, not a declaration"}
A **namespace** is a prefix of names. Between `namespace N` and `end N`, a declaration `x` gets the full name `N.x`, and the names of the form `N.y` can be written `y`.
:::

Namespaces can be nested: `Nat.Prime.two_le` is the declaration `two_le` in the namespace `Nat.Prime`, which is in the namespace `Nat`. A name with dots can be declared outside its namespace, too: `theorem Nat.foo` declares `foo` in `Nat`. This book puts its own declarations in the namespace `F4`, so that they do not clash with the names of Mathlib.

```lean
namespace F4

/-- Twice a natural number. -/
def double (n : ℕ) : ℕ := 2 * n

theorem double_add (m n : ℕ) : double (m + n) = double m + double n := by
  unfold double
  ring

#check double_add

end F4

#check F4.double_add
```

```text
F4.double_add (m n : ℕ) : double (m + n) = double m + double n
F4.double_add (m n : ℕ) : F4.double (m + n) = F4.double m + F4.double n
```

Inside the namespace, Lean prints `double` and accepts `double_add`. Outside, the full names are needed. A name inside a namespace can hide a name outside it. Mathlib has `lt_irrefl` for each preorder, and a `lt_irrefl` declared in `F4` hides it inside `F4`. The prefix `_root_` names the outer one:

```lean
namespace F4

theorem lt_irrefl (n : ℕ) : ¬ n < n := Nat.lt_irrefl n

#check lt_irrefl
#check _root_.lt_irrefl

end F4
```

```text
F4.lt_irrefl (n : ℕ) : ¬n < n
_root_.lt_irrefl.{u_1} {α : Type u_1} [Preorder α] (a : α) : ¬a < a
```

## Opening a namespace

The command `open N` lets you write the names of `N` without the prefix, up to the end of the section or the file. The form `open N in` acts on the next command only, and `open N (x y)` opens only the names `x` and `y`. A namespace can also hold notation and instances that act only when it is open. These are *scoped*. The symbol `π` for `Real.pi` is scoped notation in `Real`, and `open scoped Real` turns on the notation without opening the names.

```lean
open F4 in
#check double_add

open Nat (succ_le_iff) in
#check succ_le_iff

open scoped Real in
#check π
```

```text
F4.double_add (m n : ℕ) : double (m + n) = double m + double n
Nat.succ_le_iff {m n : ℕ} : m.succ ≤ n ↔ m < n
π : ℝ
```

Many Mathlib files have an `open` command near the top, as `open Cardinal Submodule Module Function` in the file of the rank-nullity theorem. Open few namespaces in your own files. Two opened namespaces can hold the same short name, and then the short name is ambiguous.

## Sections and variables

A `section` with `end` limits the effect of the commands in it: `open`, `variable` and options act up to the `end`. The command `variable` declares arguments once for all the theorems of the section. A theorem takes the variables that its statement or its proof uses, as arguments in the same order and with the same brackets.

```lean
section

variable {α : Type*} [LinearOrder α] (a b : α)

theorem F4.max_comm' : max a b = max b a := max_comm a b

end

#check F4.max_comm'
```

```text
F4.max_comm'.{u_1} {α : Type u_1} [LinearOrder α] (a b : α) : max a b = max b a
```

Mathlib uses `variable` in almost every file, so the source line of a theorem hides part of its statement. Use `#check` to see all of it.

## Dot notation

::: definition def:mlib-dot-notation (Dot notation) {lean="none: a rule of the elaborator, not a declaration"}
Let `e` be a term whose type, after unfolding, has the form `C a₁ a₂ ... aₖ` for a constant `C`. Then `e.f` stands for `C.f`, with `e` given as the first explicit argument of `C.f` whose type has the head `C`. This is *dot notation*.
:::

A proof `h` of `a < b` has the type `LT.lt a b`, so `h.le` is `LT.lt.le h`, and `h.trans h'` is `LT.lt.trans h h'`. A linear map `f : V →ₗ[ℝ] W` has the type `LinearMap (RingHom.id ℝ) V W`, so `f.ker` is `LinearMap.ker f`. @fig:mlib-dot-notation shows the two steps.

::: figure fig:mlib-dot-notation {fig=f4-mlib-dot-notation width=0.9}
How Lean reads dot notation. It takes the head of the type of the term before the dot, adds the name after the dot, and puts the term in as an argument. The examples that close with `rfl` below check both results.
:::

```lean
section

variable (a b c : ℕ) (h : a < b) (h' : b < c)

#check h.le
#check h.trans h'
example : h.trans h' = LT.lt.trans h h' := rfl

end

section

variable {V W : Type} [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]
variable (f : V →ₗ[ℝ] W)

#check f.ker
example : f.ker = LinearMap.ker f := rfl

end
```

```text
LT.lt.le h : a ≤ b
LT.lt.trans h h' : a < c
f.ker : Submodule ℝ V
```

Lean prints `h.le` as `LT.lt.le h`, its elaborated form, but prints `f.ker` back with the dot. The printer uses dot notation for some terms and not for others; the two forms mean the same. The proofs `rfl` hold by the meaning of the notation: the two sides are the same term. In Mathlib, `LT.lt.le` is an alias of `le_of_lt`, declared in `Mathlib/Order/Basic.lean` by the line

```text
@[to_dual self] alias LT.lt.le := le_of_lt
```

so `h.le` and `le_of_lt h` are the same proof.

::: proposition prop:mlib-dot-notation (`h.le` is `le_of_lt h`)
Let `a b` be elements of a preorder and `h : a < b`. Then `h.le` is the term `le_of_lt h`.
:::

::: proof
By @def:mlib-dot-notation, the type of `h` is `LT.lt a b`, with head `LT.lt`, so `h.le` is `LT.lt.le h`. An alias is a second name for the same declaration: `LT.lt.le` unfolds to `le_of_lt`. So `h.le` unfolds to `le_of_lt h`.
:::

```lean
example {α : Type*} [Preorder α] {a b : α} (h : a < b) : h.le = le_of_lt h := rfl
```

Here `rfl` would also hold for any two proofs of `a ≤ b`, by proof irrelevance (@prop:typ-proof-irrelevance), so the example checks less than the proposition says; the output `LT.lt.le h` above shows the first step. Aliases of this form make dot notation work for the general lemmas of order. A proof `h : a ≤ b` has the type `LE.le a b`, so `h.trans_lt h'` is `LE.le.trans_lt h h'`, an alias of `lt_of_le_of_lt`. The name tells you the type of `h`, and a dot after `h` saves you the search for the general name.

```lean
example (a b c : ℝ) (h : a ≤ b) (h' : b < c) : a < c := h.trans_lt h'
example (a b c : ℝ) (h : a ≤ b) (h' : b < c) : a < c := lt_of_le_of_lt h h'
example (p : ℕ) (hp : p.Prime) : 2 ≤ p := hp.two_le
example (n : ℕ) : n.succ ≤ n + 1 := le_refl n.succ
```

The last two lines show dot notation on terms that are not proofs. `p.Prime` is `Nat.Prime p`, since `p` has the type `ℕ`, which is `Nat`. And `hp.two_le` is `Nat.Prime.two_le hp`, since `hp` has the type `Nat.Prime p`.

::: check chk:mlib-namespaces
1. In the namespace `F4`, what does the name `double` mean, and how do you write the same name outside it?
2. Let `hf : Function.Injective f`. What does `hf.comp hg` stand for?
3. Why does `h.trans h'` not need the name `lt_trans`?
:::
