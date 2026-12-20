---
title: Covering spaces
---

Chapter 2 found the group of the circle by lifting each loop to a path in the real line. The line lies above the circle as a helix, and over each short arc of the circle it is a stack of copies of the arc (@fig:covr-opening). This chapter studies all maps of this kind, the covering maps, and finds that they are a second picture of the fundamental group.

::: figure fig:covr-opening {fig=g5-covr-opening width=0.85}
The helix above the circle. The open arc $U$ of the circle has a preimage that is a stack of disjoint arcs, each mapped onto $U$ homeomorphically. The loop $\omega_1$ at $x_0$ lifts to the path from $0$ to $1$ on the helix, and the points over $x_0$ are the integers.
:::

The subgroups of $\pi_1(X)$ and the covering spaces of $X$ match. A covering space gives the subgroup of the loops whose lifts are loops, and the number of sheets is the index of this subgroup. Conversely, for a space that is not too wild, each subgroup comes from one covering space, and the trivial subgroup gives a simply connected covering space, the universal cover. Covering spaces compute groups: the sphere covers $\mathbb{R}P^n$ twice, so $\pi_1(\mathbb{R}P^n)$ has order $2$. Groups find covering spaces: the subgroups of a free group are the covering graphs of a bouquet, so they are free.

## Goals

After this chapter you can:

- decide whether a map is a covering map, and lift paths, homotopies and maps through it;
- compute the subgroup of a covering space, its number of sheets and its deck group;
- use the lifting criterion to show that a map lifts, or that it is nullhomotopic;
- find the fundamental group of an orbit space $Y / G$ of a simply connected space, such as $\mathbb{R}P^n$, the Klein bottle and the lens spaces;
- build the universal cover from classes of paths, and list the connected covering spaces of a space by the conjugacy classes of subgroups of its group;
- draw the covering graphs of a bouquet, decide by folding whether a word lies in a subgroup of a free group, and count the subgroups of index $n$ with the Go package `covers`.

## Prerequisites

From Chapter 2 you need the fundamental group and the induced homomorphisms (@def:fgrp-induced), the change of basepoint (@thm:fgrp-basepoint) and homotopy invariance (@thm:fgrp-homotopy-invariance). You also need the [[loop-degree|degree of a loop]] (@def:fgrp-loop-degree) and the lifting of paths and homotopies for $\mathbb{R} \to S^1$ (@lem:fgrp-unique-lift, @prop:fgrp-homotopy-lifting, @thm:fgrp-circle). From Chapter 3 you need bouquets of circles and the groups of graphs (@def:svk-bouquet, @thm:svk-graph-free, @cor:svk-graph-rank). From G1 you need [[orbit-space|orbit spaces]] (@def:spq-orbit-space, @prop:spq-orbit-open) and [[locally-path-connected|locally path-connected spaces]] (@def:tcon-locally-path-connected, @thm:tcon-open-path-connected). From A3 you need [[group-action|group actions]] (@def:act-action, @thm:act-orbit-stabilizer), the index of a subgroup (@def:cos-index) and [[normalizer|normalizers]]. You also need the Schreier graphs with the Nielsen-Schreier theorem (@prop:pres-schreier-index, @thm:pres-nielsen-schreier).
