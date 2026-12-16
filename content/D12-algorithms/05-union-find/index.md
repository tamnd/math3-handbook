---
title: Union-find and the inverse Ackermann bound
---

Start with $n = 10^6$ elements, each in a set of its own, and join the sets of random pairs of elements, $2n$ times. Keep each set as a tree, and answer "which set holds $x$?" by a climb from $x$ to the root. @fig:ufd-opening shows the mean number of nodes on such a climb. With union by rank, the climbs stay short, and the mean grows to about 3. Path compression hangs each node of a climb below the root, and the mean then stays near 2. With neither rule, the trees grow tall, and the mean climb has about 1,150 nodes already for $n = 10^4$.

::: figure fig:ufd-opening {fig=d12-ufd-opening width=0.9}
The mean number of nodes on a find path during $2 \cdot 10^6$ unions of random pairs on $n = 10^6$ elements, in 40 blocks of $5 \cdot 10^4$ unions. The three curves are union by rank without path compression, path compression without union by rank, and both together.
:::

This chapter explains the lowest curve. It proves that with both rules, $m$ operations on $n$ elements cost $O(m \, \alpha(n))$ steps. Here $\alpha$ is the inverse of Ackermann's function, and $\alpha(n) \le 4$ for each $n$ that can occur in practice. The proof builds up in steps. Union by rank without compression gives $O(\log n)$ for each operation. Path compression adds the bound $O(\log^{*} n)$, through blocks of ranks. Ackermann's function then gives the potential that proves $O(\alpha(n))$. Lower bounds show that no structure of this kind does better.

The structure is a tool for many later algorithms. Kruskal's algorithm uses it to build minimum spanning trees, and Chapters 6, 7 and 9 import the Go package `unionfind` of this chapter.

## Goals

After this chapter you can:

- state the disjoint-set problem and solve it with lists, and with forests that use union by rank and path compression;
- prove the properties of ranks, and the bound $O(\log n)$ for each operation with union by rank;
- compute $\log^{*}$, Ackermann's function and its inverse for small arguments, and prove the bound $O(m \log^{*} n)$ with blocks of ranks;
- prove the bound $O(m \, \alpha(n))$ with the potential of levels and iterations;
- state the lower bounds, and use the structure for Kruskal's algorithm, for least common ancestors and for percolation.

## Prerequisites

From Chapter 11 of D1 you need [[rooted-tree|rooted trees]], [[forest|forests]], [[minimum-spanning-tree|minimum spanning trees]], Kruskal's algorithm (@alg:kruskal) and the union-find structure with union by size (@alg:union-find, @prop:tree-union-size). From Chapter 10 of D1 you need [[connected-component|components]] and [[depth-first-search|depth-first search]]. From Chapter 1 you need [[amortized-cost|amortized costs]] and the [[potential-method|potential method]] (@def:amz-potential, @thm:amz-potential-method). From F1 you need [[partition|partitions]] and [[equivalence-relation|equivalence relations]]. From school you need logarithms and iterated functions.
