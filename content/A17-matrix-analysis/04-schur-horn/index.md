---
title: The Schur-Horn theorem and Lidskii's theorem
---

The real symmetric matrix $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ has the eigenvalues $3$ and $1$, and its diagonal is $(2, 2)$. The diagonal is more even than the eigenvalues. This chapter makes the remark exact. @fig:shor-hexagon shows the diagonals of many Hermitian matrices with the eigenvalues $3, 1, 0$. The diagonal of a Hermitian matrix is majorized by its eigenvalues. Conversely, each list that is majorized by the eigenvalues is the diagonal of such a matrix. The first half is due to I. Schur, the second half to A. Horn.

::: figure fig:shor-hexagon {fig=a17-shor-hexagon width=0.95}
The diagonals of $2000$ random complex Hermitian matrices $U \operatorname{diag}(3, 1, 0) U^*$, drawn in the plane $x_1 + x_2 + x_3 = 4$ as in @fig:majz-hexagon. Here each point is the diagonal of a computed matrix. All points lie in the hexagon whose corners are the six orders of $(3, 1, 0)$, and they come near each part of it. The black dot in the center is $(4/3, 4/3, 4/3)$, the diagonal of a matrix of @sec:shor-horn.
:::

The same ideas compare the eigenvalues of two Hermitian matrices with those of their difference. Lidskii's theorem says that $\lambda(A) - \lambda(B)$ is majorized by $\lambda(A - B)$. On the way we see averages of unitary conjugates, the deletion of the blocks off the diagonal, and the traces of convex functions of matrices. The last section asks which lists are the eigenvalues of $A + B$ when those of $A$ and of $B$ are given. It shows where Lidskii's theorem stops.

## Goals

After this chapter you can:

- prove that the diagonal of a Hermitian matrix is majorized by its eigenvalues;
- build a real symmetric matrix with a given diagonal and given eigenvalues;
- describe the set of all diagonals for given eigenvalues, and the diagonals of the projections;
- write a pinching as an average of unitary conjugates, and use the trace of a convex function of a matrix;
- prove Lidskii's theorem in two ways, and bound the eigenvalues of $A + B$ from both sides;
- solve the problem of the eigenvalues of a sum for $n = 2$, and explain why Lidskii's theorem is not enough for $n = 4$.

## Prerequisites

From A1 you need [[permutation-matrix|permutation matrices]] (@def:permutation-matrix), [[orthogonal-projection|orthogonal projections]] (@def:orthogonal-projection) and the [[trace|trace]]. From A2 you need Hermitian matrices (@def:cip-self-adjoint), unitary matrices (@def:cip-unitary), the spectral theorem (@thm:spec-complex) and the singular value decomposition (@cor:spec-svd). From N1 you need [[convex-function|convex functions]] (@def:convex-function), Jensen's inequality (@prop:jensen-finite) and the intermediate value theorem (@thm:intermediate-value).

From Chapter 2 you need [[ky-fan-maximum-principle|Ky Fan's maximum principle]] (@cor:wmin-fan-sum), Weyl's inequalities (@thm:wmin-weyl) and the monotone eigenvalues (@prop:wmin-monotone). From Chapter 3 you need [[majorization]], [[t-transform|T-transforms]] (@lem:majz-transfers), the theorem of Hardy, Littlewood and Pólya (@thm:majz-hlp) and [[weak-majorization|weak majorization]] (@thm:majz-weak). Section 4.6 also uses [[wielandt-minimax|Wielandt's minimax principle]] (@thm:wmin-wielandt) for its second proof.

Sections 4.1 to 4.3 and 4.6 are the core. Section 4.6 does not use Sections 4.4 and 4.5, and Chapters 5, 6 and 10 use Sections 4.2, 4.3 and 4.6 most.
