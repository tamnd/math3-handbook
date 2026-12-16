---
title: Network flows and the max-flow min-cut theorem
---

Oil moves through pipes, cars move along roads, and trains move goods along railway lines. Each pipe, road or line carries at most a fixed amount per hour. How much can move per hour from one place to another? @fig:flw-opening shows a small network of this kind. The source $s$ sends 13 units per hour to the sink $t$, and each arc carries at most its capacity. Can $s$ send more?

::: figure fig:flw-opening {fig=d12-flw-opening width=0.95}
A network with the source $s$, the sink $t$ and six other vertices. Each arc has the label flow/capacity, and the flow has the value 13. The shaded vertices $s, a, b, d$ form one side of a cut. The three arcs $ac$, $dc$ and $df$ that leave this side, in the accent colour, are full, and their capacities sum to $4 + 3 + 6 = 13$.
:::

Each unit that travels from $s$ to $t$ must leave the shaded set $\{s, a, b, d\}$ along one of the three arcs in the accent colour. Their capacities sum to 13, so no flow has a value above 13. The flow of the figure reaches 13, so it is the best. The largest value of a flow equals the least capacity of a cut, a set of arcs that separates the source from the sink. A flow certifies a lower bound, a cut certifies an upper bound, and when they meet, both are optimal.

The method of Ford and Fulkerson improves a flow along paths of the residual network, and its proof gives the max-flow min-cut theorem. The algorithm of Edmonds and Karp picks shortest paths and runs in polynomial time. Matchings, disjoint paths, demands and the selection of projects then reduce to flows.

The Go package `examples/D12/flow` holds all algorithms of the chapter. Its tests compare the value of each flow with the least cut that a search of all cuts finds, on small random networks.

## Goals

After this chapter you can:

- define flows, their values and $s$-$t$ cuts, and prove that each flow is at most each cut;
- build the residual network of a flow, augment along a path, and run the Ford-Fulkerson method by hand;
- prove the max-flow min-cut theorem and the integrality theorem, and read a minimum cut from the last residual network;
- prove that the Edmonds-Karp algorithm makes at most $nm$ augmentations, and describe Dinitz's algorithm;
- find a largest matching in a bipartite graph by a flow, and prove the theorems of Kőnig and Hall from max-flow min-cut;
- reduce arc-disjoint paths, circulations with demands, project selection and the elimination of a team to flows and cuts.

## Prerequisites

From D1 you need [[matching|matchings]] (@def:matching), [[vertex-cover|vertex covers]] (@def:vertex-cover), [[bipartite-graph|bipartite graphs]], the theorems of Hall and Kőnig (@thm:hall, @thm:konig) and [[breadth-first-search|breadth-first search]] with its distances (@alg:bfs, @thm:bfs-distance). From Chapter 6 you need directed graphs and their lists of arcs (@def:gra-digraph).
