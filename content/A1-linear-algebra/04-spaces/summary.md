---
title: Summary
---

- A vector space is a set with an addition and a multiplication by scalars that obey the eight rules of Chapter 1 (@def:vector-space). The zero vector and each negative are unique, and $0\mathbf{v} = \mathbf{0}$, $c\mathbf{0} = \mathbf{0}$ and $(-1)\mathbf{v} = -\mathbf{v}$ follow from the rules.
- The spaces $\mathbb{R}^n$, $\mathbb{R}^{m \times n}$ and $\mathcal{P}_n$ act on lists of numbers. The functions on any set $S$ form the vector space $\mathcal{F}(S)$, with the operations taken point by point; the sequences are the case $S = \{0, 1, 2, \dots\}$.
- A subspace is a subset that is a vector space with the same operations. The subspace test: it must contain $\mathbf{0}$ and be closed under sums and under multiples (@thm:subspace-test). The solutions of homogeneous linear equations always form a subspace.
- The span of a list of vectors is the smallest subspace that contains them (@thm:span-smallest). A vector of the span can be added to the list, and a vector of the list that is a combination of the others can be removed, without a change of the span.
- The column space $C(A)$ is the span of the columns of $A$, the set of all $A\mathbf{x}$; the system $A\mathbf{x} = \mathbf{b}$ has a solution exactly when $\mathbf{b}$ is in $C(A)$. The null space $N(A)$ is the set of solutions of $A\mathbf{x} = \mathbf{0}$.
- Elimination finds both: the special solutions span $N(A)$, and the zero rows of the eliminated $[A \mid \mathbf{b}]$ give equations for $C(A)$. Row operations keep $N(A)$ and change $C(A)$.
- The sum $U + W$ and the intersection $U \cap W$ of subspaces are subspaces; the union in general is not. The sum is direct, $U \oplus W$, when each vector splits in one way, and this holds exactly when $U \cap W = \{\mathbf{0}\}$ (@thm:direct-sum-criterion).
- A field is a number system with the usual rules of addition, multiplication and division. Vector spaces, elimination and the results of this chapter work over any field, such as $\mathbb{Q}$, $\mathbb{C}$ or $\mathbb{F}_2$.
- The Hamming code is the null space of a $3 \times 7$ matrix over $\mathbb{F}_2$. The syndrome of a received word is the column of $H$ at the place of a single error, so one error can be corrected.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{P}_n$ | the vector space of the polynomials of degree at most $n$ | @sec:examples |
| $\mathcal{P}$ | the vector space of all polynomials | @sec:examples |
| $\mathcal{F}(S)$ | the vector space of the functions from a set $S$ to $\mathbb{R}$ | @sec:examples |
| $C(A)$ | the column space of $A$, the span of its columns | @sec:column-and-null-space |
| $N(A)$ | the null space of $A$, the solutions of $A\mathbf{x} = \mathbf{0}$ | @sec:column-and-null-space |
| $U + W$ | the sum of two subspaces | @sec:subspace-sums |
| $U \cap W$ | the intersection of two subspaces | @sec:subspace-sums |
| $U \oplus W$ | the direct sum of two subspaces | @sec:subspace-sums |
| $\mathbb{Q}$ | the field of the rational numbers | @sec:other-fields |
| $\mathbb{F}_2$ | the field with the two elements 0 and 1, where $1 + 1 = 0$ | @sec:other-fields |
