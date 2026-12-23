---
title: Stability and the removal of edges
---

A graph on 10 vertices with no triangle has at most 25 edges, and only $K_{5,5}$ has 25 (@thm:tur-mantel). What does a graph with no triangle look like if it has a few edges less? @fig:tstb-opening shows the graph $K_{5,5}$ and a second graph with 20 edges and no triangle.

::: figure fig:tstb-opening {fig=d7-tstb-opening width=1}
(a) $K_{5,5}$, with 25 edges. (b) The blow-up of the pentagon with parts of size 2: each vertex of a 5-cycle is replaced by two vertices that are not adjacent. It has 20 edges and no triangle. The four thick edges join two consecutive pairs. When they are deleted, the filled and the hollow vertices are the two sides of a bipartite graph.
:::

The second graph is not bipartite, and we will see that no three deletions make it bipartite. So a graph with no triangle can have 80 percent of the largest possible number of edges and still differ from every bipartite graph in several places. This cannot go on up to 25 edges: with 22 edges or more every graph on 10 vertices with no triangle is bipartite.

The theorem of Turán gives the largest number of edges of a graph with no $K_{r+1}$, and it names the only graph that reaches it. This chapter studies the graphs near this maximum from both sides. Above the maximum there must be a $K_{r+1}$, and there are in fact many. Below the maximum but close to it, a graph with no $K_{r+1}$ becomes $r$-partite after few deletions. This is called stability. It is a tool in the later chapters: they first show that a graph is close to the best one, and then use this structure to finish.

## Goals

After this chapter you can:

- prove that a graph with $\lfloor n^2/4 \rfloor + 1$ edges has at least $\lfloor n/2 \rfloor$ triangles;
- bound the number of complete subgraphs on $s$ vertices from below by the number of edges, with the inequality of Moon and Moser;
- find, for a graph with no $K_{r+1}$, an $r$-partite graph in which no degree is smaller, and read Turán's theorem from it;
- make a graph with no $K_{r+1}$ and $t_r(n) - t$ edges $r$-partite with at most $t$ deletions;
- state and prove the stability theorem with an explicit $\delta$ for each $\varepsilon$;
- prove that a graph with no $K_{r+1}$ and a large smallest degree is $r$-partite, and give the graphs that show the bound is best;
- bound the number of deletions that make a graph with no triangle bipartite, for each number of edges;
- run these constructions as a program and compare the bounds with the exact numbers for small graphs.

## Prerequisites

You need [[extremal-number|extremal numbers]] (@def:tur-extremal-number), the [[turan-graph|Turán graph]] $T_r(n)$ with its number of edges $t_r(n)$ (@def:tur-turan-graph, @prop:tur-edge-count) and [[complete-multipartite-graph|complete multipartite graphs]] (@def:tur-complete-multipartite) from D3 Chapter 8. The theorems of Mantel and Turán (@thm:tur-mantel, @thm:tur-turan) are the starting point. Of D1 you need the handshake lemma (@thm:handshake), [[bipartite-graph|bipartite graphs]] and their odd cycles (@thm:bipartite-odd-cycle), [[chromatic-number|colorings]], and the fact that every graph has a bipartite subgraph with at least half of its edges (@prop:large-cut). The inequality of Cauchy and Schwarz (@thm:cauchy-schwarz) occurs in several proofs.

In this book all graphs are finite and have no loops and no multiple edges. A graph is *$H$-free* if it has no subgraph isomorphic to $H$; the subgraph does not have to be induced. A graph is *$r$-partite* if its vertex set is a union of $r$ disjoint independent sets, and some of these sets can be empty.
