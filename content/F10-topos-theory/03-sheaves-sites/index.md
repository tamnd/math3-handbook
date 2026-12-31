---
title: Sheaves on a site and sheafification
---

Take the bounded continuous functions on open subsets of the line. On $(-n, n)$ the function $x$ is bounded by $n$. These restrictions agree on overlaps, and the intervals cover the line. @fig:shfs-opening shows that they glue only to $x$ itself, which is not bounded. So the presheaf of bounded functions misses a section on the line. Other presheaves have the opposite fault: two different sections agree near each point.

::: figure fig:shfs-opening {fig=f10-shfs-opening width=0.95}
Bounded functions on growing intervals. (a) The function $x$ on $(-1, 1)$, $(-2, 2)$ and $(-3, 3)$, with the bound $n$ of each piece as a dashed line. (b) The pieces glue to $x$ on the line, which has no bound. The program checks that the pieces agree on their overlaps and computes each bound.
:::

This chapter repairs both faults on every site. The plus construction of Section 3.2 identifies sections that agree locally and adds the sections that glue. Applied twice, it turns each presheaf into a sheaf in the best way. The result is a left adjoint $\mathbf{a}$ of the inclusion of sheaves into presheaves, and it preserves finite limits.

With $\mathbf{a}$ we compute in $\mathsf{Sh}(\mathcal{C}, J)$. Limits are formed by stages, and colimits by stages and then sheafified. The epis are the maps that are onto locally. The closed sieves form an object of truth values $\Omega_J$, and the subsheaves of a sheaf form a complete Heyting algebra. Section 3.8 says when two sites have the same sheaves. Section 3.9 finds the continuous actions of a topological group as sheaves on a site.

## Goals

After this chapter you can:

- compute the plus construction and the associated sheaf of a presheaf on a finite site;
- decide by local injectivity and local surjectivity whether sheafification inverts a map;
- compute limits, colimits, exponentials, monos and epis in a category of sheaves;
- find the closed sieves of a site, and use them to classify subsheaves;
- compute unions, implications, images and universal images of subsheaves;
- replace a site by a smaller site with the same sheaves, and describe continuous group actions as sheaves.

## Prerequisites

You need Chapter 2: matching families (@def:gtop-matching), topologies and sites (@def:gtop-topology), larger sieves and intersections (@prop:gtop-saturation), sheaves and separated presheaves (@def:gtop-sheaf), the atomic topology (@def:gtop-atomic), bases (@prop:gtop-sheaf-basis) and the topologies $J_X$ on a poset (@thm:gtop-finite-poset). From Chapter 1 you need sieves (@def:pshf-sieve), subpresheaves (@def:pshf-subpresheaf) and the classifier of presheaves (@thm:pshf-classifier). From F6 you need filtered colimits of sets and their exchange with finite limits (@prop:lim-filtered-set, @thm:lim-filtered-commute), adjunctions from universal arrows (@thm:adj-universal-arrows), the criterion for an equivalence (@thm:eqv-criterion) and sheaves on a space (@def:shv-sheaf). From G1 you need topological groups (@def:spq-topological-group).
