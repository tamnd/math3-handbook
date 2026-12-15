---
title: Summary
---

- A tree is a connected graph with no cycle, and a forest is a graph with no cycle (@def:tree, @def:forest). A forest with $n$ vertices and $c$ components has $n - c$ edges.
- Six descriptions of a tree agree: connected and acyclic; unique paths; connected with $n - 1$ edges; acyclic with $n - 1$ edges; connected with each edge a bridge; acyclic, and each new edge closes a cycle (@thm:tree-characterizations).
- A tree with at least 2 vertices has at least 2 leaves (@def:leaf, @prop:tree-two-leaves). The deletion of a leaf leaves a tree, and this is the step of induction on trees.
- Every connected graph has a spanning tree (@def:spanning-tree, @thm:spanning-tree-exists). An edge outside a spanning tree closes one cycle, and any edge of this cycle can leave in exchange.
- A lightest edge of a cut lies in a minimum spanning tree (@def:minimum-spanning-tree, @thm:cut-property). Kruskal's algorithm takes the edges from the lightest up and keeps those that close no cycle (@thm:kruskal-correct). Union-find with union by size and path compression makes the test fast (@alg:union-find). Prim's algorithm grows one tree with a heap (@alg:prim).
- A rooted tree has a parent for each vertex except the root (@def:rooted-tree). The binary trees with $n$ vertices are counted by the Catalan number $C_n$, and a binary tree with $n$ vertices has height at least $\log_2(n + 1) - 1$.
- The Prüfer code is a word of length $n - 2$ in which each vertex $v$ occurs $\deg v - 1$ times (@def:pruefer-code, @prop:tree-code-degree). It is a bijection, so there are $n^{n-2}$ trees on $n$ labelled vertices (@thm:cayley-formula).
- The matrix-tree theorem counts the spanning trees of any graph by a determinant of its Laplacian matrix.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\tau(G)$ | the number of spanning trees of a graph $G$ | @sec:spanning-trees |
