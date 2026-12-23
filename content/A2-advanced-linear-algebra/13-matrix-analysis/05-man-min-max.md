---
title: Eigenvalues of Hermitian matrices
---

For a Hermitian matrix the answers of the last section become sharp. The eigenvalues are real by @thm:cip-self-adjoint-real, so we can order them, and we write $\lambda_1(A) \ge \lambda_2(A) \ge \dots \ge \lambda_n(A)$. The tool is the Rayleigh quotient of A1, now with the complex inner product:
$$ R_A(x) = \frac{\langle x, Ax \rangle}{\langle x, x \rangle}, \qquad x \ne 0 . $$
By @thm:spec-complex, $A$ has an orthonormal basis of eigenvectors $u_1, \dots, u_n$ with $A u_i = \lambda_i u_i$. Write $x = \sum_i c_i u_i$. Then
$$ R_A(x) = \frac{\sum_i \lambda_i |c_i|^2}{\sum_i |c_i|^2} , $$ {#eq:man-rayleigh-average}
a weighted average of the eigenvalues. This gives $\lambda_n \le R_A(x) \le \lambda_1$, as in @thm:rayleigh. The next theorem finds every $\lambda_k$ in the same way.

::: theorem thm:man-courant-fischer (Courant and Fischer) {lean="none: Mathlib has the largest and the smallest eigenvalue as extremes of the Rayleigh quotient, but not the min-max formula for each eigenvalue"}
Let $A$ be an $n \times n$ Hermitian matrix and $1 \le k \le n$. Then
$$ \lambda_k(A) = \max_{\dim S = k} \; \min_{x \in S, \, x \ne 0} R_A(x) = \min_{\dim S = n - k + 1} \; \max_{x \in S, \, x \ne 0} R_A(x) , $$ {#eq:man-courant-fischer}
where $S$ runs over the subspaces of $\mathbb{C}^n$ of the given dimension.
:::

::: proof
Let $S$ have dimension $k$, and let $T$ be the span of $u_k, \dots, u_n$, of dimension $n - k + 1$. Since $k + (n - k + 1) > n$, the two subspaces meet in a vector $x \ne 0$. For this $x$ only $\lambda_k, \dots, \lambda_n$ have weight in @eq:man-rayleigh-average, so $R_A(x) \le \lambda_k$. So the minimum over each $S$ is at most $\lambda_k$. For $S$ the span of $u_1, \dots, u_k$, every $x \in S$ has $R_A(x) \ge \lambda_k$, so the maximum is $\lambda_k$. The second form follows in the same way, or from the first form for $-A$, since $\lambda_k(-A) = -\lambda_{n - k + 1}(A)$.
:::

The theorem describes $\lambda_k$ without the eigenvectors, and so it compares the eigenvalues of different matrices. The first result is H. Weyl's inequality of 1912 [@weyl1912].

::: corollary cor:man-weyl (Weyl) {lean="none: the proof needs the Courant-Fischer formula, which Mathlib does not have"}
Let $A$ and $E$ be $n \times n$ Hermitian matrices. For every $k$,
$$ \lambda_k(A) + \lambda_n(E) \le \lambda_k(A + E) \le \lambda_k(A) + \lambda_1(E) . $$
So $|\lambda_k(A + E) - \lambda_k(A)| \le \lVert E \rVert_2$.
:::

::: proof
For every $x \ne 0$, $R_{A + E}(x) = R_A(x) + R_E(x)$ and $\lambda_n(E) \le R_E(x) \le \lambda_1(E)$. Put these bounds into the first form of @eq:man-courant-fischer. For the last statement, $\lVert E \rVert_2$ is the largest $|\lambda_i(E)|$, since $E$ is normal.
:::

So the eigenvalues of a Hermitian matrix move by at most the size of the change, and the $k$-th eigenvalue moves to the $k$-th eigenvalue. This is the Hermitian form of Bauer and Fike with a matching of the eigenvalues. A1 proved a similar inequality for singular values in @lem:weyl-singular, and @exr:man-weyl-general gives the general form for eigenvalues.

The second result compares $A$ with a principal submatrix, which is what remains after we delete some rows and the same columns.

::: corollary cor:man-interlacing (Cauchy interlacing) {lean="none: the proof needs the Courant-Fischer formula, which Mathlib does not have"}
Let $A$ be an $n \times n$ Hermitian matrix, and let $B$ be the $(n - 1) \times (n - 1)$ matrix that remains after we delete row $i$ and column $i$. Then
$$ \lambda_1(A) \ge \lambda_1(B) \ge \lambda_2(A) \ge \lambda_2(B) \ge \dots \ge \lambda_{n - 1}(B) \ge \lambda_n(A) . $$
:::

::: proof
Let $W$ be the subspace of the $x \in \mathbb{C}^n$ with $x_i = 0$. Delete the entry $i$ of such an $x$ to get $y \in \mathbb{C}^{n - 1}$. Then $R_B(y) = R_A(x)$. So $\lambda_k(B)$ is the max-min of @eq:man-courant-fischer over the subspaces of $W$ of dimension $k$. The max over all subspaces of dimension $k$ is larger or equal, so $\lambda_k(B) \le \lambda_k(A)$. The min-max form of $\lambda_k(B)$ takes the subspaces of $W$ of dimension $(n - 1) - k + 1 = n - k$. Over all subspaces of $\mathbb{C}^n$ of dimension $n - k$ the min-max is $\lambda_{k + 1}(A)$, so $\lambda_k(B) \ge \lambda_{k + 1}(A)$.
:::

Apply the corollary again and again. The eigenvalues of the leading submatrices $A_1, A_2, \dots, A_n = A$ then form the pattern of @fig:man-interlacing, in which each row fills the gaps of the row above. The Lanczos method of Chapter 14 sees this pattern as it runs.

::: figure fig:man-interlacing {fig=a2-man-interlacing width=0.95}
The eigenvalues of the leading $k \times k$ submatrices $A_k$ of a symmetric $5 \times 5$ matrix $A$, one row for each $k$. Each eigenvalue of $A_{k-1}$ lies between two neighbouring eigenvalues of $A_k$ (dotted lines). The largest eigenvalue grows from $a_{11} = 2$ to $5.79$, and the smallest falls from $2$ to $-0.69$.
:::

::: check chk:man-min-max
1. A Hermitian $3 \times 3$ matrix has the eigenvalues $5$, $2$ and $-1$. What can you say about the eigenvalues of a $2 \times 2$ principal submatrix?
2. Each entry of a real symmetric $E$ has size at most $0.01$, and $E$ is $10 \times 10$. Bound the change of each eigenvalue of a symmetric $A$ when we add $E$.
3. Show that $a_{ii} \le \lambda_1(A)$ for every diagonal entry of a Hermitian $A$.
:::
