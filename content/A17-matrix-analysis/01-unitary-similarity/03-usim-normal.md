---
title: Many faces of normality
---

A matrix is normal when it commutes with its adjoint (@def:spec-normal). This condition hides behind many others, and each of them is useful somewhere in the volume. The theorem below collects eight of them. Most implications are short once the spectral theorem is at hand: a normal matrix is $A = VDV^*$ with $V$ unitary and $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$ (@thm:spec-complex).

## Eight equivalent conditions

::: theorem thm:usim-normal-list (Tests for normality) {lean="none: Mathlib has normal matrices, but not this list of equivalent conditions"}
Let $A \in M_n$ have the eigenvalues $\lambda_1, \dots, \lambda_n$, repeated by multiplicity. The following are equivalent:

1. $AA^* = A^*A$;
2. $\lVert Ax \rVert = \lVert A^*x \rVert$ for every $x \in \mathbb{C}^n$;
3. $A^* = p(A)$ for some polynomial $p$ with complex coefficients;
4. $A^* = UA$ for some unitary matrix $U$;
5. the matrices $A + A^*$ and $A - A^*$ commute;
6. the singular values of $A$ are the numbers $|\lambda_1|, \dots, |\lambda_n|$ in some order, with the same multiplicities;
7. each subspace of $\mathbb{C}^n$ that is invariant under $A$ is invariant under $A^*$;
8. $|\lambda_1|^2 + \dots + |\lambda_n|^2 = \lVert A \rVert_F^2$.
:::

::: proof
We prove that each condition is equivalent to condition 1. Condition 2 is the norm test (@prop:spec-normal-norm), and condition 8 is the case of equality in @thm:usim-schur-inequality.

Condition 5. Multiply out:
$$ (A + A^*)(A - A^*) - (A - A^*)(A + A^*) = 2(A^*A - AA^*) . $$
So the two matrices commute exactly when $A^*A = AA^*$.

Condition 3. If $A^* = p(A)$, then $A^*$ commutes with $A$, because each power of $A$ does. Conversely, let $A = VDV^*$ be normal. Let $\mu_1, \dots, \mu_m$ be the distinct eigenvalues. Lagrange interpolation gives a polynomial $p$ of degree less than $m$ with $p(\mu_k) = \overline{\mu_k}$ for each $k$. Then $p(D) = \overline{D}$, and
$$ p(A) = V p(D) V^* = V \overline{D} V^* = (VDV^*)^* = A^* . $$

Condition 4. If $A^* = UA$, then $A = A^*U^*$, and
$$ AA^* = (A^*U^*)(UA) = A^*A . $$
Conversely, let $A = VDV^*$. Put $u_i = \overline{\lambda_i}/\lambda_i$ if $\lambda_i \ne 0$ and $u_i = 1$ if $\lambda_i = 0$. Each $|u_i| = 1$ and $u_i\lambda_i = \overline{\lambda_i}$. So $U = V \operatorname{diag}(u_1, \dots, u_n) V^*$ is unitary, and $UA = V \overline{D} V^* = A^*$.

Condition 6. If $A = VDV^*$, then $A^*A = V \overline{D}DV^*$ has the eigenvalues $|\lambda_i|^2$. The singular values are their square roots (@cor:spec-svd), so they are the $|\lambda_i|$. Conversely, the eigenvalues of $A^*A$ are the $\sigma_i^2$, so
$$ \lVert A \rVert_F^2 = \operatorname{tr} A^*A = \sum_i \sigma_i^2 . $$
If condition 6 holds, the right side is $\sum_i |\lambda_i|^2$. This is condition 8.

Condition 7. If $A$ is normal, then $A^* = p(A)$ by condition 3. A subspace invariant under $A$ is invariant under each power of $A$, so it is invariant under $p(A) = A^*$. Conversely, assume condition 7. Take a Schur form $U^*AU = T$, and let $u_1, \dots, u_n$ be the columns of $U$. Since $T$ is upper triangular, each $S_k = \operatorname{span}(u_1, \dots, u_k)$ is invariant under $A$. By condition 7 it is invariant under $A^*$. So the matrix $U^*A^*U = T^*$ is upper triangular too. But $T^*$ is lower triangular, so $T^*$ and $T$ are diagonal, and $A = UTU^*$ is normal.
:::

The proof of condition 3 gives the degree of $p$: it is less than the number of distinct eigenvalues. For example, the normal matrix
$$ A = \begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix} $$
has the eigenvalues $1 \pm i$. The line $p(z) = 2 - z$ takes $1 + i$ to $1 - i$ and $1 - i$ to $1 + i$. And indeed $2I - A = \begin{pmatrix} 1 & 1 \\ -1 & 1 \end{pmatrix} = A^*$.

::: pitfall pit:usim-one-singular-value (One singular value is not enough)
Condition 6 needs all the singular values. One of them does not decide normality. Let
$$ A = \begin{pmatrix} 2 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{pmatrix} . $$
Then $\lVert A \rVert = \sigma_1 = 2$, and the spectral radius is $\rho(A) = 2$ as well. But the singular values are $2, 1, 0$, while the $|\lambda_i|$ are $2, 0, 0$. So $A$ is not normal. The product of the singular values is $|\det A| = \prod_i |\lambda_i|$ for every matrix, so the products always agree, here both $0$.
:::

::: check chk:usim-normal
1. Find a polynomial $p$ with $p(A) = A^*$ for $A = \operatorname{diag}(1, i, -1)$.
2. Use condition 5 to test $A = \begin{pmatrix} 1 & 2 \\ -2 & 1 \end{pmatrix}$ for normality.
3. Let $A$ be normal and invertible. Show that $A^{-1}A^*$ is unitary.
:::
