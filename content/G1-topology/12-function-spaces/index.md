---
title: Function spaces and the compact-open topology
---

The continuous maps from one space to another form a set, and this chapter makes it a space. There are many ways to say that two maps are close: at finitely many points, everywhere at once, or on each compact set. The last way gives the compact-open topology, whose basic sets ask the graph of a map to pass through windows over compact sets (@fig:fsp-opening). With this topology a homotopy between two maps becomes a path in a space of maps.

::: figure fig:fsp-opening {fig=g1-fsp-opening width=0.8}
A subbasic open set $V(K, U)$ of the compact-open topology on $C(\mathbb{R}, \mathbb{R})$. The window is the rectangle $K \times U$ with $K = [a, b]$ compact and $U$ an open interval. The map $f$ is in $V(K, U)$, since its graph over $K$ stays in the window. The map $g$ leaves the window, so it is not in $V(K, U)$.
:::

Section 1 gives the set of all maps the product topology, the topology of pointwise convergence. Section 2 compares it with uniform convergence and with convergence on compact sets. Section 3 defines the compact-open topology, which needs no metric. Section 4 proves that evaluation is continuous and that maps of two variables are maps into a space of maps; a homotopy is then a path. Section 5 proves the Ascoli theorem, which finds the compact sets of maps. Section 6 looks back on the volume.

## Goals

After this chapter you can:

- describe the neighbourhoods of a map in the topologies of pointwise convergence, of uniform convergence and of compact convergence, and compare these topologies;
- define the compact-open topology and show that it is the topology of compact convergence when the target is a metric space;
- prove that evaluation is continuous on $C(X, Y) \times X$ for a locally compact Hausdorff space $X$, and use the exponential law;
- read a homotopy as a path in a space of maps;
- prove the Ascoli theorem and find the compact sets of $C(X, \mathbb{R}^n)$.

## Prerequisites

From N3 you need uniform convergence, equicontinuity and the Arzelà-Ascoli theorem (@def:nsp-uniform-convergence, @thm:nsp-uniform-limit, @def:asc-equicontinuous-at, @def:asc-pointwise-bounded, @thm:asc-arzela-ascoli). From this volume you need the product topology, paths, compactness, local compactness, nets and Tychonoff's theorem (@def:spq-product, @def:tcon-path-component, @thm:tcpt-tube, @def:tcpt-locally-compact, @lem:cplt-lch-closures, @def:fil-net-limit, @thm:tych-tychonoff).
