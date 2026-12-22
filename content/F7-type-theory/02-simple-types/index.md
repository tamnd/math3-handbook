---
title: "Simple types and Tait's normalization proof"
---

Chapter 1 ended with a problem. In the untyped calculus every term can be applied to every term, even to itself, and so some terms, as $\Omega = (\lambda x.x x)(\lambda x.x x)$, reduce for ever. This chapter adds types. A type says what a term may be applied to: a term of type $o \to o$ takes an argument of type $o$ and gives a value of type $o$. A term that applies $x$ to itself then has no type, since $x$ would need a type $A$ that is at the same time the type $A \to B$ of a function on $A$. @fig:stlc-opening shows a typed term and the derivation that gives it its type.

::: figure fig:stlc-opening {fig=f7-stlc-opening width=1.0}
The term $\lambda f{:}o \to o.\lambda x{:}o.f(f x)$ and its type. Left, the typing derivation: each line is a typing judgement, and each bar is one rule, with its name at the right. Right, the tree of the term, with the type of each node. The two pictures have the same shape: each node of the tree is the conclusion of one rule.
:::

The chapter defines the simply typed λ-calculus, in which types are built from base types with the arrow. It also defines the typing judgement $\Gamma \vdash M : A$, which says that the term $M$ has the type $A$ when its free variables have the types that $\Gamma$ lists. Types are kept by β-reduction, and a closed untyped term that has a type has a principal type, of which all its types are instances; Robinson's unification computes it. The main theorems are about normalization. Every typed term has a normal form, by a proof that Turing wrote down, which picks the redexes by the size of their types. Every reduction of a typed term stops, by the method of Tait, with a predicate on terms for each type. The last section asks what the typed terms compute: on Church numerals, only the extended polynomials, a small class of functions. The Go package `examples/F7/stlc` checks terms and prints their derivations, infers principal types with a log of the unification, and normalizes terms with the degree of each redex. With it, every type and every reduction in the text can be checked on a computer.

## Goals

After this chapter you can:

- write the typing derivation of a simply typed term, in the style of Church and in the style of Curry;
- prove the basic properties of typing, as the generation lemma and subject reduction, by induction on terms and on derivations;
- find the principal type of an untyped term by type equations and unification, or show that it has no type;
- prove weak normalization by the degrees of redexes, and strong normalization by Tait's method of reducible terms;
- compute with Church numerals at a simple type, and say why the typed calculus cannot compute the predecessor at that type or interpret itself.

## Prerequisites

You need Chapter 1: pure λ-terms, substitution (@def:ulc-substitution), β-reduction (@def:ulc-beta-eta), and the weakly and strongly normalizing terms (@def:ulc-normalizing). From F2 you need [[induction-on-formulas|induction on formulas]], since types are built as formulas are and the proofs go by induction on types. From F4 you need the function types of Lean (@def:typ-function-type) and the type checker of @alg:typ-type-check, which this chapter reads as a set of rules.
