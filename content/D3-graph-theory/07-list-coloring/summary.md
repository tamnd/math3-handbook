---
title: Summary
---

- A list assignment $L$ gives each vertex a set of colors, and an $L$-coloring is a proper coloring that takes each color from the list of its vertex. A graph is $k$-choosable if every assignment of lists of size $k$ has an $L$-coloring, and the choice number $\operatorname{ch}(G)$ is the least such $k$. It satisfies $\chi \le \operatorname{ch} \le \operatorname{col} \le \Delta + 1$.
- The gap between $\operatorname{ch}$ and $\chi$ is unbounded: $K_{m,m}$ with $m = \binom{2k-1}{k}$ is bipartite and not $k$-choosable. $K_{3,3}$ is not 2-choosable.
- Erdős, Rubin and Taylor: a connected graph is 2-choosable if and only if its core is $K_1$, an even cycle or $\theta_{2,2,2m}$. Even cycles and $K_{2,3}$ are 2-choosable.
- A connected graph has a coloring from lists of size $\deg(v)$ unless it is a Gallai tree. For 2-connected graphs, one edge with different lists gives slack to the greedy order, and equal lists reduce to Brooks's theorem.
- Thomassen's theorem: in a near-triangulation with two adjacent precolored outer vertices, lists of size 3 on the outer cycle and of size 5 inside are enough. The induction splits along a chord, or removes an outer vertex and keeps two of its colors in reserve. So every planar graph is 5-choosable.
- Some planar graphs are not 4-choosable (Voigt): copies of a gadget force a bad pair of colors on one edge. Planar graphs without triangles are 4-choosable, and planar bipartite graphs are 3-choosable by the Alon-Tarsi theorem on orientations.
- A kernel of a directed graph is an independent set that receives an arc from every other vertex. If an orientation is kernel-perfect, lists longer than the out-degrees are enough.
- Galvin's theorem: bipartite graphs have $\operatorname{ch}' = \Delta$. Stable matchings give kernels of an orientation of the line graph with out-degrees at most $\Delta - 1$. The list coloring conjecture $\operatorname{ch}' = \chi'$ for all multigraphs is open.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L$ | a list assignment | @sec:lcol-lists |
| $\operatorname{ch}(G)$ | the choice number of $G$ | @sec:lcol-lists |
| $\theta_{a,b,c}$ | two vertices joined by three internally disjoint paths of lengths $a$, $b$, $c$ | @sec:lcol-two-choosable |
| $\operatorname{ch}'(G)$ | the list chromatic index of $G$ | @sec:lcol-galvin |
