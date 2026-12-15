---
title: First-order languages and structures
---

Propositional logic treats a statement as one unit. The formula $p \to q$ sees two statements and one connective, and nothing inside them. Mathematics needs more than this. The statement "each number has a larger number" speaks about all numbers and about an order between them, and its truth depends on the numbers that we speak about. It is true for the natural numbers with their usual order, and false for the four numbers $0, 1, 2, 3$ with the same order. F1 wrote it as $\forall x \, \exists y \, (x < y)$, with the quantifiers of F1, Chapter 2. This chapter makes such formulas into objects, as Chapter 1 did for propositional formulas, and it says exactly when a formula is true in a given set of objects.

::: figure fig:fol-opening {fig=f2-fol-opening width=0.95}
One sentence, $\forall x \, \exists y \, (x < y)$, read in three structures. In the natural numbers and in the rational numbers each element has a larger element, so the sentence is true. In the order $0 < 1 < 2 < 3$ the element $3$ has no larger element, so the sentence is false. The string stays the same, and its truth changes with the structure.
:::

@fig:fol-opening shows the main idea of the chapter. A formula is a string of symbols with no meaning of its own, and a structure gives the symbols a meaning. A sentence that is true in all structures is valid, and a sentence that follows from a set of axioms is true in each structure where the axioms are true.

The chapter has three parts. @sec:fol-terms and @sec:fol-formulas fix the syntax: languages, terms and formulas, their unique readability, and the free and bound occurrences of variables. @sec:fol-structures to @sec:fol-models give the semantics: structures, Tarski's definition of satisfaction, models and consequence. @sec:fol-substitution and @sec:fol-isomorphism prove three tools that the later chapters use all the time: the substitution lemma, the invariance of truth under isomorphism, and the prenex form.

## Goals

After this chapter you can:

- write terms and formulas of a first-order language, read them in one way only, and find the free and bound occurrences of each variable;
- describe a structure for a language, with its universe and the meaning of each symbol, and give finite structures by tables and pictures;
- decide by the definition of satisfaction whether a formula holds in a structure under an assignment, and do it by program for finite structures;
- write properties such as "exactly three elements" or "a total order" as sentences, and decide whether a sentence is a consequence of others;
- substitute a term for a variable without capture, and rename bound variables;
- use isomorphisms to show that two structures satisfy the same sentences, and use one sentence to show that two structures are not isomorphic;
- bring each formula into prenex form.

## Prerequisites

You need Chapter 1 of this book: formulas as strings, construction sequences and unique readability (@def:plf-formula, @thm:plf-unique-readability), induction and recursion on formulas (@thm:plf-induction-formulas, @thm:plf-recursion-formulas), truth assignments (@def:plf-truth-assignment) and substitution (@def:plf-substitution).

From F1 you need [[predicate|predicates]] and the two quantifiers (@def:predicate, @def:universal-quantifier, @def:existential-quantifier), the negation laws for quantifiers (@prop:negate-forall, @prop:negate-exists), [[relation|relations]] and [[function|functions]] (@def:relation, @def:function). You also need the Cartesian product (@def:cartesian-product), bijective functions (@def:bijective), and partial orders, total orders and equivalence relations (@def:partial-order, @def:total-order, @def:equivalence-relation). Chapters 2 to 4 are not used.
