---
title: Compound matrices and products
---

The eigenvalues of a matrix and its singular values are different lists. For $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ the eigenvalues are $0, 0$ and the singular values are $1, 0$. Still the two lists are related. The determinant gives one relation: $|\det A|^2 = \det A^*A$, so $|\lambda_1 \cdots \lambda_n| = \sigma_1 \cdots \sigma_n$. The operator norm gives another: an eigenvector $x$ with $\lVert x \rVert = 1$ gives $|\lambda| = \lVert Ax \rVert \le \sigma_1$, by @eq:wmin-sigma-bounds. In this section we fill the gap between these two relations with matrices of minors. No proof in this section uses Sections 5.1 to 5.6. Only the remark after @thm:uinv-horn-product uses Section 5.3.

Let $A$ be an $m \times n$ matrix and $1 \le k \le \min(m, n)$. For sets $S \subseteq \{1, \dots, m\}$ and $T \subseteq \{1, \dots, n\}$ with $k$ elements, $A[S, T]$ is the $k \times k$ matrix of the entries of $A$ in the rows $S$ and the columns $T$. We list the sets with $k$ elements in lexicographic order. A set $S = \{s_1 < \dots < s_k\}$ comes before $T = \{t_1 < \dots < t_k\}$ when $s_r < t_r$ at the first place $r$ where the two lists differ. For $k = 2$ and $n = 3$ the order is $\{1, 2\}, \{1, 3\}, \{2, 3\}$.

The $k$-th **compound matrix** $C_k(A)$ is the $\binom{m}{k} \times \binom{n}{k}$ matrix with the entry $\det A[S, T]$ in the row $S$ and the column $T$. By @prop:wedge-compound it is the matrix of the map $\Lambda^kA$ on the exterior powers, in the bases $e_S$ listed in this order. So $C_1(A) = A$, and $C_n(A) = (\det A)$ for a square matrix $A$ of size $n$.

::: proposition prop:uinv-compound (Compound matrices) {lean="none: Mathlib has the basis of an exterior power, but not the compound matrix of a matrix"}
Let $1 \le k$, with $k$ at most each size below.

1. $C_k(AB) = C_k(A)C_k(B)$ for an $m \times n$ matrix $A$ and an $n \times q$ matrix $B$.
2. $C_k(A^*) = C_k(A)^*$, and $C_k(I_n)$ is the identity matrix.
3. If $U \in M_n$ is unitary, then $C_k(U)$ is unitary.
4. If $T \in M_n$ is upper triangular, then $C_k(T)$ is upper triangular, and its diagonal entry in the row $S = \{s_1 < \dots < s_k\}$ is $t_{s_1s_1} \cdots t_{s_ks_k}$. If $T$ is diagonal, then $C_k(T)$ is diagonal.
5. If $A \in M_n$ has the eigenvalues $\lambda_1, \dots, \lambda_n$, with multiplicity, then the eigenvalues of $C_k(A)$, with multiplicity, are the $\binom{n}{k}$ products $\lambda_{s_1} \cdots \lambda_{s_k}$ with $s_1 < \dots < s_k$.
6. The singular values of $C_k(A)$ for $A \in M_n$ are the products $\sigma_{s_1}(A) \cdots \sigma_{s_k}(A)$ with $s_1 < \dots < s_k$. In particular $\sigma_1(C_k(A)) = \sigma_1(A) \cdots \sigma_k(A)$.
7. Let $A \in M_n$ and $Av_j = \lambda_jv_j$ for $j = 1, \dots, k$, and let $X$ be the $n \times k$ matrix with the columns $v_1, \dots, v_k$. Then the column $C_k(X)$ satisfies $C_k(A)C_k(X) = \lambda_1 \cdots \lambda_k \, C_k(X)$, and $C_k(X) \ne 0$ if and only if $\operatorname{rank} X = k$.
:::

