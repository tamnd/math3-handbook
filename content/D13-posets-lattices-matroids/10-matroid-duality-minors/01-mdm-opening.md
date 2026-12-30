---
title: Trees of a map
---

Take the plane graph $G$ of @sec:mtd-opening. It has the vertices $1, 2, 3, 4$ and the five edges
$$ a = 12, \quad b = 13, \quad c = 23, \quad d = 24, \quad e = 34 . $$
Draw it as in @fig:mdm-trees at the start of the chapter, with the edge $c$ upright in the middle. The drawing has three faces: the triangle $abc$, the triangle $cde$ and the outer face. Put one new vertex in each face. For each edge of $G$, draw a new edge that crosses it once and joins the new vertices of the two faces on its two sides. The result is the dual graph $G^{*}$ of D3 (@def:kur-dual). It has three vertices and five edges $a^{*}, \dots, e^{*}$. The two edges $a^{*}, b^{*}$ join the vertices of the triangle $abc$ and of the outer face. The two edges $d^{*}, e^{*}$ join the vertices of the triangle $cde$ and of the outer face. The edge $c^{*}$ joins the vertices of the two triangles.

Now take a spanning tree of $G$, for example $\{a, c, e\}$, the path $1, 2, 3, 4$. Two edges are left over, $b$ and $d$. Look at their partners $b^{*}$ and $d^{*}$ in the dual. They join the outer vertex to both triangles, so they form a spanning tree of $G^{*}$. This is no accident. The graph $G$ has eight spanning trees, and @sec:mtd-opening lists them. The dual $G^{*}$ also has eight spanning trees: each pair of its edges except the parallel pairs $a^{*}b^{*}$ and $d^{*}e^{*}$, and $\binom{5}{2} - 2 = 8$. For each spanning tree $T$ of $G$, the partners of the edges outside $T$ form a spanning tree of $G^{*}$. So we get a bijection between the two lists of eight trees.

In the language of Chapter 8, the complements of the bases of $M(G)$ are the bases of $M(G^{*})$. Here the dual graph needs the drawing. But the complements are defined for every matroid, with no drawing at all. Do the complements of the bases of each matroid form the bases of a matroid again? @sec:mdm-dual proves that they do. This new matroid, the dual, leads to the rest of the chapter. @sec:mdm-minors makes small matroids from large ones, and @sec:mdm-planar uses them to describe planar graphs. @sec:mdm-representations, @sec:mdm-binary and @sec:mdm-fano-vamos ask which matroids come from vectors, and @sec:mdm-connected splits a matroid into pieces that cannot be split further.

::: check chk:mdm-opening

1. Take the spanning tree $\{b, d, e\}$ of $G$. Which edges are left over, and do their partners form a spanning tree of $G^{*}$?
2. The edge $c$ lies on two triangles of $G$. Which two vertices does $c^{*}$ join? Which spanning trees of $G^{*}$ contain $c^{*}$, and which spanning trees of $G$ omit $c$?
3. Add to $G$ a vertex $5$ and an edge $f = 45$. What is $f^{*}$ in the dual graph? Which spanning trees of the new graph omit $f$?
:::
