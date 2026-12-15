---
title: Graphs as models
---

A graph keeps one kind of information: which pairs of things are linked. Many problems depend on this information and on nothing more. This section shows some of them, and it shows the first step of each solution: decide what the vertices and the edges are.

## Things and links

Here are five problems, each with its graph.

1. A map of roads. The vertices are the towns, and two towns are joined by an edge when a road goes from one to the other with no town between. A question: what is the shortest way from one town to another, counted in roads? Chapter 10 answers it with breadth-first search.
2. A molecule. The vertices are the atoms, and the edges are the chemical bonds. The molecule of butane, $\mathrm{C_4H_{10}}$, has 14 vertices and 13 edges. A question: how many molecules have the same formula but a different shape? Cayley asked it in 1874 and counted trees to answer it, which Chapter 11 does in part.
3. A network of friends. The vertices are the people, and two people are joined when they are friends. A question: in a group of 6 people, must there be 3 who are all friends or 3 who are all strangers? @exr:graph-triangle-six says yes, and Chapter 14 goes further.
4. Exams. The vertices are the exams of a school, and two exams are joined when some student takes both. Two joined exams cannot be at the same time. A question: how few time slots are enough? This is the colouring problem of Chapter 13.
5. Jobs and workers. The vertices are the workers and the jobs, and a worker is joined to each job that the worker can do. A question: can each worker get a different job? This is the matching problem of Chapter 12.

In each case we keep the things and the links, and forget everything else: the length of the roads, the angles of the bonds, how strong a friendship is. This is the step that Euler took for the bridges in @fig:konigsberg. A graph is a model, and a good model keeps exactly the information that the question needs. If the question asks for the shortest road in kilometres, the length of each road matters, and we give each edge a number. Chapter 11 uses such weighted graphs to find cheap networks.

## Two bridges between the same banks

The graph of Königsberg has a feature that the graphs of this volume usually do not have: two edges join $A$ and $B$, and two edges join $A$ and $C$. A **multigraph** allows more than one edge between the same two vertices, and it may also allow a [loop]{.idx}, an edge from a vertex to itself. For the bridge problem the second bridge between $A$ and $B$ matters, because the walk must cross it too.

Most questions in this volume do not need multiple edges. Two people are friends or they are not, and two exams share a student or they do not. So from the next section on, a graph has no loops and at most one edge between two vertices. Chapter 10 comes back to multigraphs once, to prove Euler's theorem on walks that use each edge once.

## The answer for Königsberg

The argument of the introduction works for any multigraph. Suppose a walk starts at a vertex $s$, ends at a vertex $t \ne s$, and uses each edge exactly once. Take a vertex $v$ that is neither $s$ nor $t$. Each time the walk comes to $v$ along an edge, it leaves $v$ along another edge. So the edges at $v$ come in pairs, and their number is even. At $s$ the first edge has no partner, and at $t$ the last edge has none, so these two vertices have an odd number of edges. If the walk ends where it starts, every vertex has an even number of edges.

So a walk that crosses each bridge of Königsberg once has at most two land areas with an odd number of bridges. All four have an odd number, and the walk does not exist. Euler proved this in his paper [@euler1741]. He also stated the converse: if a connected multigraph has at most two vertices with an odd number of edges, the walk exists. Euler gave no proof of the converse. Hierholzer proved it, and his proof was printed in 1873, after his death. Chapter 10 gives his proof as an algorithm.

::: pitfall pit:graph-drawing-is-not-graph (A drawing is not the graph)
A drawing shows a graph, but the graph is only the vertices and the list of edges. Where the dots are, how long the lines are, and whether two lines cross do not matter. In @fig:konigsberg the island is on the left of the graph, but any place would do. Two lines that cross in a drawing do not meet at a vertex.
:::

::: check chk:graph-models
1. In the graph of a road map, what does the number of edges at a town tell you?
2. Five pieces of land are joined by bridges, with 3, 4, 2, 5 and 2 bridges at the five pieces. Can a walk cross each bridge exactly once?
3. Why is the graph of the exams of a school a graph with at most one edge between two exams, even when many students take both?
:::
