---
title: Summary
---

- The Smith normal form is found by row and column moves and checked by minors, over $\mathbb{Z}$ and over $F[x]$, with the matrices $P$ and $Q$ recorded (@sec:pidm-by-hand).
- A list of relations among generators is a matrix, and its Smith normal form gives the abelian group. The groups of order $n$ match the partitions of the exponents of $n$, so there are six of order $360$ (@prop:pidm-count-360).
- Row moves are enough to bring an integer matrix to its Hermite normal form, which depends only on the subgroup spanned by the rows (@def:pidm-hermite-form, @thm:pidm-hermite). The Smith normal form solves $Ax = b$ in integers and gives a basis of the solutions of $Ax = 0$ (@thm:pidm-integer-systems).
- The critical group of a connected graph is the cokernel $\mathbb{Z}^{n-1}/L_q\mathbb{Z}^{n-1}$ of its reduced Laplacian, and its order is the determinant of the reduced Laplacian (@def:pidm-critical-group, @thm:pidm-critical-order). $K(C_n) \cong \mathbb{Z}/n$ and $K(K_n) \cong (\mathbb{Z}/n)^{n-2}$. Chip firing stabilizes, and each class holds one recurrent configuration (@prop:pidm-stabilize, @thm:pidm-recurrent-group).
- The Smith normal form of $xI - A$ gives the rational and the Jordan form of $A$ and decides similarity (@sec:pidm-canonical).
- With the shift as $x$, the solutions of a linear recurrence form a $k[x]$-module, and a root $\lambda$ of multiplicity $m$ gives the terms $n^j\lambda^n$, $j < m$ (@thm:pidm-recurrence). The derivative gives $t^je^{\lambda t}$ in the same way (@prop:pidm-exp-jordan).
- Outside principal ideal domains and finitely generated modules the theorem fails: the ideal $(x, y)$ of $k[x, y]$ is indecomposable and not free (@prop:pidm-xy-not-free), and $\mathbb{Q}$ and $\mathbb{Z}^{\mathbb{N}}$ are not free (@thm:pidm-baer-specker).
