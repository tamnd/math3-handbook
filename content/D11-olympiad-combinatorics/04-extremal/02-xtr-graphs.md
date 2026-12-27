---
title: Extremal objects in graphs
---

A finite graph has finitely many paths, finitely many cycles and finitely many vertices. So a longest path exists, a vertex of largest degree exists, and so does a vertex of least degree. Step 2 of the extremal principle is free in a finite graph, and the work is in steps 1 and 3. In this section every graph is a finite simple graph, as in D1 Chapter 9, and $\delta(G)$ is the least degree of a vertex of $G$.

## A longest path

Let $P = v_0 v_1 \dots v_m$ be a longest [[graph-path|path]] in a graph $G$. Its first vertex $v_0$ has a property that comes from the choice.

::: lemma lem:xtr-end (The end of a longest path)
Every neighbour of $v_0$ lies on the path $P$.
:::

::: proof
Let $w$ be a neighbour of $v_0$ that is not on $P$. Then $w v_0 v_1 \dots v_m$ is a path with $m + 1$ edges, longer than $P$. This contradicts the choice of $P$.
:::

::: lean lem:xtr-end
:::

The lemma turns a condition on degrees into a long path or a long cycle. If every vertex has degree at least $d$, then $v_0$ has at least $d$ neighbours, all among $v_1, \dots, v_m$. So $m \ge d$, and $G$ has a path with at least $d$ edges. The neighbours also close [[graph-cycle|cycles]], as @fig:xtr-longest-path shows.

::: figure fig:xtr-longest-path {fig=d11-xtr-longest-path}
A graph with seven vertices in which every vertex has degree at least 3, drawn along its longest path $v_0 v_1 \dots v_6$. The neighbours of $v_0$ are $v_1$, $v_2$ and $v_4$, all on the path. The farthest of them, $v_4$, closes the shaded cycle $v_0 v_1 v_2 v_3 v_4$, of length 5.
:::

::: proposition prop:xtr-long-cycle (A long cycle)
Let $G$ be a graph with $\delta(G) = d \ge 2$. Then $G$ has a cycle of length at least $d + 1$.
:::

::: proof
Take a longest path $v_0 v_1 \dots v_m$. By @lem:xtr-end, the at least $d$ neighbours of $v_0$ lie among $v_1, \dots, v_m$. Let $v_j$ be the neighbour with the largest index. The indices of the $d$ neighbours are $d$ different numbers from 1 to $j$, so $j \ge d$. The vertices $v_0, v_1, \dots, v_j$ with the edge $v_j v_0$ form a cycle of length $j + 1 \ge d + 1$. It is a cycle because $j \ge d \ge 2$, so it has at least three vertices.
:::

::: lean prop:xtr-long-cycle
:::

The bound is the best possible. In the complete graph $K_{d+1}$ every vertex has degree $d$, and no cycle has more than $d + 1$ vertices. The case $d = 2$ is worth stating: a graph in which every vertex has degree at least 2 has a cycle. Its contrapositive gives the fact from D1 Chapter 11 that a tree with at least two vertices has a vertex of degree 1. The end of a longest path in a tree is such a vertex.

The choice "longest" was step 1, and it did all the work. Other choices fail. A longest cycle is the natural first guess, but we know nothing about a longest cycle until we know that a cycle exists. A path is a safer object, since every graph with an edge has one.

## A vertex of largest degree

::: example ex:xtr-degree-one (Equal degrees, no common neighbour)
A finite graph has at least one edge, and no two vertices of the same degree have a common neighbour. Show that some vertex has degree 1.
:::

Let $v$ be a vertex of largest degree, and let $\Delta$ be its degree. Since the graph has an edge, $\Delta \ge 1$. The $\Delta$ neighbours of $v$ have $v$ as a common neighbour, so by the hypothesis their degrees are all different. Each of these degrees is at least 1, since the vertex is next to $v$, and at most $\Delta$, since $\Delta$ is the largest degree. So $\Delta$ different numbers lie in the set $\{1, 2, \dots, \Delta\}$, which has exactly $\Delta$ elements. They fill the set, and one of the neighbours has degree 1.

The choice of a vertex of largest degree gave two things at once: many neighbours, and an upper bound on their degrees. A vertex of least degree would give neither.

## How to choose

The three proofs of this section follow one pattern. We need a structure, such as a cycle or a vertex of degree 1. We take an object that is largest or least in some sense, such as a longest path or a vertex of largest degree. If the structure were missing, we could build a better object, which is impossible. The hard part is to guess the object. Here are some guesses that often work in graphs:

- a longest path, or a longest cycle once a cycle is known to exist;
- a vertex of largest or of least degree;
- a split of the vertices into two parts with the most edges between the parts;
- a largest set of vertices with no edge inside it.

The third guess solves the parliament of Chapter 3, @exr:mono-parliament, in one line. The split with the most edges between the houses has the property, since moving a member with two or more enemies in the same house would raise the count. That is the monovariant proof read backwards.

::: check chk:xtr-graphs
1. In @fig:xtr-longest-path, which cycle does the neighbour $v_2$ of $v_0$ close? Is there a cycle longer than 5 in the graph?
2. A graph has $\delta(G) = 1$. Show that it has a path with at least one edge, and give an example with no cycle.
3. Draw a graph with at least one edge in which no two vertices of the same degree have a common neighbour.
:::
