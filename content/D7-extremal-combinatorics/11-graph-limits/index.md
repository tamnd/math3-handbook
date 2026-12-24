---
title: Graph limits and Sidorenko's conjecture
---

A sequence of rational numbers can approach $\sqrt{2}$. To speak about the limit, we first need the real numbers. This chapter does the same for graphs. A sequence of larger and larger graphs can settle down to one shape, but the shape is not a graph.

::: figure fig:glim-opening {fig=d7-glim-opening width=1}
Three sequences of graphs as black and white matrices, with 10, 30 and 90 vertices. Row 1 is at the top. (a) Each pair of vertices is an edge with probability $\frac{1}{2}$. (b) The vertices $i$ and $j$ are adjacent if $i + j > n$. (c) The vertex $j$ is joined to each older vertex $i < j$ with probability $\frac{i}{j}$. The last column shows three functions on a square, darker for larger values.
:::

From far away the matrices of @fig:glim-opening look like the gray pictures on the right. All three have half of the possible edges, up to a small error, and still they are different. A gray picture is a function $W(x, y)$ on the square $[0, 1]^2$. Such functions, the graphons, are the limits of graphs.

The point of a limit is that analysis can work on it. The graphons form a compact space. So a function that is continuous on this space has a minimum, and a sequence of counterexamples has a limit that we can study. In this way we prove the removal lemma of Chapter 5 again, without the regularity lemma of Szemerédi. Graphons are also the natural place for a famous question on inequalities. For which graphs $H$ do large random graphs have, up to a small error, the least number of copies of $H$ among all graphs of the same size with the same number of edges?

## Goals

After this chapter you can:

- write a graph as a step function, and compute the homomorphism density $t(H, W)$ of small graphs $H$;
- find the cut norm of a step function, and compare two graphons in the cut distance;
- prove that graphons near each other in the cut distance have nearly the same densities;
- explain why the space of graphons is compact, with the weak regularity lemma and the convergence of martingales;
- take a random graph from a graphon, and prove that large samples are near the graphon;
- turn a statement about large graphs into a statement about one limit, and back;
- prove the inequality of Sidorenko's conjecture for trees, even cycles, complete bipartite graphs and each bipartite graph with a vertex that is joined to the whole other side;
- say what is conjectured and what is known about forcing graphs.

## Prerequisites

This chapter uses more analysis than the others. From N6 you need the integral on the square, the theorems of Tonelli and Fubini (@thm:fub-tonelli, @thm:fub-fubini), bounded convergence (@cor:mct-bounded) and the space $L^1$. From P3 you need [[conditional-expectation|conditional expectations]] on a partition (@prop:cexp-partition) and the convergence of bounded [[martingale|martingales]] (@prop:mconv-lp). From P1 we use the inequalities of Chebyshev and Hoeffding (@thm:chebyshev-inequality, @thm:hoeffding), the first lemma of Borel and Cantelli (@thm:borel-cantelli-first) and the strong law (@thm:strong-law). From this book you need the [[weak-regularity-lemma|weak regularity lemma]] and the [[quasirandom-graph|quasirandom graphs]] of Chapter 4. @sec:glim-applications gives new proofs of theorems of Chapters 1 and 5.

All graphs are finite, with no loops and no multiple edges. $H$ is a fixed small graph and $G$ is a large graph. $\lvert S \rvert$ is the Lebesgue measure of a set $S \subseteq [0, 1]$, and the number of elements of a finite set. In this chapter sets in $[0, 1]$ and functions on $[0, 1]^k$ are Borel sets and [[borel-measurable-function|Borel functions]]. This is no loss, since each Lebesgue measurable function is equal to a Borel function almost everywhere.
