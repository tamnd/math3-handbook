---
title: Congruence and singular values
---

For $A \in H_n$ and an invertible $S$, the matrix $S^*AS$ is [[congruent-matrices|congruent]] to $A$. Sylvester's law of inertia (@thm:form-hermitian-inertia) says that $S^*AS$ and $A$ have the same numbers of positive, negative and zero eigenvalues. A theorem of A. Ostrowski from 1959 measures how far each eigenvalue can move [@ostrowski1959]. The second part takes the earlier theorems from eigenvalues to [[singular-value|singular values]].

For a complex $m \times n$ matrix $A$ put $p = \min(m, n)$. The matrix $A^*A$ is [[positive-semidefinite|positive semidefinite]], and for $i \le p$ we put $\sigma_i(A) = \sqrt{\lambda_i(A^*A)}$, as in @def:singular-value. For $i > p$ we put $\sigma_i(A) = 0$. Since $\lambda_i(A^*A) = 0$ for $p < i \le n$, we have $\sigma_i(A) = \sqrt{\lambda_i(A^*A)}$ for all $i \le n$. By @lem:wmin-rayleigh with $k = 1$ and $k = n$,
$$ \sigma_n(A) \lVert x \rVert \le \lVert Ax \rVert \le \sigma_1(A) \lVert x \rVert \quad \text{for } x \in \mathbb{C}^n , $$ {#eq:wmin-sigma-bounds}
since $\lVert Ax \rVert^2 = x^*A^*Ax$. Equality holds on the right for an eigenvector of $A^*A$ for $\lambda_1$. So the operator norm $\lVert A \rVert = \max_{\lVert x \rVert = 1} \lVert Ax \rVert$, which @def:man-operator-norm gives for square matrices, equals $\sigma_1(A)$.

## Ostrowski's theorem

::: theorem thm:wmin-ostrowski (Ostrowski) {lean="none: Mathlib has no theorem on the eigenvalues of a congruence"}
Let $A \in H_n$, let $S$ be a complex $n \times n$ matrix, which can be singular, and let $1 \le k \le n$. Then $\lambda_k(S^*AS)$ lies between $\sigma_n(S)^2 \lambda_k(A)$ and $\sigma_1(S)^2 \lambda_k(A)$. So $\lambda_k(S^*AS) = \theta_k \lambda_k(A)$ for a number $\theta_k$ with $\sigma_n(S)^2 \le \theta_k \le \sigma_1(S)^2$.
:::

::: proof
Put $\lambda = \lambda_k(A)$, $a = \min(\sigma_n(S)^2 \lambda, \sigma_1(S)^2 \lambda)$ and $b = \max(\sigma_n(S)^2 \lambda, \sigma_1(S)^2 \lambda)$. For a subspace $U$ of $\mathbb{C}^n$, let $S^{-1}(U)$ be the subspace of the $y$ with $Sy \in U$. Let $r$ be the rank of $S$. By @lem:wmin-meet, $U$ meets the range of $S$ in dimension at least $\dim U + r - n$. The kernel of $S$ has dimension $n - r$ by @thm:rank-nullity-maps, and $S$ maps $S^{-1}(U)$ onto the meet of $U$ with the range. So $\dim S^{-1}(U) \ge \dim U$.

Let $U = \operatorname{span}(u_1, \dots, u_k)$ for an eigenbasis $u_1, \dots, u_n$ of $A$, and let $T$ be a subspace of $S^{-1}(U)$ of dimension $k$. For $y \in T$ we have $Sy \in U$, so $(Sy)^*A(Sy) \ge \lambda \lVert Sy \rVert^2$ by @lem:wmin-rayleigh. By @eq:wmin-sigma-bounds, $\lVert Sy \rVert^2$ lies between $\sigma_n(S)^2 \lVert y \rVert^2$ and $\sigma_1(S)^2 \lVert y \rVert^2$. So $y^*(S^*AS)y \ge a \lVert y \rVert^2$ on $T$, whatever the sign of $\lambda$, and @eq:wmin-courant-fischer gives $\lambda_k(S^*AS) \ge a$.

Now let $W = \operatorname{span}(u_k, \dots, u_n)$, and let $T$ be any subspace of dimension $k$. Then $\dim S^{-1}(W) \ge n - k + 1$, so $T \cap S^{-1}(W)$ has a unit vector $y$ by @lem:wmin-meet. As before, $y^*(S^*AS)y \le \lambda \lVert Sy \rVert^2 \le b$. So the minimum over $T$ is at most $b$, and $\lambda_k(S^*AS) \le b$. If $\lambda \ne 0$, put $\theta_k = \lambda_k(S^*AS)/\lambda$. If $\lambda = 0$, then $a = b = 0$, so $\lambda_k(S^*AS) = 0$, and $\theta_k = \sigma_1(S)^2$ does it.
:::

If $S$ is invertible, then $\sigma_n(S) > 0$, so each $\theta_k$ is positive. So $\lambda_k(S^*AS)$ and $\lambda_k(A)$ have the same sign, and this is Sylvester's law again.

::: example
Let $A = \operatorname{diag}(1, -1)$ and $S = \operatorname{diag}(2, 1/2)$. Then $\sigma_1(S) = 2$, $\sigma_2(S) = 1/2$ and $S^*AS = \operatorname{diag}(4, -1/4)$. So $\theta_1 = 4 = \sigma_1(S)^2$ and $\theta_2 = 1/4 = \sigma_2(S)^2$, and both ends of the interval occur.
:::

## Singular values as eigenvalues

For a complex $m \times n$ matrix $A$, the Jordan-Wielandt matrix is the Hermitian matrix
$$ J(A) = \begin{pmatrix} 0 & A \\ A^* & 0 \end{pmatrix} \in H_{m + n} . $$

::: lemma lem:wmin-jordan-wielandt (Singular values as eigenvalues) {lean="none: Mathlib has no theorem on the spectrum of this block matrix"}
Let $A$ be a complex $m \times n$ matrix of rank $r$. There are orthonormal vectors $f_1, \dots, f_r$ in $\mathbb{C}^m$ and $v_1, \dots, v_r$ in $\mathbb{C}^n$ with $A = \sum_{i = 1}^r \sigma_i(A) f_iv_i^*$. The eigenvalues of $J(A)$ are $\pm\sigma_1(A), \dots, \pm\sigma_r(A)$ and $0$ with multiplicity $m + n - 2r$. In particular $\lambda_i(J(A)) = \sigma_i(A)$ for $i \le \min(m, n)$, and $\sigma_i(A^*) = \sigma_i(A)$ for all $i$.
:::

::: proof
Since $x^*A^*Ax = \lVert Ax \rVert^2$, the matrices $A^*A$ and $A$ have the same kernel. So $A^*A$ has rank $r$, and $\sigma_i = \sigma_i(A) > 0$ exactly for $i \le r$. Let $v_1, \dots, v_n$ be an orthonormal eigenbasis of $A^*A$ with $A^*Av_i = \sigma_i^2 v_i$, and put $f_i = Av_i/\sigma_i$ for $i \le r$. Then $f_i^*f_l = v_i^*A^*Av_l/(\sigma_i\sigma_l) = \delta_{il}$, and $A^*f_i = \sigma_i v_i$. The matrix $\sum_{i \le r} \sigma_i f_iv_i^*$ sends $v_i$ to $\sigma_if_i = Av_i$ for $i \le r$ and to $0 = Av_i$ for $i > r$, so it equals $A$. Next,
$$ J(A) \begin{pmatrix} f_i \\ \pm v_i \end{pmatrix} = \begin{pmatrix} \pm A v_i \\ A^*f_i \end{pmatrix} = \pm\sigma_i \begin{pmatrix} f_i \\ \pm v_i \end{pmatrix} . $$
These $2r$ vectors are orthogonal, since $f_i^*f_l \pm v_i^*v_l$ is $0$ for $i \ne l$, and $1 - 1 = 0$ for the two signs with $i = l$. The kernel of $J(A)$ is the set of the $(y, x)$ with $Ax = 0$ and $A^*y = 0$. It has dimension $(n - r) + (m - r)$, since $A^*$ also has rank $r$. These counts add up to $m + n$. For $i \le \min(m, n)$ we have $i \le m + n - r$, so the list in decreasing order gives $\lambda_i(J(A)) = \sigma_i(A)$, with both sides $0$ for $i > r$. Finally, $J(A^*)$ is $J(A)$ with the two blocks of rows and of columns exchanged, so it has the same eigenvalues.
:::

The formula for $A$ is the singular value decomposition of a complex $m \times n$ matrix. @cor:spec-svd is the case $m = n$.

::: lemma lem:wmin-low-rank (A matrix of low rank is far away) {lean="none: Mathlib has no theorem on singular values and rank"}
Let $M$ and $F$ be complex $m \times n$ matrices, and let $F$ have rank at most $r$. Then $\sigma_{r + 1}(M) \le \lVert M - F \rVert$.
:::

::: proof
If $r \ge n$, then $\sigma_{r + 1}(M) = 0$. Otherwise the kernel of $F$ has dimension at least $n - r$ by @thm:rank-nullity-maps, so it contains a subspace $T$ of dimension $n - r$. For a unit vector $x \in T$ we have $\lVert Mx \rVert = \lVert (M - F)x \rVert \le \lVert M - F \rVert$. The second form of @eq:wmin-courant-fischer for $M^*M$ gives $\lambda_{r + 1}(M^*M) \le \max_{x \in T, \, \lVert x \rVert = 1} x^*M^*Mx \le \lVert M - F \rVert^2$.
:::

::: theorem thm:wmin-singular (Weyl's inequalities for singular values) {lean="none: Mathlib has no theorem on the order of singular values"}
Let $A$ and $B$ be complex matrices, and let $i, j \ge 1$.

1. If $A$ and $B$ are $m \times n$, then $\sigma_{i + j - 1}(A + B) \le \sigma_i(A) + \sigma_j(B)$.
2. If $A$ is $m \times n$ and $B$ is $n \times q$, then $\sigma_{i + j - 1}(AB) \le \sigma_i(A)\sigma_j(B)$.
3. If $B$ comes from the $m \times n$ matrix $A$ when $r$ rows and columns are deleted in total, then $\sigma_i(A) \ge \sigma_i(B) \ge \sigma_{i + r}(A)$.
:::

::: proof
Part 1. Put $p = \min(m, n)$. If $i + j - 1 > p$, the left side is $0$. Otherwise $J(A + B) = J(A) + J(B)$, and @thm:wmin-weyl with @lem:wmin-jordan-wielandt gives the inequality, since $i$ and $j$ are at most $p$ too.

Part 2. The rank of $AB$ is at most $n$ and at most $q$. So if $i > n$ or $j > q$, both sides are $0$. Let $i \le n$ and $j \le q$. Let $v_1, \dots, v_n$ be an orthonormal eigenbasis of $A^*A$ as in the last proof, let $P$ be the [[orthogonal-projection|orthogonal projection]] onto the span of $v_1, \dots, v_{i - 1}$, and put $A' = AP$. Then $A'$ has rank at most $i - 1$. For each $x$, the vector $y = (I - P)x$ lies in the span of $v_i, \dots, v_n$ and has $\lVert y \rVert \le \lVert x \rVert$. So $\lVert (A - A')x \rVert^2 = y^*A^*Ay \le \sigma_i(A)^2 \lVert x \rVert^2$ by @lem:wmin-rayleigh, and $\lVert A - A' \rVert \le \sigma_i(A)$. In the same way $B$ has a matrix $B'$ of rank at most $j - 1$ with $\lVert B - B' \rVert \le \sigma_j(B)$. The matrix
$$ F = AB - (A - A')(B - B') = A'B + (A - A')B' $$
has rank at most $i + j - 2$. By @lem:wmin-low-rank, $\sigma_{i + j - 1}(AB) \le \lVert (A - A')(B - B') \rVert \le \sigma_i(A)\sigma_j(B)$, since $\lVert XY \rVert \le \lVert X \rVert \lVert Y \rVert$ for operator norms.

Part 3. Let $B$ be $A$ without column $c$. Then $B^*B$ is $A^*A$ without row $c$ and column $c$, a compression of $A^*A$. By @thm:wmin-interlacing, $\lambda_i(A^*A) \ge \lambda_i(B^*B) \ge \lambda_{i + 1}(A^*A)$ for $i \le n - 1$, so $\sigma_i(A) \ge \sigma_i(B) \ge \sigma_{i + 1}(A)$. For $i \ge n$ the numbers $\sigma_i(B)$ and $\sigma_{i + 1}(A)$ are $0$, and $\sigma_i(A) \ge 0$. If $B$ is $A$ without a row, then $B^*$ is $A^*$ without a column, and $\sigma_i(A^*) = \sigma_i(A)$ by @lem:wmin-jordan-wielandt. For $r$ deletions, delete one row or column at a time and add up the steps.
:::

::: corollary cor:wmin-singular-sum (Sums of singular values) {lean="none: Mathlib has no theorem on the order of singular values"}
For complex $m \times n$ matrices $A$ and $B$ and $k \le \min(m, n)$,
$$ \sum_{i = 1}^k \sigma_i(A + B) \le \sum_{i = 1}^k \sigma_i(A) + \sum_{i = 1}^k \sigma_i(B) . $$
:::

::: proof
Apply @cor:wmin-fan-sum to $J(A) + J(B) = J(A + B)$, and use @lem:wmin-jordan-wielandt.
:::

This is the triangle inequality. Also $\sigma_i(cA) = |c| \, \sigma_i(A)$ for a number $c$, and $\sigma_1(A) = \lVert A \rVert > 0$ for $A \ne 0$. So the sum of the $k$ largest singular values is a norm on the matrices, the Ky Fan norm. Chapter 5 studies these norms.

::: check chk:wmin-congruence
1. Let $A = \operatorname{diag}(2, -3)$ and $S = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$. Find the eigenvalues of $S^*AS$ and check them against @thm:wmin-ostrowski.
2. Find the eigenvalues of $J(A)$ for $A = \begin{pmatrix} 0 & 2 \\ 0 & 0 \end{pmatrix}$.
3. Delete the first row of $A = \operatorname{diag}(3, 2, 1)$. Check part 3 of @thm:wmin-singular for the $2 \times 3$ matrix that remains.
:::
