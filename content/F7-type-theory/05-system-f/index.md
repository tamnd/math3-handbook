---
title: "System F and parametricity"
---

In the simply typed λ-calculus of Chapter 2 the identity on Booleans and the identity on numbers are two terms, and a program that reverses lists must be written again for each type of entries. System F writes such a program once. It adds variables over types, a λ for them and an application of a term to a type. The identity becomes one term of the type $\forall X.X \to X$, which we can use at every type, its own type included (@fig:sysf-opening).

::: figure fig:sysf-opening {fig=f7-sysf-opening width=1.0}
One polymorphic identity at three types. The term $\mathrm{id} = \Lambda X.\lambda x{:}X.x$ of the type $\forall X.X \to X$ is applied to the types $\mathrm{Nat}$, $\mathrm{Bool}$ and $\forall X.X \to X$. Each application gives the identity of the type, and the third one takes $\mathrm{id}$ itself as an argument.
:::

Booleans, numbers, pairs, sums and lists become types made from $\to$ and $\forall$, and the predecessor, which Chapter 2 proved to be out of reach, has a short definition. Read as logic, System F is second-order propositional logic, in which $\wedge$, $\vee$, $\bot$ and $\exists$ are defined from $\to$ and $\forall$. A type $\forall X.A$ quantifies over all types, itself included, so the calculus is strong and has no model in sets. The last idea is Reynolds's parametricity. A term of a polymorphic type cannot look at the type it is used at, so its type gives theorems about it; for example, every closed term of $\forall X.X \to X$ is the identity. The Go package `examples/F7/sysf` checks terms of System F, prints their derivations, normalizes them with a count of steps, and tests the free theorem of lists.

## Goals

After this chapter you can:

- write terms of System F and check their types, and say why the rule for $\forall$ has a side condition;
- prove subject reduction for System F and relate it to the erased terms of Curry style;
- encode Booleans, numbers, products, sums and lists in System F, and compute with them, the predecessor included;
- read System F as second-order propositional logic and define the connectives from $\to$ and $\forall$;
- explain impredicativity, in System F and in `Prop` of Lean;
- state and prove Reynolds's abstraction theorem, and derive free theorems from types.

## Prerequisites

You need Chapter 2: the typing rules (@def:stlc-typing), the substitution lemma (@prop:stlc-substitution), subject reduction (@thm:stlc-subject-reduction) and the limits of the numerals at one type (@prop:stlc-no-predecessor). From Chapter 3 you need proof terms (@def:cuho-proof-term) and the Curry-Howard correspondence (@thm:cuho-curry-howard). From Chapter 1 you need substitution (@def:ulc-substitution) and the theorem of Church and Rosser (@thm:ulc-church-rosser). From F4 you need propositions as types (@def:typ-propositions-as-types) and universes (@def:typ-universe), and from F1 you need [[relation|relations]]. The Link section uses natural transformations from F6.
