---
title: Summary
---

- A sum $V_1 + \dots + V_k$ of subspaces is direct when each vector of it splits in one way. Five tests are equivalent: unique splitting, zero splits only as $0 + \dots + 0$, each $V_j$ meets the sum of the earlier ones only at $0$, the dimensions add, and joined bases are a basis (@thm:inv-direct-sum-many). Pairwise intersections are not enough.
- The external direct sum of spaces is the space of lists $(v_1, \dots, v_k)$. A direct sum of subspaces is a copy of it.
- Each subspace of a finite-dimensional space has a complement, and in general many (@thm:inv-complement-exists).
- A projection is an operator with $P^2 = P$. Projections match the pairs of complementary subspaces: $V = \operatorname{im} P \oplus \ker P$, and $I - P$ projects onto $\ker P$ along $\operatorname{im} P$ (@thm:inv-projection-correspondence). In $F^n$, $P = M \operatorname{diag}(I, 0) M^{-1}$ with the bases of $U$ and $W$ in $M$. A projection on $\mathbb{R}^n$ is orthogonal exactly when $P^{\mathsf T} = P$.
- A subspace $U$ is invariant under $T$ when $T$ maps it into itself. Kernels, images and eigenspaces are invariant, and the invariant lines are the lines of eigenvectors. The span of $v, Tv, T^2 v, \dots$ is the smallest invariant subspace that contains $v$.
- An invariant subspace gives a block upper triangular matrix $\begin{bmatrix} A & B \\ 0 & D \end{bmatrix}$, with $A$ the matrix of the restriction $T|_U$ and $D$ the matrix of the quotient operator $T/U$. Two invariant complements give a block diagonal matrix. The characteristic polynomial is $\chi_{T|_U} \chi_{T/U}$.
- An operator is triangularizable exactly when its characteristic polynomial splits, so always over $\mathbb{C}$ (@thm:inv-triangularization). The diagonal holds the eigenvalues. Deflation computes the triangular form one eigenvector at a time. A real operator has an invariant subspace of dimension $1$ or $2$.
- Commuting operators keep each other's kernels, images and eigenspaces. Over $\mathbb{C}$ they have a common eigenvector and a common triangular basis, and commuting diagonalizable operators have a common basis of eigenvectors.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $V_1 \oplus \dots \oplus V_k$ | the direct sum of several spaces, internal or external | @sec:inv-direct-sums |
| $T\rvert_U$ | the restriction of an operator to an invariant subspace | @sec:inv-invariant |
| $T/U$ | the operator that $T$ gives on the quotient space $V/U$ | @sec:inv-block-triangular |
