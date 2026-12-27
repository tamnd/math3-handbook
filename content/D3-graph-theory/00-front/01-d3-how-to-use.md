---
title: How to use this book
---

The Petersen graph has 10 vertices and 15 edges, and every vertex has three neighbours. It has no cycle through all its vertices, it needs four colors on its edges, and it cannot be drawn in the plane without crossings. Each of these three facts has a short proof, and each one is the first case of a theorem in this book. D1 Discrete Mathematics taught you graphs, trees, matchings, colorings and plane graphs. It stated some of the main theorems of the subject without proof. This book proves them, and it goes on to connectivity, colorings with lists, extremal graphs, directed graphs and the eigenvalues of graphs. It ends with Kuratowski's theorem: a graph is planar if and only if it contains no subdivision of $K_5$ or $K_{3,3}$. @fig:d3-chapter-graph shows the twelve chapters and how they depend on each other.

::: figure fig:d3-chapter-graph {fig=d3-front-chapter-graph width=0.95}
The twelve chapters of this book with short titles, colored by part. An arrow from one chapter to another says that the second chapter uses the first directly. The middle row holds the chapters on connectivity, matchings and colorings, which lead to Kuratowski's theorem in Chapter 12. The upper row leads from Hamiltonian cycles and directed graphs to the matrices of a graph.
:::

## Why read it

Graphs model networks of roads, computers, molecules, people and tasks. A question about a network is often a question about a graph. How many links can fail before the network falls apart? How do we pair the nodes, schedule tasks that conflict, or draw the network without crossings? The theorems of this book answer such questions exactly, and many of their proofs are also algorithms. The book prepares you for D4 Probabilistic Method, D7 Extremal Combinatorics, D10 Structural Graph Theory and D12 Algorithms. It also prepares you for D13 Posets, Lattices and Matroids, D22 Spectral Graph Theory and Expanders, and C7 Combinatorial Optimization.

D1 states five theorems without a proof, and this book proves all of them. They are Tutte's theorem on perfect matchings (Chapter 2), Brooks's theorem (Chapter 5), Vizing's theorem (Chapter 6), the matrix-tree theorem (Chapter 10) and Kuratowski's theorem (Chapter 12).

When you finish the book, you can:

- find the blocks and the cut vertices of a graph, build an ear decomposition of a 2-connected graph, and prove Menger's theorem in its vertex and edge forms;
- prove Tutte's theorem and the Tutte-Berge formula, find the Gallai-Edmonds decomposition of a graph, and run Edmonds' blossom algorithm by hand;
- prove Petersen's theorems on 1-factors and 2-factors, and test a graph for an $f$-factor by Tutte's reduction;
- prove that a graph has a Hamiltonian cycle by the conditions of Ore, Bondy and Chvátal, and Chvátal and Erdős, and prove that a graph has none by toughness or by Grinberg's formula;
- prove Brooks's theorem, build graphs with no triangle and a large chromatic number, and use the structure of critical graphs;
- prove Kőnig's and Vizing's theorems on edge colorings, and color the edges of a graph with $\Delta + 1$ colors by the Misra-Gries algorithm;
- prove that every planar graph can be colored from any lists of five colors, and that the edges of a bipartite graph can be colored from any lists of $\Delta$ colors;
- prove Mantel's and Turán's theorems in four ways, and bound the number of edges of a graph with no 4-cycle;
- work with directed graphs, strong components and tournaments, and prove the theorems of Rédei, Camion, Landau and Gallai and Roy;
- count spanning trees by a determinant, test for a perfect matching by a random determinant, and bound the chromatic number and the independence number by eigenvalues;
- compute the eigenvalues of a strongly regular graph from its parameters, and prove the Hoffman-Singleton theorem and the friendship theorem;
- prove Kuratowski's theorem, test a graph for planarity, draw a 3-connected planar graph with convex faces, and prove Heawood's bound for graphs on other surfaces.

## Who this book is for

The book is for students in the second year of university who have finished D1 Discrete Mathematics and A1 Linear Algebra. It is also for adults who learn on their own and want the graph theory that computer science, operations research and combinatorics use. Olympiad students who have finished D11 Olympiad Combinatorics find the theory behind its graph problems here.

You need Chapters 9 to 13 of D1. They teach graphs and degrees, walks and connectivity, Eulerian and Hamiltonian cycles, trees, matchings, colorings and plane graphs. You need Section 15.4 and Section 15.7 of D1 for expectation and the probabilistic method, which Chapter 5 and Chapter 10 use once each. You need Chapters 3, 7, 8 and 12 and Section 9.3 of A1: matrices and walks, determinants, eigenvalues, the spectral theorem for symmetric matrices and the Laplacian of a graph. Chapters 10 and 11 use them, and the rest of the book needs only Section 3.8. You need F1 Proofs for proofs by induction and by contradiction, and for congruences. This book does not teach these topics again. Each chapter starts with a short paragraph that recalls the results of D1 and A1 that it uses, with a reference, and then goes on.

