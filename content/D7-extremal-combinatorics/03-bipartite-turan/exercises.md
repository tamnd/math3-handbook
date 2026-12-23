---
title: Exercises
---

::: exercise exr:zara-four {level=1}
1. Write down a matrix with 4 rows, 4 columns, 9 ones and no rectangle.
2. Show that the columns of each such matrix have 3, 2, 2, 2 ones in some order.
3. Show that all such matrices are equal up to the order of the rows and of the columns.
:::

::: exercise exr:zara-thirteen {level=1}
1. Which upper bound does @thm:zara-kst-matrix give for $z(13, 13; 2, 2)$? Compare it with the bound of @thm:zara-reiman.
2. Which upper bound does @thm:zara-kst-matrix give for $z(13, 13; 3, 3)$?
:::

::: exercise exr:zara-squares-seven {level=1}
1. List the nonzero squares and the nonresidues modulo 7.
2. In the field $\mathbb{F}_7[\sqrt 3]$ with 49 elements compute $(2 + \sqrt 3)(1 + 2 \sqrt 3)$ and the inverse of $2 + \sqrt 3$. Check the product with the norm.
3. Suppose that we take $d = 2$ in the construction of @sec:zara-norm-graph for $p = 7$. Find two elements that are not zero and have the product zero.
:::

::: exercise exr:zara-norm-nine {level=1}
Work in $\mathbb{F}_3[\sqrt 2]$.

1. Compute the norm and the inverse of $1 + 2 \sqrt 2$.
2. Compute the powers of $1 + \sqrt 2$ up to the eighth. Which elements occur?
:::

::: exercise exr:zara-six {level=2}
Prove that $z(6, 6; 2, 2) = 16$. For the lower bound delete a point and a line from the Fano plane.
:::

::: exercise exr:zara-order-three {level=2}
1. Prove that in a projective plane of order $q$ each point is on exactly $q + 1$ lines, and that two different lines meet in exactly one point.
2. Take the points $0, 1, \dots, 12$, and for each $i$ the set $\{i, i + 1, i + 3, i + 9\}$, with numbers modulo 13. Prove that the 13 sets are the lines of a projective plane of order 3. How many ones has its incidence matrix?
3. Deduce that $z(12, 12; 2, 2) \ge 45$.
:::

::: exercise exr:zara-k23 {level=2}
1. Let $G$ be a $K_{2,3}$-free graph with $n \ge 1$ vertices. Count the pairs of neighbors of each vertex, and prove that $e(G) \le \frac{n}{4} \left( 1 + \sqrt{8n - 7} \right)$.
2. The rook's graph has the 16 cells of a 4 by 4 board as vertices. Two cells are adjacent if they are in the same row or in the same column. Show that this graph and $K_4$ reach the bound.
:::

::: exercise exr:zara-paths {level=2}
Let $k \ge 1$. Prove that a graph with $n$ vertices and no path with $k$ edges has at most $\frac{(k - 1) n}{2}$ edges. Show that equality holds for some graph if $k$ divides $n$. Use induction on $n$, and in a connected graph with large degrees close a longest path to a cycle.
:::

::: exercise exr:zara-trees {level=2}
Let $T$ be a tree with $k \ge 2$ edges.

1. Prove that every graph in which each vertex has degree at least $k$ contains $T$.
2. Deduce that $\operatorname{ex}(n, T) < (k - 1) n$ for every $n \ge 1$.
3. Show that degree at least $k - 1$ is not enough in part 1.
:::

::: exercise exr:zara-loops {level=2}
Let $p$ be an odd prime. We say that a vertex $(A, a)$ of the norm graph has a loop if $N(A + A) = a^2$.

1. Show that exactly $p^2 - 1$ vertices have a loop.
2. Deduce that the norm graph has $\frac{1}{2} (p^2 - 1)(p^3 - p^2 - 1)$ edges. Check the numbers for $p = 3$ and $p = 7$ in @ex:zara-norm-three.
:::

::: exercise exr:zara-eight-cycle {level=2}
Let $k \ge 2$ and let $p$ be a prime.

1. Let $z \ne w$ be in $\mathbb{F}_p$, and let $s, t \in \mathbb{F}_p$ be different from 0. Show that $0$, $t \, \gamma(z)$, $t \, \gamma(z) + s \, \gamma(w)$ and $s \, \gamma(w)$ are the points of a cycle $C_8$ in $W_k(p)$.
2. Let $k \ge 4$. Show that every $C_8$ in $W_k(p)$ comes from such a parallelogram with one corner at any point $x$ in place of 0. Deduce that $W_k(p)$ has exactly $\frac{1}{8} p^{k+1} (p - 1)^3$ cycles of length 8.
:::

::: exercise exr:zara-rhombus {level=2}
1. Show that a 4-cycle in a unit distance graph is always a rhombus: its four points $a, b, c, d$, in this order, satisfy $a + c = b + d$.
2. Let $v_1, \dots, v_k$ be vectors of length 1 in the plane such that the $2^k$ sums $\sum_{i \in S} v_i$ with $S \subseteq \{1, \dots, k\}$ are different. Why do such vectors exist? Show that the $n = 2^k$ sums have at least $\frac{1}{2} n \log_2 n$ pairs at distance 1.
:::

