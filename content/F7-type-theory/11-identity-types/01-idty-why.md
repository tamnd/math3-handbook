---
title: "Equality as a type"
---

Type theory has two kinds of equality. The first is definitional equality, the relation $\equiv$ of @def:dept-conversion. It holds when two terms compute to a common form, the kernel decides it, and a user never writes a proof of it. In Lean, $2 + 2 \equiv 4$ and $(\lambda x{:}\mathrm{Nat}.\,x + 0)\,n \equiv n$, since a δ-step, a β-step and ι-steps take each side to the same normal form. The second is propositional equality: a type $a = b$ whose terms are proofs. It is a statement that may need a proof by induction, as $0 + n = n$ does for a variable $n$ (@prop:cic-nat-add). The kernel of Chapter 9 accepts $\mathrm{Eq.refl}\,\mathrm{Nat}\,n$ as a proof of $n + 0 = n$ and refuses it for $0 + n = n$, and the difference is exactly the difference between the two kinds.

In Lean the second kind is the inductive family

```lean
inductive Eq {α : Sort u} (a : α) : α → Prop
  | refl : Eq a a
```

with the parameter $a$ and one index. It is a family in the sense of @def:indt-family. The constructor `Eq.refl a` builds a proof of `a = a` and nothing else, so a proof of `a = b` can exist for a variable `b` only through a hypothesis. The recursor `Eq.rec` follows the recipe of @def:indt-recursor. With the option `pp.proofs` on, Lean 4.36.0 prints

```text
@Eq.rec : {α : Sort u_2} → {a : α} → {motive : (a_1 : α) → a = a_1 → Sort u_1} →
  motive a (Eq.refl a) → {a_1 : α} → (t : a = a_1) → motive a_1 t
```

The motive depends on the end point $a_1$ and on the proof $t$, and the one minor premise is the case of `refl`. So to prove a property of each $b$ and each proof of $a = b$, it is enough to prove it for $b$ set to $a$ and the proof set to `refl`. This is the induction principle of equality.

Every use of an equation in Lean comes down to this recursor. A rewrite `rw [h]` with `h : a = b` builds the term `Eq.mpr (congrArg P h) ?new` (@prop:tac-rw-is-eq-rec), and `Eq.mpr` is an application of `Eq.rec`. Symmetry, transitivity and congruence are definitions by `Eq.rec`. The term `h ▸ e`, which moves `e : P a` to `P b`, is `Eq.rec` with the motive `fun x _ => P x`.

The recursor answers how to use a proof of $a = b$. It leaves open what such a proof is, and the question has a precise form. Let $p$ and $q$ be two proofs of $a = b$. Is there a proof of $p = q$? In Lean the answer is yes by definition: `Eq` lives in `Prop`, and two proofs of one proposition are definitionally equal. So `example (p q : a = b) : p = q := rfl` is accepted. But this answer comes from the rule of proof irrelevance of Lean, not from the inductive declaration. Declare the same family in `Type`, as Martin-Löf did, and the rules give no proof of $p = q$, as Section 11.4 shows.

The type theory of Martin-Löf [@martinlof1975; @martinlof1984] has no `Prop`. Its identity type lives in a universe of types, and its recursor eliminates into any type. The rest of the chapter studies this identity type.

::: check chk:idty-why
1. In the kernel of Chapter 9, which of the two equations $n + 0 = n$ and $0 + n = n$ has the proof $\mathrm{Eq.refl}\,\mathrm{Nat}\,n$, and why?
2. Write the motive of `Eq.rec` that `h ▸ e` uses when `e : P a` and `h : a = b`.
:::
