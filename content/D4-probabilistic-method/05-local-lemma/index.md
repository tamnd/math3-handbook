---
title: The Lovász local lemma
---

Put 24 points on a circle and cut the circle into 8 blocks of 4 consecutive points. Each block shares one point with the block before it and one with the block after it. Color each point in one of two colors at random. A block has one color with probability $2 \cdot 2^{-4} = 1/8$, so the union bound gives $8 \cdot 1/8 = 1$ and proves nothing. But each block meets only two others, and blocks far apart do not interact. This chapter turns such local information into a proof that a good coloring exists, and into an algorithm that finds one.

::: figure fig:lll-opening {fig=d4-lll-opening width=1}
The 4-uniform hypergraph with the 24 vertices $0, \dots, 23$ on a circle and the 8 edges $E_1, \dots, E_8$, with $E_i = \{3i - 3, \dots, 3i\}$ modulo 24. Each edge meets the edge before it and the edge after it in one vertex. The 2-coloring comes from the resampling algorithm (seed 1) after 1 resampling, and no edge is monochromatic.
:::

The first moment method of Chapter 1 needs the mean number of bad events to be less than 1. The local lemma asks instead that each bad event be rare compared with the number of bad events near it. Then, with a positive probability that may be exponentially small, no bad event happens. P. Erdős and L. Lovász proved the lemma in 1975 to color hypergraphs [@erdoslovasz1975]. In 2010 R. A. Moser and G. Tardos showed that a simple random search finds the good point fast [@mosertardos2010].

## Goals

After this chapter you can:

- find a dependency graph of events from the variables that the events depend on;
- prove the general and the symmetric local lemma;
- color hypergraphs and satisfy formulas of $k$-SAT in which each edge or clause meets few others;
- improve the lower bounds for $R(k, k)$, for $R(3, k)$ and for van der Waerden numbers;
- find list colorings of graphs and even cycles in directed graphs;
- run the resampling algorithm and bound the mean number of its steps.

## Prerequisites

From P1: [[conditional-probability|conditional probability]] (@def:conditional-probability), [[mutually-independent|mutual independence]] (@def:mutually-independent), @prop:cp-independent-complements, @prop:cp-multiplication-rule and the union bound (@thm:union-bound). From D1: [[ramsey-number|Ramsey numbers]] (@def:ramsey-number) and @thm:van-der-waerden. From D3: [[list-coloring|list colorings]] (@def:lcol-list-assignment, @def:lcol-choosable) and [[directed-graph|directed graphs]] (@def:kcon-directed-graph). From Chapter 1: [[uniform-hypergraph|uniform hypergraphs]] (@def:fmm-hypergraph), [[property-b|property B]] (@def:fmm-property-b), @thm:fmm-property-b-lower and @eq:fmm-ramsey-mean. From Chapter 2: @thm:altr-ramsey-deletion and @prop:altr-r3k.
