---
title: Are you ready?
---

This test checks the skills that this book uses from D1 Discrete Mathematics, D2 Combinatorics, D3 Graph Theory and A1 Linear Algebra. It has 15 questions. Do them with a pencil, and draw a picture for each poset and each graph. Most people need about 60 minutes. The answers are at the back of the book, in @sec:d13-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1 and 2 are needed from Chapter 1 on, and Questions 3 to 6 from Chapter 6 on. Questions 7 and 8 are needed in Sections 1.6 and 1.8. Questions 9, 10 and 11 are needed from Chapter 9 on. Questions 13 and 15 are needed from Section 4.4 on. Questions 12 and 14 are needed in Parts III and IV, from Chapter 8 on.

## Posets and Möbius functions

In Questions 1 to 4, $D_{12}$ is the set of the divisors of 12, ordered by divisibility.

1. Draw the Hasse diagram of $D_{12}$. Find all longest chains. How many elements does a longest chain have, and what is its length? Find all antichains with the largest number of elements.
2. In the lattice $D_{12}$, compute $4 \vee 6$ and $4 \wedge 6$. In the lattice of the subsets of $\{1, 2, 3\}$, what are the join and the meet of two subsets?
3. Compute $\mu(1, 12)$ and $\mu(1, 6)$ in $D_{12}$. State the rule for $\mu(1, n)$ in the divisors of $n$. Then use Möbius inversion to find Euler's function $\varphi(12)$ from the identity $\sum_{d \mid n} \varphi(d) = n$.
4. Compute $\mu(\emptyset, \{1, 2, 3\})$ in the subsets of $\{1, 2, 3\}$ from the definition by recursion. What is $\mu(\emptyset, S)$ for a set $S$ with $k$ elements?
5. The diamond $M_3$ has a least element $\hat 0$, three elements $a, b, c$ that are pairwise incomparable, and a greatest element $\hat 1$. Compute $\mu(\hat 0, \hat 1)$.
6. In the subsets of $\{1, 2, 3\}$, count the chains from $\emptyset$ to $\{1, 2, 3\}$ by their length $i$, where a chain of length $i$ has $i + 1$ elements. Call the counts $c_1, c_2, c_3$. Check that $\sum_i (-1)^i c_i$ is the value of Question 4. Which theorem says this?

## Graphs

7. A bipartite graph has the vertices $a, b, c, d$ on the left and $1, 2, 3, 4$ on the right. The vertex $a$ is joined to 1, the vertices $b$ and $c$ to 1 and 2, and $d$ to 2, 3 and 4. Find a largest matching and a smallest vertex cover. Find a set of left vertices that shows with Hall's condition that no matching covers the left side.
8. Find the chromatic number and the largest clique of the cycle $C_5$. Is $C_5$ a perfect graph? Is the path with 4 vertices perfect?
9. Compute the chromatic polynomial $P(C_4, t)$ of the cycle with 4 vertices by deletion and contraction. Find $P(C_4, 2)$ and $P(C_4, 3)$.
10. Count the acyclic orientations of $C_4$, and compare the count with $P(C_4, -1)$. Which theorem explains the result?
11. The cube $Q_3$ is a plane graph with 8 vertices and 12 edges. How many faces does it have? Describe its dual graph, with its numbers of vertices, edges and faces.

## Rank and finite fields

12. Let $A$ be the matrix with the rows $(1, 1, 0)$, $(0, 1, 1)$ and $(1, 0, 1)$. Compute its determinant. Find its rank over the real numbers and over $\mathbb{F}_2$.
13. How many subspaces of dimension 1 does $\mathbb{F}_2^3$ have, and how many of dimension 2?
14. How many points $(x, y)$ of $\mathbb{F}_p^2$ lie on none of the three lines $x = 0$, $y = 0$ and $x = y$? Give a formula in $p$ and the value for $p = 5$.
15. Over $\mathbb{F}_3$, find the dimension of the kernel of the map $(x, y, z) \mapsto x + y + z$ from $\mathbb{F}_3^3$ to $\mathbb{F}_3$, and the number of vectors in it.