::: proof
Part 1 is the product rule of @prop:wedge-compound.

Part 2. The matrix $A^*[S, T]$ is $(A[T, S])^*$, and $\det Y^* = \overline{\det Y}$. So the entry $(S, T)$ of $C_k(A^*)$ is the conjugate of the entry $(T, S)$ of $C_k(A)$. For the identity, $I[S, S] = I_k$ has the determinant $1$. If $S \ne T$, choose $s \in S$ with $s \notin T$. The row of $I[S, T]$ that comes from $s$ is $0$, so $\det I[S, T] = 0$.

Part 3. By parts 1 and 2, $C_k(U)^*C_k(U) = C_k(U^*U) = C_k(I_n) = I$.

Part 4. Let $S = \{s_1 < \dots < s_k\}$ come after $R = \{r_1 < \dots < r_k\}$, and let $p$ be the first place with $s_p \ne r_p$, so $s_p > r_p$. In $T[S, R]$ take a row $i \ge p$ and a column $j \le p$. Then $s_i \ge s_p > r_p \ge r_j$, so the entry $t_{s_ir_j}$ is $0$. Thus the first $p$ columns of $T[S, R]$ have nonzero entries only in the first $p - 1$ rows. These $p$ columns lie in a space of dimension $p - 1$, so they are linearly dependent, and $\det T[S, R] = 0$. So the entries of $C_k(T)$ below the diagonal are $0$. The matrix $T[S, S]$ is upper triangular with the diagonal $t_{s_1s_1}, \dots, t_{s_ks_k}$, which gives the diagonal entries. If $T$ is diagonal, then $T$ and $T^*$ are upper triangular, so by part 2 both $C_k(T)$ and $C_k(T)^*$ are upper triangular.

Part 5. By @thm:spec-schur, $A = QTQ^*$ with $Q$ unitary and $T$ upper triangular. The characteristic polynomial of $T$ is $\prod_i (t - t_{ii})$, so the diagonal of $T$ is $\lambda_1, \dots, \lambda_n$ in some order. By parts 1 to 3, $C_k(A) = C_k(Q)C_k(T)C_k(Q)^{-1}$. So $C_k(A)$ has the same eigenvalues as the upper triangular matrix $C_k(T)$, which are its diagonal entries, and part 4 gives them.

Part 6. By @cor:spec-svd, $A = U\Sigma V^*$ with $U, V$ unitary and $\Sigma = \operatorname{diag}(\sigma_1(A), \dots, \sigma_n(A))$. By parts 1 to 4, $C_k(A) = C_k(U)C_k(\Sigma)C_k(V)^*$, where $C_k(U)$ and $C_k(V)$ are unitary and $D = C_k(\Sigma)$ is diagonal with the entries $\sigma_{s_1}(A) \cdots \sigma_{s_k}(A) \ge 0$. Then $C_k(A)^*C_k(A) = C_k(V)D^2C_k(V)^*$ has the eigenvalues $(\sigma_{s_1}(A) \cdots \sigma_{s_k}(A))^2$. Their square roots are the singular values. Since $s_r \ge r$ and the $\sigma_i(A)$ decrease, each product is at most $\sigma_1(A) \cdots \sigma_k(A)$, which is the product for $S = \{1, \dots, k\}$.

Part 7. The column $j$ of $AX$ is $\lambda_jv_j$, so $AX = X\Lambda$ with $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_k)$. By part 1, $C_k(A)C_k(X) = C_k(AX) = C_k(X)C_k(\Lambda)$, and $C_k(\Lambda)$ is the $1 \times 1$ matrix $(\det \Lambda) = (\lambda_1 \cdots \lambda_k)$. The entries of $C_k(X)$ are the numbers $\det X[S, \{1, \dots, k\}]$. If $\operatorname{rank} X = k$, then $X$ has $k$ linearly independent rows, and the minor of these rows is not $0$. If $\operatorname{rank} X < k$, then every $k$ rows of $X$ are dependent, and every minor is $0$.
:::

