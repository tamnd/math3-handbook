---
title: "Matchings in general graphs: Tutte's theorem and the Gallai-Edmonds decomposition"
---

Twelve students must work in pairs, and two students can pair up when they know each other. The graph of @fig:gmat-opening shows who knows whom. Can all twelve find a partner? No. If the two students $s$ and $t$ stay home, the others fall into four groups of odd size. In each odd group one student must pair with $s$ or $t$, and there are only two of them.

::: figure fig:gmat-opening {fig=d3-gmat-opening width=0.8}
Twelve students. The removal of $s$ and $t$ leaves four odd components, in four colors: the triangles $abc$, $def$ and $hij$ and the single vertex $g$. So at least two students have no partner.
:::

Tutte's theorem says that such a set of students is the only obstacle to a perfect matching. D1 proved the easy half. This chapter proves the theorem, turns it into a formula for the size of a largest matching, and describes the structure that all largest matchings share. Edmonds' blossom algorithm finds a largest matching and the set that proves it largest.

## Goals

After this chapter you can:

- prove Tutte's theorem and use it to show that a graph has a perfect matching;
- compute the deficiency of a small graph and find a barrier, a set that proves a matching maximum;
- decide whether a graph is factor-critical, and build an odd ear decomposition of one;
- find the Gallai-Edmonds sets $D$, $A$ and $C$ of a graph, and describe every maximum matching with them;
- run Edmonds' blossom algorithm by hand: grow alternating trees, shrink blossoms and lift augmenting paths;
- use Gallai's identities to turn a maximum matching into a smallest edge cover.

## Prerequisites

From D1 you need [[matching|matchings]], [[perfect-matching|perfect matchings]], [[vertex-cover|vertex covers]] and [[augmenting-path|augmenting paths]], with the theorems of Hall, Kőnig, Berge, Tutte and Petersen (Chapter 12). The algorithm of @alg:bipartite-matching and @pit:match-odd-cycles are the starting point of @sec:gmat-blossom. From Chapter 1 you need [[ear-decomposition|ears and closed ears]] (@def:kcon-ear-decomposition). The programs use the graph type of D1 (@alg:graph-type).
