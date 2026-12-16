---
title: Subspaces, products and quotients
---

Take a square of paper and glue its top edge to its bottom edge: you get a tube. Then bend the tube and glue its two end circles: you get the surface of a ring, the torus. Topology makes this exact. The glued square is a set of classes of points, and it gets the finest topology for which the map that sends each point to its class is continuous. @fig:spq-opening shows the square and the torus.

::: figure fig:spq-opening {fig=g1-spq-opening width=1}
(a) A square with its edges marked: the two edges $a$ are glued so that their arrows match, and so are the two edges $b$. (b) The result is the torus. The edge $a$ becomes a circle round the hole, and the edge $b$ a circle round the tube.
:::

This chapter builds new spaces from old ones in three ways. A subset of a space is a space, with the traces of the open sets. A product of spaces is a space, with the coarsest topology that makes the projections continuous. A quotient of a space by an equivalence relation is a space, with the finest topology that makes the quotient map continuous. These are the initial and final topologies of Chapter 2, and each has a universal property that tells which maps into it or out of it are continuous.

With quotients we glue spaces. The torus, the Möbius band, the Klein bottle and the projective plane all come from a square. A disc with its boundary collapsed to a point is a sphere, and two circles joined at a point form a figure eight. The chapter ends with topological groups, which act on spaces, and with the orbit spaces of these actions.

## Goals

After this chapter you can:

- find the open and closed sets of a subspace, and use the universal property of the subspace topology;
- describe the product topology and the box topology by bases, and decide when a map into a product is continuous;
- describe the quotient topology, prove that a map is a quotient map, and use the universal property of quotients;
- build the torus, the Möbius band, the Klein bottle, the projective plane, wedges, cones and suspensions by gluing;
- give examples of topological groups and of orbit spaces.

## Prerequisites

From Chapter 1 you need topologies, closed sets, the closure, neighbourhoods, convergence and bases (@def:tsp-topology, @def:tsp-closed, @def:tsp-closure, @def:tsp-neighbourhood, @def:tsp-convergence, @def:tsp-basis, @thm:tsp-basis-criterion). From Chapter 2 you need continuous maps, homeomorphisms, embeddings, open and closed maps, and initial and final topologies (@def:tmap-continuous, @def:tmap-homeomorphism, @def:tmap-embedding, @def:tmap-open-map, @thm:tmap-initial-universal, @thm:tmap-final-universal). From F1 you need equivalence relations and quotient sets (@def:quotient-set). From N3 you need the open sets of a metric subspace, the product metrics and the compact sets of $\mathbb{R}^n$ (@prop:mtop-relatively-open, @def:ms-product-metric, @thm:cpt-heine-borel).
