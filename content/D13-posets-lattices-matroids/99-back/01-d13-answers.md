---
title: Answers to the test
---

## Are you ready?

These are the answers to @sec:d13-are-you-ready at the start of the book. After each answer, the brackets name the section of an earlier book that teaches the skill. If you missed a question, read that section, and then do the question again.

1. The diagram has 1 at the bottom, 2 and 3 above it, 4 and 6 above 2, with 6 also above 3, and 12 at the top. The longest chains are $1, 2, 4, 12$ and $1, 2, 6, 12$ and $1, 3, 6, 12$. Each has 4 elements and length 3. The largest antichains have 2 elements, and they are $\{2, 3\}$, $\{3, 4\}$ and $\{4, 6\}$. (D2, Section 9.1.)
2. The join is the least common multiple and the meet is the greatest common divisor, so $4 \vee 6 = 12$ and $4 \wedge 6 = 2$. In the subsets, the join is the union and the meet is the intersection. (D2, Section 9.2.)
3. We have $\mu(1, n) = (-1)^k$ when $n$ is a product of $k$ different primes, and $\mu(1, n) = 0$ when a square larger than 1 divides $n$. So $\mu(1, 12) = 0$ and $\mu(1, 6) = 1$. Inversion gives $\varphi(n) = \sum_{d \mid n} \mu(1, d) \, n/d$. For $n = 12$ the divisors 1, 2, 3 and 6 contribute $12 - 6 - 4 + 2 = 4$, so $\varphi(12) = 4$. (D2, Section 9.5.)
4. $\mu(\emptyset, \emptyset) = 1$. A set with one element gets $-1$, and a set with two elements gets $-(1 - 1 - 1) = 1$. Then $\mu(\emptyset, \{1, 2, 3\}) = -(1 - 3 + 3) = -1$. In general $\mu(\emptyset, S) = (-1)^k$ when $S$ has $k$ elements. (D2, Section 9.4.)
5. $\mu(\hat 0, a) = \mu(\hat 0, b) = \mu(\hat 0, c) = -1$. So $\mu(\hat 0, \hat 1) = -(1 - 1 - 1 - 1) = 2$. (D2, Section 9.4.)
6. The chain $\emptyset < \{1, 2, 3\}$ has length 1, so $c_1 = 1$. A chain of length 2 has one set with one or two elements in the middle, so $c_2 = 6$. A chain of length 3 is a maximal chain, one for each order of the three elements, so $c_3 = 6$. Then $-1 + 6 - 6 = -1$, the value of Question 4. This is Philip Hall's theorem. (D2, Section 9.6.)
7. The vertices $a$, $b$ and $c$ have only the neighbours 1 and 2, so Hall's condition fails for $\{a, b, c\}$, and a matching covers at most two of them. The matching $a1$, $b2$, $d3$ has 3 edges, and it is a largest one. The set $\{1, 2, d\}$ meets every edge, so it is a smallest vertex cover. Both have 3 elements, as Kőnig's theorem says. (D1, Sections 12.2 and 12.3.)
8. The cycle $C_5$ needs 3 colors, since it is an odd cycle, and its largest clique has 2 vertices. So $C_5$ is not perfect. The path with 4 vertices is bipartite, and so is each of its induced subgraphs. Each such subgraph with an edge has chromatic number 2 and a largest clique of 2 vertices, and without an edge both numbers are at most 1. So the path is perfect. (D3, Section 5.7.)
9. Delete an edge to get a path with 4 vertices, with $t(t-1)^3$ colorings. Contract it to get a triangle, with $t(t-1)(t-2)$ colorings. So $P(C_4, t) = t(t-1)^3 - t(t-1)(t-2) = t^4 - 4t^3 + 6t^2 - 3t$. Then $P(C_4, 2) = 2$ and $P(C_4, 3) = 18$. (D3, Section 5.6.)
10. There are $2^4 = 16$ orientations. Only the two orientations around the cycle have a directed cycle, so 14 are acyclic. Also $P(C_4, -1) = 1 + 4 + 6 + 3 = 14$. This is Stanley's theorem: $(-1)^n P(G, -1)$ counts the acyclic orientations of a graph with $n$ vertices. (D3, Section 5.6.)
11. Euler's formula gives $8 - 12 + f = 2$, so $f = 6$. The dual has one vertex in each of the 6 faces, and one edge across each of the 12 edges of the cube. Each face of the cube meets four others, and each vertex of the cube lies on three faces. So the dual is the octahedron, with 6 vertices, 12 edges and 8 triangular faces. (D3, Section 12.1.)
12. The expansion by the first row gives $1 \cdot (1 - 0) - 1 \cdot (0 - 1) + 0 = 2$. So $A$ has rank 3 over the real numbers. Over $\mathbb{F}_2$ the determinant is 0, and the first two rows add up to the third, so the rank is 2. (A1, Sections 4.7 and 7.5.)
13. A subspace of dimension 1 is spanned by one of the 7 vectors that are not 0, so there are 7. A subspace of dimension 2 is the kernel of one of the 7 maps $v \mapsto a \cdot v$ with $a \neq 0$, so there are 7 again. The Gaussian binomial $\binom{3}{1}_2 = \binom{3}{2}_2 = 7$ gives the same numbers. (D2, Section 4.4.)
14. The three lines meet only in the origin, and each line has $p$ points. So they cover $3(p - 1) + 1$ points, and $p^2 - 3p + 2 = (p - 1)(p - 2)$ points are left. For $p = 5$ this is 12. (A1, Section 4.7.)
15. The map is onto, so its image has dimension 1, and the rank-nullity theorem gives a kernel of dimension $3 - 1 = 2$. It has $3^2 = 9$ vectors. (A1, Section 6.3.)
