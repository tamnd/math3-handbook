---
title: Summary
---

- A feasible potential rises along each arc by at most the cost of the arc (@def:spst-potential). It exists if and only if there is no negative cycle.
- The distance from $s$ to $t$ is the largest difference $\pi(t) - \pi(s)$ (@thm:spst-duality). A path is shortest exactly when all its arcs are tight for an optimal potential.
- A guess $h$ of the remaining distance is allowed if $-h$ is a feasible potential. A larger guess finishes no more vertices, up to ties (@thm:spst-astar).
- For nonnegative integer costs, the distance is the largest number of cuts that fit into the costs (@thm:spst-cut-packing).
- The formula of Karp finds the smallest mean of a cycle from the costs of walks with exactly $k$ arcs, in $O(nm)$ steps (@thm:spst-karp).
- The spanning tree polytope has one inequality for each set of vertices (@thm:spst-tree-polytope). Kruskal's algorithm gives a dual solution.
- The cut relaxation can lose a factor of up to $2(1 - 1/n)$ (@prop:spst-cut-gap). With partitions in place of cuts nothing is lost (@thm:spst-partition).
- Contraction of cycles finds a cheapest arborescence, together with a packing of cuts (@alg:spst-edmonds-arborescence, @thm:spst-arborescence).
- There are $k$ arborescences with the root $r$ and no common arc if and only if at least $k$ arcs enter each nonempty set without $r$ (@thm:spst-disjoint-arborescences).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\pi$ | a feasible potential | @sec:spst-potentials |
| $c_\pi(a)$ | the reduced cost $c(a) + \pi(v) - \pi(w)$ of the arc $a = (v, w)$ | @sec:spst-potentials |
| $\delta(s, v)$ | the distance from $s$ to $v$ | @sec:spst-potentials |
| $\delta^+(U)$ | the set of the arcs that leave $U$ | @sec:spst-cut-packing |
| $\delta^-(U)$ | the set of the arcs that enter $U$ | @sec:spst-cut-packing |
| $\mu^*$ | the smallest mean of a cycle | @sec:spst-mean-cycle |
| $d_k(v)$ | the smallest cost of a walk with exactly $k$ arcs from $s$ to $v$ | @sec:spst-mean-cycle |
| $E[U]$ | the set of the edges with both ends in $U$ | @sec:spst-tree-polytope |
| $\delta(U)$ | the set of the edges with exactly one end in $U$ | @sec:spst-cut-relaxation |
| $\delta(\mathcal{P})$ | the set of the edges between different classes of the partition $\mathcal{P}$ | @sec:spst-cut-relaxation |
