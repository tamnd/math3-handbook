---
title: Summary
---

- A sequent $\Gamma \Rightarrow C$ has a multiset of formulas on the left and one formula on the right (@def:cutel-sequent). The calculus LJ has a right rule and a left rule for each connective and no structural rules (@def:cutel-lj, @alg:cutel-lj).
- Weakening and contraction are admissible and keep the height, and most rules can be inverted (@lem:cutel-weaken, @prop:cutel-inversion, @thm:cutel-admissible). The cut rule uses a lemma (@def:cutel-cut).
- Proof terms and derivations in LJ + Cut translate into each other; an elimination whose major part is not a variable becomes a cut, and a cut-free derivation gives a normal term (@thm:cutel-translation).
- Every cut can be removed (@thm:cutel-hauptsatz, @lem:cutel-cut, @fig:cutel-principal, @alg:cutel-eliminate), but the size can grow exponentially (@prop:cutel-growth, @fig:cutel-growth).
- Cut-free derivations have the subformula property (@prop:cutel-subformula), which gives consistency, the disjunction property (@prop:cutel-disjunction), decidability (@prop:cutel-decidable) and Craig interpolation (@thm:cutel-interpolation).
- The search in LJ can loop (@fig:cutel-loop). The calculus G4ip has premises smaller than their conclusions in a multiset order, so its search stops (@def:cutel-g4ip, @thm:cutel-g4ip-terminates, @alg:cutel-g4ip). It derives the same sequents as LJ (@prop:cutel-g4ip-equivalent), and Lean's `itauto` runs it.
- LK allows several formulas on the right and derives the classical tautologies. Its rules are all invertible, so its search decides truth, and cut elimination for LK follows (@alg:cutel-lk, @thm:cutel-lk).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Gamma \Rightarrow C$ | the sequent with the left side $\Gamma$ and the right side $C$ | @sec:cutel-sequents |
| $\mathrm{L}{\wedge}$, $\mathrm{R}{\wedge}$, ... | the left and right rules of a connective | @sec:cutel-sequents |
| $h^*(\Gamma \Rightarrow C)$ | the least height of a derivation of a sequent | @sec:cutel-consequences |
| $\top$ | the formula $\bot \to \bot$ | @sec:cutel-consequences |
| $\mathrm{L}0{\to}$, $\mathrm{L}{\wedge}{\to}$, $\mathrm{L}{\vee}{\to}$, $\mathrm{L}{\to}{\to}$ | the rules of G4ip for an implication on the left | @sec:cutel-g4ip |
| $w(A)$ | the weight of a formula | @sec:cutel-g4ip |
| $N \prec M$ | the multiset order on weights | @sec:cutel-g4ip |
| $\Gamma \Rightarrow \Delta$ | a sequent of LK, with a multiset on the right | @sec:cutel-lk |
