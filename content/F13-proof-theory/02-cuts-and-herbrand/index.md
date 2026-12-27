---
title: "Cut elimination for first-order logic and Herbrand's theorem"
---

A proof can show that something exists and not say what it is. The proof in @fig:focl-opening shows that there are irrational numbers $a$ and $b$ with a rational power $a^b$. It names two pairs, and it does not say which one is right. This chapter shows that each proof of such a statement, from axioms of a suitable form, leaves a finite list of candidates.

::: figure fig:focl-opening {fig=f13-focl-opening width=1.0}
The two cases of the proof. The first case names the pair $(\sqrt 2, \sqrt 2)$ and the second the pair $(\sqrt 2^{\sqrt 2}, \sqrt 2)$. In the row of each case, the marked pair is a pair of irrational numbers with a rational power. In the first case the power of the second pair is rational too, but its first number is rational.
:::

One gets the list by a change of the proof. The proof becomes a derivation in a sequent calculus, a program removes the detours from it, and the candidates then stand in the steps for the existential quantifier.

F7 removed the cuts from derivations in propositional logic. With quantifiers there are three new points. A step for a universal quantifier has a condition on its variable. The parts of $\forall x \, A$ are its instances $A[t/x]$, and there are infinitely many of them. And the height of the derivation can go up by one exponential function for each level of the cut formulas. The end of the chapter shows that no method can avoid such growth.

## Goals

After this chapter you can:

- write a formula in negation normal form, and derive sequents in a one-sided calculus with six rules;
- compute the height and the cut rank of a derivation, and use inversion;
- remove a cut by hand, and bound the height of the result;
- find the finite list of terms that the theorem of Herbrand promises, by hand and with a program;
- replace a quantifier by a new function symbol, and say what this changes and what it does not change;
- bring a derivation into the form in which all quantifier steps stand at the end;
- read an interpolant from a derivation without cuts;
- give a sequence of sequents with short derivations by one cut, such that no fixed tower of exponentials bounds the derivations without cuts.

## Prerequisites

From F2 you need natural deduction with quantifiers and equality (@def:fnd-derivable), the eigenvariable condition (@def:fnd-eigenvariable), prenex formulas (@def:fol-prenex) and the completeness theorem (@thm:henk-completeness). From F7 you need the sequent calculus LJ (@def:cutel-lj) and the idea of its cut elimination (@thm:cutel-hauptsatz). From Chapter 1 you need only the notion of a conservative extension (@def:hilp-conservative), in @sec:focl-skolem.