Part 7 says that the minors of $k$ eigenvectors form an eigenvector of $C_k(A)$ when the eigenvectors are independent. Chapter 9 uses this for totally positive matrices.

::: example ex:uinv-compound-three (A second compound matrix)
Let
$$ M = \begin{pmatrix} 2 & 1 & 0 \\ 1 & 2 & 1 \\ 0 & 1 & 2 \end{pmatrix} . $$
With the sets $\{1, 2\}, \{1, 3\}, \{2, 3\}$ in this order, the nine minors give
$$ C_2(M) = \begin{pmatrix} 3 & 2 & 1 \\ 2 & 4 & 2 \\ 1 & 2 & 3 \end{pmatrix} . $$
For example the entry in the row $\{1, 3\}$ and the column $\{1, 2\}$ is $\det \begin{pmatrix} 2 & 1 \\ 0 & 1 \end{pmatrix} = 2$. The eigenvalues of $M$ are $2 + \sqrt 2$, $2$ and $2 - \sqrt 2$. Their products in pairs are $4 + 2\sqrt 2$, $4 - 2\sqrt 2$ and $(2 + \sqrt 2)(2 - \sqrt 2) = 2$. These are the eigenvalues of $C_2(M)$, as part 5 says: their sum is $10 = \operatorname{tr} C_2(M)$, and their product is $16 = \det C_2(M)$. Here $M$ and $C_2(M)$ are positive definite, so their singular values are their eigenvalues, and $\sigma_1(C_2(M)) = 4 + 2\sqrt 2 = \sigma_1(M)\sigma_2(M)$, as part 6 says.
:::

Now we fill the gap. We order the eigenvalues of $A \in M_n$ by their absolute values, $|\lambda_1(A)| \ge \dots \ge |\lambda_n(A)|$, and write $|\lambda(A)|$ for the list of the numbers $|\lambda_i(A)|$.

::: theorem thm:uinv-weyl-majorant (Weyl) {lean="none: Mathlib has no compound matrices and no singular values of a complex matrix"}
Let $A \in M_n$. Then $|\lambda(A)| \prec_{\log} \sigma(A)$, that is
$$ |\lambda_1(A) \cdots \lambda_k(A)| \le \sigma_1(A) \cdots \sigma_k(A) \qquad (k = 1, \dots, n) , $$
with equality for $k = n$.
:::

::: proof
Let $1 \le k \le n$. By part 5 of @prop:uinv-compound, $\mu = \lambda_1(A) \cdots \lambda_k(A)$ is an eigenvalue of $C_k(A)$. Let $y$ be an eigenvector with $\lVert y \rVert = 1$. By @eq:wmin-sigma-bounds and part 6,
$$ |\mu| = \lVert C_k(A)y \rVert \le \sigma_1(C_k(A)) = \sigma_1(A) \cdots \sigma_k(A) . $$
For $k = n$ we have $|\lambda_1 \cdots \lambda_n| = |\det A|$, and $|\det A|^2 = \det A^*A = \sigma_1(A)^2 \cdots \sigma_n(A)^2$.
:::

We call @thm:uinv-weyl-majorant **Weyl's majorant theorem**. Both lists are decreasing, so this is the log-majorization of @def:majz-log. With @prop:majz-log for $f(t) = t^p$ it gives sums.

::: corollary cor:uinv-weyl-sums (Sums of powers) {lean="none: Mathlib has no singular values of a complex matrix"}
Let $A \in M_n$ and $p > 0$. Then
$$ \sum_{i = 1}^k |\lambda_i(A)|^p \le \sum_{i = 1}^k \sigma_i(A)^p \qquad (k = 1, \dots, n) . $$
:::

