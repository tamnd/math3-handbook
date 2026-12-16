---
title: The cumulative hierarchy and the reflection principle
---

Start with the empty set. Take all the subsets of what you have, and do it again, transfinitely often. At each limit, collect everything built so far. The sets you get form the stages $V_\alpha$ of the cumulative hierarchy, and @fig:cum-opening draws them as the letter V. This chapter shows that, under the axiom of foundation, each set appears at some stage. So the stages give a map of the whole universe of sets.

::: figure fig:cum-opening {fig=f3-cum-opening width=0.75}
The universe $V$ as the letter V. The ordinals run up the axis, and the stage $V_\alpha$ is the part below the level $\alpha$. The stages grow with $\alpha$, and each set is in some stage.
:::

Section 10.1 defines the stages and finds their sizes for small indices; $V_\omega$ is the set of the hereditarily finite sets of Chapter 1. Section 10.2 defines the rank of a set, the stage at which the set first appears, and Section 10.3 turns foundation into a principle of induction and recursion on $\in$. Section 10.4 places the number systems of Chapter 2 in the hierarchy. Section 10.5 shows that $V_\kappa$ is a model of ZFC when $\kappa$ is an inaccessible cardinal, so ZFC cannot prove that such cardinals exist. Section 10.6 proves the reflection principle: each formula that is true in $V$ is true in some stage. Section 10.7 gives the Mathlib names.

## Goals

After this chapter you can:

- compute the stages $V_n$ for small $n$, with their sizes and their Ackermann codes, by @alg:cum-stage;
- prove that each stage is transitive, and that foundation puts each set in some stage;
- compute the rank and the transitive closure of a set, by hand and with @alg:cum-rank and @alg:cum-transitive-closure;
- prove statements about all sets by $\in$-induction, and define functions by $\in$-recursion;
- find the stage of $\omega$, $\mathbb{R}$ and $\mathcal{P}(\mathbb{R})$, and show that $V_{\omega + \omega}$ is a model of Zermelo's axioms but not of replacement;
- prove that $V_\kappa$ is a model of ZFC for an inaccessible $\kappa$, and explain why ZFC does not prove that $\kappa$ exists;
- state and prove the reflection principle, and deduce that ZFC has no finite set of axioms;
- read the Mathlib names `ZFSet.vonNeumann`, `ZFSet.rank`, `ZFSet.inductionOn` and `Cardinal.IsInaccessible`.

## Prerequisites

You need the axioms of Chapter 1, foundation in particular (@def:zfc-foundation, @def:zfc-replacement), and the hereditarily finite sets with their Ackermann codes (@def:zfc-hereditarily-finite, @thm:zfc-ackermann). You need transitive sets and pairs from Chapter 2 (@def:zrel-transitive, @def:zrel-kuratowski-pair). You need ordinals from Chapter 3 (@def:wo-ordinal, @def:wo-limit), and recursion on well-founded relations from Chapter 4 (@thm:tfr-recursion, @thm:tfr-recursion-wf, @prop:tfr-epsilon-well-founded). From Chapters 6 and 8 you need the beth numbers, regular cardinals and strong limits (@def:crd-beth, @def:cof-regular, @def:cof-strong-limit). Section 10.5 states Gödel's second incompleteness theorem from F2 (@thm:inc-second).
