---
title: Summary
---

- An abelian group is finitely generated when it is $\langle g_1, \dots, g_n \rangle$, the set of the integer combinations of finitely many elements (@def:fab-finitely-generated). Such a group is a quotient $\mathbb{Z}^n / K$, where $K$ is the subgroup of the relations (@prop:fab-quotient-of-zn).
- The torsion subgroup $T(G)$ is the set of the elements of finite order (@def:fab-torsion), and $G / T(G)$ is torsion-free.
- A free abelian group has a basis, and it is isomorphic to $\mathbb{Z}^n$ (@def:fab-free-abelian). The rows of a square integer matrix form a basis of $\mathbb{Z}^n$ exactly when its determinant is $\pm 1$ (@prop:fab-unimodular). The number of elements of a basis, the rank, is well defined (@thm:fab-rank-invariant), and every subgroup of $\mathbb{Z}^n$ is free of rank at most $n$ (@thm:fab-subgroup-free).
- Integer row and column operations bring every integer matrix to its Smith form $PAQ = \operatorname{diag}(d_1, \dots, d_r)$ with $d_1 \mid d_2 \mid \dots$ (@thm:fab-smith, @alg:fab-smith). The products $d_1 \cdots d_k$ are the gcds of the $k \times k$ minors, so the form is unique (@prop:fab-smith-minors).
- Every finitely generated abelian group is $\mathbb{Z}^s \times \mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_t$ with $d_1 \mid \dots \mid d_t$, and the rank $s$ and the invariant factors $d_i$ are determined by the group (@thm:fab-structure). They are read off the Smith form of a relation matrix (@alg:fab-structure). The index of the sublattice spanned by the rows of $A$ is $|\det A|$ (@prop:fab-index-det).
- The Chinese remainder theorem splits each invariant factor into prime powers, the elementary divisors (@def:fab-elementary-divisors). They are determined by the numbers $|G[p^j]|$ of the elements killed by $p^j$ (@thm:fab-uniqueness). There are $p(n)$ abelian groups of order $p^n$, one for each partition of $n$ (@prop:fab-count-p-power).
- The exponent of a finite abelian group is its largest invariant factor, and some element has this order (@prop:fab-exponent-element). A finite subgroup of the multiplicative group of a field is cyclic (@prop:fab-field-cyclic). The group $U(p^k)$ is cyclic for odd $p$, and $U(2^k) \cong \mathbb{Z}/2 \times \mathbb{Z}/2^{k-2}$ for $k \geq 3$ (@prop:fab-units-structure).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $T(G)$ | the torsion subgroup of an abelian group $G$ | @sec:fab-additive |
