---
title: Summary
---

- A choice function for a set $\mathcal{F}$ of nonempty sets picks $f(X) \in X$ for each $X \in \mathcal{F}$ (@def:cho-choice-function). Over ZF, the axiom of choice is equivalent to a nonempty product of nonempty sets, to a right inverse for each surjection, and to a transversal of each disjoint family (@prop:cho-forms).
- With choice, each set has a well-order (@thm:cho-well-ordering). The proof lists the set by a transfinite recursion that applies a choice function to what is left, and Hartogs' theorem makes it stop. So each set has a cardinal (@cor:cho-cardinal).
- A chain is a subset on which the order is total (@def:cho-chain). Zorn's lemma: if each chain of a partial order has an upper bound, there is a maximal element (@thm:cho-zorn). The proof climbs by strict upper bounds and stops by Hartogs' theorem. For finite posets, @alg:cho-maximal-chain finds a maximal chain with no choice.
- Comparability of any two sets gives well-orders (@prop:cho-comparability). Choice, the well-ordering theorem, Zorn's lemma and comparability are equivalent over ZF (@thm:cho-equivalence).
- Each partial order has a linear extension (@thm:cho-szpilrajn); @alg:cho-linear-extension builds one for a finite poset. A family has finite character when a set is in it exactly when its finite subsets are (@def:cho-finite-character). Tukey's lemma and the Hausdorff maximal principle follow from Zorn's lemma (@prop:cho-tukey, @prop:cho-hausdorff), and they give maximal independent sets and bases of vector spaces.
- Countable choice and dependent choice are weaker axioms (@def:cho-countable-choice, @def:cho-dependent-choice). Countable choice proves that a countable union of countable sets is countable (@prop:cho-countable-union). Dependent choice proves that a relation with no infinite descending sequence is well-founded (@prop:cho-descending).
- ZF neither proves nor refutes choice, if ZF is consistent (Gödel, Cohen). With choice, a ball can be cut into finitely many pieces that make two balls (Banach and Tarski).
- In Mathlib, choice is the axiom `Classical.choice` of the logic, and `zorn_le`, `zorn_subset`, `WellOrderingRel`, `Function.Embedding.total` and `extend_partialOrder` state the results of this chapter.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathsf{CC}$ | the axiom of countable choice | @sec:cho-weak-forms |
| $\mathsf{DC}$ | the axiom of dependent choice | @sec:cho-weak-forms |
