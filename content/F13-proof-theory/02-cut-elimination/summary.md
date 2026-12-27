---
title: Summary
---

- A sequent is a finite set of formulas in negation normal form, and it stands for their disjunction. Negation is an operation on formulas. The calculus has six rules: axiom, and, or, for all, exists, and cut (@def:focl-calculus). An axiom is a sequent whose literals are valid together, and congruence closure checks this (@lem:focl-axioms).
- Weakening, substitution and the inversion of the rules for $\wedge$, $\vee$ and $\forall$ change neither the bound for the height nor the one for the cut rank (@lem:focl-inversion). The calculus derives what natural deduction derives, with equality (@prop:focl-equivalent), and it is complete (@cor:focl-complete).
- Two derivations of heights $a$ and $b$ with a cut formula of rank $\rho$ give one of height $a + b$ with cuts of smaller rank (@lem:focl-reduction). So all cuts can go, and a height $d$ with cut rank $\rho$ becomes at most $2_\rho(d)$ (@thm:focl-cut-elimination). Without cuts only subformulas of the end occur (@cor:focl-subformula).
- If $\exists \vec x \, A$ follows from universal axioms, then finitely many closed instances of $A$ and of the axioms are enough, and the terms stand in each derivation without cuts (@thm:focl-herbrand). A search finds them, but no computable function bounds their depth (@prop:focl-no-bound).
- For a prenex sentence, the Herbrand normal form puts new function symbols for the universal quantifiers. The sentence is derivable if and only if its Herbrand normal form is (@thm:focl-herbrand-general). Without equality a program turns the instances back into a derivation (@prop:focl-herbrand-finite).
- Skolem functions with their axioms give a conservative extension (@thm:focl-skolem-conservative). The proof uses models. Axiom schemes must not be extended to the new symbols.
- A derivable set of prenex formulas has a derivation in which all steps for quantifiers stand below one sequent without quantifiers (@thm:focl-midsequent).
- From a derivation of $A \to B$ without cuts one reads an interpolant in the common language, if there are no function symbols and no equality (@thm:focl-interpolation).
- The sequents $G_k$ have derivations of height at most $8k + 11$ with one cut, and each derivation without cuts needs at least $2_k$ instances of one axiom (@thm:focl-lower-bound). So no fixed number of exponentials bounds the cost of cut elimination (@cor:focl-no-fixed-tower).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\neg A$ | the negation of $A$ as an operation on formulas in negation normal form | @sec:focl-calculus |
| $A[t/x]$ | the formula $A$ with the term $t$ for the free variable $x$ | @sec:focl-calculus |
| $\operatorname{rk}(A)$ | the rank of $A$, the depth of its signs $\wedge$, $\vee$, $\forall$, $\exists$ | @sec:focl-calculus |
| $\vdash^{a}_{\rho} \Gamma$ | $\Gamma$ has a derivation of height at most $a$ with cut formulas of rank less than $\rho$ | @sec:focl-calculus |
| $2_k(d)$, $2_k$ | the tower of $k$ twos with $d$ on top, and $2_k(1)$ | @sec:focl-elimination |
| $A^H$, $\Gamma^H$ | the Herbrand normal form of $A$, and of all sentences in $\Gamma$ | @sec:focl-skolem |
| $f_\varphi$, $T^S$ | the Skolem function symbol for $\exists y \, \varphi$, and the Skolemization of $T$ | @sec:focl-skolem |
| $\mathrm{Hyp}_1$, $\mathrm{Hyp}_2$, $C_k$, $G_k$ | the axioms, the sentences and the sequents of the lower bound | @sec:focl-lower-bound |
