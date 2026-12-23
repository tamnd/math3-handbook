---
title: Counting and removal lemmas
---

Take $n$ points and choose triples of them, such that no 6 of the points contain 3 of the chosen triples. How many triples can you choose? On 6 points you can choose 2, and on 9 points you can choose 6. @fig:rmvl-opening shows a system of 36 triples on 27 points, with four of them as thick lines.

::: figure fig:rmvl-opening {fig=d7-rmvl-opening width=0.8}
A system of 36 triples on 27 points. The points stand in three columns, and each column has the residues 0 to 8 modulo 9. For each residue $x$ and each $a$ in the set $\{1, 2, 4, 5\}$ there is one triple: $x$ in the first column, $x + a$ in the second, $x + 2a$ in the third. The picture shows the four triples with $x = 0$ as thick lines, and the other 32 as thin lines.
:::

The condition looks weak, since it speaks only of 6 points at a time. So one can hope for a system with $\frac{n^2}{1000}$ triples for each large $n$. There is none. The number of triples is smaller than every fixed part of $n^2$ when $n$ is large. On the other side, it can be larger than $n^{1.99}$. No short count can prove an upper bound of this strange kind.

The proof goes through a graph in which each edge lies in exactly one triangle. Such a graph has few triangles. The triangle removal lemma says that few triangles can be destroyed by the deletion of few edges. This sounds like nothing, but it is a deep statement: "few triangles" means a small part of $n^3$, and this can be far more than the number of all edges. The proof uses Szemerédi's regularity lemma from Chapter 4.

In the same way the chapter proves that a dense set of whole numbers contains three terms in arithmetic progression. It also proves the theorem of Erdős and Stone again, it finds $\operatorname{ex}(n, C_5)$ exactly for large $n$, and it tests a huge graph with a fixed number of questions.

## Goals

After this chapter you can:

- count triangles, and copies of any fixed graph, in regular pairs;
- prove the triangle removal lemma and the removal lemma for each graph $H$;
- pass between systems of triples, sets without progressions, and graphs in which each edge is in one triangle;
- prove that dense subsets of the grid contain corners, and deduce Roth's theorem;
- prove the stability theorem for each forbidden graph;
- decide whether a graph has a critical edge, and find its extremal number for large $n$;
- design a test for a property of graphs that looks at a constant number of vertices, and find its chance of error;
- compute largest sets without progressions and without corners in small cases.

## Prerequisites

From Chapter 4 you need the [[edge-density|edge density]] $d(A, B)$, [[epsilon-regular-pair|regular pairs]] (@def:szrl-regular-pair, @lem:szrl-degrees) and the [[szemeredi-regularity-lemma|regularity lemma]] with equal parts (@thm:szrl-equitable). You also need the [[reduced-graph|reduced graph]] (@prop:szrl-cleaning). From Chapter 1 you need the [[turan-stability-theorem|stability theorem]] for cliques (@thm:tstb-stability). From Chapter 2 you need blow-ups (@def:esst-blowup) and the theorem on complete $k$-partite hypergraphs (@cor:esst-partite-zero). From D3 you need Turán's theorem (@thm:tur-turan) and the [[turan-graph|Turán graph]] $T_r(n)$ with its $t_r(n)$ edges (@prop:tur-edge-count). From D4 we use the inequality of bounded differences (@thm:expo-bounded-differences), in one place.

As before all graphs are finite, with no loops and no multiple edges. A graph is $H$-free if it has no subgraph isomorphic to $H$, induced or not. A *copy* of $H$ in $G$ is a subgraph of $G$ that is isomorphic to $H$. The numbers of vertices and edges of $H$ are $v(H)$ and $e(H)$.
