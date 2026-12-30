---
title: Variational principles and Weyl's inequalities
---

You know the eigenvalues of two Hermitian matrices $A$ and $B$. What do you know about the eigenvalues of $A + B$? The eigenvalues of $A$ and of $B$ do not fix them, because the eigenvectors of $A$ and $B$ can sit in many positions. @fig:wmin-opening shows the smallest example. The matrix $A$ has the eigenvalues $2$ and $0$, the matrix $B$ has the eigenvalues $1$ and $0$, and $B$ turns. The two eigenvalues of $A + B$ move, but the larger one stays between $2$ and $3$.

::: figure fig:wmin-opening {fig=a17-wmin-opening width=0.95}
The eigenvalues of $A + B$ for $A = \operatorname{diag}(2, 0)$ and the projection $B$ onto the line at the angle $\theta$, for $0 \le \theta \le \pi$. The upper curve is $\lambda_1(A + B)$, and it stays in the band from $2$ to $3$. The lower curve is $\lambda_2(A + B)$, and it stays in the band from $0$ to $1$. The two curves are symmetric about the height $3/2$, since their sum is the trace $3$.
:::

This chapter answers the question in part. By the theorem of Courant and Fischer, each eigenvalue is a maximum of minima of $x^*Ax$ over subspaces. From this fact come the inequalities of H. Weyl, Ky Fan and H. Wielandt. The same method compares a matrix with its compressions and with a change of rank one, and there each list that interlaces occurs. Singular values follow, and the last section proves a theorem of H. Huang on the cube.

## Goals

After this chapter you can:

- write the sum of the $k$ largest eigenvalues of a Hermitian matrix, and any sum of its eigenvalues, as an extreme value over subspaces;
- prove Weyl's inequalities with the case of equality, and use them to bound the eigenvalues of a sum;
- prove that the eigenvalues of a compression and of a change of rank one interlace, and build a matrix for two given lists that interlace;
- carry these inequalities over to congruent matrices and to singular values;
- prove Huang's theorem on the cube with interlacing.

## Prerequisites

From A1 you need [[positive-semidefinite|positive semidefinite]] matrices (@def:positive-semidefinite), the [[rayleigh-quotient|Rayleigh quotient]] (@thm:rayleigh), [[singular-value|singular values]] (@def:singular-value), and the [[trace|trace]]. You also need its theorem on the dimension of a sum of subspaces (@thm:dimension-of-sum) and the rank-nullity theorem (@thm:rank-nullity-maps). From A2 you need Hermitian matrices and their real eigenvalues (@def:cip-self-adjoint, @thm:cip-self-adjoint-real), and positive operators over $\mathbb{C}$ (@def:spec-positive-operator). You also need the spectral theorem (@thm:spec-complex), the Gram-Schmidt process over $\mathbb{C}$ (@alg:cip-gram-schmidt) and the law of inertia for Hermitian forms (@thm:form-hermitian-inertia). The last two topics from A2 are the operator norm (@def:man-operator-norm) and Section 13.5 on the eigenvalues of Hermitian matrices: the theorem of Courant and Fischer (@thm:man-courant-fischer), Weyl's bound (@cor:man-weyl) and Cauchy's interlacing (@cor:man-interlacing). From N3 you need the theorem of Heine and Borel (@thm:cpt-heine-borel) and the extreme value theorem on a compact set (@thm:mcont-extreme-value).

This chapter uses no result of Chapter 1. Sections 2.1 to 2.4 are the core, and the later chapters use them most, together with Sections 2.5 and 2.7.
