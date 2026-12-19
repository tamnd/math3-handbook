---
title: "Sequent calculus and cut elimination"
---

Chapter 3 proved that every derivation of natural deduction can be brought to a normal form, and drew from normal forms the subformula property, consistency and the disjunction property. This chapter proves the same facts in another calculus, the sequent calculus of Gentzen. A sequent $\Gamma \Rightarrow C$ says that the formulas of $\Gamma$ give $C$. Each rule of the calculus introduces a connective, on the right of the arrow or on the left, and the only rule whose premises can have a formula that does not occur in its conclusion is the cut. Gentzen's Hauptsatz says that the cut is not needed. @fig:cutel-opening shows a derivation with a cut and the derivation without it that the proof of the Hauptsatz makes.

::: figure fig:cutel-opening {fig=f7-cutel-opening width=1.0}
One sequent, two derivations. Left, a derivation of $p \wedge q \Rightarrow q$ with a cut on $q \wedge p$, made from the proof term $\lambda x{:}p \wedge q.\operatorname{fst} \langle \operatorname{snd} x, \operatorname{fst} x \rangle$ of Chapter 3; the cut and the two rules for $q \wedge p$ above it are marked. Right, the derivation without a cut that the program of @alg:cutel-eliminate makes from it. The numbers under the trees are their sizes, $8$ and $2$ rules.
:::

Read from the bottom up, a rule without a cut is a step of a search for a proof, and every formula of the search is a part of the formula it starts from. This makes the sequent calculus the natural place for decision procedures, and the chapter ends with two of them. Dyckhoff's calculus G4ip changes the rule for an implication on the left so that the search cannot loop, and the classical calculus LK, with several formulas on the right, decides classical tautologies with no backtracking at all. The Go package `examples/F7/seq` checks derivations, turns proof terms into derivations and back, removes cuts with a trace, proves and refutes sequents by G4ip, reads interpolants off derivations and runs LK, so that each example of the text can be run again. Lean's tactic `itauto` is an implementation of G4ip, and we use it beside the program.

## Goals

After this chapter you can:

- derive sequents in the calculus LJ and check a derivation rule by rule;
- prove that weakening and contraction are admissible, and use the inversion lemmas;
- translate between natural deduction and the sequent calculus, and see a cut as a detour;
- prove the Hauptsatz by induction on the cut formula and the heights of the premises, and say how the size of a derivation can grow when its cuts are removed;
- draw from cut-free derivations the subformula property, consistency, the disjunction property, decidability and Craig interpolation;
- run Dyckhoff's prover G4ip and the classical prover LK, and read their derivations and their failed branches.

## Prerequisites

You need Chapter 3: proof terms (@def:cuho-proof-term) and the Curry-Howard correspondence (@thm:cuho-curry-howard), detours and normal terms (@def:cuho-detour), and the Kripke models of @sec:cuho-kripke, which refute the sequents that have no derivation. From Chapter 2 you need the substitution lemma (@prop:stlc-substitution). From F2 you need natural deduction (@def:pnd-rule, @def:pnd-intuitionistic), [[subformula|subformulas]] (@def:plf-subformula), truth assignments (@def:plf-truth-assignment) and König's lemma (@thm:psc-konig). @sec:cutel-g4ip uses orders with no infinite descending chain, and it proves the one fact about them that it needs.
