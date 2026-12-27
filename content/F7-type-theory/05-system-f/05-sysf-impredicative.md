---
title: "Impredicativity"
---

A definition is impredicative when it quantifies over a collection that contains the object it defines. Russell and Poincaré saw such definitions as the source of the paradoxes, and Russell's ramified type theory forbids them. The type $\forall X.X \to X$ is impredicative: $X$ ranges over all types, and $\forall X.X \to X$ is one of them. So System F allows the instance $\mathrm{id}\,[\forall X.X \to X]$, and $\mathrm{id}\,[\forall X.X \to X]\,\mathrm{id}$ is a term of the type of $\mathrm{id}$.

The encodings of @sec:sysf-encodings depend on this. The predecessor uses the numeral $\overline{n}$, an element of $\mathrm{Nat} = \forall X.(X \to X) \to X \to X$, at the type $\mathrm{Nat} \times \mathrm{Nat}$, which contains $\mathrm{Nat}$. A predicative system, in which $\forall X$ ranges only over types smaller than the type it defines, forbids this instance. The same feature makes normalization hard. Tait's method in Chapter 2 defines the reducible terms of a type from those of its parts. But the parts of $\forall X.A$ are all its instances $A[X := B]$, and some of them are larger than $\forall X.A$. Chapter 6 shows how Girard went around this.

## No model in sets

In the simply typed λ-calculus a type can be read as a set: an atom as any set, and $A \to B$ as the set of all functions from the set of $A$ to that of $B$. A term is then a function, and β-equal terms are the same function. For System F this reading fails.

::: theorem thm:sysf-reynolds (Reynolds) {lean="none: the statement is about models of System F in classical set theory, which are not defined in Lean"}
Let a model of System F in classical set theory give a set to each type and an element of that set to each term, once the free variables are sent to sets and elements. Suppose that the model has these properties:

1. a type variable gives the set it is sent to, and $A \to B$ gives the set of all functions from the set of $A$ to that of $B$;
2. an element of the set of $\forall X.A$ gives an element of the set of $A$ for each set that $X$ is sent to, and is determined by them;
3. $A[X := B]$ gives the set of $A$ with $X$ sent to the set of $B$;
4. $M\,N$ gives the function of $M$ applied to the element of $N$, $M\,[B]$ gives the element of $M$ at the set of $B$, and β-equal terms give the same element.

Then $\mathrm{true}$ and $\mathrm{false}$ give the same element.
:::

We state the theorem without proof [@reynolds1984]. The proof takes the type $T = \forall X.(F(X) \to X) \to X$ with $F(X) = (X \to \mathrm{Bool}) \to \mathrm{Bool}$. In such a model the set of $T$ would contain a copy of the set of all sets of subsets of itself, which Cantor's theorem forbids.

## Impredicativity in Lean

Lean has impredicativity in one place: the type `Prop` of propositions. A proposition may quantify over all propositions, while a type that quantifies over all types of `Type` lives one universe higher, as F4 explained for universes (@def:typ-universe):

```lean
#check (∀ p : Prop, p)        -- ∀ (p : Prop), p : Prop
#check (∀ α : Type, α → α)    -- (α : Type) → α → α : Type 1

theorem pid : ∀ p : Prop, p → p := fun _ h => h
example : ∀ p : Prop, p → p := pid (∀ p : Prop, p → p) pid

def tid : ∀ α : Type, α → α := fun _ a => a
```

Lean applies the proof `pid` of $\forall p.\,p \to p$ to its own statement and to itself, as System F does with $\mathrm{id}$. The same application of `tid` fails. For `tid (∀ α : Type, α → α) tid` Lean reports an application type mismatch: the argument `(α : Type) → α → α` has the type `Type 1`, but `tid` expects a type of `Type`. The impredicative `Prop` is safe because a proof of a proposition carries no data, by the proof irrelevance of F4 (@prop:typ-proof-irrelevance), and Lean has no type of all types, which would be inconsistent (@prop:typ-no-type-in-type). Chapter 10 returns to this paradox.
