---
title: "Dependent types: Π, Σ and the λ-cube"
---

In System F a type can depend on a type. This chapter lets a type depend on a term. The type $\mathrm{Vec}\,n$ of the vectors of length $n$ changes with $n$, and the type of append computes the length of the result (@fig:dept-opening). Two type formers carry this dependence: the Π-type of functions whose result type depends on the argument, and the Σ-type of pairs whose second type depends on the first part.

::: figure fig:dept-opening {fig=f7-dept-opening width=1.0}
Appending a vector of length $2$ to one of length $3$. The type of $\mathrm{append}$ is a Π-type over the two lengths, and its result type $\mathrm{Vec}\,(n + m)$ names them. With $n = 2$ and $m = 3$ it is $\mathrm{Vec}\,(2 + 3)$, which computes to $\mathrm{Vec}\,5$.
:::

Barendregt put the three directions of dependence on the axes of a cube, with the simply typed calculus at one corner and the calculus of constructions at the opposite corner. A checker for dependent types must compute, since $\mathrm{Vec}\,(2 + 3)$ and $\mathrm{Vec}\,5$ are the same type. The Go package `examples/F7/dept` is such a checker. Lean is the running example, since its core is a dependent type theory.

## Goals

After this chapter you can:

- write the rules for Π-types and Σ-types, with the arrow and $\forall$ as cases of Π;
- explain why `Exists` in Lean has no first projection;
- define a pure type system, place a system in the λ-cube, and prove subject reduction;
- state the calculus of constructions, and encode higher-order logic and Leibniz equality in it;
- check terms with bidirectional rules and normalization by evaluation;
- read a Lean term with implicit arguments as the kernel term.

## Prerequisites

From F4: the dependent function type (@def:typ-dependent-function-type), definitional equality (@def:typ-definitional-equality) and propositions as types (@def:typ-propositions-as-types). From F2: the rules for the quantifiers (@def:fnd-forall-rules). From Chapter 2: the typing rules and generation (@def:stlc-typing, @prop:stlc-generation). From Chapter 5: System F (@def:sysf-typing). Chapter 6 gives the method behind the normalization theorem of @sec:dept-coc (@thm:girsn-girard).
