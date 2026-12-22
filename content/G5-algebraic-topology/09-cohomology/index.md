---
title: Cohomology and the universal coefficient theorem
---

Put a number on each edge of a graph, so that the numbers add up to $0$ around each triangle. Is each number the difference of two values at the ends of its edge? On a disc the answer is yes. On an annulus it can be no, because of the hole (@fig:coh-opening). Such functions on the chains of a space give its cohomology groups, the subject of this chapter.

::: figure fig:coh-opening {fig=g5-coh-opening width=0.7}
A function $f$ on the twelve edges of the annulus $\mathcal{K}$. Each edge points from its smaller vertex to its larger one. Around each of the six triangles the values add up to $0$, with a sign $-1$ for each edge that is run against its arrow. Around the inner triangle $3, 4, 5$ they add up to $-1$.
:::

Cohomology is built from the same chains as homology, by the functor $\operatorname{Hom}(\cdot, G)$. The universal coefficient theorem computes $H^n(X; G)$ from $\operatorname{Hom}(H_n(X), G)$ and $\operatorname{Ext}(H_{n-1}(X), G)$. A class of degree $1$ is a map to the circle, and Chapter 10 multiplies classes into a ring.

Sections 9.1 to 9.3 build cochains, the tensor product, $\operatorname{Ext}$ and $\operatorname{Tor}$. Section 9.4 defines singular cohomology, Section 9.5 proves the universal coefficient theorems and Section 9.6 computes examples. Section 9.7 classifies the maps to the circle, and Section 9.8 links this to F6.

## Goals

After this chapter you can:

- compute cochains, coboundaries and simplicial cohomology from the transposed boundary matrices;
- compute tensor products, $\operatorname{Hom}$, $\operatorname{Ext}$ and $\operatorname{Tor}$ of finitely generated abelian groups;
- define singular cohomology and use its long exact sequences, excision and the Mayer-Vietoris sequence;
- state and prove the universal coefficient theorems for cohomology and for homology, and use them to pass between coefficients;
- compute the cohomology of spheres, surfaces, projective spaces and lens spaces, by hand and with the Go package `cohomology`;
- describe the maps from a CW complex to the circle up to homotopy by $H^1(X; \mathbb{Z})$.

## Prerequisites

You need chain complexes and singular homology from Chapter 6 (@def:shom-chain-complex, @prop:shom-prism, @thm:shom-hurewicz, @prop:shom-rp2). From Chapter 7 you need the long exact sequence, small chains and the Mayer-Vietoris sequence (@thm:exc-long-exact, @prop:exc-small-chains, @thm:exc-mayer-vietoris), and from Chapter 8 you need cellular homology (@thm:cell-cellular-singular). From Chapters 2 to 4 you need the degree of a loop, maximal trees and the lifting criterion (@def:fgrp-loop-degree, @thm:svk-graph-free, @thm:covr-lifting-criterion). From A2 you need the [[tensor-product|tensor product]] (@def:tp-tensor-product) and [[zorns-lemma|Zorn's lemma]] (@thm:fld-zorn). From A3 and A4 you need [[free-abelian-group|free abelian groups]], the structure theorem (@thm:fab-structure), [[split-exact-sequence|split exact sequences]] (@thm:modh-split) and the Smith normal form (@thm:snf-smith).
