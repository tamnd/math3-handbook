---
title: Presheaves and sheaves on a topological space
---

A continuous function on an open set of $\mathbb{R}$ restricts to each smaller open set, and two continuous functions that agree where their domains overlap glue to one continuous function on the union. A bounded function also restricts, but bounded pieces can glue to a function that is not bounded.

@fig:shv-opening shows both behaviours.

::: figure fig:shv-opening {fig=f6-shv-opening width=0.95}
Functions that agree on overlaps glue, and a bound that holds on each piece of a cover need not hold on the union. Left: the function $f(x) = x^2$ on $(-2, 1)$, and the function $g$ on $(-1, 2)$ with $g(x) = x^2$ for $x < 1$ and $g(x) = 2x - 1$ for $x \ge 1$. They agree on the overlap $(-1, 1)$, so they glue to one continuous function on $(-2, 2)$. Right: the restrictions of the function $x$ to the intervals $(n - 1, n + 1)$ for $n \in \mathbb{Z}$, drawn for $|n| \le 2$. Each restriction is bounded by $|n| + 1$, and two of them agree where both are defined, but the function $x$ that they glue to is not bounded on $\mathbb{R}$.
:::

A presheaf on a space $X$ assigns a set to each open set of $X$, with restriction maps between these sets. A sheaf is a presheaf in which data that agree on overlaps glue in exactly one way. Continuity and differentiability are local conditions, so continuous and differentiable functions form sheaves. Boundedness is a global condition, so bounded functions do not.

The chapter treats sheaves with the tools of the earlier chapters. A presheaf is a functor on the category of open sets, the sheaf condition is an equalizer, a stalk is a filtered colimit, and the sheaf of a presheaf is a reflection. Each sheaf is the sheaf of sections of a space over $X$, its étalé space. Sheaves of abelian groups form an abelian category, in which a cokernel need not be computed open set by open set. A continuous map moves sheaves in both directions, by an adjoint pair of functors.

A Go package `sheaf` stores presheaves on finite spaces, checks the sheaf condition over all covers, and computes stalks and sheafifications.

## Goals

After this chapter you can:

- describe a presheaf on a space as a functor on its category of open sets, and give its sections and restriction maps;
- check the sheaf condition for a cover, and write it as an equalizer;
- decide whether presheaves of functions, of constants and of sections are sheaves;
- describe the sheaves on a discrete space, on the Sierpiński space and on a finite space;
- compute stalks and germs, and test isomorphisms of sheaves on stalks;
- build the étalé space of a presheaf, and pass between sheaves and local homeomorphisms;
- compute the sheafification of a presheaf, the constant sheaf and the skyscraper sheaves;
- explain why the cokernel of a map of sheaves needs sheafification;
- define the direct and the inverse image along a continuous map, and use their adjunction;
- check the sheaf condition and compute sheafifications on finite spaces with a program.

## Prerequisites

The chapter uses [[topological-space|topological spaces]], [[top-open-set|open sets]] and [[top-neighbourhood|neighbourhoods]] from G1 (@def:tsp-topology, @def:tsp-neighbourhood), with the topologies on finite sets (@alg:tsp-count). It uses [[continuous-map|continuous maps]] (@def:tmap-continuous, @def:mcont-continuous). It uses [[presheaf|presheaves]] on a category (@def:yon-presheaf), [[equalizer|equalizers]] (@def:lim-equalizer, @prop:lim-set) and [[filtered-colimit|filtered colimits]] (@def:lim-filtered, @prop:lim-filtered-set). It uses [[adjunction|adjunctions]] and [[reflective-subcategory|reflective subcategories]] (@def:adj-adjunction, @def:adj-reflective), [[abelian-category|abelian categories]] (@def:abc-abelian), and right Kan extensions (@def:kan-right).
