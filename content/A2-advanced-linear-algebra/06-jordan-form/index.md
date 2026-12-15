---
title: The Jordan form
---

Two similar matrices have the same characteristic polynomial and the same minimal polynomial. The converse is false. Take the two nilpotent $4 \times 4$ matrices
$$ N_1 = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 \end{bmatrix}, \qquad N_2 = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{bmatrix}. $$
Both have $\chi = x^4$ and $m = x^2$. But $N_1$ has rank $2$ and $N_2$ has rank $1$, and similar matrices have the same rank. So $N_1$ and $N_2$ are not similar. A nilpotent $4 \times 4$ matrix has one of five shapes, one for each way to write $4$ as a sum of positive integers (@fig:jor-opening). The ranks of the powers of a nilpotent matrix decide its shape.

::: figure fig:jor-opening {fig=a2-jor-opening width=1.0}
The five nilpotent $4 \times 4$ Jordan matrices, one for each partition of $4$. Above each matrix is its dot diagram: one column of dots for each block, as tall as the block. The matrices $N_1$ and $N_2$ of the text are the third and the fourth.
:::

This chapter proves that the same holds for each operator whose characteristic polynomial splits, so for each complex matrix. In a good basis, the matrix of $T$ is block diagonal, and each block has one eigenvalue $\lambda$ on its diagonal and ones directly above it. This is the Jordan form. Two matrices are similar exactly when they have the same Jordan form, and the ranks of the powers of $A - \lambda I$ give the form with no search for a basis. The proof splits $V$ into the generalized eigenspaces of $T$, by the primary decomposition of Chapter 5. On each of them, $T - \lambda I$ is nilpotent, and the main work is the structure of one nilpotent operator.

The Jordan form also computes. A power or the exponential of a Jordan block has an explicit formula, so the Jordan form gives each solution of $\mathbf{x}' = A\mathbf{x}$ and the general test for stability. It does not compute well in floating point: a small change in a matrix can change its Jordan form. Section 6.6 shows how much.

## Goals

After this chapter you can:

- find the generalized eigenspaces of an operator, and split $V$ into them;
- find a basis of chains for a nilpotent operator, and draw its dot diagram from the ranks of its powers;
- prove that each operator whose characteristic polynomial splits has a Jordan form, and that the form is unique up to the order of the blocks;
- decide whether two matrices are similar from the ranks of the powers of $A - \lambda I$;
- explain why the Jordan form is computed exactly and not in floating point;
- compute the powers and the exponential of a matrix from its Jordan form, and decide stability of $\mathbf{x}' = A \mathbf{x}$ for each $A$;
- write the real Jordan form of a real matrix.

## Prerequisites

From A1 we use [[eigenvalue|eigenvalues]], [[eigenspace|eigenspaces]], the [[algebraic-multiplicity|algebraic]] and [[geometric-multiplicity|geometric multiplicities]], the [[rank-of-matrix|rank]] of a matrix, [[similar-matrices|similar matrices]], the [[matrix-exponential|matrix exponential]] and [[stable]] systems $\mathbf{x}' = A\mathbf{x}$. From D1 we use partitions of an integer and the conjugate partition, but Section 6.5 recalls what it needs. From Chapter 4 we use [[invariant-subspace|invariant subspaces]] and direct sums. From Chapter 5 we use the [[minimal-polynomial|minimal polynomial]], [[nilpotent-operator|nilpotent operators]], the primary decomposition and the [[jordan-chevalley-decomposition|Jordan-Chevalley decomposition]].
