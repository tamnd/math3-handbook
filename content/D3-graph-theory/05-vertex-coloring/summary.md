---
title: Summary
---

- The bounds $\omega(G) \le \chi(G)$ and $n/\alpha(G) \le \chi(G) \le \Delta(G) + 1$ come from D1. The smallest last order gives $\chi(G) \le \operatorname{col}(G) = 1 + \max_H \delta(H)$. Interval graphs have $\chi = \omega$, by greedy in the order of the left ends.
- Brooks's theorem: a connected graph that is neither complete nor an odd cycle has $\chi \le \Delta$. Lovász's proof colors two nonadjacent neighbours of $x$ first and $x$ last.
- Mycielski's graph $M(G)$ has $\chi(M(G)) = \chi(G) + 1$ and $\omega(M(G)) = \omega(G)$. So there are triangle-free graphs of any chromatic number.
- Erdős's theorem: for all $k$ and $g$, some graph has girth more than $g$ and $\chi > k$. The proof deletes one vertex from each short cycle of a random graph.
- A $k$-critical graph has $\delta \ge k - 1$, no separating clique, and is $(k - 1)$-edge-connected. The Hajós join keeps $\chi \ge k$, and it builds all graphs with $\chi \ge k$.
- The chromatic polynomial satisfies $P(G, k) = P(G - e, k) - P(G/e, k)$. It is monic of degree $n$, with $-m$ as the second coefficient and coefficients of alternating sign. Trees give $k(k - 1)^{n-1}$, and cycles give $(k - 1)^n + (-1)^n (k - 1)$.
- A graph is perfect if $\chi(H) = \omega(H)$ for all induced subgraphs $H$. Bipartite graphs, their complements and chordal graphs are perfect. A graph is chordal if and only if it has a perfect elimination order, and lexicographic breadth first search finds one.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{col}(G)$ | the coloring number of the graph $G$ | @sec:vcol-degeneracy |
| $g(G)$ | the girth of the graph $G$ | @sec:vcol-mycielski |
| $M(G)$ | the Mycielski graph of $G$ | @sec:vcol-mycielski |
| $P(G, k)$ | the chromatic polynomial of $G$ at $k$ | @sec:vcol-chromatic-polynomial |
