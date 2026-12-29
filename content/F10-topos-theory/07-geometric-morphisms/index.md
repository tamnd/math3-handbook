---
title: Geometric morphisms and points
---

A continuous map of spaces moves sheaves in both directions, by direct and by inverse image. This chapter makes such a pair of functors the notion of a map between toposes. A map from the topos of sets into a topos is a point, and its inverse image takes stalks. Some toposes have the points they need, some have points that no space has, and some have no point at all. @fig:gmor-opening shows the first example, the two points of the topos of graphs.

::: figure fig:gmor-opening {fig=f10-gmor-opening width=0.9}
Left: a graph $X$ with three vertices and four edges. Right: what the two points see. The vertex point sees the set $X(V)$, and the edge point sees the set $X(E)$. The source and target maps $X(E) \to X(V)$ are drawn as arrows; they are natural in $X$, so they are transformations between the two points. The program checks that the source and target maps commute with each map of graphs that it tries.
:::

Section 7.1 finds the two points of the topos of graphs. Section 7.2 defines geometric morphisms and their transformations. Sections 7.3 and 7.4 describe the maps into a presheaf topos by flat functors and by three filtering conditions, and Section 7.5 adds a topology and treats frames. Section 7.6 computes points of presheaf toposes and of spaces, Section 7.7 asks when there are enough of them, and Section 7.8 proves the theorem of Deligne. Section 7.9 treats slices and torsors.

## Goals

After this chapter you can:

- define a geometric morphism and its transformations, and compute both for maps of spaces, change of stages and slices;
- prove the theorem of Diaconescu, which classifies the maps into a presheaf topos by flat functors, and test flatness by the filtering conditions;
- compute the points of a presheaf topos and of the sheaves on a space, and tell when a space is sober;
- test a site for enough points, and prove that sheaves on an atomless complete Boolean algebra have no point;
- prove that a topos with a coherent site has enough points;
- classify the maps into a slice and into the topos of $G$-sets by global elements and by torsors.

## Prerequisites

From Chapter 1 you need change of stages (@thm:pshf-change-of-base). From Chapter 2 you need topologies, the join topology and the dense topology (@def:gtop-topology, @prop:gtop-join-topology, @def:gtop-dense), regular elements (@prop:gtop-regular-elements) and the Zariski site (@prop:gtop-zariski-basis). From Chapter 3 you need sheafification and epis of sheaves (@thm:shfs-sheafification, @thm:shfs-epi, @cor:shfs-balanced, @prop:shfs-local-iso). From Chapter 4 you need sums and right adjoints in a Grothendieck topos (@lem:gira-sum-pullback, @cor:gira-adjoint) and slices (@thm:gira-slice). From Chapter 5 you need the pullback functors (@thm:etop-pullback-functor) and natural numbers (@prop:etop-nno-grothendieck). From F6 you need adjunctions (@prop:adj-compose, @thm:adj-reflective), the Kan extension along the Yoneda embedding (@thm:kan-yoneda-extension), filtered colimits (@prop:lim-filtered-set, @thm:lim-filtered-commute) and sheaves on a space (@def:shv-stalk, @thm:shv-image-adjunction).
