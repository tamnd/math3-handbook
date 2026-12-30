---
title: Paracompact spaces and Stone's theorem
---

A compact space lets you replace each open cover by a finite one. A paracompact space lets you replace it by a locally finite one, and for a Hausdorff space that is enough for partitions of unity. Partitions of unity glue local maps into one map, so paracompact spaces are the natural home of the maps from a space into a polyhedron.

The long line is not paracompact. No locally finite family of open sets refines its cover by initial segments (@fig:pcpt-opening).

::: figure fig:pcpt-opening {fig=g27-pcpt-opening width=0.95}
The long line $L$ and the open sets $L_\alpha$ below the marked points $(\alpha, 0)$. A locally finite refinement would be finite near these points, and finitely many sets $L_\alpha$ do not cover $L$.
:::

This chapter proves Michael's theorem, which gives paracompactness by weaker refinements, and Stone's theorem on star refinements. It shows that products with a compact space, manifolds and CW complexes are paracompact. Then it maps a paracompact space into the nerve of an open cover. Chapter 4 uses this map to define dimension by covers.

## Goals

After this chapter you can:

- show that the long line and the Sorgenfrey plane are not paracompact, and name the open cover that fails;
- prove Michael's theorem for regular spaces, and shrink a point-finite open cover of a normal space;
- prove that a $T_1$ space is paracompact and Hausdorff exactly when each open cover has an open star refinement;
- prove that the product of a paracompact space and a compact space is paracompact;
- build the nerve of a cover and the canonical map into it, and prove that this map is continuous for the metric topology and for the weak topology;
- compute nerves of covers and their homology with the Go package `nerves`.

## Prerequisites

From G1 you need [[paracompact-space|paracompact spaces]], refinements and [[locally-finite-family|locally finite families]] (@def:metz-paracompact, @def:metz-refinement, @lem:metz-closure-union), Stone's theorem (@thm:metz-stone), Dieudonné's theorem (@thm:metz-paracompact-normal) and [[partition-of-unity|partitions of unity]] (@thm:metz-partition). You also need [[regular-space|regular]], [[normal-space|normal]] and [[lindelof-space|Lindelöf]] spaces (@def:sax-regular, @def:sax-normal, @def:sax-lindelof), the [[sorgenfrey-line|Sorgenfrey line]] (@prop:sax-sorgenfrey), the long line (@prop:metz-long-line) and the tube lemma (@thm:tcpt-tube). From G5 you need [[simplicial-complex|simplicial complexes]] (@def:shom-simplicial-complex), [[open-star|open stars]] (@def:lef-star), [[cw-complex|CW complexes]] (@def:cw-complex) and, for one exercise, [[simplicial-homology|simplicial homology]] (@def:shom-simplicial-homology). From F3 you need [[zorn-lemma|Zorn's lemma]] (@thm:cho-zorn).
