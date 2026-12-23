---
title: The Erdős-Stone-Simonovits theorem
---

How many edges can a graph on $n$ vertices have if it contains no octahedron? The octahedron is the graph $K_{2,2,2}$. It has 6 vertices, 12 edges and 8 triangles. One triangle appears as soon as a graph has more than $n^2/4$ edges. @fig:esst-opening shows the octahedron and the largest graph on 6 vertices without it.

::: figure fig:esst-opening {fig=d7-esst-opening width=1}
(a) The octahedron $K_{2,2,2}$, with 12 edges. The three dashed lines are the pairs of the same part, which are not edges. (b) A graph on 6 vertices with 13 edges and no octahedron. The two dashed lines are its only missing edges, and they meet in a vertex.
:::

For large $n$ the answer is a surprise: the octahedron needs only $o(n^2)$ edges more than the triangle does. The same is true for each graph with chromatic number 3, however large it is. The reason is that a graph with $\varepsilon n^2$ edges above the bound for the triangle has not one triangle but a positive part of all triples. Such a dense set of triples contains every pattern that can be split into three classes.

The chapter makes this precise, and it works with hypergraphs from the start. The theorem of Erdős and Stone, which D3 stated without proof, is then a short consequence of Turán's theorem. For hypergraphs the same tools give the first facts, and the first open problem comes with only four vertices.

## Goals

After this chapter you can:

- define the Turán density of a hypergraph, and bound it from one small case by averaging;
- prove that a density above the Turán density gives a positive part of all possible copies;
- prove Erdős's theorem on complete $k$-partite hypergraphs, and deduce that a blow-up has the same Turán density as the hypergraph;
- prove the Erdős-Stone theorem, also with parts of size $c \log n$, and show that this size has the right order;
- find the second term of $\operatorname{ex}(n, K_{2,2,2})$ from below;
- prove $5/9 \le \pi(K_4^{(3)}) \le 2/3$, and say what is known and what is open for hypergraphs with 3 vertices in each edge.

## Prerequisites

From D3 Chapter 8 you need the [[extremal-number|extremal number]] (@def:tur-extremal-number), the [[turan-graph|Turán graph]] $T_r(n)$ and its number of edges $t_r(n)$ (@prop:tur-edge-count). You also need Turán's theorem (@thm:tur-turan), the bound of Kővári, Sós and Turán (@thm:tur-kst) and the [[turan-density|Turán density]] of a graph (@def:tur-turan-density). From D4 Chapter 1 you need [[uniform-hypergraph|uniform hypergraphs]] (@def:fmm-hypergraph) and the first moment method. From D4 Chapter 4 you need the [[binomial-random-graph|binomial random graph]] $G(n, p)$ (@def:gnp-model). Jensen's inequality (@thm:jensen) and the inequalities of Markov and Chebyshev (@thm:markov-inequality and @thm:chebyshev-inequality) come from P1. Chapter 1 of this volume is not needed for the proofs, but it answers the same kind of question for cliques.
