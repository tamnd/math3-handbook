---
title: Schur's inequality
---

By Schur's theorem (@thm:spec-schur), every $A \in M_n$ is unitarily similar to an upper triangular matrix $T = U^*AU$, a Schur form of $A$. The diagonal entries of $T$ are the eigenvalues $\lambda_1, \dots, \lambda_n$ of $A$, repeated by multiplicity. The entries above the diagonal are not determined by $A$, but one number made from them is.

## The inequality

::: theorem thm:usim-schur-inequality (Schur's inequality) {lean="none: Mathlib has no Schur form"}
Let $A \in M_n$ have the eigenvalues $\lambda_1, \dots, \lambda_n$, repeated by multiplicity. Then
$$ \sum_{i=1}^n |\lambda_i|^2 \le \lVert A \rVert_F^2 = \operatorname{tr} A^*A , $$ {#eq:usim-schur-inequality}
with equality if and only if $A$ is normal.
:::

::: proof
Let $T = U^*AU$ be a Schur form. By @eq:usim-frobenius-invariant, $\lVert A \rVert_F = \lVert T \rVert_F$. Split the sum of the squares of the entries of $T$ into the diagonal and the part above it:
$$ \lVert A \rVert_F^2 = \lVert T \rVert_F^2 = \sum_{i=1}^n |\lambda_i|^2 + \sum_{i < j} |t_{ij}|^2 . $$ {#eq:usim-departure}
This gives the inequality. Equality holds exactly when $t_{ij} = 0$ for all $i < j$, that is, when $T$ is diagonal. If $T$ is diagonal, then $A = UTU^*$ is normal by @thm:spec-complex. Conversely, if $A$ is normal, then $T = U^*AU$ is normal, since $T^*T = U^*A^*AU = U^*AA^*U = TT^*$. A normal upper triangular matrix is diagonal (@lem:spec-triangular-normal).
:::

The proof gives more than the inequality. The number
$$ \operatorname{dep}(A) = \Bigl( \lVert A \rVert_F^2 - \sum_{i=1}^n |\lambda_i|^2 \Bigr)^{1/2} $$
is the Frobenius norm of the strictly upper triangular part of $T$, and by @eq:usim-departure it is the same for every Schur form of $A$. It is the departure from normality of $A$, and it does not change under unitary similarity. C3 uses such measures for pseudospectra and the transient growth of $\lVert A^k \rVert$.

::: example ex:usim-schur-numbers (Two matrices with the same eigenvalues)
For the pair of @sec:usim-opening, $|\lambda_1|^2 + |\lambda_2|^2 = 1 + 4 = 5$. The normal matrix $D$ has $\lVert D \rVert_F^2 = 5$, with equality. The matrix $A$ has $\lVert A \rVert_F^2 = 6$, so $\operatorname{dep}(A) = 1$. Here $A$ is already in Schur form, and $1$ is the size of its entry above the diagonal.

For $N = \begin{pmatrix} 0 & c \\ 0 & 0 \end{pmatrix}$ both eigenvalues are $0$, and $\operatorname{dep}(N) = |c|$. So the eigenvalues say nothing about the size of a nilpotent matrix, and $\operatorname{dep}$ says all of it.
:::

The inequality also gives a test for unitary similarity that needs no Schur form. If $A$ and $B$ have the same eigenvalues but $\operatorname{tr} A^*A \ne \operatorname{tr} B^*B$, then they are not unitarily similar. @sec:usim-specht adds more such numbers.

## Commuting matrices

A2 put two commuting matrices in triangular form with one basis (@prop:inv-simultaneous-triangular). With the inner product we can ask for an orthonormal basis.

::: proposition prop:usim-commuting (A common Schur form) {lean="none: Mathlib has no Schur form"}
Let $A, B \in M_n$ with $AB = BA$. Then there is one unitary matrix $U$ such that $U^*AU$ and $U^*BU$ are both upper triangular.
:::

::: proof
We use induction on $n$; for $n = 1$ take $U = (1)$. Let $n \ge 2$. By @prop:inv-common-eigenvector, $A$ and $B$ have a common unit eigenvector $u_1$. Extend it to an orthonormal basis of $\mathbb{C}^n$ (@alg:cip-gram-schmidt), the columns of a unitary $U_1$. The first columns of $U_1^*AU_1$ and $U_1^*BU_1$ are multiples of $e_1$. So these matrices are block upper triangular, with lower right blocks $A', B' \in M_{n-1}$. The lower right block of a product of two such matrices is the product of the blocks, so $A'B' = B'A'$. By induction a unitary $V' \in M_{n-1}$ makes $V'^*A'V'$ and $V'^*B'V'$ upper triangular. Then $U = U_1 \operatorname{diag}(1, V')$ works.
:::

The same induction with $B = I$ gives more freedom: at each step we may take an eigenvector for any eigenvalue that is still left. So the eigenvalues of $A$ can stand on the diagonal of a Schur form in any order. @sec:usim-specht uses this for $2 \times 2$ matrices.

If $A$ and $B$ are normal, then $U^*AU$ and $U^*BU$ are normal and triangular, hence diagonal by @lem:spec-triangular-normal. This gives again the common orthonormal basis of eigenvectors of @thm:spec-commuting. Without $AB = BA$ the proposition fails: $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ and $\begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$ have no common eigenvector.

::: check chk:usim-schur-inequality
1. Find $\operatorname{dep}(A)$ for $A = \begin{pmatrix} 2 & 3 \\ 0 & 2 \end{pmatrix}$ and for $A = \begin{pmatrix} 1 & 1 \\ -1 & 1 \end{pmatrix}$.
2. A matrix $A \in M_3$ has the eigenvalues $1$, $1$, $i$ and $\lVert A \rVert_F^2 = 3$. What can you say about $A$?
3. Why does @thm:usim-schur-inequality give no information for a Hermitian matrix?
:::
