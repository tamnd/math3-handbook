---
title: "Cut elimination for first-order logic and Herbrand's theorem"
---

A proof can show that something exists and not say what it is. This chapter asks what such a proof still tells us. The answer is a finite list of candidates, and one gets the list by a change of the proof. The proof becomes a derivation in a sequent calculus, a program removes the detours from it, and the candidates then stand in the derivation, in the steps for the existential quantifier.

F7 removed the cuts from derivations in propositional logic. With quantifiers there are three new points. A step for a universal quantifier has a condition on its variable, and each lemma must keep this condition. The parts of a formula $\forall x \, A$ are its instances $A[t/x]$, and there are infinitely many of them. And the derivation can grow much more: its height goes up by one exponential function for each level of the cut formulas. The end of the chapter shows that no better method can avoid this.

## Goals

After this chapter you can:

- write a formula in negation normal form, and derive sequents in a one-sided calculus with six rules;
- compute the height and the cut rank of a derivation, and use inversion;
- remove a cut by hand, and bound the height of the result;
- find the finite list of terms that the theorem of Herbrand promises, by hand and with a program;
- replace a quantifier by a new function symbol, and say what this changes and what it does not change;
- bring a derivation into the form in which all quantifier steps stand at the end;
- read an interpolant from a derivation without cuts;
- give a sequence of sequents for which each derivation without cuts is larger than each fixed tower of exponentials.

## Prerequisites

From F2 you need natural deduction with quantifiers and equality (@def:fnd-derivable), the eigenvariable condition (@def:fnd-eigenvariable), prenex formulas (@def:fol-prenex) and the completeness theorem (@thm:henk-completeness). Section 2.4 uses the algorithm for congruence closure in the form of a lemma that we prove here. From F7 you need the sequent calculus LJ (@def:cutel-lj) and the idea of its cut elimination (@thm:cutel-hauptsatz); the proofs of this chapter do not use the ones of F7. From Chapter 1 you need only the notion of a conservative extension (@def:hilp-conservative), in @sec:focl-skolem.
