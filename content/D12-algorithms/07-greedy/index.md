---
title: Greedy algorithms and exchange arguments
---

A lecture hall gets twelve requests for one day. Each request is an interval of time, and two requests that overlap cannot both use the hall. @fig:grd-opening shows the twelve intervals. Which requests should the hall accept, so that it accepts as many as possible? A simple rule works: accept the request that ends first, drop the requests that overlap it, and repeat. The rule accepts the six intervals $2, 4, 6, 8, 10, 12$. A search of all $2^{12}$ subsets confirms that no seven of the intervals are pairwise disjoint, and that these six are the only set of six.

::: figure fig:grd-opening {fig=d12-grd-opening width=0.95}
Twelve requests for a lecture hall, as intervals of time. The rule "accept the request that ends first, and repeat" accepts the six intervals in the accent colour. No seven of the intervals are pairwise disjoint.
:::

A rule of this kind is greedy. It makes one choice at a time, the choice that looks best now, and it never takes a choice back. Greedy rules are fast and short, but most of them are wrong for most problems. The work is in the proof. This chapter gives two ways to prove that a greedy rule is optimal. In the first, the greedy solution stays ahead of each other solution, step by step. In the second, an exchange argument changes an optimal solution, one small swap at a time, into the greedy solution without making it worse.

The chapter applies the two methods to scheduling, to the codes of Huffman that compress text, and to minimum spanning trees, where it adds the algorithm of Borůvka to those of Kruskal and Prim. Then it asks why greedy works. The answer for one large family of problems is the matroid, a set system with an exchange axiom. The theorem of Rado and Edmonds says that greedy is optimal for all weights exactly when the system is a matroid. The chapter ends with problems where greedy fails, and with the matroids of Mathlib.

The Go package `examples/D12/greedy` holds all algorithms of the chapter, with tests against brute force on small inputs.

## Goals

After this chapter you can:

- find a largest set of disjoint intervals by the earliest finish time, and prove it optimal by a stays-ahead argument;
- partition intervals into as few rooms as their depth, and minimize the maximum lateness or the weighted sum of completion times by an exchange argument;
- describe a prefix code by a binary tree, state and prove the Kraft inequality, and build a Huffman code with a heap and prove it optimal;
- state the cut and cycle properties of minimum spanning trees, run Borůvka's algorithm in $O(m \log n)$ steps, and show that distinct weights give a unique tree;
- state the axioms of a matroid, give the graphic and uniform matroids, and prove the theorem of Rado and Edmonds;
- give examples where a greedy rule fails, and solve the fractional knapsack problem by greedy.

## Prerequisites

From D1 you need [[spanning-tree|spanning trees]] (@def:spanning-tree), the cut property (@thm:cut-property), Kruskal's and Prim's algorithms (@alg:kruskal, @alg:prim, @thm:kruskal-correct), [[rooted-tree|rooted trees]] (@def:rooted-tree) and greedy colouring (@alg:greedy-coloring, @thm:greedy-bound). From Chapter 1 you need the word RAM (@def:amz-word-ram). From Chapter 4 you need priority queues (@def:dst-priority-queue, @prop:dst-heap-ops), and from Chapter 5 the union-find structure (@alg:dsu-find, @alg:dsu-union).
