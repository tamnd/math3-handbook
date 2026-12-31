---
title: Schur's theorem
---

Write $A = U \Lambda U^*$ with $U$ unitary and $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$, by the spectral theorem (@thm:spec-complex). Then each diagonal entry of $A$ is an average of the eigenvalues with weights $|u_{ij}|^2$. The weights in a row add up to $1$, and so do the weights in a column. Chapter 3 turns this remark into majorization.

::: theorem thm:shor-schur (Schur) {lean="none: Mathlib has the eigenvalues of a Hermitian matrix, but no majorization"}
Let $A \in H_n$ have the diagonal $d = (a_{11}, \dots, a_{nn})$. Let $A = U \Lambda U^*$ with $U$ unitary and $\Lambda = \operatorname{diag}(\lambda(A))$. Then the matrix $D$ with the entries $d_{ij} = |u_{ij}|^2$ is doubly stochastic, $d = D\lambda(A)$, and so
$$ d \prec \lambda(A) . $$
:::

::: proof
The entry $(i, i)$ of $U \Lambda U^*$ is
$$ a_{ii} = \sum_{j = 1}^n u_{ij} \lambda_j \overline{u_{ij}} = \sum_{j = 1}^n |u_{ij}|^2 \lambda_j , $$
so $d = D\lambda(A)$. The entries of $D$ are $\ge 0$. The sum of row $i$ of $D$ is the squared length of row $i$ of $U$, and this is $1$ since $UU^* = I$. The sum of column $j$ is the squared length of column $j$ of $U$, and this is $1$ since $U^*U = I$. So $D$ is doubly stochastic, and @thm:majz-doubly-stochastic gives $d \prec \lambda(A)$.
:::

The matrices $D$ of the proof have a name. A matrix of the form $(|u_{ij}|^2)$ with $U$ unitary is a **unistochastic matrix**. The proof shows that each unistochastic matrix is doubly stochastic. For $n = 2$ the converse holds: each doubly stochastic $2 \times 2$ matrix is $\begin{pmatrix} t & 1 - t \\ 1 - t & t \end{pmatrix}$ with $0 \le t \le 1$, and it comes from the rotation with $\cos^2 \theta = t$. For $n = 3$ the converse fails, as @sec:shor-pinching shows.

The theorem gives $a_{11} + \dots + a_{kk} \le \lambda_1(A) + \dots + \lambda_k(A)$, and the same bound for any $k$ diagonal entries. For $k = 1$ this is the bound $a_{ii} \le \lambda_1(A)$ of @sec:shor-opening. For $n \ge 4$ the bounds with $k = 2$ say more. Take the eigenvalues $(2, 1, 1, 0)$ and the list $d = (2, 2, 0, 0)$. Each entry of $d$ lies in $[0, 2]$, and the total is $4$. But $d_1 + d_2 = 4 > 3 = \lambda_1 + \lambda_2$, so no Hermitian matrix with these eigenvalues has the diagonal $d$.

The partial sums of the diagonal also come from Ky Fan's maximum principle. With $E = (e_1, \dots, e_k)$ we have $a_{11} + \dots + a_{kk} = \operatorname{tr}(E^*AE)$, and @eq:wmin-ky-fan bounds this trace. The proof above gives more: it writes the diagonal as $D\lambda(A)$ with a matrix $D$ of a special kind.

For a matrix that is not Hermitian, we compare the sizes of the diagonal entries with the singular values. Recall from @sec:majz-weak that $x \prec_w y$ means $S_k(x) \le S_k(y)$ for $k = 1, \dots, n$, with no condition on the totals.

::: proposition prop:shor-singular-diagonal (The diagonal and the singular values) {lean="none: Mathlib has the singular value decomposition only in special forms, and no majorization"}
Let $A$ be a complex $n \times n$ matrix. Then
$$ (|a_{11}|, \dots, |a_{nn}|) \prec_w (\sigma_1(A), \dots, \sigma_n(A)) . $$
:::

::: proof
By @cor:spec-svd, $A = U \Sigma V^*$ with $U$ and $V$ unitary and $\Sigma = \operatorname{diag}(\sigma_1, \dots, \sigma_n)$, where $\sigma_j = \sigma_j(A)$. Then $a_{ii} = \sum_j u_{ij} \sigma_j \overline{v_{ij}}$, and the triangle inequality gives
$$ |a_{ii}| \le \sum_{j = 1}^n |u_{ij}| \, |v_{ij}| \, \sigma_j . $$
Let $S$ be the matrix with the entries $s_{ij} = |u_{ij}| \, |v_{ij}|$. By the inequality $pq \le (p^2 + q^2)/2$ for real $p, q$, the sum of row $i$ of $S$ is at most
$$ \frac12 \sum_{j = 1}^n \big( |u_{ij}|^2 + |v_{ij}|^2 \big) = \frac12 (1 + 1) = 1 , $$
since the rows of $U$ and of $V$ are unit vectors. In the same way each column sum is at most $1$. So $S$ is doubly substochastic. The list $\sigma = (\sigma_1, \dots, \sigma_n)$ has entries $\ge 0$, so $S\sigma \prec_w \sigma$ by @thm:majz-weak.

Put $x = (|a_{11}|, \dots, |a_{nn}|)$ and $u = S\sigma$, so that $x_i \le u_i$ for each $i$. The sum of the $k$ largest entries of $x$ is the sum of $x_i$ over some set $K$ of $k$ indices. It is at most the sum of $u_i$ over $K$, and this is at most $S_k(u)$. So $S_k(x) \le S_k(u) \le S_k(\sigma)$ for each $k$.
:::

The matrix $S$ need not be doubly stochastic, and the order $\prec_w$ cannot become $\prec$. For $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ the diagonal is $(0, 0)$ and the singular values are $1$ and $0$. Here we can take $U = I$ and $V = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, and then $S = 0$.

::: check chk:shor-schur
1. Is $(5/2, 1, 1/2)$ the diagonal of a Hermitian matrix with the eigenvalues $3, 1, 0$? Is $(5/2, 3/2, 0)$? Is $(7/2, 1/2, 0)$?
2. Find the unistochastic matrix of $U = \frac{1}{\sqrt 2}\begin{pmatrix} 1 & 1 \\ i & -i \end{pmatrix}$.
3. Check the proposition for $A = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$, whose singular values are $\sqrt 2 + 1$ and $\sqrt 2 - 1$.
:::
