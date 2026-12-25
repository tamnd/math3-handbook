---
title: Summary
---

- We count sets that contain no forbidden pattern. The patterns are the edges of a hypergraph, and the sets are its independent sets (@def:hcon-independent).
- A list of triangle-free graphs that contain all triangle-free graphs on $[n]$ needs at least $2^{n^2/8}$ members (@prop:hcon-many-maximal). A list of graphs with few triangles can be short.
- The algorithm of Kleitman and Winston finds a small part $S$ of an independent set $I$ in a graph (@alg:hcon-graph-container). The container of $I$ depends only on $S$ (@lem:hcon-graph-container).
- There are at most $2^{C n^{3/2}}$ graphs on $[n]$ without a 4-cycle (@thm:hcon-c4-free).
- The container lemma needs a hypergraph in which the edges are spread out: the bounds @eq:hcon-condition for the maximum codegrees. Then each independent set has a fingerprint with at most $(k-1) b$ elements and a container that misses at least $\delta r$ vertices (@lem:hcon-container).
- The proof has at most $k$ rounds. Each round either excludes many vertices or gives a hypergraph with smaller edges that still has many edges (@lem:hcon-round).
- We use the lemma again and again until the container has few edges (@cor:hcon-iterate). For $H$-free graphs the fingerprints have at most $C n^{2 - 1/m_2(H)}$ edges, and the containers have fewer than $\varepsilon n^{v(H)}$ copies of $H$ (@thm:hcon-containers). By supersaturation the containers also have few edges (@cor:hcon-few-edges).
- There are $2^{\operatorname{ex}(n, H) + o(n^2)}$ graphs on $[n]$ without a copy of $H$ (@thm:hcon-count). Almost all triangle-free graphs become bipartite if we delete at most $\varepsilon n^2$ edges (@thm:hcon-typical).
- For $p \ge C n^{-1/m_2(H)}$ the largest $H$-free subgraph of $G(n, p)$ typically has at most $(\pi(H) + \varepsilon) p \binom n2$ edges (@thm:hcon-random-turan). For $p = c\, n^{-1/m_2(H)}$ with small $c > 0$ this is false (@prop:hcon-sharp).
- The set $[n]$ has $2^{n/2 + o(n)}$ sum-free subsets (@thm:hcon-sum-free).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $F_n(H)$ | the number of $H$-free graphs on $[n]$ | @sec:hcon-counting |
| $S(I)$ | the fingerprint of the independent set $I$ | @sec:hcon-graphs |
| $A(I)$ | the vertices that are still open when the algorithm stops | @sec:hcon-graphs |
| $R$ | the number of open vertices at which the algorithm stops | @sec:hcon-graphs |
| $f(S)$ | the container that belongs to the fingerprint $S$ | @sec:hcon-lemma |
| $V(\mathcal{H})$, $e(\mathcal{H})$ | the set of vertices and the number of edges of the hypergraph $\mathcal{H}$ | @sec:hcon-lemma |
| $\mathcal{H}[U]$ | the hypergraph of the edges of $\mathcal{H}$ inside $U$ | @sec:hcon-lemma |
| $d_{\mathcal{H}}(T)$ | the number of edges of $\mathcal{H}$ that contain the set $T$ | @sec:hcon-lemma |
| $\Delta_\ell(\mathcal{H})$ | the largest number of edges that contain a set of $\ell$ vertices | @sec:hcon-lemma |
| $\mathcal{T}_n$ | the hypergraph of the triangles in $K_n$; its vertices are the pairs in $[n]$ | @sec:hcon-lemma |
| $b$, $r$ | the two numbers in the condition of the container lemma | @sec:hcon-lemma |
| $\delta$ | the constant $2^{-k(k+1)}$ of the container lemma | @sec:hcon-lemma |
| $D_\ell^{(i)}$ | the bound for the degrees in round $i$ of the proof | @sec:hcon-proof |
| $m_2(H)$ | the 2-density of the graph $H$ | @sec:hcon-main |
| $\pi(H)$ | the Turán density of $H$ | @sec:hcon-main |
| $V_p$ | a random subset of $V$ that contains each element with probability $p$ | @sec:hcon-random-turan |
