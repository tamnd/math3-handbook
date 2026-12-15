---
title: Are you ready?
---

This test checks the skills that this book uses from D1 Discrete Mathematics and A1 Linear Algebra. It has 15 questions. Do them with a pencil and no computer. Most people need about 45 minutes. The answers are at the back of the book, in @sec:d3-answers, and each answer names the section of D1 or A1 that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1 to 5 are needed from Chapter 1 on. Questions 6 to 8 are needed for Chapters 2, 3 and 6. Questions 9 to 11 are needed for Chapters 5, 6, 7 and 12. Question 12 is needed for Sections 5.4 and 10.4, and questions 13 to 15 for Chapters 10 and 11.

## Graphs

1. Prove that no graph has 9 vertices that all have degree 3. How many edges does a graph with 8 vertices of degree 3 have?
2. Is the cube graph $Q_3$ bipartite? Is the Petersen graph bipartite? Give a proof for each answer.
3. The graph $G$ has the vertices $1, \dots, 6$ and the edges $12$, $13$, $23$, $34$, $45$, $46$ and $56$. Which edges of $G$ are bridges? State the test of D1 for a bridge in terms of cycles.
4. How many edges does a tree with 10 vertices have? A tree has only vertices of degree 1 and degree 3, and four of its vertices have degree 3. How many leaves does it have?
5. Which of the graphs $K_4$, $K_5$ and $K_{2,4}$ have an Eulerian circuit? State the theorem that you use.

## Matchings

6. State Hall's theorem. In the bipartite graph with the parts $\{a, b, c, d\}$ and $\{1, 2, 3, 4\}$, the vertices $a$, $b$ and $c$ are adjacent to 1 and 2 only, and $d$ is adjacent to 3 and 4. Is there a matching that covers $a$, $b$, $c$ and $d$? Name the set that Hall's condition fails on, if there is one.
7. The path $P$ has the vertices $1, \dots, 6$ in order, and $M = \{23, 45\}$ is a matching of $P$. Find an augmenting path for $M$ and the larger matching that it gives. State Berge's theorem.
8. State Kőnig's theorem. Find a largest matching and a smallest vertex cover of $K_{2,3}$.

## Colorings and plane graphs

9. Explain why the greedy algorithm colors every graph with at most $\Delta(G) + 1$ colors. Find $\chi(C_5)$ and $\chi$ of the Petersen graph.
10. A connected plane graph has 10 vertices and 15 edges. How many faces does it have? Prove that a planar simple graph with $n \ge 3$ vertices has at most $3n - 6$ edges, and deduce that $K_5$ is not planar.
11. Color the edges of $K_4$ with three colors so that edges with a common end get different colors. Why does $K_3$ need three colors on its edges?

## Probability

12. Each vertex of a graph with $m$ edges is colored red or blue at random, each with probability $1/2$, independently of the other vertices. What is the expected number of edges whose ends get different colors? Deduce that every graph has a cut with at least $m/2$ edges.

## Linear algebra

13. Compute the determinant of $\begin{bmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{bmatrix}$ by a cofactor expansion along the first row.
14. Let $A$ be the adjacency matrix of $K_3$. Compute $A^2$ and $A^3$. How many closed walks of length 3 start at a given vertex? How does the trace of $A^3$ count the triangles of a graph?
15. Write the Laplacian $L = D - A$ of the path with the vertices 1, 2 and 3 and the edges $12$ and $23$. Show that $(1, 1, 1)$, $(1, 0, -1)$ and $(1, -2, 1)$ are eigenvectors of $L$, and find the eigenvalues. How many eigenvalues are 0, and what does that number count?
