---
title: 'Las Vegas and Monte Carlo: minimum cuts by contraction'
---

A network of cables falls apart when enough cables break. The smallest number of cables whose loss splits it is the size of a minimum cut. The maximum flows of D12 find this number, but they need $n - 1$ flows for a network with $n$ vertices. This chapter finds it with a rule that a child can follow: pick a cable at random, merge its two ends into one point, and go on until two points are left. The cables between the two points form a cut. The rule often gives a wrong answer. But it gives a minimum cut with a probability that we can bound from below on every graph, and enough repetitions make an error rare. @fig:mcut-k4 plays this rule once on the complete graph $K_4$.

::: figure fig:mcut-k4 {fig=d15-mcut-k4 width=0.95}
One run of the rule on $K_4$. Left: the six edges, and the edge $ab$ that is picked first. Middle: after the merge, the vertex $ab$ has two edges to $c$ and two edges to $d$, and five edges are left; the second pick is one edge from $ab$ to $c$. Right: the vertices $abc$ and $d$ with the three edges between them, a cut of size 3.
:::

The chapter uses this example to set up the language of the whole volume. A Las Vegas algorithm is always right, and its running time is random. A Monte Carlo algorithm runs in a fixed time, and its answer is right with some probability. Section 1.3 changes one kind into the other and repeats a Monte Carlo algorithm to make its error small. Then the chapter proves the bound of Karger for the contraction rule, and counts the minimum cuts and the near-minimum cuts of a graph with the same argument. It makes the rule faster with the recursion of Karger and Stein. The last two sections show the rule as the algorithm of Kruskal with a random order of the edges, and say what is known beyond this chapter.

## Goals

After this chapter you can:

- tell a Las Vegas algorithm from a Monte Carlo algorithm, and say what one-sided and two-sided error mean;
- stop a Las Vegas algorithm early, restart a Monte Carlo algorithm whose answer can be checked, and compute the number of repetitions that makes an error smaller than a given $\delta$;
- contract an edge of a multigraph, and prove that one run of the contraction algorithm returns a given minimum cut with probability at least $2/(n(n-1))$;
- prove that a connected multigraph has at most $\binom{n}{2}$ minimum cuts and fewer than $n^{2\alpha}$ cuts with at most $\alpha$ times as many edges;
- analyse the recursion of Karger and Stein, its time $O(n^2 \log n)$ and its probability of success $\Omega(1/\log n)$;
- run the contraction algorithm as the algorithm of Kruskal on a random order of the edges.

## Prerequisites

From D12 you need the word RAM (@def:amz-word-ram) of D12 Chapter 1 and randomized quicksort and selection (@thm:srt-quicksort-expected, @thm:srt-randomized-select) of D12 Chapter 2. You also need the theorem of the maximum flow and the minimum cut (@thm:flw-max-flow-min-cut) of D12 Chapter 9. From D1 you need [[multigraph|multigraphs]] (D1 Chapter 9), the algorithm of Kruskal (@alg:kruskal) and union-find (@alg:union-find) of D1 Chapter 11, and the [[graph-cut|cut]] of a graph (@def:dp-cut). The contraction of an edge of a simple graph (@def:kcon-contraction) comes from D3 Chapter 1. From P1 you need [[independent-events|independent events]], the union bound (@thm:union-bound) and Markov's inequality (@thm:markov-inequality).
