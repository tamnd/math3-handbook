---
title: Summary
---

- System F adds type variables, the types $\forall X.A$, and the terms $\Lambda X.M$ and $M\,[A]$ to the simply typed λ-calculus (@def:sysf-types, @def:sysf-typing). One term serves every type (@fig:sysf-opening), and a checker follows one rule for each form of term (@alg:sysf-check).
- Substitution, subject reduction and the theorem of Church and Rosser hold as in Chapter 2 (@prop:sysf-substitution, @thm:sysf-subject-reduction, @thm:sysf-church-rosser). In the style of Curry, typability and type checking are undecidable (@thm:sysf-wells).
- System F encodes Booleans, numbers, products, sums, lists and the empty type by what they do (@def:sysf-encoding). The closed normal terms of the encodings are the expected ones (@prop:sysf-booleans), arithmetic works (@prop:sysf-numerals), and the predecessor is definable, in time linear in $n$ (@prop:sysf-predecessor, @fig:sysf-pred).
- Read as logic, System F is second-order propositional logic, and it defines $\wedge$, $\vee$, $\bot$ and $\exists$ with their rules (@prop:sysf-connectives).
- The quantifier $\forall X$ ranges over all types, itself included. This impredicativity rules out a model in sets (@thm:sysf-reynolds); in Lean it is allowed only for `Prop`.
- The relational interpretation of types gives the abstraction theorem: every term is related to itself (@def:sysf-relation, @lem:sysf-relation, @thm:sysf-abstraction, @fig:sysf-relation). Its free theorems say that a term of $\forall X.X \to X$ is the identity and that a term of $\forall X.\mathrm{List}\,X \to \mathrm{List}\,X$ commutes with $\mathrm{map}$ (@thm:sysf-identity, @prop:sysf-map, @fig:sysf-free-theorem), which is the square of a natural transformation.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\forall X.A$ | the type of the terms that work at every type $X$ | @sec:sysf-rules |
| $\Lambda X.M$ | the abstraction of a term over a type variable | @sec:sysf-rules |
| $M\,[A]$ | the application of a term to a type | @sec:sysf-rules |
| $\operatorname{FTV}(A)$ | the free type variables of a type, or of a context | @sec:sysf-rules |
| $\lvert M \rvert$ | the erasure of a term, with its types removed | @sec:sysf-rules |
| $\mathrm{Bool}$, $\mathrm{Nat}$, $\mathrm{List}\,A$ | the encoded Booleans, numbers and lists | @sec:sysf-encodings |
| $A \times B$, $A + B$ | the encoded product and sum | @sec:sysf-encodings |
| $\bot$ | the empty type, $\forall X.X$, of System F | @sec:sysf-encodings |
| $\exists Y.A$ | the encoded existential quantifier | @sec:sysf-logic |
| $R : B \leftrightarrow C$ | a relation between closed terms of two types | @sec:sysf-parametricity |
| $[\![A]\!]\rho$ | the relational interpretation of a type in an environment | @sec:sysf-parametricity |
| $\rho_1 A$, $\rho_2 A$ | the two instances of a type under an environment | @sec:sysf-parametricity |
