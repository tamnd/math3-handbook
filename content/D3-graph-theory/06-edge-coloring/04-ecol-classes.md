---
title: Class one and class two
---

By Vizing's theorem, $\chi'(G)$ takes one of two values. This splits the simple graphs into two classes.

::: definition def:ecol-class (Class one and class two)
A simple graph $G$ with at least one edge is of **class one** if $\chi'(G) = \Delta(G)$, and of **class two** if $\chi'(G) = \Delta(G) + 1$.
:::

::: lean def:ecol-class
:::

Bipartite graphs are of class one by @thm:ecol-konig. By @prop:col-round-robin, $K_n$ is of class one for even $n$ and of class two for odd $n$. Odd cycles are of class two. An $r$-regular graph is of class one if and only if it has a 1-factorization, since each color class of an edge coloring with $r$ colors is then a perfect matching.

## Too many edges

The simplest reason for class two is a count. A matching in a graph with $n$ vertices has at most $\lfloor n/2 \rfloor$ edges.

::: definition def:ecol-overfull (Overfull graph)
A graph $G$ with $n$ vertices and $m$ edges is an **overfull graph** if $m > \Delta(G) \lfloor n/2 \rfloor$.
:::

::: lean def:ecol-overfull
:::

An overfull graph has an odd number of vertices, since for even $n$ the sum of the degrees gives $2m \le \Delta n$.

::: theorem thm:ecol-overfull (Overfull graphs are of class two) {lean="none: needs the chromatic index and a count of color classes; the proof is long"}
Let $G$ be a simple graph. If $G$ has a subgraph $H$ with $\Delta(H) = \Delta(G)$ that is overfull, then $G$ is of class two. In particular every regular graph with an odd number of vertices is of class two.
:::

::: proof
An edge coloring of $G$ with $\Delta(G)$ colors restricts to one of $H$ with $\Delta(H)$ colors. Its color classes are $\Delta(H)$ matchings of $H$, with at most $\lfloor n_H/2 \rfloor$ edges each. They cannot cover more than $\Delta(H) \lfloor n_H/2 \rfloor$ edges, which is fewer than the edges of $H$. For the second claim, an $r$-regular graph with $n$ vertices, $n$ odd, has $rn/2 > r(n-1)/2$ edges, so it is overfull.
:::

@fig:ecol-overfull shows two overfull graphs. The second is not regular.

::: figure fig:ecol-overfull {fig=d3-ecol-overfull width=0.65}
Two overfull graphs with five vertices, so matchings have at most two edges. $K_5$ has $\Delta = 4$ and 10 edges. $K_4$ with one edge subdivided has $\Delta = 3$ and 7 edges.
:::

Many graphs of class two are overfull or contain an overfull subgraph of the same largest degree. The Petersen graph is not overfull: it has $n = 10$, $\Delta = 3$ and $15 = 3 \cdot 5$ edges. A different argument is needed.

## The Petersen graph

Chapter 3 promised that the Petersen graph has no 1-factorization. A cubic graph is of class one if and only if it has a 1-factorization.

::: theorem thm:ecol-petersen-class-two (The Petersen graph is of class two) {lean="none: D1 has the Petersen graph, but a check of all edge colorings with three colors by decide is too slow"}
The Petersen graph $P$ has $\chi'(P) = 4$.
:::

::: proof
Suppose that $P$ has an edge coloring with three colors. Each color class is a matching. Each vertex has degree 3 and meets all three colors, so each class is a perfect matching. The union of two classes is a 2-regular spanning subgraph whose cycles alternate between the two colors, so these cycles are even.

Now take any 2-regular spanning subgraph $Q$ of $P$. It is a union of disjoint cycles with 10 vertices in all. The Petersen graph has no cycle of length 3 or 4, since its girth is 5 (@exr:vcol-petersen-girth). It has no cycle of length 10, since it is not Hamiltonian (@thm:ham-petersen). A cycle of length 6 or more would leave at most 4 vertices for the other cycles, too few. So $Q$ consists of two cycles of length 5, which are odd. This contradicts the first paragraph.
:::

@exr:ecol-petersen-parity gives a second proof by a parity count. The search in `examples/D3/edgecolor` confirms the result: `ChromaticIndex` tries all edge colorings of the 15 edges with three colors and finds none.

## Snarks

A cubic graph with a bridge has no 1-factorization (@prop:fctr-bridge-no-matching), so it is of class two for a dull reason. The cubic graphs of class two without bridges are rare and have a name.

::: definition def:ecol-snark (Snark)
A **snark** is a cubic graph without bridges that is of class two.
:::

::: lean def:ecol-snark
:::

The Petersen graph is the smallest snark. Some authors also ask for girth at least 5 and for more connectivity, to exclude snarks made from smaller ones in obvious ways. J. Petersen found his graph in 1898 for this purpose [@petersen1898]. It showed that a cubic graph without bridges need not have three disjoint perfect matchings, although it has one by his theorem (@thm:match-petersen). For decades few snarks were known. R. Isaacs built infinite families in 1975 [@isaacs1975], and M. Gardner named them in 1976 after the creature of a poem by Lewis Carroll that is hard to find.

By @sec:ecol-tait, the four color theorem says that no snark is planar. Snarks are also hard to recognize.

::: theorem thm:ecol-holyer (Holyer) {lean="none: NP-completeness needs a model of computation and reductions, which Mathlib does not have"}
The problem of deciding whether a cubic graph has an edge coloring with three colors is NP-complete.
:::

I. Holyer proved this in 1981 by a reduction from satisfiability [@holyer1981]. So no algorithm is known that decides the class of a graph in polynomial time, and none exists unless $P = NP$. Vizing's theorem gives a coloring within one of the best, and the Misra-Gries algorithm finds it fast. The last color is the hard one.

::: check chk:ecol-classes
1. Is the wheel $W_5$, with five rim vertices and a hub, of class one or of class two? Is $W_4$?
2. Show that $K_{2n+1}$ minus any $n - 1$ edges is overfull.
3. Is $K_4$ overfull? Of which class is $K_4$, and of which class is $K_4$ with one edge subdivided?
:::
