---
title: Complete metric spaces and the Baire category theorem
---

N3 proved the Baire category theorem for complete metric spaces. Completeness is a property of a metric, and a topological space has many compatible metrics. This chapter asks which spaces have a complete compatible metric, and which topological spaces have the conclusion of the Baire theorem. The answers lead to the Polish spaces, the spaces of descriptive set theory. Their model is the space of all sequences of natural numbers, a tree in which each point is an infinite branch (@fig:cplt-opening).

::: figure fig:cplt-opening {fig=g1-cplt-opening width=0.9}
The tree of the finite sequences of natural numbers. Each node $s$ has the children $s0, s1, s2, \dots$, and the figure shows only some of them. An infinite path from the root, such as the bold path $1, 0, 2, \dots$, is a point $x$ of $\mathbb{N}^{\mathbb{N}}$. The points whose paths pass through the node $s = (1, 0)$ form an open set $N_s$.
:::

Section 1 shows that completeness is not a topological property and names the completely metrizable spaces. Section 2 finds them among the subspaces of a complete space: they are the $G_\delta$ sets. Section 3 introduces the Polish spaces and shows that each one is a continuous image of $\mathbb{N}^{\mathbb{N}}$. Section 4 proves the Baire theorem for locally compact Hausdorff spaces, which need not be metrizable. Section 5 gives the structure in which Cauchy sequences make sense without a metric, the uniform space.

## Goals

After this chapter you can:

- show that two homeomorphic metric spaces can differ in completeness, and decide whether a space is completely metrizable;
- prove that the completely metrizable subspaces of a complete metric space are its $G_\delta$ sets;
- work with the space $\mathbb{N}^{\mathbb{N}}$, its cylinders and its tree, and map it onto each Polish space;
- prove the Baire category theorem for locally compact Hausdorff spaces and use it outside metric spaces;
- define uniform spaces, entourages and Cauchy filters, and find the uniform structure of a metric space and of a topological group.

## Prerequisites

From N3 you need complete metric spaces, Cantor's intersection theorem and the Baire category theorem (@def:cmpl-complete, @thm:cmpl-cantor-intersection, @thm:baire-category, @def:baire-space, @def:baire-g-delta, @prop:baire-rationals). From Chapters 5, 6 and 10 you need local compactness, the one-point compactification, regularity and metrizability (@def:tcpt-locally-compact, @thm:tcpt-one-point, @thm:sax-compact-normal, @def:metz-metrizable, @thm:metz-countable-product). Section 5 uses the filters of Chapter 8 and the topological groups of Chapter 3 (@def:fil-filter-limit, @def:spq-topological-group).
