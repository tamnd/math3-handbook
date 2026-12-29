---
title: Grothendieck topologies and sites
---

Take three open intervals that cover an interval $U$ of the line. A continuous function on $U$ is the same as three continuous functions on the three intervals that agree where two of them meet. @fig:gtop-opening shows that this rule never looks at a point. It uses only which families of open sets cover which open set, and three facts about covers.

::: figure fig:gtop-opening {fig=f10-gtop-opening width=0.95}
Three facts about covers. (a) The open intervals $U_1$, $U_2$, $U_3$ cover the interval $U$. (b) Their traces on a smaller interval $V$ cover $V$; here $U_3$ leaves no trace. (c) Each $U_i$ has a cover by two smaller intervals, and the six small intervals together cover $U$. The program checks each union.
:::

Alexander Grothendieck made these three facts into a definition. A Grothendieck topology on a small category says, for each object, which sieves on it cover it. The objects need not be open sets, and they need not have points. A ring with elements $f_1, \dots, f_n$ that generate the unit ideal is covered by the rings $R[1/f_i]$, and this cover obeys the same three facts.

Sections 2.2 to 2.4 give the definition, by sieves and by families of arrows. Section 2.5 studies frames, and Sections 2.6 and 2.7 study sheaves on a site. Section 2.8 builds a site of rings, and Section 2.9 finds all topologies on a finite poset.

## Goals

After this chapter you can:

- decide whether a set of sieves is a Grothendieck topology, and find the topology that a family of covers generates;
- check the sheaf condition on a site, with sieves or with the families of a basis;
- compute the sheaves for the trivial, the dense and the atomic topology in small examples;
- find the canonical topology of a category, and prove that a topology is subcanonical;
- prove that the cover of a ring by the rings $R[1/f_i]$ satisfies the sheaf condition for representable presheaves;
- list all topologies on a finite poset by the subsets of the poset.

## Prerequisites

You need Chapter 1: presheaves with the restriction $x \cdot f$ (@def:pshf-stages), sieves and their pullback (@def:pshf-sieve), and sieves as the subpresheaves of a representable presheaf (@prop:pshf-omega-forced). From F6 you need the Yoneda lemma (@thm:yon-lemma), sheaves on a space (@def:shv-sheaf), colimits and Galois connections (@def:adj-galois). From A4 you need rings, ideals and quotient rings (@def:rng-generated-ideal, @prop:rquo-universal), and from G1 topological spaces (@def:tsp-topology).
