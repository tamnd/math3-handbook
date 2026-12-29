---
title: Propositions, sets and the hierarchy of n-types
---

Some types have at most one element up to paths, some have at most one path between two elements, and some have more structure. This chapter sorts types by the height at which their paths stop carrying information. A type is contractible at level $-2$, a proposition at level $-1$, a set at level $0$, and each further level allows one more height of paths. We prove that each level is closed under retracts, $\Sigma$-types and $\Pi$-types and that a type with decidable equality is a set, by the theorem of Hedberg. We also prove that the types of a fixed level form a type of the next level. Then we read the level off loop spaces, and we show that univalence forbids a choice of an element of $A$ from $\neg\neg A$ for all types $A$. @fig:ntyp-ladder shows the first rungs of the ladder.

::: figure fig:ntyp-ladder {fig=f11-ntyp-ladder width=0.8}
The levels $-2$, $-1$, $0$ and $1$ with one example each. At level $-2$ the type $\mathbf{1}$ has one point. At level $-1$ the type $\mathbf{0}$ has no point. At level $0$ the type $\mathbb{N}$ has many points and at most one path between two of them. At level $1$ the type of sets $\mathcal{U}_0^{\leq 0}$ has the point $\mathbf{2}$ with two loops, $\mathrm{refl}$ and $\mathrm{ua}(\mathrm{exch})$, and at most one path between two loops. Each step up allows one more height of paths.
:::

## Goals

After this chapter you can:

- say what an $n$-type is for each $n \ge -2$, and convert between these levels and the h-levels of F7;
- prove that a type is a proposition, a set or an $n$-type with the closure rules for retracts, $\Sigma$-types and $\Pi$-types;
- prove that a type with decidable equality is a set, in two ways, and say which way uses function extensionality;
- tell an embedding from an injective map, and give a map that is injective on points and is not an embedding;
- find the level of a type from its loop spaces, and the level of the type of all $n$-types;
- explain why univalence refutes a choice of an element from a double negation for all types, and state excluded middle for propositions and propositional resizing as named hypotheses.

## Prerequisites

You need Chapter 4 in full. In particular you need function extensionality (@thm:uafe-weak-funext, @thm:uafe-funext) and the property of being an equivalence (@thm:uafe-equivalence-property). You also need transport along $\mathrm{ua}$ (@lem:uafe-transport-ua) and the two loops of $\mathcal{U}_0$ at $\mathbf{2}$ (@prop:uafe-universe-not-set, @ex:uafe-two-matchings). From Chapter 3 you need contractible types and retracts (@prop:eqvt-retract-contractible, @prop:eqvt-sigma-contractible) and fibers (@def:eqvt-fibre, @prop:eqvt-fibre-projection). You also need the three kinds of data for an equivalence (@thm:eqvt-contractible-fibres) and the fundamental theorem (@thm:eqvt-fundamental-identity). From Chapter 2 you need paths in $\Sigma$-types (@thm:pths-sigma-paths), transport in families of paths (@thm:pths-transport-paths) and [[loop-space-of-type|loop spaces]] (@def:pths-loops). From F7 you need [[contractible-type|contractible types]], propositions and sets (@def:idty-contractible), and axiom K with UIP (@def:idty-uip, @thm:idty-k-uip). For the Lean exercise you need the proof irrelevance of Lean from F7 (@prop:idty-lean-uip).
