---
title: Graphs
---

In the town of Königsberg a river runs around an island and splits into two branches. Seven bridges join the four pieces of land, as in @fig:konigsberg. The people of the town asked a question: can you walk through the town and cross each bridge exactly once? Euler answered it in 1736. He saw that the shape of the land, the length of the bridges and the order of the streets do not matter. Only one thing matters: which bridge joins which two pieces of land. So he replaced each piece of land by a point and each bridge by a line between two points.

::: figure fig:konigsberg {fig=d1-konigsberg width=0.95}
The seven bridges of Königsberg. Left: the river, the island $A$, the banks $B$ and $C$, and the land $D$ between the two branches. Right: one vertex for each piece of land and one edge for each bridge. The vertex $A$ has 5 edges, and $B$, $C$ and $D$ have 3 each.
:::

The picture on the right is a graph: a set of points, the vertices, and a set of lines, the edges, each between two vertices. With this picture Euler saw the answer at once. A walk that crosses each bridge once enters a piece of land as many times as it leaves it, except at the start and at the end. So all but at most two pieces of land must touch an even number of bridges. In Königsberg all four touch an odd number, and no such walk exists.

This chapter starts the part of the volume on graphs. It gives the definitions that Chapters 10 to 14 use: simple graphs, degrees, the special graphs with names, subgraphs, complements and isomorphism. The first theorem is the handshake lemma of Chapter 1 in the words of graphs. It leads to the question which lists of numbers are the degrees of a graph, and to an algorithm that answers it. The chapter ends with the two ways to store a graph in a computer, and with the Go type for graphs that the programs of Chapters 9 to 14 share.

## Goals

After this chapter you can:

- model a problem by a graph, and say what the vertices and the edges stand for;
- use the words of graphs: vertex, edge, adjacent, neighbour, degree, regular;
- prove that the degrees add up to twice the number of edges, and use it to show that a graph with given degrees does not exist;
- decide with the Havel-Hakimi algorithm whether a list of numbers is the degree sequence of a graph, and build such a graph;
- name and draw the complete graphs, paths, cycles, complete bipartite graphs, hypercubes and the Petersen graph, and count their edges;
- tell a subgraph from an induced subgraph, and find the complement of a graph;
- prove that two graphs are isomorphic by a bijection, and prove that they are not by an invariant;
- store a graph as adjacency lists or as a matrix of 0s and 1s, and read a graph from a text file with a program.

## Prerequisites

You need Chapter 1: the handshake count (@prop:handshake-count) and [[double-counting|double counting]]. From Chapter 2 you need the binomial coefficient $\binom{n}{2}$ as the number of 2-subsets of an $n$-set. From F1 you need [[relation|relations]] and [[symmetric-relation|symmetric relations]] (F1 Chapter 6), [[bijective]] functions (F1 Chapter 5), [[equivalence-relation|equivalence relations]] (F1 Chapter 6) and the [[pigeonhole-principle|pigeonhole principle]] (F1 Chapter 10). The last section has a Link to A1 on the products of matrices; you can skip it.
