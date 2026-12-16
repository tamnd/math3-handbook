---
title: Notes
---

## History

Ernst Lindelöf proved in 1903 that each family of open sets of Euclidean space has a countable subfamily with the same union [@lindelof1903]. This is the Lindelöf property of $\mathbb{R}^n$, which @thm:sax-second-countable proves from a countable basis. Felix Hausdorff put the first and second countability axioms into his book of 1914 [@hausdorff1914]. His axioms for a space also contained the separation of two points, so his spaces were what @def:tcpt-hausdorff calls Hausdorff spaces. The weaker and stronger separation axioms came in the next decade, when topologists began to study spaces without a metric.

F. Burton Jones proved his lemma in 1937 [@jones1937]. He showed that under the assumption $2^{\aleph_1} > 2^{\aleph_0}$ a separable normal Moore space is metrizable, and so he began a long study of the question whether each normal Moore space is metrizable. That question turned out to be beyond the usual axioms of set theory. Robert Sorgenfrey gave his line and its square in a note of 1947 [@sorgenfrey1947]. Jean Dieudonné had asked whether the product of two paracompact spaces is paracompact, a property that sits between compact and normal, and the Sorgenfrey plane gave the answer no.

## Where it goes

Chapter 7 turns normality into continuous functions: the Urysohn lemma gives a continuous function that separates two disjoint closed sets, and the Tietze theorem extends continuous functions from closed sets. Chapter 8 replaces sequences by nets, so that the first countability axiom is no longer needed to test closure and continuity. Chapter 10 proves that a regular second countable space is metrizable, the Urysohn metrization theorem, and so explains the role of second countability in @thm:sax-second-countable.

## Other books

[@munkres2000, Chapter 4] treats the countability and separation axioms, normal spaces and the Sorgenfrey plane. [@engelking1989, Chapter 1] treats the separation axioms with many examples, and Chapter 3 treats Lindelöf spaces. [@steen1978] is the source of many examples of this chapter, with a table of properties for 143 spaces. In Mathlib the countability axioms are `FirstCountableTopology`, `SecondCountableTopology`, `SeparableSpace` and `LindelofSpace`, and `SecondCountableTopology.to_separableSpace` is part of @thm:sax-second-countable. The separation axioms are `T0Space`, `T1Space`, `T2Space`, `RegularSpace` and `NormalSpace`. As @sec:sax-t-axioms says, `RegularSpace` and `NormalSpace` do not contain $T_1$; our regular and normal spaces are `T3Space` and `T4Space`. Points are closed in a $T_1$ space by `isClosed_singleton`, sequences test closure by `mem_closure_iff_seq_limit`, and @thm:sax-compact-normal and @thm:sax-lindelof-normal are `NormalSpace.of_compactSpace_r1Space` and `NormalSpace.of_regularSpace_lindelofSpace` [@mathlib2026].
