---
title: Summary
---

- In a finite acyclic directed graph with weights on the edges, $m(u, v)$ is the sum of the weights of the paths from $u$ to $v$. For sources $a_i$ and sinks $b_j$ the path matrix is $M = \bigl(m(a_i, b_j)\bigr)$.
- One pass over the vertices in a topological order computes $m(a, v)$ for all $v$. Fraction-free elimination computes $\det M$ over the integers with exact divisions.
- A path family is a permutation $\sigma$ with a path from each $a_i$ to $b_{\sigma(i)}$. Its sign is $\operatorname{sgn} \sigma$, and $\det M$ is the signed sum of all path families.
- The Lindström-Gessel-Viennot lemma: $\det M$ is the signed sum of the nonintersecting path families. The tail swap at the first meeting point is a sign-reversing involution on the other families.
- For lattice paths with sources and sinks in southeast order, two paths that must cross must meet. So only $\sigma = \mathrm{id}$ survives, and $\det M$ counts the families that do not meet.
- For two paths this gives $\binom{n}{k}^2 - \binom{n}{k-1}\binom{n}{k+1}$ as a count of pairs, so the rows of the Pascal triangle are log-concave.
- Plane partitions in an $a \times b \times c$ box, lozenge tilings of the hexagon $H(a, b, c)$ and families of $a$ paths that do not meet are three pictures of one object. Their number is $\det\bigl(\binom{b+c}{b-i+j}\bigr)$, and MacMahon's formula gives it as a product.
- The Hankel determinants $\det(C_{i+j})$ and $\det(C_{i+j+1})$ of the Catalan numbers are 1, because the only family of Dyck paths that do not meet is the family of tents. The same holds for the Motzkin numbers with shift 0.
- The semistandard tableaux of shape $\lambda$ with entries at most $n$ are the families of paths, one for each row, that do not meet. Their number is $\det\bigl(\binom{\lambda_j - j + i + n - 1}{n - 1}\bigr)$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{PP}(a, b, c)$ | the number of plane partitions in a box | @sec:lgv-plane-partitions |
