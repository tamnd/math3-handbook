---
title: Giraud's theorem
---

Sets, graphs and the sheaves on the line pass two tests. A map into a sum splits its domain into parts, and a quotient is the quotient by the pairs that it identifies. Abelian groups fail the first test and spaces fail the second. @fig:gira-opening records the results. Giraud's theorem says that the two tests, with finite limits and a set of generators, characterize the Grothendieck toposes.

::: figure fig:gira-opening {fig=f10-gira-opening width=0.95}
Five categories and two tests. A row gives a category and a column a test: whether sums are disjoint and stable, and whether each epi is the quotient of its kernel pair. A filled mark passes and a cross fails. Sets, graphs and sheaves on the line pass both, abelian groups fail the sum test, and spaces fail the quotient test. The program checks the sum test for sets and graphs on small instances, and computes the failure for abelian groups with the diagonal of $\mathbb{Z}/3 \oplus \mathbb{Z}/3$.
:::

Sections 4.2 and 4.3 state the two tests as conditions on sums and on quotients, and prove them for sheaves. Section 4.4 adds the size condition, a generating set. Sections 4.5 and 4.6 prove the theorem. The site is the full subcategory on the generators with the jointly epic sieves as covers, and each sheaf is glued back from generators. Section 4.7 draws first uses: representable functors, right adjoints and slices. Section 4.8 finds the toposes that come from frames, and Section 4.9 shows that six familiar categories are not toposes.

## Goals

After this chapter you can:

- decide whether the sums of a category are disjoint and stable;
- compute kernel pairs and quotients, and test whether an equivalence relation is effective;
- present an object of a topos as a quotient of a sum of generators;
- state Giraud's theorem with its size conditions, and build the site from a generating set;
- prove that a functor out of a topos that preserves colimits has a right adjoint, and that slices are toposes;
- name a condition that fails for abelian groups, spaces, compact Hausdorff spaces, finite sets, posets and small categories.

## Prerequisites

You need Chapter 3: limits and colimits of sheaves and their stability (@prop:shfs-limits-colimits), sheafification (@thm:shfs-sheafification), epis of sheaves (@thm:shfs-epi), subsheaves (@prop:shfs-subsheaves), the comparison lemma (@thm:shfs-comparison) and Grothendieck toposes (@def:shfs-grothendieck-topos). From Chapter 2 you need topologies and sheaves (@def:gtop-topology, @def:gtop-sheaf), frames and the join topology (@def:gtop-frame, @prop:gtop-join-topology) and the canonical topology (@thm:gtop-canonical). From Chapter 1 you need slices of presheaf categories (@thm:pshf-slice) and sieves (@def:pshf-sieve). From F6 you need pullbacks (@def:lim-pullback, @prop:lim-pasting), subobjects (@def:aft-subobject, @def:aft-well-powered), the special adjoint functor theorem (@thm:aft-special), adjunctions from universal arrows (@thm:adj-universal-arrows) and the criterion for an equivalence (@thm:eqv-criterion).
