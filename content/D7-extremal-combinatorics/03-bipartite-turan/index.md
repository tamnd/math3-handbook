---
title: Bipartite Turán problems
---

Write zeros and ones into a square table with 7 rows and 7 columns. Four ones form a rectangle if they stand in two rows and two columns. How many ones can the table have if there is no rectangle? @fig:zara-opening shows a table with 21 ones, and next to it the drawing that it comes from.

::: figure fig:zara-opening {fig=d7-zara-opening width=1}
(a) A table with 7 rows and 7 columns. The 21 filled squares are the ones, and there is no rectangle. (b) Seven points and seven lines, one of them drawn as a circle. The row $i$ of the table belongs to the point $i$, and its ones show the lines through this point. The line of the column $j$ of the table is the $j$-th of the sets 123, 145, 167, 246, 257, 347, 356.
:::

Two points lie on one common line, so two rows share one column of ones and not two. The table cannot have 22 ones, and a count of pairs shows this in three lines. So a question about tables has an answer from geometry.

The table is also a graph. The rows and the columns are the vertices, and each one is an edge between its row and its column. A rectangle is then a cycle of length 4. So the question asks for the largest number of edges of a bipartite graph without $C_4$, with 7 vertices in each class. Such questions are the subject of this chapter. If $H$ is a bipartite graph, then the Turán density of $H$ is 0, and the theorem of Erdős and Stone gives only $\operatorname{ex}(n, H) = o(n^2)$. The true order of $\operatorname{ex}(n, H)$ lies far below $n^2$, and it is known for few graphs. In each proof an upper bound comes from counting, and a lower bound comes from algebra or geometry.

## Goals

After this chapter you can:

- define the Zarankiewicz function $z(m, n; s, t)$, and compute small values by hand and by a search;
- prove the bound of Kővári, Sós and Turán for matrices, and deduce the bound for graphs;
- prove Reiman's bound for $z(n, n; 2, 2)$, and show that equality means a projective plane;
- build the norm graph over a field with $p^2$ elements, and prove that three of its vertices have at most two common neighbors;
- prove that a graph on $n$ vertices without $C_{2k}$ has fewer than $8k \, n^{1 + 1/k}$ edges;
- build graphs without $C_4$, $C_6$ or $C_{10}$ that show that this order is right for $k = 2, 3, 5$;
- say what is known about the exponents of bipartite graphs and about the number of unit distances in the plane.

## Prerequisites

From D3 Chapter 8 you need the [[extremal-number|extremal number]] $\operatorname{ex}(n, H)$ (@def:tur-extremal-number), the bound for $\operatorname{ex}(n, K_{s,t})$ (@thm:tur-kst) and the [[polarity-graph|polarity graph]] (@thm:tur-polarity). From D1 you need [[bipartite-graph|bipartite graphs]], [[graph-distance|distances]] in a graph and [[breadth-first-search|breadth-first search]]. From D3 Chapter 11 you need the squares modulo a prime (@prop:srg-squares-mod-p), and one exercise uses the friendship theorem (@thm:srg-friendship). From D4 Chapter 2 you need the [[deletion-method|deletion method]] and, for one exercise, the crossing lemma (@thm:altr-crossing-lemma). From D4 Chapter 6 we use one bound for bipartite graphs (@thm:drch-turan-bipartite). Chapter 2 of this volume explains why bipartite graphs need a theory of their own (@thm:esst-erdos-stone). No knowledge of finite fields is needed: the one field that we use is built by hand.
