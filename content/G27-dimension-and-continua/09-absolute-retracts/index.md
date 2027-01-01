---
title: Absolute retracts and absolute neighbourhood retracts
---

The Tietze theorem extends each map from a closed set of a metric space into an interval. For the circle $S^1$ this fails: the identity of $S^1$ has no extension to the disc $D^2$. It extends only to a neighbourhood of $S^1$ (@fig:anrs-opening).

::: figure fig:anrs-opening {fig=g27-anrs-opening width=0.8}
(a) The disc $D^2$ with its boundary circle $S^1$. No map $D^2 \to S^1$ is the identity on $S^1$. (b) The punctured disc $D^2 \setminus \{ 0 \}$ is an open set of $D^2$ that contains $S^1$. The radial map $x \mapsto x / |x|$ sends each point along its ray to $S^1$, and it extends the identity of $S^1$.
:::

The spaces into which all maps extend are the absolute retracts. The spaces into which all maps extend over a neighbourhood are the absolute neighbourhood retracts. Polyhedra, convex sets and the Hilbert cube are examples, and the Hawaiian earring is not.

## Goals

After this chapter you can:

- prove Dugundji's extension theorem for maps into convex sets of normed spaces;
- prove that a space is an AR or an ANR exactly when it is an AE or an ANE, with the Kuratowski-Wojdysławski embedding;
- show that convex sets, finite polyhedra, the Hilbert cube and cones over compact ANRs are ARs or ANRs, and that each ANR is locally contractible;
- prove Borsuk's homotopy extension theorem and the domination of a compact ANR by a finite polyhedron;
- prove that the Hawaiian earring is not an ANR and that its fundamental group is uncountable, and compute the images of its loops in free groups with the Go package `earring`.

## Prerequisites

From G1 you need the Urysohn lemma and the Tietze theorem (@thm:ury-urysohn, @thm:ury-tietze, @thm:ury-tietze-unbounded), the pasting lemma (@thm:tmap-pasting) and the tube lemma (@thm:tcpt-tube). G1 also gives [[paracompact-space|paracompact spaces]] and [[partition-of-unity|partitions of unity]] (@thm:metz-stone, @thm:metz-partition), and the embedding of a separable metrizable space in $[0, 1]^{\mathbb{N}}$ (@cor:metz-separable). From N3 you need the Lebesgue number lemma (@thm:cpt-lebesgue-number). From G5 you need [[topological-retraction|retractions]] (@def:htpy-retraction), [[contractible-space|contractible spaces]] (@def:htpy-contractible), [[cone-on-space|cones]] (@prop:htpy-cone-contractible), the [[homotopy-extension-property|homotopy extension property]] (@thm:cw-hep). G5 also gives the fundamental group of the circle (@thm:fgrp-circle, @cor:fgrp-no-retraction), free groups and wedges (@prop:svk-wedge) and Brouwer's fixed point theorem (@cor:exc-brouwer). From Chapter 2 you need [[nerve-of-cover|nerves]] and [[canonical-map-to-nerve|canonical maps]] (@def:pcpt-nerve, @thm:pcpt-nerve-map).
