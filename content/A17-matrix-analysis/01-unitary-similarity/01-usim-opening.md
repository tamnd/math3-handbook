---
title: Same eigenvalues, different matrices
---

Look again at the two matrices of @fig:usim-opening:
$$ D = \begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}, \qquad A = \begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix} . $$
Both have the eigenvalues 1 and 2. With $S = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ we get $SD = \begin{pmatrix} 1 & 2 \\ 0 & 2 \end{pmatrix}$, and $SDS^{-1} = A$. So $A$ and $D$ are similar: they are the matrices of one operator in two bases. The columns of $S$ are the eigenvectors $(1, 0)$ and $(1, 1)$ of $A$. They meet at 45 degrees, and this is the cause of all the differences below.

## Unitary similarity

On a space with lengths and angles the natural bases are the orthonormal ones. A change from one orthonormal basis to another is a unitary matrix (@def:cip-unitary).

::: definition def:usim-unitary-similarity (Unitary similarity) {lean="none: Mathlib has unitary matrices, but no named relation of unitary similarity"}
Two matrices $A$ and $B$ in $M_n$ are **unitarily similar** when $B = U^*AU$ for some unitary matrix $U$. This relation is **unitary similarity**.
:::

The relation is an equivalence relation, since $U^{-1} = U^*$ and a product of unitary matrices is unitary. Unitarily similar matrices are similar, so they have the same eigenvalues with the same multiplicities. They also share each number that the adjoint can see. If $B = U^*AU$, then $B^* = U^*A^*U$, so
$$ \operatorname{tr} B^*B = \operatorname{tr} U^*A^*AU = \operatorname{tr} A^*A . $$ {#eq:usim-frobenius-invariant}
The left side is $\lVert B \rVert_F^2$, the sum of the squares of the sizes of the entries. So the Frobenius norm does not change under unitary similarity. For our pair,
$$ \lVert D \rVert_F^2 = 1 + 4 = 5, \qquad \lVert A \rVert_F^2 = 1 + 1 + 4 = 6 . $$
The two numbers differ, so $A$ and $D$ are not unitarily similar.

@fig:usim-opening shows the same fact. The eigenvalues of $A^*A$ are $\sigma_1^2$ and $\sigma_2^2$ (@cor:spec-svd), so $\lVert A \rVert_F^2 = \operatorname{tr} A^*A = \sigma_1^2 + \sigma_2^2$. The singular values are the semi-axes of the image of the unit circle. For $D$ they are 2 and 1. For $A$ the matrix $A^*A = \begin{pmatrix} 1 & 1 \\ 1 & 5 \end{pmatrix}$ has the eigenvalues $3 \pm \sqrt 5$. So the semi-axes are $\sqrt{3 + \sqrt 5} \approx 2.29$ and $\sqrt{3 - \sqrt 5} \approx 0.87$. A unitary change of basis moves the ellipse by a rotation or a reflection, and it cannot change its axes.

## What lengths and angles see

The pair raises the question of this chapter, and of much of the volume. Which numbers of a matrix are seen only through its eigenvalues, and which need lengths and angles too? The eigenvalues are invariants of similarity. The singular values, the norms and the numbers $\langle x, Ax \rangle$ are invariants of unitary similarity only.

For normal matrices the two notions meet. By the complex spectral theorem (@thm:spec-complex), a normal matrix is unitarily similar to the diagonal matrix of its eigenvalues. So two normal matrices are unitarily similar if and only if they have the same eigenvalues with the same multiplicities. The matrix $D$ is normal, and $A$ is not. @sec:usim-schur-inequality turns the gap $6 - 5 = 1$ into a measure of the distance from normality, and @sec:usim-normal lists the many forms of normality.

For matrices that are not normal, the eigenvalues are not enough. @sec:usim-specht gives a complete list of invariants, the traces of the products of $A$ and $A^*$ in all orders. @sec:usim-numerical-range gives a picture of the part of $A$ that the eigenvalues miss. For $D$ the numbers $\langle x, Dx \rangle = |x_1|^2 + 2|x_2|^2$ fill the segment $[1, 2]$. For $A$ they fill an elliptical disc with the foci 1 and 2 and with a minor axis of length $\sqrt{6 - 5} = 1$ (@prop:usim-ellipse).

::: check chk:usim-opening
1. Show that $\begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ and $\begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix}$ are unitarily similar. Find a unitary $U$.
2. Are $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ and $\begin{pmatrix} 0 & 2 \\ 0 & 0 \end{pmatrix}$ similar? Are they unitarily similar?
3. Let $A$ be unitarily similar to a Hermitian matrix. Show that $A$ is Hermitian.
:::
