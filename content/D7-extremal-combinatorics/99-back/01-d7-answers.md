---
title: Answers to the test
---

## Are you ready?

These are the answers to @sec:d7-are-you-ready at the start of the book. After each answer, the brackets name the section of an earlier book that teaches the skill. If you missed a question, read that section, and then do the question again.

1. The number is $\lfloor 9^2/4 \rfloor = 20$. Only $K_{4,5}$ has 20 edges and no triangle. (D3, Sections 8.1 and 8.2.)
2. The parts have the sizes 4, 3 and 3, so the number is $4 \cdot 3 + 4 \cdot 3 + 3 \cdot 3 = 33$. By Turán's theorem no graph on 10 vertices without $K_4$ has more edges, and $T_3(10)$ is the only one with 33. (D3, Section 8.2.)
3. The chromatic numbers are 3, 2 and 3. So $\operatorname{ex}(n, C_7)$ and $\operatorname{ex}(n, K_{2,2,2})$ are both $(1/4 + o(1))n^2$, and $\operatorname{ex}(n, K_{3,3}) = o(n^2)$. (D3, Section 8.6.)
4. Each vertex has $\binom42 = 6$ pairs of neighbors. A pair of vertices is counted at most once, since two common neighbors would give a 4-cycle. So $6n \le \binom n2 = n(n-1)/2$, and this gives $n - 1 \ge 12$. (D3, Section 8.5.)
5. The eigenvalues are 3 and $-3$, each once, and 0 four times. The graph is regular of degree 3 with 6 vertices. The ratio bound is $6 \cdot 3/(3 + 3) = 3$, and each side of $K_{3,3}$ is an independent set of size 3. (D3, Sections 10.5 and 10.6.)
6. $K_{10}$ has 120 triangles, and each of them survives with probability $1/8$. The mean is 15. So some graph on 10 vertices has at most 15 triangles. The empty graph shows this too, and such an argument says more when the graph must also have many edges. (D4, Section 1.2.)
7. By the inequality of Bollobás $h \le \binom{2+3}{2} = 10$. Take the 10 subsets of $\{1, \ldots, 5\}$ of size 2 as the sets $A_i$, and their complements as the sets $B_i$. (D4, Section 1.4.)
8. The mean number of copies is about $n^4p^6/24$. The densest part of $K_4$ is $K_4$, with 6 edges on 4 vertices, so the threshold is $n^{-2/3}$. Since $n^{-1/2}$ is much larger than $n^{-2/3}$, the probability goes to 1. (D4, Section 4.3.)
9. A vertex $v$ is a common neighbor with probability $(d(v)/n)^2$. The mean number is $\sum_v d(v)^2/n^2$. By convexity $\sum_v d(v)^2 \ge n (n/2)^2$, so the mean is at least $n/4$. (D4, Section 6.2.)
10. The inequality of bounded differences gives at most $e^{-2 \cdot 100^2/1000} = e^{-20}$, about $2 \cdot 10^{-9}$. (D4, Section 7.2.)
11. Three different sets form a sunflower with 3 petals if every two of them have the same intersection. The lemma of Erdős and Rado needs more than $2! \cdot 2^2 = 8$ sets, so 9 are enough. The edges of two triangles without a common point are 6 sets without such a sunflower. No three of them are pairwise disjoint, and no three share a point. (D4, Section 12.6.)
12. A vertex of $K_6$ has 5 edges, so at least 3 of them have the same color, say red. If an edge between two of the three other ends is red, there is a red triangle. If not, the three ends form a blue one. In $K_5$ color the edges of a pentagon red and the five diagonals blue. (D1, Section 14.1.)
13. There are 21 pairs, and each triple holds 3 of them, so there are 7 triples. The point 1 lies in 6 pairs, and each triple that contains 1 holds 2 of them, so there are 3 such triples. (D1, Section 1.5.)
14. The determinant of $M$ is 2, so the rank over $\mathbb{Q}$ is 3. Over $\mathbb{F}_2$ the determinant is 0. The first two rows are independent and the third row is their sum, so the rank is 2. The space $\mathbb{F}_2^3$ has dimension 3, so at most 3 of its vectors are independent. (A1, Sections 4.7 and 5.4.)
15. Jensen's inequality for $x^2$ gives $\mathbb{E}[X^2] \ge 25$, and the value is $5 + 25 = 30$. If $X = 0$, then $|X - 5| \ge 5$. So the probability is at most $5/5^2 = 1/5$. (P1, Sections 4.6 and 4.7.)