Take the test @sec:d3-are-you-ready first. It takes about 45 minutes. Each answer names the section of D1 or A1 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section starts with a picture of a small graph, and then gives definitions, theorems with full proofs, and more examples. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Many sections give an algorithm, with a program in the language Go. The programs are in the folder `examples/D3` of the source of the book, with tests that check them. They find blocks, disjoint paths, maximum matchings, factors, Hamiltonian cycles, colorings of vertices and edges, strong components, the number of spanning trees, eigenvalues and plane drawings. They use the graph type of `examples/D1/graphs`.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers and classic books. Every exercise has a solution or a hint at the end of its chapter.

Boxes with the name "In Lean" stand after many statements of this book. Such a box gives the name of the statement in Lean and the statement as Lean reads it, and you can skip it. Many theorems of the book are also proved in Lean, a computer program that checks every step of a proof, in the Lean library of the series. F1 teaches how to read Lean, from Section 1.6 on. Chapter 12 of this book ends with the four color theorem, whose proof was checked by such a program.

## How to read

Draw the graph. Before you read a proof, draw a small example of the theorem, with five to ten vertices, and test the statement on it. Then draw a graph that fails one hypothesis of the theorem, and see where the statement breaks. Most figures of the book are such examples, and the Petersen graph, $K_5$, $K_{3,3}$ and the cube appear many times.

Before you read a proof, try to find the idea yourself for a few minutes. Many proofs in this book take an extreme object (a longest path, a largest matching, a graph with the most edges) and show that it has the property. After you read a proof, close the book and write it again in your own words.

A computer is useful to test a conjecture on all small graphs. The Go programs of the book do this for most theorems in it. Do the small cases by hand first.

## Notation

The book uses the notation of D1. A graph $G$ has the vertex set $V(G)$ and the edge set $E(G)$, with $n$ vertices and $m$ edges. The edge with the ends $u$ and $v$ is $uv$. The degree of a vertex $v$ is $\deg(v)$, and $\delta(G)$ and $\Delta(G)$ are the smallest and the largest degree. The numbers $\omega(G)$, $\alpha(G)$, $\chi(G)$ and $\chi'(G)$ are the clique number, the independence number, the chromatic number and the chromatic index, and $\nu(G)$ is the size of a largest matching. For a set $S$ of vertices, $G - S$ is the graph without them and $G[S]$ is the subgraph that they induce. The number of odd components of a graph $H$ is $\operatorname{odd}(H)$.

The new symbols are these. Chapter 1 writes $\kappa(G)$ and $\kappa'(G)$ for the connectivity and the edge connectivity, $G/e$ for a contraction, and $\deg^+(v)$ and $\deg^-(v)$ for the out-degree and the in-degree of a vertex of a directed graph. Chapter 4 writes $t(G)$ for the toughness. Chapter 5 writes $P(G, k)$ for the chromatic polynomial, and Chapter 7 writes $\operatorname{ch}(G)$ and $\operatorname{ch}'(G)$ for the choice number and the list chromatic index. Chapter 8 writes $\operatorname{ex}(n, H)$ for the extremal number and $T_r(n)$ for the Turán graph with $t_r(n)$ edges. Chapter 10 uses the matrices of A1: $A$ for the adjacency matrix, $D$ for the diagonal matrix of the degrees, $L = D - A$ for the Laplacian and $B$ for the incidence matrix of an orientation. It writes $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_n$ for the eigenvalues of $A$, $0 = \mu_1 \le \mu_2 \le \dots \le \mu_n$ for those of $L$, and $\tau(G)$ for the number of spanning trees. Chapter 11 writes $(n, k, a, c)$ for the parameters of a strongly regular graph. A reference such as "D1, Section 12.2" points to a section of D1.

## The five parts

Part I, Chapters 1 to 3, studies connectivity and matchings: blocks and ear decompositions, Menger's theorem, Tutte's theorem with the Gallai-Edmonds decomposition and the blossom algorithm, and the factors of a graph. Part II, Chapters 4 to 7, studies cycles and colorings: Hamiltonian cycles, colorings of vertices and of edges, and colorings from lists. Part III, Chapters 8 and 9, studies the largest graphs without a given subgraph, and directed graphs with tournaments. Part IV, Chapters 10 and 11, reads facts about a graph from its matrices and their eigenvalues, and studies strongly regular graphs. Part V, Chapter 12, proves Kuratowski's theorem, tests planarity, studies graphs on other surfaces, and ends with the four color theorem and its formal proof.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books.

- The core path, for one semester: Chapters 1, 2, 4, 5, 6 and 12, with Sections 8.1 and 8.2 and Sections 10.1 and 10.2.
- The structural path, toward D10 Structural Graph Theory: Chapters 1 to 5 and 12.
- The coloring path: Sections 1.1 to 1.4, then Chapters 5, 6, 7 and 12.
- The extremal path, toward D4 Probabilistic Method and D7 Extremal Combinatorics: Section 1.7, then Chapters 5, 8 and 10.
- The algebraic path, toward D22 Spectral Graph Theory and Expanders and D6 Algebraic Combinatorics: Section 1.1, Sections 2.1 to 2.3 and Sections 9.1 and 9.2, then Chapters 10 and 11.
- The algorithms path, toward D12 Algorithms and C7 Combinatorial Optimization: Chapters 1, 2, 6 and 9, with Sections 4.6, 10.2, 10.4 and 12.5 and the Go programs.
- The olympiad path, after D11 Olympiad Combinatorics: Sections 1.1 to 1.3 and Sections 3.1 to 3.3, then Chapters 4, 8 and 9.
