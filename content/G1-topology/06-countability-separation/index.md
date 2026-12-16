---
title: Countability and separation axioms
---

A metric space has two kinds of good behaviour that a topological space can lose. Each point has the countably many balls of radius $1/n$ about it, and two disjoint closed sets lie in disjoint open sets. @fig:sax-opening shows three steps of the second kind: two points, a point and a closed set, and two closed sets, each pair in disjoint open sets.

::: figure fig:sax-opening {fig=g1-sax-opening width=0.95}
Three separation properties. Left: two points $x$ and $y$ in disjoint open sets, as in a Hausdorff space. Middle: a point $x$ and a closed set $F$ in disjoint open sets, as in a regular space. Right: two disjoint closed sets $F$ and $G$ in disjoint open sets, as in a normal space.
:::

This chapter names these properties and compares them. The countability axioms ask for countable families of open sets: about each point, for the whole topology, or inside each open cover. The separation axioms ask for open sets that keep points and closed sets apart. Metric spaces have all of the separation axioms, and for them the countability axioms are nearly the same. In general they come apart, and the Sorgenfrey line, the Sorgenfrey plane and the Moore plane show how. The chapter ends with a table of fifteen spaces against ten properties, which you can use as a map of the examples of the volume.

## Goals

After this chapter you can:

- test a space for the first and second countability axioms, separability and the Lindelöf property, and use sequences in a first countable space;
- state the axioms $T_0$, $T_1$, Hausdorff, regular and normal, and order them by strength;
- prove that compact Hausdorff spaces, regular Lindelöf spaces, metric spaces and well-ordered sets are normal;
- tell which axioms pass to subspaces and to products;
- use Jones's lemma to prove that the Sorgenfrey plane and the Moore plane are not normal;
- find in the table of @sec:sax-table a space with a given list of properties.

## Prerequisites

From N3 you need separable metric spaces and the separation of closed sets in a metric space (@def:mtop-separable, @exr:mtop-countable-base, @cor:mcont-closed-sets). From F1 and F3 you need Cantor's theorem and the cardinal $\mathfrak{c} = 2^{\aleph_0}$ (@thm:cantor-power-set, @prop:crd-continuum), and the first uncountable ordinal (@sec:wo-countable). From Chapters 1 to 5 you need bases, closures, convergence, the order topology, subspaces, products, compact spaces and Hausdorff spaces (@def:tsp-basis, @def:tsp-closure, @def:tsp-convergence, @def:tsp-order-topology, @def:spq-subspace, @def:spq-product, @def:tcpt-compact, @def:tcpt-hausdorff).
