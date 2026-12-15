---
title: Natural deduction for first-order logic
---

Chapter 3 gave rules of proof for the connectives, and Chapter 5 gave first-order formulas and their meaning. This chapter joins the two. It adds rules for $\forall$, $\exists$ and $=$ to the rules of Chapter 3, and it proves that the new system derives only consequences. The rules copy the moves of the proofs in F1. To prove "for all $x$, $P(x)$", we take an arbitrary $x$ and prove $P(x)$. To use "there is an $x$ with $P(x)$", we say "let $c$ be such an element" and go on with $c$.

::: figure fig:fnd-opening {fig=f2-fnd-opening width=0.95}
A derivation of $\forall x \, (P(x) \wedge Q(x)) \to \forall x \, P(x)$ (left) and the same proof as a paragraph (right). The step ${\forall}\mathrm{I}$, in colour, concludes $\forall x \, P(x)$ from $P(x)$. It is allowed because the variable $x$ is not free in the open assumption $\forall x \, (P(x) \wedge Q(x))$: that is what "$x$ is arbitrary" means.
:::

@fig:fnd-opening shows the main new point. The word "arbitrary" becomes a condition on variables, the eigenvariable condition, and a checker can test it. Without the condition the rules derive false statements, as @sec:fnd-forall shows.

The chapter has three parts. @sec:fnd-forall to @sec:fnd-equality give the rules for the quantifiers and for equality, and @sec:fnd-practice uses them on the laws of F1, on the drinker formula and on the axioms of groups. @sec:fnd-soundness proves that each derivable formula is a consequence, and @sec:fnd-theories applies this to theories and their consistency. @sec:fnd-checking extends the checker of Chapter 3 to the new rules, and @sec:fnd-lean shows the same rules as tactics of Lean.

## Goals

After this chapter you can:

- use the rules ${\forall}\mathrm{I}$, ${\forall}\mathrm{E}$, ${\exists}\mathrm{I}$, ${\exists}\mathrm{E}$ and the rules for equality, and test their side conditions;
- find derivations of first-order formulas, such as the negation laws of the quantifiers and the drinker formula;
- prove the soundness theorem by induction on derivations, and use a countermodel to show that a formula has no derivation;
- show that a theory with a model is consistent, and state the deduction theorem for sentences;
- check first-order derivations by program, with the eigenvariable test in the same walk as the other tests.

## Prerequisites

You need Chapter 3: inference rules, derivations, open and discharged assumptions, and induction on derivations (@def:pnd-rule, @def:pnd-derivation, @def:pnd-open-assumption, @def:pnd-derivable, @lem:pnd-induction-derivations, @alg:pnd-check). From Chapter 4 you need the soundness theorem and consistent sets (@thm:psc-soundness, @def:psc-consistent). From Chapter 5 you need formulas, free variables, satisfaction, consequence and substitution (@def:fol-formula, @def:fol-free-occurrence, @def:fol-satisfaction, @def:fol-consequence, @def:fol-substitutable, @thm:fol-coincidence, @thm:fol-substitution). From F1 you need the [[universal-quantifier|universal]] and [[existential-quantifier|existential]] quantifiers and the proofs of F1, Chapters 2 and 3.