::: proof
The function $f(t) = t^p$ is increasing on $[0, \infty)$, and $f(e^t) = e^{pt}$ is convex. By @thm:uinv-weyl-majorant and @prop:majz-log, $|\lambda(A)|^p \prec_w \sigma(A)^p$. Both lists are decreasing, so the partial sums are the sums of the first $k$ entries.
:::

For $p = 1$ and $k = n$ this gives $|\operatorname{tr} A| \le \sum_i |\lambda_i| \le \sum_i \sigma_i$. For $p = 2$ and $k = n$ it gives $\sum_i |\lambda_i|^2 \le \operatorname{tr} A^*A$, which is Schur's inequality of Chapter 1. @fig:uinv-weyl compares the two lists for a random matrix.

::: figure fig:uinv-weyl {fig=a17-uinv-weyl width=0.95}
For a random real $8 \times 8$ matrix $A$ with a fixed seed, the sums $\sum_{i \le k} \log |\lambda_i(A)|$ (blue, round dots) and $\sum_{i \le k} \log \sigma_i(A)$ (orange, hollow dots) for $k = 1, \dots, 8$. See that the blue line stays below the orange line, as @thm:uinv-weyl-majorant says, and that the two lines meet at $k = 8$, where both sums are $\log |\det A|$.
:::

The same method compares the singular values of a product with those of the factors. We write $\sigma(A)\sigma(B)$ for the list with the entries $\sigma_i(A)\sigma_i(B)$. It is decreasing.

::: theorem thm:uinv-horn-product (Horn) {lean="none: Mathlib has no compound matrices and no singular values of a complex matrix"}
Let $A, B \in M_n$. Then $\sigma(AB) \prec_{\log} \sigma(A)\sigma(B)$, that is
$$ \sigma_1(AB) \cdots \sigma_k(AB) \le \sigma_1(A) \cdots \sigma_k(A) \, \sigma_1(B) \cdots \sigma_k(B) \qquad (k = 1, \dots, n) , $$
with equality for $k = n$.
:::

::: proof
For matrices $X$ and $Y$ of fitting sizes, @eq:wmin-sigma-bounds gives $\lVert XYx \rVert \le \sigma_1(X)\lVert Yx \rVert \le \sigma_1(X)\sigma_1(Y)\lVert x \rVert$, so $\sigma_1(XY) \le \sigma_1(X)\sigma_1(Y)$. By parts 1 and 6 of @prop:uinv-compound,
$$ \sigma_1(AB) \cdots \sigma_k(AB) = \sigma_1(C_k(A)C_k(B)) \le \sigma_1(C_k(A))\,\sigma_1(C_k(B)) , $$
and the right side is the product of the two products. For $k = n$ both sides are $|\det AB| = |\det A||\det B|$, as in the last proof.
:::

As before, @prop:majz-log gives $\sum_{i \le k} \sigma_i(AB)^p \le \sum_{i \le k} \sigma_i(A)^p\sigma_i(B)^p$ for $p > 0$. With Fan's dominance theorem of Section 5.3, $\lVert AB \rVert_\Phi \le \Phi(\sigma(A)\sigma(B))$ for every symmetric gauge function $\Phi$.

The theorem compares products, not single singular values. The bound $\sigma_j(AB) \le \sigma_j(A)\sigma_j(B)$ is false in general. For $A = \operatorname{diag}(1, 0.1)$ and $B = \operatorname{diag}(0.1, 1)$ we get $\sigma(AB) = (0.1, 0.1)$ and $\sigma(A)\sigma(B) = (1, 0.01)$, so $\sigma_2(AB) > \sigma_2(A)\sigma_2(B)$. The products are $0.01$ on both sides.

::: check chk:uinv-compound
1. Find $C_2(\operatorname{diag}(a, b, c))$.
2. Check @thm:uinv-weyl-majorant for $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, whose singular values are $(\sqrt 5 \pm 1)/2$.
3. Let $A \in M_n$ be invertible. Why is $C_k(A)$ invertible, and what is its inverse?
:::
