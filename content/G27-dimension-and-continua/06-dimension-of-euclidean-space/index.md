---
title: "$\\mathbb{R}^n$ has dimension $n$"
---

A continuous map of a segment can fill a square, so the number of coordinates is not a property of a space. This chapter proves that the three dimensions of Chapters 4 and 5 give $\mathbb{R}^n$, $I^n$ and $S^n$ the number $n$. The key is a square cut by two partitions (@fig:eucd-opening).

::: figure fig:eucd-opening {fig=g27-eucd-opening width=0.75}
The square $I^2$ with a partition $L_1$ between the left side and the right side, and a partition $L_2$ between the bottom and the top. The two partitions meet at the marked point.
:::

Chapters 4 and 5 gave the upper bounds. The lower bounds rest on one theorem: $n$ partitions between the $n$ pairs of opposite faces of $I^n$ have a common point. From it we get Lebesgue's covering theorem, the subsets of $\mathbb{R}^n$ of full dimension, the Cantor-manifolds, and the infinite dimension of the Hilbert cube.

## Goals

After this chapter you can:

- prove the theorem on partitions of the cube from Brouwer's fixed point theorem, and deduce $\operatorname{ind} \mathbb{R}^n = \operatorname{Ind} \mathbb{R}^n = \dim \mathbb{R}^n = n$;
- prove Lebesgue's covering theorem from the KKM lemma, and build Lebesgue's bricks, a cover of order exactly $n$;
- decide the dimension of a subset of $\mathbb{R}^n$ from its interior;
- prove that each $n$-dimensional compactum contains an $n$-dimensional Cantor-manifold, and that no small set cuts a region of the plane;
- prove that the Hilbert cube is not a countable union of finite-dimensional subspaces.

## Prerequisites

From Chapter 5 you need partitions (@def:indd-partition), the small inductive dimension (@def:indd-ind, @lem:indd-subspace), the sum and decomposition theorems (@thm:indd-sum, @thm:indd-decomposition), the separation lemma (@lem:indd-separation) and the coincidence theorem (@thm:indd-coincidence). From Chapter 4 you need the covering dimension (@def:covd-order, @def:covd-dim), its forms by shrinkings, partitions and maps into spheres (@lem:covd-shrink-order, @thm:covd-partitions, @thm:covd-spheres), and the countable sum theorem (@thm:covd-countable-sum). From Chapter 1 you need the [[kkm-lemma|KKM lemma]] (@lem:pean-kkm), [[sperner-lemma|Sperner's lemma]] (@thm:pean-sperner) and the [[hilbert-cube|Hilbert cube]] $Q$ (@sec:pean-opening). From G5 you need Brouwer's fixed point theorem (@cor:exc-brouwer). From G1 you need [[normal-space|normal spaces]] (@thm:sax-metric-normal), the pasting lemma (@thm:tmap-pasting), the Tietze extension theorem (@thm:ury-tietze-unbounded), components and quasi-components (@def:tcon-component, @def:tcon-quasi-component) and the finite intersection property (@thm:tcpt-fip). From F3 you need [[zorn-lemma|Zorn's lemma]] (@thm:cho-zorn). From N3 you need the [[lebesgue-number|Lebesgue number]] (@thm:cpt-lebesgue-number) and the connected sets of the line (@thm:mcon-intervals).
