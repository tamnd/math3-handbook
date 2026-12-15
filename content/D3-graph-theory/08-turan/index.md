---
title: "Mantel's and Turán's theorems"
---

How many edges can a graph on $n$ vertices have if it has no triangle? Split the vertices into two halves and join every vertex of one half to every vertex of the other. This graph has $n^2/4$ edges and no triangle, and Mantel proved in 1907 that no graph does better. Turán asked the same question for $K_{r+1}$ in place of the triangle. The answer is the graph of @fig:tur-opening and its relatives: split the vertices into $r$ parts of almost equal sizes, and join each pair of vertices in different parts.

::: figure fig:tur-opening {fig=d3-tur-opening width=0.42}
The Turán graph $T_3(9)$: three parts of three vertices, with all 27 edges between different parts. It has no $K_4$, and every graph on nine vertices with more edges has one.
:::

These two theorems start extremal graph theory. For a fixed graph $H$, the extremal number $\operatorname{ex}(n, H)$ is the largest number of edges of a graph on $n$ vertices with no copy of $H$. This chapter finds $\operatorname{ex}(n, K_{r+1})$ in five ways, and then asks what happens near the extremal graphs, and for other graphs $H$. The answer depends on the chromatic number of $H$. If $\chi(H) \ge 3$, the Erdős-Stone theorem gives $\operatorname{ex}(n, H)$ up to an error of $o(n^2)$. If $H$ is bipartite, the extremal number is $o(n^2)$, and its true order is often unknown.

## Goals

After this chapter you can:

- prove Mantel's theorem in three ways, with the equality case, and count triangles above the bound;
- compute the Turán graph $T_r(n)$ and its edge count $t_r(n)$, and prove Turán's theorem by induction and by Zykov symmetrization;
- prove the Caro-Wei bound with a random order, and get Turán's theorem from it and from the Motzkin-Straus theorem;
- prove that a graph with no triangle and with minimum degree above $2n/5$ is bipartite;
- bound $\operatorname{ex}(n, K_{s,t})$ by a double count, and build graphs with no 4-cycle from a projective plane;
- state the Erdős-Stone theorem and use it to find $\operatorname{ex}(n, H)$ up to $o(n^2)$.

## Prerequisites

From D1 you need [[subgraph|subgraphs]], [[clique|cliques]] and [[independent-set|independent sets]] with $\omega(G)$ and $\alpha(G)$ (@def:col-clique-independent), the complement of a graph (@def:complement-graph), [[complete-bipartite-graph|complete bipartite graphs]] (@def:graph-complete-bipartite) and the odd cycle test for bipartite graphs (@thm:bipartite-odd-cycle). You also need the expectation of a random variable, its linearity, and the first moment principle (@thm:linearity-expectation-finite, @prop:dp-first-moment). From A1 you need the Cauchy-Schwarz inequality (@thm:cauchy-schwarz), quadratic forms (@def:quadratic-form) and fields (@def:field). From Chapter 5 you need the triangle-free graphs with many colors (@cor:vcol-triangle-free) as a contrast to the stability theorem.
