---
title: Summary
---

- The deficiency $\operatorname{def}(G)$ is the largest value of $\operatorname{odd}(G - S) - \lvert S \rvert$. A maximum matching leaves exactly $\operatorname{def}(G)$ vertices free (the Tutte-Berge formula), and Tutte's theorem is the case $\operatorname{def}(G) = 0$.
- A barrier is a set $S$ that attains the deficiency. It proves that a matching is maximum, and every maximum matching covers it.
- A graph is factor-critical if $G - v$ has a perfect matching for every $v$. These are the graphs with an odd ear decomposition.
- The Gallai-Edmonds sets $D$, $A$ and $C$ describe all maximum matchings: the components of $G[D]$ are factor-critical, $G[C]$ has a perfect matching, and $A$ is matched into different components of $G[D]$.
- Edmonds' blossom algorithm grows alternating trees, shrinks odd cycles, and finds a maximum matching and a barrier in time proportional to $n^3$.
- Gallai's identities: $\alpha + \beta = n$ and $\nu + \beta' = n$. A maximum matching extends to a smallest edge cover.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{def}(G)$ | the deficiency of a graph $G$, the largest value of $\operatorname{odd}(G - S) - \lvert S \rvert$ over all sets $S$ of vertices | @sec:gmat-odd-components |
| $\beta'(G)$ | the edge cover number of a graph $G$, the smallest size of an edge cover | @sec:gmat-gallai-identities |
