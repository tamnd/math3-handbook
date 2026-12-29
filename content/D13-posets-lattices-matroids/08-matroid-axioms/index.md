---
title: "Matroids: independence, rank, circuits and closure"
---

Some sets of vectors are linearly independent, and some sets of edges of a graph contain no cycle. These two kinds of sets obey the same few laws. A *matroid* is a finite set together with a family of subsets that obeys these laws, and nothing more. This chapter gives the laws in five forms: by independent sets, by rank, by circuits, by closure and by the greedy algorithm. It proves that the five forms describe the same objects. @fig:mtd-two-lists shows five vectors and five edges with the same independent sets.

::: figure fig:mtd-two-lists {fig=d13-mtd-two-lists width=0.8}
Left: the five vectors $a = (1,0,0)$, $b = (0,1,0)$, $c = (1,1,0)$, $d = (0,0,1)$ and $e = (1,1,1)$ of $\mathbb{Q}^3$, drawn from the origin. Right: a graph with four vertices and five edges with the same names. A set of vectors is linearly independent exactly when the edges with the same names contain no cycle. The relations $a + b = c$ and $c + d = e$ correspond to the triangles $abc$ and $cde$.
:::

## Goals

After this chapter you can:

- check the laws of a matroid for vectors, for the edges of a graph, for jobs with deadlines and for the sets that a matching covers;
- go from the independent sets of a matroid to its bases, rank function, circuits, closure and flats, and back, and prove that each of these descriptions has its own short list of laws;
- prove that the greedy algorithm finds a base of largest weight for each weight exactly when the family is a matroid, and use it for spanning trees, jobs and workers;
- compute the circuits, flats and hyperplanes of a small matroid, such as the matroid of the complete graph $K_4$;
- draw a matroid of rank 3 as points and lines, and describe the uniform matroids, the Fano matroid, the non-Fano matroid and the matroid of Vámos.

## Prerequisites

You need [[linear-independence|linear independence]], [[span|span]], [[basis|bases]] and the exchange lemma (@thm:exchange, @def:basis) from A1, over any [[field|field]]. From D1 you need [[multigraph|multigraphs]], [[graph-cycle|cycles]], [[forest|forests]], [[spanning-tree|spanning trees]] (@def:forest, @def:spanning-tree, @prop:tree-forest-edges) and Kruskal's algorithm (@alg:kruskal). @sec:mtd-transversals uses [[bipartite-graph|bipartite graphs]], [[matching|matchings]] and [[augmenting-path|augmenting paths]] (@def:augmenting-path, @thm:berge). @sec:mtd-closure uses closure operators from @sec:dml-closure. The word matroid has its home in D12, Section 7.5, and the rank function and circuits are used for optimization in C7, Chapter 8. This chapter does not use those volumes: it defines each word again and proves all that it uses.
