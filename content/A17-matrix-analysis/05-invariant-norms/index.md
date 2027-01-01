---
title: Unitarily invariant norms
---

How far is the matrix $\operatorname{diag}(3, 1)$ from the matrices of rank $1$? The answer depends on the norm, but in three common norms it is $1$, and $\operatorname{diag}(3, 0)$ is a nearest matrix in all three. @fig:uinv-lowrank shows the distances to the matrices $\operatorname{diag}(t, 0)$. This chapter explains the agreement. Each of the three norms sees a matrix only through its singular values. So it does not change when you multiply the matrix by unitary matrices on the left or on the right.

::: figure fig:uinv-lowrank {fig=a17-uinv-lowrank width=0.95}
The distance from $\operatorname{diag}(3, 1)$ to $\operatorname{diag}(t, 0)$ for $0 \le t \le 6$, in the operator norm (blue), the Frobenius norm (orange) and the trace norm (teal). All three curves have the smallest value $1$ at $t = 3$, the black dot. The blue curve is flat for $2 \le t \le 4$, so in the operator norm the nearest matrix is not unique.
:::

J. von Neumann described all such norms in 1937 by functions on lists that he called symmetric gauge functions. With this description, an inequality between singular values gives an inequality in every unitarily invariant norm at once. Ky Fan reduced the comparison of two matrices in all these norms to $n$ special norms. The chapter ends with products of matrices.

## Goals

After this chapter you can:

- prove that the unitarily invariant norms on $M_n$ are exactly the symmetric gauge functions of the singular values;
- pass from a weak majorization of singular values to an inequality in every unitarily invariant norm, with Fan's dominance theorem;
- prove von Neumann's trace inequality, find the dual of each such norm, and prove Hölder's inequality for Schatten norms;
- prove Mirsky's theorem, and find a best approximation of rank $k$ and a nearest unitary or Hermitian matrix in every such norm;
- compute compound matrices, and prove the theorems of Weyl and Horn on products of singular values.

## Prerequisites

From A1 you need [[singular-value|singular values]] (@def:singular-value), [[permutation-matrix|permutation matrices]] and the [[frobenius-norm|Frobenius norm]]. From A2 you need the [[polar-decomposition|polar decomposition]] (@thm:spec-polar), the singular value decomposition (@cor:spec-svd), the [[schur-form|Schur form]] (@thm:spec-schur) and the compound matrix of an [[exterior-power|exterior power]] (@prop:wedge-compound). From N1 you need [[convex-function|convex functions]] (@def:convex-function) and the test by the second derivative (@prop:convex-second-derivative).

From Chapter 2 you need the singular values of the block matrix $J(A)$ (@lem:wmin-jordan-wielandt), Weyl's inequalities for singular values (@thm:wmin-singular) and the monotone eigenvalues (@prop:wmin-monotone). From Chapter 3 you need [[weak-majorization|weak majorization]] (@thm:majz-weak), the theorem of Hardy, Littlewood and Pólya (@thm:majz-hlp) and [[log-majorization|log-majorization]] (@prop:majz-log). From Chapter 4 you need [[lidskii-theorem|Lidskii's theorem]] (@thm:shor-lidskii) and the diagonal of a matrix (@prop:shor-singular-diagonal).

Sections 5.1 to 5.5 are the core. Section 5.7 does not use the earlier sections of this chapter, so you can read it after Chapter 3. The proofs of Chapter 6 use Sections 5.2 and 5.4, and Chapter 9 uses Section 5.7.
