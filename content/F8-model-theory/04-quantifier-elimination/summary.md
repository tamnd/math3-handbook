---
title: Summary
---

- The quantifier $\exists x$ is a projection. To eliminate it means to describe the shadow of a set without speaking of $x$. The result depends on the structure and on the language (@ex:qelm-three-fields, @prop:qelm-rational-squares).
- If $T$ eliminates quantifiers, each embedding between models is elementary (@prop:qelm-elementary). $T$ is complete if one structure embeds in all models (@prop:qelm-complete).
- Test: let two models share a substructure $\mathfrak{A}$. $T$ eliminates quantifiers if and only if a solution of a conjunction of literals over $\mathfrak{A}$ in one model gives a solution in an elementary extension of the other (@thm:qelm-test).
- $T$ is model complete if and only if each model is existentially closed in each larger model, and if and only if each formula is equivalent to an existential one (@thm:qelm-robinson-test).
- Infinite sets, infinite vector spaces and ordered divisible abelian groups eliminate quantifiers (@thm:qelm-examples, @thm:qelm-doag). In the last case the definable subsets of the line are finite unions of points and intervals (@cor:qelm-doag-line).
- The integers with $+$, $<$, $0$, $1$ and divisibility by each $n$ eliminate quantifiers (@thm:qelm-presburger). So this theory and Presburger arithmetic are complete and decidable (@cor:qelm-presburger-complete, @cor:qelm-pr-complete).
- Each model of an inductive theory lies in an existentially closed model (@thm:qelm-existentially-closed). The theory has a model companion if and only if the existentially closed models have axioms (@thm:qelm-companion). Groups have no model companion (@thm:qelm-groups).
- Cooper's algorithm replaces $\exists x$ by finitely many test points (@alg:qelm-cooper). Each algorithm that decides the sentences about the addition of natural numbers is slow on some of them (@thm:qelm-fischer-rabin).

## Symbols

| Symbol | Meaning | Section |
|---|---|---|
| $T^+$ | the theory $T$ with a name for each formula | 4.2 |
| $\operatorname{DOAG}$ | the theory of the ordered divisible abelian groups | 4.5 |
| $D_n$ | the predicate for the multiples of $n$ | 4.6 |
| $\mathcal{L}_{\mathbb{Z}}$ | the language with $+$, $<$, $0$, $1$ and $D_n$ for $n \geq 2$ | 4.6 |
| $T_{\mathbb{Z}}$ | the theory of the integers with addition, order and divisibility by each $n$ | 4.6 |
| $\varphi_{-\infty}$ | the form of $\varphi$ for values of $x$ below all bounds | 4.6 |
| $T^{*}$ | a model companion of $T$ | 4.8 |
