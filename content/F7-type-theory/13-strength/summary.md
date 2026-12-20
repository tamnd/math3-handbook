---
title: Summary
---

- A proof of consistency needs a stronger theory (@prop:tstr-second-incompleteness). Relative consistency and consistency strength order the theories (@fig:tstr-opening).
- Consistency follows from normalization and the shape of closed normal terms (@thm:tstr-normalization-consistency), or from a model (@fig:tstr-two-ways).
- With no axioms, each closed term of type `Nat` is equal to exactly one numeral (@def:tstr-canonicity, @thm:tstr-canonicity). The axioms of Lean break this (@prop:tstr-choice-breaks-canonicity, @fig:tstr-canonicity), and @alg:tstr-canonical finds where.
- A set model reads Π as a product of sets (@def:tstr-set-model, @fig:tstr-set-model). It is sound (@thm:tstr-set-model), and the axioms of Lean hold in it (@prop:tstr-axioms-sound). Over a finite set it is computable (@alg:tstr-finite-model, @fig:tstr-finite, @prop:tstr-finite-model).
- Set models of Lean need inaccessibles (@fig:tstr-universes). Lean is above ZFC and below ZFC with enough inaccessibles (@thm:tstr-werner, @fig:tstr-werner, @thm:tstr-carneiro, @prop:tstr-lean-zfc).
- Martin-Löf type theory with a universe and W-types interprets CZF (@thm:tstr-aczel, @fig:tstr-aczel).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathrm{Con}_T$ | the sentence of arithmetic that says that the theory $T$ is consistent | @sec:tstr-ways |
| $\underline{k}$ | the numeral of $k$ in the calculus of inductive constructions, $\mathrm{Nat.succ}$ applied $k$ times to $\mathrm{Nat.zero}$ | @sec:tstr-canonicity |
| $[\![A]\!]\gamma$ | the set that the set model gives to the type $A$ at the environment $\gamma$ | @sec:tstr-set-model |
| $\mathsf{ZFC}_n$ | ZFC with the axiom that there are $n$ inaccessible cardinals | @sec:tstr-strength |
| $\mathrm{CIC}_n$ | the calculus of inductive constructions with the $n$ universes $\mathrm{Type}_1$ to $\mathrm{Type}_n$, in the numbering of Werner | @sec:tstr-strength |
