---
title: The constructible universe L
---

The set $V_3$ has the four elements $0$, $1 = \{0\}$, $\{1\}$ and $2 = \{0, 1\}$, so it has 16 subsets. Can we name each subset by a formula? @fig:cstr-opening does it for 14 of them, with seven formulas and their negations.

::: figure fig:cstr-opening {fig=f9-cstr-opening width=0.95}
The 16 subsets of $V_3$ in eight pairs. In each row the four dots stand for $0$, $1$, $\{1\}$ and $2$, and the filled dots are the elements of the subset. The formula picks the subset on the left, and its negation picks the complement on the right. One formula is left to the reader.
:::

For infinite sets the answer changes. The stage $V_{\omega + 1}$ of the cumulative hierarchy contains all subsets of $V_\omega$, and there are more of them than formulas. What does "all" mean here? The axioms of set theory leave this open, and this is one reason why they do not decide the continuum hypothesis.

Kurt Gödel gave the word "all" a smaller meaning. A new stage gets only those subsets that a formula can name. The stages with this rule are $L_0, L_1, L_2, \dots$, and they go on through all ordinals. This chapter builds their union $\mathbf{L}$ and shows that it is a model of ZF. It also has a property that no other inner model has: it is contained in each of them.

Section 2.1 finds a formula for each subset of $V_3$, and a subset of $V_\omega$ that has none. Section 2.2 defines the set of the definable subsets, and Section 2.3 builds the stages. Section 2.4 proves the axioms of ZF in $\mathbf{L}$. Section 2.5 shows that each inner model finds the same $\mathbf{L}$. Section 2.6 gives one sentence that tells the stages of $\mathbf{L}$ from all other transitive sets. Section 2.7 adds a given set to the construction. Section 2.8 names sets by ordinals and gets a model of the axiom of choice. In Section 2.9 a program finds the definable subsets of finite sets.

## Goals

After this chapter you can:

- write a formula that defines a given subset of a small transitive set;
- say at which stage of $\mathbf{L}$ a given set appears;
- prove each axiom of ZF in $\mathbf{L}$, with reflection for the axiom of separation;
- explain why the construction of $\mathbf{L}$ gives the same class in each inner model, and why $\mathbf{V} = \mathbf{L}$ is consistent relative to ZF;
- recognize a stage $L_\delta$ among the transitive sets by one sentence;
- tell $\mathbf{L}[A]$ from $\mathbf{L}(A)$;
- prove that the axiom of choice is true in $\mathbf{HOD}$, and that it is consistent relative to ZF;
- find the definable subsets of a finite set with a program.

## Prerequisites

You need Chapter 1: relativization, the test of the axioms in a transitive class (@prop:absm-axiom-tests), and the absoluteness of recursion and of satisfaction (@thm:absm-recursion, @prop:absm-recursive-notions). From F2 you need [[definable-set|definable sets]] (@def:dfn-definable) and Tarski's theorem on truth (@thm:inc-tarski). From F3 you need ordinals, cardinals and the reflection principle (@thm:cum-reflection).
