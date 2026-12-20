---
title: Summary
---

- Tait's clause for $\forall X.A$ would define the set of a type from the sets of its instances, which include the type itself (@eq:girsn-tait-forall, @fig:girsn-circle). It is enough to treat pure terms in the style of Curry (@lem:girsn-erasure).
- A reducibility candidate is a set of terms with CR1, CR2 and CR3 (@def:girsn-neutral, @def:girsn-candidate). SN is the largest candidate and $\mathrm{N}_0$ the least, and the candidates are closed under the arrow and under nonempty intersections (@prop:girsn-sn-candidate, @prop:girsn-arrow, @prop:girsn-forall, @fig:girsn-lattice). `Least` finds $\mathrm{N}_0$ inside a finite set of terms.
- A type is read as a candidate, with $\forall X$ as the intersection over all candidates (@def:girsn-interpretation, @thm:girsn-candidates), and substitution in types matches the reading (@prop:girsn-substitution).
- Every typed term lies in the interpretation of its type (@thm:girsn-adequacy), so every term of System F is strongly normalizing (@thm:girsn-girard, @fig:girsn-opening). `Longest` computes $\nu$, the length of the longest reduction.
- No closed term has the type $\forall X.X$, so second-order propositional logic is consistent (@thm:girsn-consistency). The proof quantifies over all sets of terms, and second-order arithmetic cannot prove the theorem (@thm:girsn-unprovable, @fig:girsn-strength).
- System F defines the functions that second-order arithmetic proves total (@thm:girsn-representable), among them the Ackermann-Péter function, whose normalization needs more than a primitive recursive number of steps (@prop:girsn-ackermann).
- In Lean the candidates are predicates `T → Prop`, and the intersection over all of them is again such a predicate because `Prop` is impredicative (@sec:girsn-lean).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Lambda(M)$ | the number of the symbols $\Lambda$ in a term | @sec:girsn-failure |
| $\mathcal{C}$ | the set of all reducibility candidates | @sec:girsn-candidates |
| $R \to S$ | the arrow of two sets of terms | @sec:girsn-candidates |
| $\mathrm{N}_0$ | the least candidate | @sec:girsn-candidates |
| $\rho[X \mapsto R]$ | a valuation changed at $X$ | @sec:girsn-interpretation |
| $[\![A]\!]\rho$ | the interpretation of a type by candidates | @sec:girsn-interpretation |
| $\mathsf{PA}_2$ | second-order arithmetic | @sec:girsn-consistency |
