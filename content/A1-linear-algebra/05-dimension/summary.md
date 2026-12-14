---
title: Summary
---

- Vectors $\mathbf{v}_1, \dots, \mathbf{v}_k$ are linearly independent when only the trivial combination gives $\mathbf{0}$ (@def:linearly-independent). They are dependent exactly when one of them is a combination of the others. Adding a vector outside the span keeps a list independent.
- The columns of $A$ are independent exactly when $N(A) = \{\mathbf{0}\}$, that is, when each column is a pivot column (@prop:independence-test).
- The exchange lemma: $m$ independent vectors in the span of $n$ vectors satisfy $m \le n$ (@thm:exchange). The proof turns the question into a homogeneous system with more unknowns than equations.
- A basis is an independent list that spans the space. Each vector is a combination of a basis in exactly one way. Each finite spanning list contains a basis, and each independent list extends to a basis (@thm:basis-exists).
- All bases of a finite-dimensional space have the same length, its dimension: $\dim \mathbb{R}^n = n$, $\dim \mathcal{P}_n = n + 1$, $\dim \mathbb{R}^{m \times n} = mn$. A subspace has a smaller dimension unless it is the whole space. In a space of dimension $n$, $n$ vectors are a basis when they are independent or when they span.
- The pivot columns of $A$ are a basis of $C(A)$, and the special solutions are a basis of $N(A)$. So $\dim C(A) = \operatorname{rank} A$ and $\dim N(A) = n - \operatorname{rank} A$.
- The coordinate vector $[\mathbf{x}]_{\mathcal{B}}$ lists the weights of $\mathbf{x}$ in the basis $\mathcal{B}$. Coordinates respect sums and multiples, so a space of dimension $n$ works like $\mathbb{F}^n$. In $\mathbb{R}^n$, $[\mathbf{x}]_{\mathcal{B}} = B^{-1}\mathbf{x}$.
- An $m \times n$ matrix of rank $r$ has four fundamental subspaces. The row space $C(A^{\mathsf T})$ and the null space $N(A)$ lie in $\mathbb{R}^n$ and have the dimensions $r$ and $n - r$. The column space $C(A)$ and the left null space $N(A^{\mathsf T})$ lie in $\mathbb{R}^m$ and have the dimensions $r$ and $m - r$. One reduction of $[\,A \mid I\,]$ gives a basis of each. Row rank equals column rank (@thm:row-rank-column-rank).
- For subspaces $U$ and $W$, $\dim (U + W) + \dim (U \cap W) = \dim U + \dim W$ (@thm:dimension-of-sum). So two planes through $\mathbf{0}$ in $\mathbb{R}^3$ always meet in a line at least.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\dim V$ | the dimension of $V$, the number of vectors in a basis | @sec:dimension-of-a-space |
| $[\mathbf{x}]_{\mathcal{B}}$ | the coordinate vector of $\mathbf{x}$ in the basis $\mathcal{B}$ | @sec:coordinate-vectors |
| $C(A^{\mathsf T})$ | the row space of $A$, the span of its rows | @sec:four-subspaces |
| $N(A^{\mathsf T})$ | the left null space of $A$, the vectors $\mathbf{y}$ with $\mathbf{y}^{\mathsf T}A = \mathbf{0}^{\mathsf T}$ | @sec:four-subspaces |
