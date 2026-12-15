---
title: Matchings
---

A company has five workers and five jobs, and each worker can do only some of the jobs. Can each worker get a job, with no job given twice? A hospital programme asks a similar question each year: thousands of young doctors rank the hospitals, the hospitals rank the doctors, and each doctor must go to one hospital. These are questions about matchings: sets of edges of a graph with no common end. @fig:matching shows a graph of workers and jobs and a largest set of pairs.

::: figure fig:matching {fig=d1-matching width=0.45}
A bipartite graph with the sides $X = \{x_1, \dots, x_5\}$ and $Y = \{y_1, \dots, y_5\}$. The four coloured edges form a largest matching. The hollow vertices $x_5$ and $y_5$ are not covered, and no matching covers all ten vertices.
:::

This chapter first asks when a bipartite graph has a matching that covers one side. Hall's theorem gives the answer: no set of vertices may have fewer neighbours than elements. Kőnig's theorem then says that the largest matching has the size of the smallest set of vertices that touches all edges. Paths that alternate between edges in and out of a matching give a fast algorithm and a proof that a matching is largest. When both sides have preferences, the algorithm of Gale and Shapley finds pairs that no two people want to break. The last section states Tutte's theorem, which says when any graph has a matching that covers all vertices.

## Goals

After this chapter you can:

- find a largest matching and a smallest vertex cover of a small graph, and use one to prove that the other is optimal;
- state and prove Hall's theorem, and use it for regular bipartite graphs and Latin squares;
- prove Kőnig's theorem;
- find augmenting paths, prove Berge's theorem, and run the augmenting path algorithm;
- run the algorithm of Gale and Shapley, and prove that it gives a stable matching;
- use Tutte's condition to show that a graph has no perfect matching.

## Prerequisites

You need Chapter 9: graphs, bipartite graphs (@def:bipartite-graph) and regular graphs (@def:graph-regular). From Chapter 10 you need paths, cycles and components, and the fact that a graph is bipartite exactly when it has no odd cycle (@thm:bipartite-odd-cycle). The proofs use [[strong-induction|strong induction]] from F1 and counting in two ways.
