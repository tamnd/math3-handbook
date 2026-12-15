---
title: "Vertex coloring: Brooks's theorem, Mycielski's graphs and critical graphs"
---

A triangle needs three colors, and $K_4$ needs four. Does a graph need many colors only when it contains a large clique? @fig:vcol-opening says no. The graph in it has 11 vertices and no triangle, so its largest clique has two vertices. Still, no proper coloring with three colors exists, and the figure shows one with four.

::: figure fig:vcol-opening {fig=d3-vcol-opening width=0.5}
The Grötzsch graph, with a proper coloring by four colors. It has no triangle, and a search through all $3^{11}$ colorings with three colors finds no proper one.
:::

D1 gave the first bounds on the [[chromatic-number|chromatic number]] $\chi(G)$ and stated Brooks's theorem. This chapter proves Brooks's theorem and asks how far $\chi(G)$ can be from the bounds. Mycielski and Erdős give graphs with no short cycles and a large chromatic number. Then come the critical graphs, the chromatic polynomial, which counts the colorings, and the perfect graphs, for which the clique bound is exact.

## Goals

After this chapter you can:

- bound $\chi(G)$ by the largest least degree of a subgraph, and color interval graphs with the fewest colors;
- prove Brooks's theorem, and find a coloring with $\Delta(G)$ colors by a program;
- build triangle-free graphs of any chromatic number, and explain why graphs of large girth and large chromatic number exist;
- prove that critical graphs have large least degree, no separating clique and high edge connectivity;
- compute chromatic polynomials by deletion and contraction;
- recognize chordal graphs by a perfect elimination order, and color them with $\omega(G)$ colors.

## Prerequisites

From D1 you need [[coloring|colorings]], the chromatic number with its lower bounds (@prop:col-lower-bounds), [[greedy-coloring|greedy coloring]] (@alg:greedy-coloring, @thm:greedy-bound), Brooks's theorem as stated in @thm:brooks with the case @prop:col-brooks-nonregular, and Kőnig's theorem (@thm:konig). Section 5.4 uses the finite probability of D1, Chapter 15: linearity of expectation (@thm:linearity-expectation-finite) and Markov's inequality (@prop:dp-markov). From Chapter 1 you need [[cut-vertex|cut vertices]], [[graph-block|blocks]] and leaf blocks, the [[edge-connectivity|edge connectivity]] and the [[edge-contraction|contraction]] $G/e$.
