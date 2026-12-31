---
title: One best approximation for many norms
---

Let $A = \operatorname{diag}(3, 1)$. We look for a matrix $B$ of rank at most $1$ that is as near to $A$ as possible. The distance is $\lVert A - B \rVert$ for a norm on $M_2$, and we try three norms. The operator norm is $\lVert X \rVert = \sigma_1(X)$, by @eq:wmin-sigma-bounds. The Frobenius norm is $\lVert X \rVert_F = (\sum_{i, j} |x_{ij}|^2)^{1/2}$, and $\lVert X \rVert_F^2 = \operatorname{tr} X^*X = \sigma_1(X)^2 + \sigma_2(X)^2$. The trace norm is $\sigma_1(X) + \sigma_2(X)$. All three are functions of the singular values.

First a lower bound. If $B$ has rank at most $1$, then $\sigma_2(B) = 0$. Part 1 of @thm:wmin-singular with $i = 2$ and $j = 1$ gives
$$ 1 = \sigma_2(A) = \sigma_2(B + (A - B)) \le \sigma_2(B) + \sigma_1(A - B) = \sigma_1(A - B) . $$
So the distance is at least $1$ in each of the three norms, since each of them is at least $\sigma_1(X)$. The matrix $B_0 = \operatorname{diag}(3, 0)$ has rank $1$, and $A - B_0 = \operatorname{diag}(0, 1)$ has the singular values $1$ and $0$. Its norm is $1$ in all three norms. So $B_0$ is a nearest matrix of rank at most $1$ in all three norms, and the distance is $1$ in each.

In the operator norm $B_0$ is not the only nearest matrix. For $B_t = \operatorname{diag}(t, 0)$ we get $\lVert A - B_t \rVert = \max(|3 - t|, 1)$. This is $1$ for each $t$ with $2 \le t \le 4$. In the Frobenius norm the distance to $B_t$ is $\sqrt{(3 - t)^2 + 1}$, and in the trace norm it is $|3 - t| + 1$. These two are $1$ only at $t = 3$. @fig:uinv-lowrank shows the three curves.

The three norms do not always agree. Compare $X = \operatorname{diag}(3, 0)$ and $Y = \operatorname{diag}(2.5, 2.5)$:

| Norm | $X$ | $Y$ |
| --- | --- | --- |
| operator | $3$ | $2.5$ |
| Frobenius | $3$ | $\sqrt{12.5} \approx 3.536$ |
| trace | $3$ | $5$ |

In the operator norm $X$ is the larger matrix, and in the other two norms $Y$ is the larger one. Section 5.3 shows when one matrix is smaller than another in all such norms at once.

What do the three norms have in common? Let $U$ and $V$ be unitary. Then $(UAV)^*(UAV) = V^*A^*AV = V^{-1}(A^*A)V$ is similar to $A^*A$, so it has the same eigenvalues. Thus $\sigma(UAV) = \sigma(A)$, where $\sigma(A) = (\sigma_1(A), \dots, \sigma_n(A))$ is the list of the singular values. A norm that depends only on $\sigma(A)$ satisfies $N(UAV) = N(A)$ for all unitary $U$ and $V$. Such a norm is called a unitarily invariant norm. The converse holds as well: if $N(UAV) = N(A)$ for all unitary $U$ and $V$, then the singular value decomposition $A = U\operatorname{diag}(\sigma(A))V$ gives $N(A) = N(\operatorname{diag}(\sigma(A)))$. So a unitarily invariant norm depends only on the singular values. Section 5.2 finds all the functions of $\sigma(A)$ that are norms. Sections 5.3 and 5.4 compare these norms and find their duals. Sections 5.5 and 5.6 use them to find nearest matrices, and Sections 5.7 and 5.8 turn to products.

Not every common norm is unitarily invariant. The norm $N(A) = \max_{i, j} |a_{ij}|$ gives $N(I) = 1$. The real orthogonal matrix
$$ Q = \frac{1}{\sqrt 2} \begin{pmatrix} 1 & 1 \\ -1 & 1 \end{pmatrix} $$
satisfies $N(Q) = 1/\sqrt 2$, although $Q = QI$ comes from $I$ by a unitary factor.

::: check chk:uinv-opening
1. Find the distance from $\operatorname{diag}(3, 1)$ to $\operatorname{diag}(2, 0)$ in the three norms.
2. Find $\sigma(X)$ for $X = \begin{pmatrix} 0 & 2 \\ 0 & 0 \end{pmatrix}$, and its three norms.
3. Is $N(A) = |a_{11}| + |a_{22}|$ a unitarily invariant norm on $M_2$?
:::
