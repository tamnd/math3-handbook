---
title: Trees
---

A company wants to join ten towns by cables so that a signal can go from each town to each other town. Each cable has a price. A cable that closes a ring is never needed: the signal can go the other way around the ring. So the cheapest network has no cycle, and it is connected. Such a graph is a tree. Trees are the connected graphs with the fewest edges. They appear as family trees, as the folders on a computer, as the search trees of Chapter 10, and as structures that store data in a program.

This chapter proves that several definitions of a tree agree, and it shows how to argue by induction on trees, with the leaves as the tool. Every connected graph has a tree inside it that reaches all vertices. When the edges have prices, two greedy algorithms find the cheapest such tree: Kruskal's algorithm with the union-find structure, and Prim's algorithm. Then the chapter counts trees. A tree with a root gives the binary trees and the Catalan numbers, and the code of Prüfer proves Cayley's formula: there are $n^{n-2}$ trees on $n$ labelled vertices. @fig:trees-six shows the trees with six vertices, up to isomorphism.

::: figure fig:trees-six {fig=d1-trees-six width=0.85}
The six trees with six vertices, up to isomorphism, with the number of leaves of each. The first is the path $P_6$ and the last is the star $K_{1,5}$.
:::

## Goals

After this chapter you can:

- prove that the usual definitions of a tree agree, and use the one that suits the problem;
- prove statements about trees by induction, with a leaf as the step;
- find a spanning tree of a connected graph, and a minimum spanning tree of a weighted graph with Kruskal's and Prim's algorithms;
- prove the cut property and the correctness of Kruskal's algorithm;
- explain union-find with union by size and path compression;
- count binary trees, and compute the Prüfer code of a labelled tree and the tree of a code;
- prove Cayley's formula.

## Prerequisites

You need Chapter 10: walks, paths, cycles, components, bridges (@prop:conn-bridge-cycle) and the search trees of breadth-first search. From Chapter 3 you need the lattice paths of @cor:bin-paths-below, and from Chapter 7 the Catalan numbers (@def:catalan-number). From F1 you need [[strong-induction|strong induction]] and [[bijective|bijections]]. The last section uses determinants and the Laplacian matrix from A1, and nothing else in the chapter depends on it.
