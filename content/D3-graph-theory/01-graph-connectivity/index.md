---
title: "Connectivity: blocks, ear decompositions and Menger's theorem"
---

The road network of @fig:kcon-opening joins ten towns, and it is connected. But it is not safe. If the town $d$ is closed, the towns $a$, $b$ and $c$ lose the rest of the network, and the closure of the one road $fh$ cuts off $h$, $i$ and $j$. This chapter asks how well a graph is connected: how many towns or roads must close before the network falls apart, and how many routes between two towns share no town.

::: figure fig:kcon-opening {fig=d3-kcon-opening width=1.0}
A network of ten towns. The hollow towns $d$, $f$ and $h$ are cut vertices: the removal of one of them disconnects the network. The road $fh$ is a bridge. The colors show the four blocks, the pieces that one closed town cannot cut.
:::

Menger's theorem joins the two questions: the least number of vertices that separate two vertices equals the largest number of paths between them that share no inner vertex.

## Goals

After this chapter you can:

- compute the connectivity and the edge connectivity of small graphs, and prove that $\kappa(G) \le \kappa'(G) \le \delta(G)$;
- find the cut vertices and the blocks of a graph by hand and with one depth-first search, and draw its block-cutvertex tree;
- prove that a graph is 2-connected by an ear decomposition or by cycles through pairs of vertices;
- contract edges, and find an edge of a 3-connected graph whose contraction keeps it 3-connected;
- prove Menger's theorem and use it in its local, global, edge and fan forms;
- find a largest set of disjoint paths in a directed graph by augmenting paths, and compute $\kappa(G)$ and $\kappa'(G)$ with it;
- prove that a graph with average degree at least $4k$ has a $(k + 1)$-connected subgraph.

## Prerequisites

From D1 you need [[walk|walks]], [[graph-path|paths]] and [[graph-cycle|cycles]], [[connected-graph|connected graphs]] and [[connected-component|components]], and [[bridge|bridges]] with [[depth-first-search|depth-first search]] (Chapter 10). You also need [[tree|trees]] and [[leaf|leaves]] (Chapter 11) and the [[augmenting-path|augmenting paths]] of bipartite matching (Chapter 12). The graphs $K_n$, $K_{m,n}$, $C_n$, $P_n$, the cube $Q_d$ and the [[petersen-graph|Petersen graph]] are those of Chapter 9. The programs use the graph type of D1 (@alg:graph-type).
