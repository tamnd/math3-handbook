---
title: Covering dimension
---

A wall of bricks covers the plane, and no point of the wall lies in more than three bricks. Lebesgue saw in 1911 that this count does not depend on the size of the bricks. You cannot cover a square by small closed sets so that each point lies in at most two of them.

::: figure fig:covd-opening {fig=g27-covd-opening width=0.95}
(a) A wall of bricks. Each row is shifted by half a brick, so at most three bricks meet at a point, and three meet at each marked corner. (b) A grid of squares. Four squares meet at each marked corner.
:::

This chapter turns the count into a dimension for normal spaces, the covering dimension $\dim X$. Then it gives other ways to compute it: by partitions, by maps into spheres, by all open covers of a paracompact space and by maps into polyhedra.

## Goals

After this chapter you can:

- compute the order of a cover, and prove that the Cantor set has dimension $0$ and that $[0, 1]$ has dimension $1$;
- prove that dimension does not increase on closed subspaces, that a countable union of closed sets of dimension at most $n$ has dimension at most $n$, and that $\dim \beta X = \dim X$;
- test the dimension of a normal space by partitions between closed sets and by extensions of maps into spheres;
- prove Dowker's theorem: in a paracompact Hausdorff space of dimension at most $n$, each open cover has an open refinement of order at most $n$;
- prove that a compactum has dimension at most $n$ exactly when it has ε-maps into polyhedra of dimension at most $n$, and bound the dimension of a product of compact spaces;
- compute the orders and nerves of grid covers and brick covers with the Go package `covers`.

## Prerequisites

From G1 you need [[normal-space|normal spaces]] (@def:sax-normal, @prop:sax-regular-nbhd), the shrinking lemma (@lem:ury-shrinking) and Urysohn's lemma (@thm:ury-urysohn). You also need the Tietze extension theorem (@thm:ury-tietze) and finite [[partition-of-unity|partitions of unity]] (@thm:ury-partition). Further tools from G1 are [[paracompact-space|paracompact spaces]] and refinements (@def:metz-paracompact, @def:metz-refinement, @thm:metz-paracompact-normal), and [[top-connected-space|connected spaces]] (@def:tcon-connected). You also need products of compact spaces (@thm:tcpt-finite-product) and the [[sorgenfrey-line|Sorgenfrey line]] (@prop:sax-sorgenfrey). From N3 you need Lebesgue numbers (@thm:cpt-lebesgue-number) and the [[cantor-set|Cantor set]] (@def:cpt-cantor-set, @prop:cpt-cantor-digits). From G5 you need [[simplicial-complex|simplicial complexes]] (@def:shom-simplicial-complex). From Chapter 2 you need shrinkings of covers (@def:pcpt-shrinking, @prop:pcpt-shrinking), and nerves with their canonical maps (@def:pcpt-nerve, @def:pcpt-space, @def:pcpt-canonical, @thm:pcpt-nerve-map). From Chapter 3 you need closures in $\beta X$ (@thm:stch-c-star).
