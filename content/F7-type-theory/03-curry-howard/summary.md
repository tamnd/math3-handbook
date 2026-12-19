---
title: Summary
---

- The BHK interpretation reads a proof of a formula as a construction, and a proof of an implication as a method (@def:cuho-bhk). Intuitionistic logic is the logic of this reading.
- Proof terms are the typed terms of Chapter 2 with $\bot$ and $\operatorname{abort}$ (@def:cuho-proof-term). Each derivation of natural deduction has a proof term and each proof term a derivation (@alg:cuho-extract, @prop:cuho-proof-to-term, @fig:cuho-opening), so a formula is intuitionistically derivable exactly when it has a closed term (@thm:cuho-curry-howard).
- A detour is an elimination of a connective that was introduced in the step before, of an abort or of a case, and removing it is a reduction step (@def:cuho-detour, @fig:cuho-detour, @alg:cuho-normalize). Every proof term has a normal form (@thm:cuho-normalization, @lem:cuho-abort).
- Normal terms are introductions, spines, aborts of spines and cases on spines (@lem:cuho-normal-shape), so they have the subformula property (@thm:cuho-subformula). This makes the logic consistent (@prop:cuho-consistency) and gives it the disjunction property (@prop:cuho-disjunction).
- A search through normal terms decides inhabitation for formulas without $\vee$ (@alg:cuho-inhabit, @thm:cuho-inhabitation-decidable, @fig:cuho-search), and its failed tree shows why Peirce's law has no proof (@prop:cuho-peirce). For formulas whose only connective is $\to$ the problem is PSPACE-complete (@thm:cuho-statman).
- Kripke models (@def:cuho-kripke, @def:cuho-forcing, @lem:cuho-persistence, @fig:cuho-kripke) are sound (@prop:cuho-kripke-sound), and complete for finite models by the canonical model of prime theories (@thm:cuho-kripke-complete, @lem:cuho-prime, @lem:cuho-truth, @fig:cuho-canonical). A program finds countermodels (@alg:cuho-kripke).
- The negative translation embeds classical logic in intuitionistic logic (@def:cuho-negative, @lem:cuho-stable, @prop:cuho-double-negation). Classical laws are the types of control operators, and Lean takes them from axioms that do not compute.
- The proof terms of $\to$, $\wedge$ and a true formula $\top$ form a cartesian closed category, the free one on the atoms, as the link section to F6 states.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Gamma \vdash_{\mathrm{i}} A$ | $A$ has an intuitionistic derivation from $\Gamma$ | @sec:cuho-bhk |
| $\operatorname{abort}_A M$ | the proof of $A$ made from a proof $M$ of $\bot$ | @sec:cuho-correspondence |
| $\operatorname{inl}_B M$, $\operatorname{inr}_A M$ | the proofs of $A \vee B$ made from proofs of $A$ and of $B$ | @sec:cuho-correspondence |
| $\operatorname{case} M \operatorname{of} \operatorname{inl} x \Rightarrow N_1 \mid \operatorname{inr} y \Rightarrow N_2$ | the proof by cases on a proof $M$ of a disjunction | @sec:cuho-correspondence |
| $E[M]$ | an elimination with the major part $M$ | @sec:cuho-normalization |
| $\operatorname{Sub}(A)$ | the set of the subformulas of $A$ | @sec:cuho-normalization |
| $w \Vdash A$, $w \nVdash A$ | the world $w$ forces $A$, does not force $A$ | @sec:cuho-kripke |
| $A^{\mathrm{N}}$, $\Gamma^{\mathrm{N}}$ | the negative translation of a formula, of a set of formulas | @sec:cuho-classical |
