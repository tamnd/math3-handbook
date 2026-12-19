---
title: "The Curry-Howard correspondence"
---

Chapter 2 gave each λ-term a type, and its rules looked like rules of logic: the rule ${\to}\mathrm{E}$ for an application is modus ponens, and the rule ${\to}\mathrm{I}$ for an abstraction is the rule of F2 that proves an implication from a derivation under an assumption. This chapter shows that the likeness is exact. A type is a formula, a term of that type is a derivation of the formula in intuitionistic natural deduction, and a reduction step of the term removes a detour from the derivation. @fig:cuho-opening shows a derivation and its term side by side.

::: figure fig:cuho-opening {fig=f7-cuho-opening width=1.0}
One proof in two forms. Left, the derivation in natural deduction of $(p \to q) \to (q \to r) \to p \to r$, with the labels $1$, $2$, $3$ on the assumptions and on the rules that discharge them. Right, its proof term, $\lambda x_1{:}p \to q.\lambda x_2{:}q \to r.\lambda x_3{:}p.x_2(x_1 x_3)$, as a tree. Each rule ${\to}\mathrm{I}$ with the label $n$ is a $\lambda x_n$, each rule ${\to}\mathrm{E}$ is an application, and each assumption with the label $n$ is the variable $x_n$.
:::

The chapter starts from the reading of Brouwer, Heyting and Kolmogorov, in which a proof is a construction and a proof of an implication is a method. The correspondence of Curry and Howard makes this reading precise: it turns derivations into terms and terms into derivations, one connective at a time. The strong normalization of Chapter 2 then becomes a theorem about proofs: every derivation can be brought to a normal form, normal derivations have the subformula property, and so the logic is consistent and has the disjunction property. Three tools decide what intuitionistic logic proves. A search for terms finds a proof or shows that there is none. Kripke models give a semantics for which the logic is sound and complete, so that a formula without a proof has a finite countermodel. And the translation of Gödel and Gentzen embeds classical logic in intuitionistic logic. The Go package `examples/F7/cuho` turns the derivations of the checker of F2 into terms and back, removes detours with a trace, searches for terms and for countermodels, and builds the canonical model of the completeness proof, so that each claim about a formula in the text can be checked on a computer.

## Goals

After this chapter you can:

- read a formula of intuitionistic logic as a type, and a derivation as a term, in both directions;
- find the detours in a derivation, remove them, and use normal derivations to prove consistency, the subformula property and the disjunction property;
- decide by a search for terms whether a formula built with $\to$, $\wedge$ and $\bot$ is intuitionistically derivable;
- build a Kripke countermodel for a formula that is not derivable, and prove the soundness and completeness of intuitionistic logic for finite Kripke models;
- translate a classical derivation into an intuitionistic one by double negation, and say what Lean does with classical logic.

## Prerequisites

You need Chapter 2: typing judgements (@def:stlc-typing), the products and sums of @sec:stlc-rules, subject reduction (@thm:stlc-subject-reduction) and Tait's method (@sec:stlc-tait). From F2 you need natural deduction (@def:pnd-rule, @def:pnd-derivation), [[intuitionistic-logic|intuitionistic logic]] (@def:pnd-intuitionistic) and the checker of @alg:pnd-check, whose text format for derivations the programs of this chapter read. From F4 you need the reading of propositions as types in Lean (@def:typ-propositions-as-types).
