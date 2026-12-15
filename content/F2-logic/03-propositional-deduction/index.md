---
title: Natural deduction for propositional logic
---

Chapters 1 and 2 decide whether a formula is a tautology by computation: a truth table, or a search such as the DPLL algorithm. This chapter gives the second method, a proof. In F1 a proof was a text in English, and each step used a rule of logic that the reader accepted. Here we fix a short list of rules once and for all, and a proof becomes a finite tree of formulas built by these rules, a derivation. @fig:pnd-opening shows a derivation beside the same proof written as a paragraph in the style of F1. Each sentence of the paragraph matches one step of the tree.

::: figure fig:pnd-opening {fig=f2-pnd-opening width=0.95}
A derivation of $(p \to q) \to (\neg q \to \neg p)$ (left) and the same proof as a paragraph (right). The tree reads from the top down. Two steps of ${\to}\mathrm{E}$ give $q$ and then $\bot$, and three steps of ${\to}\mathrm{I}$ discharge the assumptions with the labels 1, 2 and 3. A discharged assumption is written in brackets. Each sentence on the right names the rule of its step.
:::

The rules are those of natural deduction, which G. Gentzen set up to follow the way mathematicians argue [@gentzen1935]. Each connective has a rule that introduces it and a rule that uses it, and an assumption can be made for a part of the proof and then removed. A derivation is a finite object, and a program can check it in linear time. Chapter 4 proves that the derivable formulas are exactly the tautologies, so the two methods agree. F4 uses the same rules in Lean, where each rule is a term.

## Goals

After this chapter you can:

- state the introduction and elimination rules for $\wedge$, $\to$, $\vee$ and $\bot$, and the classical rule RAA;
- build a derivation of a given formula from given assumptions, and find its open assumptions;
- find the fault in a tree that is not a derivation;
- prove facts about all derivations by induction, such as weakening and cut;
- tell which derivations use RAA, and derive excluded middle, double negation and Peirce's law with it;
- derive formulas in a Hilbert system, and prove the deduction theorem and the equivalence of the two systems;
- check a derivation with a program, and write the same derivation in Lean.

## Prerequisites

You need Chapter 1 of this book: formulas (@def:plf-formula), induction on formulas (@thm:plf-induction-formulas), formation trees (@def:plf-formation-tree), truth assignments (@def:plf-truth-assignment) and semantic consequence (@def:plf-consequence). From F1 you need the rules of logic of Chapter 1, in particular [[modus-ponens|modus ponens]], and the methods of proof of Chapter 3: [[proof-by-cases|proof by cases]] and [[proof-by-contradiction|proof by contradiction]]. The idea of a proof (@def:proof) is the starting point of @sec:pnd-why. Chapter 2 of this book is not needed.