::: exercise exr:zara-forest {level=3}
Let $H$ be a forest with $h$ vertices and at least two edges.

1. Prove that $\lfloor n/2 \rfloor \le \operatorname{ex}(n, H) < (h - 2) n$ for every $n \ge 1$.
2. Let $s \ge 2$, and let $H$ consist of $s$ disjoint edges. Prove that $\operatorname{ex}(n, H)/n \to s - 1$ as $n \to \infty$.
3. Let $H$ be a star with $s \ge 2$ edges. Find the limit of $\operatorname{ex}(n, H)/n$, and compare it with part 2.
:::

::: exercise exr:zara-unit-four-thirds {level=3}
1. Let $P$ be a set of $n$ points in the plane with $U$ pairs at distance 1. Draw the circle with radius 1 around each point of $P$. Follow @exr:altr-unit-circles, but keep all constants. Show that a graph with $n$ vertices, at least $U - n$ edges and crossing number at most $n^2$ exists.
2. Deduce from @thm:altr-crossing-lemma that $U \le 5 n^{4/3}$.
3. In $\mathbb{R}^4$ take points $\frac{1}{\sqrt 2} (\cos \alpha, \sin \alpha, 0, 0)$ and $\frac{1}{\sqrt 2} (0, 0, \cos \beta, \sin \beta)$. Show that for each $n \ge 1$ some $n$ points of $\mathbb{R}^4$ have at least $\lfloor n^2/4 \rfloor$ pairs at distance 1.
:::

::: exercise exr:zara-theta {level=3}
Prove that $\operatorname{ex}(n, \theta_{3,3}) < 30 \, n^{4/3}$ for every $n \ge 1$. Follow the proof of @thm:zara-bondy-simonovits with levels $V_0 = \{x\}$, $V_1$, $V_2$, $V_3$ in a bipartite graph $G'$ without $\theta_{3,3}$ whose degrees are all larger than $\delta = 15 \, n^{1/3}$.

1. Show that there are fewer than $3 (\lvert V_1 \rvert + \lvert V_2 \rvert)$ edges between $V_1$ and $V_2$. Look for a theta graph with one end $x$.
2. Give each vertex of $V_2$ one neighbor in $V_1$ as its parent. Show that the neighbors in $V_2$ of a vertex of $V_3$ have at most two different parents.
3. Show that there are fewer than $6 (\lvert V_2 \rvert + \lvert V_3 \rvert)$ edges between $V_2$ and $V_3$.
4. Finish the proof.
:::

::: exercise exr:zara-girth-deletion {level=3}
Let $k \ge 2$.

1. Let $0 < b < 1$ and $p = n^{b - 1}$. Compare the mean number of edges of $G(n, p)$ with the mean number of its cycles of length $2k$ as $n \to \infty$. For which $b$ is the second number smaller than the first one for large $n$? Explain why the method that gives @eq:zara-deletion cannot give a graph with girth larger than $2k$ and a constant times $n^{1 + 1/k}$ edges.
2. Prove that a graph with $n \ge 1$ vertices and girth larger than $2k$ has fewer than $n^{1 + 1/k} + n$ edges.
:::

::: exercise exr:zara-equality-graph {level=4 source=furedi1996a}
Reiman's bound for a graph $G$ with $n$ vertices and no $C_4$ is $e(G) \le \frac{n}{4} (1 + \sqrt{4n - 3})$.

1. Suppose that equality holds. Show that every two vertices of $G$ have exactly one common neighbor, and that all degrees are equal.
2. Deduce from @thm:srg-friendship that $n = 3$ and $G = K_3$.
3. Let $q \ge 2$ be a whole number that is not a square, and let $M$ be a symmetric incidence matrix of a projective plane of order $q$. Compute $M^2$, and use the trace to show that $M$ has exactly $q + 1$ ones on its diagonal.
4. Which graph on $q^2 + q + 1$ vertices without $C_4$ does $M$ give, and how many edges has it?
:::

::: exercise exr:zara-triples {level=2 compute=true}
Write a program that builds the norm graph for $p = 5$, and count its triples of vertices by the number of their common neighbors. Check the result with a count of the pairs of a vertex and three of its neighbors. Then replace the condition $N(A + B) = ab$ by $N(A - B) = ab$. Which numbers change?
:::

::: exercise exr:zara-lean {level=2 lean=true}
1. Prove in Lean that a 3 by 3 matrix with entries 0 and 1 and without a rectangle has at most 6 ones. Show that 6 is possible.
2. On paper: the proof of part 1 adds up the condition over all rectangles. What does the same sum give for matrices with $n$ rows and $n$ columns? Is it a good bound?
:::

## Talk about it

1. A friend says: "The bound for the 7 by 7 table counts pairs, so the best table must be a geometry." Which part of this is right for $n = 7$, and what goes wrong for $n = 8$?
2. The norm graph and the graph $W_k(p)$ both use a prime $p$. In each of the two proofs, where do we use that every nonzero number modulo $p$ has an inverse?
3. The proof of the bound for even cycles looks at the levels from one vertex. Explain with a drawing why short cycles are the difficulty, and how one long cycle with a chord removes it.
4. Claims about old conjectures now sometimes appear as preprints before a referee has read them. How would you use such a claim in your own work?
