---
title: "Hierarchies"
---

A tower of universes can be built in two ways, and each way may or may not let a type climb the tower by itself. This section sets out the choices of Coq, Agda and Lean, and shows how Lean moves a type up a level without cumulativity.

## Universes as types and as codes

In a universe *à la Russell*, the terms of a universe are types. From $A : \mathrm{Type}$ we may write $x : A$ at once, and the rule for Π-types reads: if $A : \mathrm{Type}$ and $B : \mathrm{Type}$ under $x : A$, then $\Pi x{:}A.\,B : \mathrm{Type}$. The sorts of a pure type system are universes of this kind, and so are the universes of Lean.

In a universe *à la Tarski*, the terms of a universe $V$ are codes, and a family $\mathrm{El} : V \to \mathrm{Type}$ turns each code into the type it names. The universe has a code $\hat{\mathbb{N}}$ with $\mathrm{El}\,\hat{\mathbb{N}} = \mathbb{N}$, and a code $\hat{\Pi}\,a\,b$ for each $a : V$ and $b : \mathrm{El}\,a \to V$, with
$$ \mathrm{El}\,(\hat{\Pi}\,a\,b) = \Pi x{:}\mathrm{El}\,a.\,\mathrm{El}\,(b\,x). $$
Martin-Löf stated his later universes in this style. A universe à la Tarski is an inductive type of codes with a recursive family $\mathrm{El}$, so it can be built inside a type theory with no new sort. @sec:univ-girard-paradox uses this style to state Girard's paradox inside Lean: a type $V$ with a code for each type of `Type` gives `False`.

## Cumulative universes

::: definition def:univ-cumulative (Cumulative universe)
A tower of universes $U_0 : U_1 : U_2 : \cdots$ is a **cumulative universe** hierarchy if each type of a universe is also a type of every universe above it: from $\Gamma \vdash A : U_i$ and $i \le j$ we may conclude $\Gamma \vdash A : U_j$.
:::

::: lean def:univ-cumulative
:::

With cumulativity a term may have many types, one in each universe from some level on. Coq has cumulative universes: a type of `Type@{i}` is a type of `Type@{j}` for $i \le j$, and the conversion rule becomes a rule of subtyping. Lean is not cumulative, and Agda is not by default. In Lean each term has one type up to definitional equality, so `ℕ : Type` and not `ℕ : Type 1`.

A tower without cumulativity needs a way to move a type up. Agda has a record type `Lift` in its standard library, and Lean has `ULift` for types and `PLift` for propositions. @fig:univ-cumulative sets the two towers side by side.

::: figure fig:univ-cumulative {fig=f7-univ-cumulative width=1.0}
Two towers of universes. On the left, a cumulative tower: each universe contains the one below it, so `ℕ`, drawn once in the smallest universe, is also in `Type 1` and in `Type 2`. On the right, the tower of Lean: each type has one universe, and `ULift.{1} ℕ` is a new type in `Type 1`, joined to `ℕ` by `ULift.up` and `ULift.down`.
:::

## Lifting in Lean

`ULift` is a structure with one field. Its declaration in the core library reads as follows, here under the name `MyULift`:

```lean
structure MyULift.{r, s} (α : Type s) : Type (max s r) where
  up ::
  down : α
```

so `ULift.{r} α` holds a term of `α`, and its universe is the larger of the universe of `α` and the level `r`. `PLift` does the same for every sort, with `PLift : Sort u → Type u`, so it turns a proposition into a type of `Type`.

::: proposition prop:univ-ulift (Lifting a type)
Let `α : Type u` and let `v` be a level. Then `ULift.{v} α : Type (max u v)`, and the maps `ULift.up` and `ULift.down` are mutual inverses up to definitional equality: `(ULift.up a).down ≡ a` for each `a : α`, and `ULift.up x.down ≡ x` for each `x : ULift.{v} α`. The same holds for `PLift` with `α : Sort u` and the result in `Type u`.
:::

::: proof
A structure may be declared in each universe that bounds the universe of each field. The field `down : α` lives in `Type u`, and $u \le \max\,u\,v$, so the declared universe `Type (max u v)` is valid. The projection `down` is the recursor at the motive `fun _ => α` with the case `fun a => a`. Its ι-rule (@def:indt-recursor) gives `(ULift.up a).down ≡ a`. For the second equation, Lean has the η-rule for structures: a term `x` of a structure type is definitionally equal to the constructor applied to its projections, which is `ULift.up x.down`. The proof for `PLift` is the same, with `PLift.up` and `PLift.down`.
:::

::: lean prop:univ-ulift
:::

Mathlib states the proposition as the equivalences `Equiv.ulift` and `Equiv.plift`. Lean asks the user to insert `ULift.up` and `ULift.down` where a cumulative system would insert nothing. In exchange, the type of each term is unique, and the conversion check needs no subtyping.

::: check chk:univ-hierarchy
1. What is the universe of `ULift.{3} Bool`?
2. Is `PLift (1 = 1)` a proposition or a type in `Type`?
:::
