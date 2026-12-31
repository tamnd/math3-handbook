---
title: Every type of Lean is a set
---

Lean has two kinds of universes. The universes `Type u` hold data, and the universe `Prop` holds propositions. The kernel has a rule for `Prop` that it does not have for `Type u`: if `P : Prop` and `p q : P`, then `p` and `q` are equal by definition. This is the [[definitional-proof-irrelevance|definitional proof irrelevance]] of F7 (@prop:lkern-proof-irrelevance). It is a rule and not an axiom, so `#print axioms` never shows it.

## One rule

The equality of Lean has the type `Eq : α → α → Prop`. So `a = b` is a proposition, and the rule applies to its proofs.

::: proposition prop:hlea-sets (Every type of Lean is a set) {lean="none: compiled in the text as eq_unique; no tie in math3-lean yet"}
In Lean let `α : Sort u`, let `a b : α`, and let `p q : a = b`. Then `p` and `q` are equal by definition, and `p = q` has the proof `rfl`. So for the equality `Eq` every type of Lean is a set.
:::

::: proof
The type `a = b` of `p` and `q` lies in `Prop`, so proof irrelevance gives $p \equiv q$. The term `rfl` has the type `p = p`. This type is `p = q` by definition, and so `rfl` proves `p = q`. A type is a set when each of its identity types has at most one element up to equality. We have proved this for every type `α` and all `a` and `b`.
:::

```lean
theorem eq_unique {α : Sort u} {a b : α} (p q : a = b) : p = q := rfl
```

Univalence needs two different proofs of `Bool = Bool`, one for the identity and one for the exchange. So it is false in Lean, as F7 proved in @thm:idty-not-lean. That theorem names its statement exactly: no function `ua : (Bool ≃ Bool) → Bool = Bool` satisfies `Equiv.cast (ua e) = e` for all `e`.

## An identity type of your own

Is the universe `Prop` the only culprit? We can define a second identity type that lives in `Type u`, where the rule does not apply.

```lean
inductive Ident {α : Type u} (a : α) : α → Type u
  | refl : Ident a a
```

This does not help. The new type has at most one element for each `a` and `b`, by an argument that uses no proof irrelevance for `Ident` itself.

::: proposition prop:hlea-own-identity (An identity type in Type) {lean="none: compiled in the text as Ident.unique; no tie in math3-lean yet"}
In Lean let `α : Type u`, let `a b : α`, and let `p q : Ident a b`. Then `p = q`.
:::

::: proof
Define $t : \mathrm{Ident}\,a\,b \to (a = b)$ by $t(\mathrm{refl}) := \mathrm{rfl}$, with the induction principle of `Ident`. Define $o : (a = b) \to \mathrm{Ident}\,a\,b$ by $o(\mathrm{rfl}) := \mathrm{refl}$, with the induction principle of `Eq`. Then $o(t(p)) = p$ for each $p$, since for $p := \mathrm{refl}$ both sides compute to $\mathrm{refl}$. Now $t(p)$ and $t(q)$ are proofs of the proposition $a = b$, so $t(p) \equiv t(q)$. Hence $p = o(t(p)) \equiv o(t(q)) = q$.
:::

```lean
theorem Ident.toEq {α : Type u} {a b : α} : Ident a b → a = b
  | .refl => rfl

def Ident.ofEq {α : Type u} {a b : α} : a = b → Ident a b
  | rfl => .refl

theorem Ident.of_to {α : Type u} {a b : α} :
    (p : Ident a b) → Ident.ofEq p.toEq = p
  | .refl => rfl

theorem Ident.unique {α : Type u} {a b : α} (p q : Ident a b) : p = q :=
  (Ident.of_to p).symm.trans (Ident.of_to q)
```

The step that matters is `Ident.ofEq`. It takes a proof, which carries no data, and returns data. Lean allows this for `Eq` by the rule of [[subsingleton-elimination]] (@def:univ-subsingleton-elim). A proposition with no constructor may be eliminated into `Type`. So may a proposition with one constructor whose arguments are all proofs or indices of the result type. The same argument works for each family with a constructor and an induction principle like those of `Ident`. So a library for homotopy type theory inside Lean 3 or Lean 4 needs a second identity type, and also a check that no proof uses this elimination. @sec:hlea-known names two libraries of this kind.

## False, trivial or useful

What becomes of the theorems of this book when we read them in Lean? We fix how to read them. The identity type becomes `Eq`, and a mere existence becomes `∃`. An $n$-truncation with $n \ge 0$ becomes the type itself, since each type is a set already. A suspension becomes the quotient of @sec:hlea-collapse. @fig:hlea-status sorts ten statements.

::: figure fig:hlea-status {fig=f11-hlea-status width=0.95}
Ten statements of this book, read in Lean. The first five are false there. The next three are true for a trivial reason. The last two are true and useful. The first column gives the chapter.
:::

These are the reasons, in the order of the figure.

1. Univalence is false by @thm:idty-not-lean.
2. The type $\mathbf{2} = \mathbf{2}$ has one element by @prop:hlea-sets, and not two different ones.
3. No type of Lean with a point and a loop has a loop that differs from $\mathrm{refl}$, again by @prop:hlea-sets.
4. For the same reason the loops at a point of any type form a type with one element. The set $\mathbb{Z}$ has more, so $\Omega(S^1) \simeq \mathbb{Z}$ is false for every candidate $S^1$.
5. Take $G := G' := \mathbb{Z}/3$. There is one proof of $G = G'$, and there are two automorphisms, $x \mapsto x$ and $x \mapsto -x$. So $(G = G') \simeq (G \cong G')$ is false.
6. Both sides of the Eckmann-Hilton equation are proofs of one proposition, so they are equal by the rule.
7. In Hedberg's theorem the conclusion holds for every type, with or without decidable equality.
8. An $n$-connected type $X$ with $n \ge 0$ has a contractible $n$-truncation. In Lean this truncation is $X$ itself, so $X$ has exactly one element. By @prop:hlea-suspension-collapse the suspension has one element too. So Freudenthal's $\sigma$ is a map between types with one element.
9. Function extensionality is the theorem `funext`. Its proof uses quotients and the axiom `Quot.sound` (@thm:lkern-funext), and no univalence.
10. A contractible fiber over $b$ is an $x$ with $f(x) = b$, together with a proof that each other such $x$ is equal to it. So the theorem of Chapter 3 says that $f$ has these data for each $b$ if and only if it has a two-sided inverse. This is useful: the data give the inverse function with no axiom. From the proposition `Function.Bijective f` Lean gets the inverse only with `Classical.choice`.

::: pitfall pit:hlea-inconsistent (Which statement is refuted)
Do not say that Lean refutes homotopy type theory. Lean refutes univalence for the equality `Eq`, and also for `Ident`. It says nothing against a type theory that Lean studies from outside, with its types as objects of a model. @sec:hlea-groupoids takes a step in this direction.
:::

::: check chk:hlea-sets

1. In which universe does `a = b` live, and in which one does `Ident a b` live, for `α : Type u`?
2. Does the proof of @prop:hlea-own-identity need the axiom `Quot.sound`?
3. Read "every subtype given by a family of propositions has the paths of the type" in Lean. Is it false, trivial or useful?
:::
