---
title: Compactness
---

N3 defined a compact metric space by covers: each cover by open sets has a finite subcover. The definition uses only open sets, so it makes sense in each topological space. @fig:tcpt-opening shows the difference between $[0, 1]$, where each open cover has a finite subcover, and $(0, 1]$, where one cover has none.

::: figure fig:tcpt-opening {fig=g1-tcpt-opening width=0.9}
Top: an open cover of $[0, 1]$ by intervals, with a finite subcover in the accent colour. Bottom: the cover of $(0, 1]$ by the intervals $(1/n, 2]$. Each finite part of it misses the points near $0$.
:::

In a metric space compactness has many forms: by covers, by sequences, and by total boundedness and completeness. In a topological space these forms come apart, and the cover form is the one that carries over best. It works together with a separation property that metric spaces have and general spaces need not have: two points lie in disjoint open sets. This chapter studies the two together. Compact sets of such a space are closed, continuous bijections from a compact space are often homeomorphisms, and finite products of compact spaces are compact. Then we compare the other forms of compactness, with the countable ordinals as the main example. At the end we make a space compact by adding one point, and we study the maps that pull compact sets back to compact sets.

## Goals

After this chapter you can:

- prove that a space is compact by covers or by closed sets with the finite intersection property;
- use the facts on compact sets of Hausdorff spaces: they are closed, their continuous images are compact, and a continuous bijection from a compact space to a Hausdorff space is a homeomorphism;
- prove that a finite product of compact spaces is compact with the tube lemma;
- tell compactness from limit point compactness, countable compactness and sequential compactness, with an example for each difference;
- build the one-point compactification of a locally compact Hausdorff space, and recognize it as a sphere for $\mathbb{R}^n$;
- test a map for properness and use proper maps as closed maps.

## Prerequisites

From N3 you need open covers, compact metric spaces and sequential compactness. You also need the finite intersection property and the Heine-Borel theorem (@def:cpt-open-cover, @def:cpt-compact, @def:cpt-sequentially-compact, @def:cpt-fip, @thm:cpt-heine-borel), and the facts on continuous maps on compact metric spaces (@thm:mcont-compact-image, @thm:mcont-compact-bijection). From F3 you need the first uncountable ordinal $\omega_1$ (@sec:wo-countable). From Chapters 1 to 3 you need closed sets, limit points, the order topology, homeomorphisms, closed maps, subspaces and products (@def:tsp-closed, @def:tsp-limit-point, @def:tsp-order-topology, @def:tmap-homeomorphism, @def:tmap-closed-map, @def:spq-subspace, @def:spq-product).
