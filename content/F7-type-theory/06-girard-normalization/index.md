---
title: "Strong normalization of System F"
---

Chapter 2 proved with Tait's method that every reduction of a simply typed term stops. Chapter 5 left the same question open for System F, and three results there wait for the answer. They are: the closed terms of $\mathrm{Bool}$ are $\mathrm{true}$ and $\mathrm{false}$, the type $\forall X.X$ has no closed term, and so second-order propositional logic is consistent. This chapter proves Girard's theorem: every term of System F is strongly normalizing. The proof follows Tait's plan, with one change. A type is read as a set of terms with three closure properties, a reducibility candidate, and the type $\forall X.A$ is read as the intersection over all candidates (@fig:girsn-opening).

::: figure fig:girsn-opening {fig=f7-girsn-opening width=1.0}
The plan of the chapter in five boxes. The reducibility candidates (@sec:girsn-candidates) give the interpretation of the types (@sec:girsn-interpretation). Adequacy puts each typed term in the interpretation of its type, and so it is strongly normalizing (@sec:girsn-girard). Consistency follows (@sec:girsn-consistency). The last box is the price: the proof quantifies over all sets of terms, so second-order arithmetic cannot carry it out.
:::

The change has a cost. The definition quantifies over all sets of terms, so the proof uses more mathematics than second-order arithmetic gives, and by Gödel's second incompleteness theorem it cannot use less. The same strength shows in what System F computes: every function that second-order arithmetic proves total, the Ackermann-Péter function among them. The Go package `examples/F7/girsn` computes the length of the longest reduction of a term with a memo table, and tests the conditions on a candidate on finite sets of terms. Lean states the conditions as predicates of the sort `Prop`, whose impredicativity lets the proof go through.

## Goals

After this chapter you can:

- say why Tait's definition of reducibility has no case for $\forall X.A$;
- state the conditions CR1, CR2 and CR3, test them on a set of terms, and find the least candidate;
- define the interpretation of a type by candidates and prove its substitution property;
- prove that every term of System F is strongly normalizing, and deduce the consistency of second-order propositional logic;
- explain why the proof cannot be done in second-order arithmetic, and define the Ackermann-Péter function in System F;
- write the conditions on a candidate in Lean, and say where `Prop` is impredicative in them.

## Prerequisites

From Chapter 2 you need Tait's method (@sec:stlc-tait): the sets $\mathrm{Red}_A$, the conditions CR1 to CR3 (@prop:stlc-reducible-sn) and the lemma on abstractions (@lem:stlc-abstraction). From Chapter 5 you need the rules of System F in the styles of Church and Curry (@def:sysf-typing), the erasure, and the closed normal terms of the encodings (@prop:sysf-booleans). From Chapter 1 you need strongly normalizing terms and $\nu(M)$ (@def:ulc-normalizing). From F2 you need the second incompleteness theorem (@thm:inc-second), and from F5 the Ackermann-Péter function (@def:prec-ackermann).
