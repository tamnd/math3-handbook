---
title: Hyperbolic sets and the Smale horseshoe
---

Take a square, stretch it to three times its width, squeeze it to a third of its height, bend the long strip into the shape of a horseshoe and lay it back across the square. @fig:hors-opening shows the result. The two legs of the horseshoe cross the square in two horizontal strips, and they come from two vertical strips. A point that stays in the square for one step forward and one step back lies in one of the four boxes where a vertical strip meets a horizontal one. Name each box by two symbols: the strip the point is in now, and the strip it came from. Repeat the construction for more steps, and the points that stay forever form a Cantor set, each point named by a sequence of symbols infinite in both directions.

::: figure fig:hors-opening {fig=n10-hors-opening panels=2 width=1.0}
The horseshoe map of @def:hors-horseshoe. (a) The unit square $S$ with the vertical strips $V_0$ and $V_1$ and the middle strip between them. (b) The image $f(S)$: the horizontal strips $H_0 = f(V_0)$ and $H_1 = f(V_1)$ lie in $S$, and the bend, the image of the middle strip, lies outside. The four boxes $V_i \cap H_j$ hold the points that stay in $S$ for one step forward and one step back. A box is labelled $s_{-1} s_0$, with $s_{-1} = j$ and $s_0 = i$.
:::

Smale introduced this map and showed that it is the two-sided shift of Chapter 8 in disguise [@smale1965]. The map is invertible and given by a simple picture. Yet it has a periodic orbit of every period, a dense orbit, and orbits that separate however close they start. All of this survives small changes of the map, because the map stretches in one direction and contracts in another at every point of the Cantor set. Such a set is a hyperbolic set, the notion that extends the hyperbolic fixed points of Chapters 2 and 3 to sets with complicated dynamics. The same horseshoe appears in the Hénon map for large values of its parameter, near every transverse homoclinic point of Chapter 3, and in flows in three dimensions.

## Goals

After this chapter you can:

- build the horseshoe map of a square, and describe its invariant set as the product of two Cantor sets;
- code the points of the invariant set by two-sided sequences, and prove that the coding is a conjugacy to the two-sided shift;
- define hyperbolic sets, prove that a set is hyperbolic with invariant cones, and recognize the cat map as an Anosov diffeomorphism;
- state the local stable and unstable manifolds of a hyperbolic set, its local product structure and its expansiveness;
- prove that the Hénon map has a horseshoe for large $a$, with a contraction on sequences, and that the horseshoe persists under small perturbations;
- compute the periodic orbits of the Hénon horseshoe from their codes, and the boxes of its invariant set by interval arithmetic;
- explain why a transverse homoclinic point gives a horseshoe, and where horseshoes appear in flows.

## Prerequisites

From Chapter 2 you need hyperbolic fixed points and linear maps (@def:hgr-hyperbolic-fixed-point, @def:hgr-hyperbolic-linear), the adapted norm (@thm:hgr-adapted-norm) and the Hénon map (@ex:hgr-henon). From Chapter 3 you need the cones (@def:stm-cone), the unstable manifold theorem (@thm:stm-unstable-manifold), homoclinic points and transversality (@def:stm-homoclinic-point, @def:stm-transverse, @prop:stm-homoclinic-accumulates) and Melnikov's theorem (@thm:stm-melnikov). From Chapter 4 you need the cat map and expansive maps (@def:sst-cat-map, @def:sst-expansive, @prop:sst-expansive). From Chapter 8 you need the shift and the two-sided shift (@thm:symb-shift, @prop:symb-two-sided). From N3 you need the Cantor set (@def:cpt-cantor-set, @thm:cpt-cantor-set) and the contraction mapping principle (@thm:cmap-banach).
