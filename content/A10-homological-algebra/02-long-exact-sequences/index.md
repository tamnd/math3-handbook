---
title: Long exact sequences
---

Three complexes stand in a short exact sequence, and we know the cohomology of two of them. What can we say about the third? Not everything: the three groups in one degree need not form a short exact sequence. What is missing sits one degree higher. A class of the quotient may fail to lift, and the obstacle is a class of the subcomplex in the next degree. @fig:lexh-ladder shows how the groups of all degrees then join into one thread.

::: figure fig:lexh-ladder {fig=a10-lexh-ladder width=0.95}
The long exact sequence as a spiral. Each turn has the cohomology of $A$, $B$ and $C$ in one degree. The colored arrow $\delta$ leads from $C$ in one degree to $A$ in the next.
:::

This chapter builds the thread in any abelian category, and then it asks where the arrow $\delta$ comes from. The answer is a complex, the cone of a morphism. Its cohomology measures how far the morphism is from an isomorphism on cohomology, and every short exact sequence of complexes is, up to a quasi-isomorphism, the sequence of a cone. The cone also has a symmetry that a short exact sequence does not have: we can turn it. After three turns we come back to the start, one degree higher. The derived category of Chapter 12 keeps the cones and forgets the short exact sequences.

## Goals

After this chapter you can:

- write the long exact sequence of a short exact sequence of complexes, and compute its connecting morphism by a chase;
- find the homology modulo $n$ of a complex of torsion-free groups from its integral homology, and say what the Bockstein homomorphism sees;
- write the cone and the cylinder of a morphism with the right signs, and read off from the cone if the morphism is a quasi-isomorphism or a homotopy equivalence;
- replace a short exact sequence of complexes by a cone, and say when the replacement is a homotopy equivalence;
- turn a cone triangle, and write the long exact sequences of homotopy classes;
- use the sequence of a pullback square and the braid of a composite.

## Prerequisites

You need Chapter 1: the [[cochain-complex|complexes]] in an [[abelian-category|abelian category]], [[homotopy-of-complexes|homotopies]], [[quasi-isomorphism|quasi-isomorphisms]], the [[shift-of-complex|shift]] and the [[hom-complex|Hom complex]] with their signs (@sec:chcx-signs), the chase by covers (@sec:chcx-covers) and the [[snake-lemma|snake lemma]] in the form of @thm:chcx-snake. The last section uses [[pullback-square|pullback squares]] and [[filtered-colimit|filtered colimits]] from F6 (@def:lim-pullback, @def:lim-filtered).
