---
title: "Link: set theories and type theories"
---

This section compares the set theory of F3 with type theory. The later chapters do not depend on it.

## Set theories and type theories {#sec:tstr-link-f3 link=F3}

F3 stated the axioms of [[zfc|ZFC]] and built the cumulative hierarchy, the stages $V_\alpha$ that hold every set (@def:cum-stage). It defined an [[inaccessible-cardinal|inaccessible cardinal]] (@def:cum-inaccessible) and showed that $V_\kappa$ is a model of ZFC when $\kappa$ is inaccessible (@thm:cum-inaccessible-model). So if ZFC is consistent, it cannot prove that an inaccessible exists, by @thm:inc-second, and each inaccessible adds consistency strength.

The universes of Lean match the stages at inaccessibles, as @sec:univ-sizes said, but only in part. In ZFC, membership is a relation between any two sets, and the statement $x \in y$ can be false. In Lean, $a : A$ is a judgement that the kernel checks, and each term has one type up to definitional equality. A set can be a member of many sets, but a term of `Nat` is not a term of `Int`, and a coercion must map it. The hierarchy of ZFC is cumulative by its definition, since $V_\alpha \subseteq V_\beta$ for $\alpha < \beta$. In Lean, `Type u` is not a subtype of `Type (u + 1)`, and `ULift` moves a type up.

By the theorems of Werner, his anticipated Theorem 20 and the claim of Carneiro in @sec:tstr-strength, the two foundations interleave: each $\mathsf{ZFC}_n$ is below some $\mathrm{CIC}_m$, and each $\mathrm{CIC}_m$ below some $\mathsf{ZFC}_n$. So neither hierarchy, taken as a whole, is stronger than the other, and the choice is mostly about the form of the work.

Set theory suits the study of the universe of sets: large cardinals, forcing and the independence results of F3. Type theory suits proofs that a machine checks. Mathlib uses both: it is written in type theory, and `ZFSet` gives a model of set theory inside it.

::: check chk:tstr-link-f3
1. Why is the hierarchy of the universes of Lean not cumulative in the sense of F3?
2. A proof in ZFC uses an inaccessible cardinal. Can it be written in Lean with no new axiom?
:::
