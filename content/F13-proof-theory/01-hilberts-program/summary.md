---
title: Summary
---

- In a calculus of eight rules for sums one can derive $2 + 2 = 4$ (@ex:hilp-two-plus-two, @fig:hilp-opening), and a count of signs shows that $0 = S0$ has no derivation (@prop:hilp-toy-consistent).
- Hilbert asked for a formal system for all of mathematics and for a finitary proof that it is consistent (@fig:hilp-program). A consistent theory that contains $\mathsf{Q}$ proves only true $\Pi_1$ sentences (@prop:hilp-real-statements).
- $\mathsf{PRA}$ has a sign for each definition of a primitive recursive function and induction for formulas without quantifiers (@def:hilp-pra). The thesis of Tait says that these are the finitary methods.
- $\mathsf{PRA}$ proves that each true equation of a primitive recursive function has a proof (@thm:hilp-provable-completeness), and this gives the three derivability conditions in $\mathsf{PRA}$ (@cor:hilp-derivability).
- No consistent theory that contains $\mathsf{PRA}$ and has a c.e. set of axioms proves its own consistency (@thm:hilp-second, @fig:hilp-second).
- The formula matters: for the provability formula of Rosser, even $\mathsf{PRA}$ proves the consistency statement of $\mathsf{PA}$ (@prop:hilp-rosser-consistency).
- An interpretation of $S$ in $T$ gives a proof of $\mathrm{Con}_T \rightarrow \mathrm{Con}_S$ in $\mathsf{PRA}$, if $S$ has finitely many axioms or $\mathsf{PRA}$ can follow the proofs of the translated axioms (@thm:hilp-relative).
- What remains of the program is the question which ideal methods are conservative over which finite ones (@def:hilp-conservative, @eq:hilp-remaining-question).
- With the axiom $\mathrm{Con}_{\mathsf{PA}}$ some theorems of $\mathsf{PA}$ get proofs that are shorter by more than any computable function (@thm:hilp-speedup, @fig:hilp-speedup).
- Five questions guide the book: consistency, ordinals, total functions, independent statements, conservativity (@fig:hilp-questions). A program checks and finds derivations (@alg:hilp-check).

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathsf{PRA}$ | primitive recursive arithmetic | @sec:hilp-pra |
| $\chi_A$ | the function with the value 1 where the formula $A$ without quantifiers holds, and 0 elsewhere | @sec:hilp-pra |
| $\ulcorner A \urcorner$ | the code of the formula $A$ | @sec:hilp-arithmetization |
| $\operatorname{num}$ | the function that takes $x$ to the code of the numeral of $x$ | @sec:hilp-arithmetization |
| $\ulcorner A(\dot{x}) \urcorner$ | the code of $A$ with the numeral of $x$ in place of the variable | @sec:hilp-arithmetization |
| $\mathrm{Prf}_T$ | the function that checks if $p$ codes a proof in $T$ of the formula with the code $a$ | @sec:hilp-arithmetization |
| $A^{\circ}$ | the translation of the formula $A$ of $\mathsf{PRA}$ into the language of $T$ | @sec:hilp-arithmetization |
| $\Box_T A$ | the sentence that says that $T$ proves $A^{\circ}$ | @sec:hilp-arithmetization |
| $\mathrm{Con}_T$ | the sentence that says that $T$ is consistent | @sec:hilp-arithmetization |
| $\mathrm{Prov}^{R}$ | the provability formula of Rosser | @sec:hilp-second |
| $A^{\iota}$ | the translation of $A$ by an interpretation $\iota$ | @sec:hilp-relative |
| $\mathsf{PA}^{+}$ | $\mathsf{PA}$ with the axiom $\mathrm{Con}_{\mathsf{PA}}$ | @sec:hilp-speedup |
| $2_k$ | the tower of $k$ twos, with $2_0 = 1$ | @sec:hilp-speedup |
