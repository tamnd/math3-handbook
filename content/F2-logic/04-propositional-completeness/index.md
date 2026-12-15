---
title: Soundness and completeness for propositional logic
---

Chapter 1 defined $\Gamma \models \varphi$ by truth: each truth assignment that makes all formulas of $\Gamma$ true makes $\varphi$ true. Chapter 3 defined $\Gamma \vdash \varphi$ by proof: some derivation of natural deduction ends with $\varphi$ and has its open assumptions in $\Gamma$. The two definitions have nothing in common at first sight. One is about functions from variables to $\{0, 1\}$, and the other is about finite trees of formulas. This chapter proves that they agree. @fig:pnd-opening of Chapter 3 shows one derivation, and @fig:psc-opening shows the two directions of the agreement.

::: figure fig:psc-opening {fig=f2-psc-opening width=0.95}
The two relations of the chapter. On the left, $\Gamma \vdash \varphi$: a finite tree of formulas built by the rules of Chapter 3. On the right, $\Gamma \models \varphi$: a condition on all truth assignments. Soundness goes from left to right (@sec:psc-soundness), and completeness from right to left (@sec:psc-completeness). Compactness (@sec:psc-compactness) follows from the two, since a derivation uses finitely many assumptions.
:::

The direction from $\vdash$ to $\models$ is soundness: each rule keeps truth, so each derivable formula is true where the assumptions are true. The proof is one induction on derivations. The direction from $\models$ to $\vdash$ is completeness, and it is harder. For a set $\Gamma$ from which $\varphi$ is not derivable, we must build a truth assignment that makes $\Gamma$ true and $\varphi$ false. We build it from the formulas themselves. We enlarge $\Gamma \cup \{\neg \varphi\}$ to a set that decides each formula, and we read the assignment off that set.

Two results follow. Derivability from a finite set is decidable, by a truth table. And a set of formulas is satisfiable when each of its finite subsets is satisfiable: this is the compactness theorem. We prove compactness a second time by a lemma on infinite trees, König's lemma, and we use it to color infinite maps and to tile the plane. Chapter 7 proves the same theorems for first-order logic, and its proof follows the plan of this chapter step by step.

## Goals

After this chapter you can:

- prove the soundness theorem by induction on derivations, and use a truth assignment to show that a formula is not derivable;
- show with a table of three values that a formula is not derivable in intuitionistic logic;
- work with consistent and maximal consistent sets, and prove Lindenbaum's lemma;
- prove the completeness theorem through the truth lemma, and decide derivability by a truth table;
- prove the compactness theorem in two ways, by completeness and by König's lemma;
- apply compactness to infinite sets of conditions, such as colorings of infinite maps and tilings of the plane.

## Prerequisites

You need Chapters 1 and 3 of this book. From Chapter 1: truth assignments and their extension to formulas (@def:plf-truth-assignment, @thm:plf-valuation-extension), satisfiable sets (@def:plf-satisfiable), semantic consequence (@def:plf-consequence, @prop:plf-consequence-unsat) and induction on formulas (@thm:plf-induction-formulas). From Chapter 3: derivations (@def:pnd-derivation, @def:pnd-derivable), the rule RAA, induction on derivations (@lem:pnd-induction-derivations), and the facts on derivations of @sec:pnd-derived-rules. From F1 you need [[countable-set|countable sets]] (@def:countable) and the countable set of finite lists of F1, Chapter 10 (@prop:card-finite-sequences). Chapter 2 is used only for the program of @sec:psc-soundness.
