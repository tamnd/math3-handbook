---
title: Sums of the largest eigenvalues
---

The largest eigenvalue is the maximum of $x^*Ax$ over the unit vectors $x$. Over two orthonormal vectors, the maximum of $x_1^*Ax_1 + x_2^*Ax_2$ is $\lambda_1(A) + \lambda_2(A)$. Let $U$ be the $n \times k$ matrix with the columns $x_1, \dots, x_k$. The columns are orthonormal if and only if $U^*U = I_k$, and then
$$ \operatorname{tr}(U^*AU) = \sum_{j = 1}^k x_j^*Ax_j . $$
Section 2.4 calls $U^*AU$ a compression of $A$.

::: theorem thm:wmin-ky-fan (Ky Fan) {lean="none: Mathlib has the trace and the eigenvalues of a Hermitian matrix, but not this maximum"}
Let $A \in H_n$ and $1 \le k \le n$. Then
$$ \lambda_1(A) + \dots + \lambda_k(A) = \max \{ \operatorname{tr}(U^*AU) : U \in \mathbb{C}^{n \times k}, \ U^*U = I_k \} . $$ {#eq:wmin-ky-fan}
The maximum is reached at $U = (u_1, \dots, u_k)$ for each eigenbasis $u_1, \dots, u_n$ of $A$.
:::

We call @eq:wmin-ky-fan **Ky Fan's maximum principle**. For $k = 1$ it is the bound $x^*Ax \le \lambda_1(A)$ of @thm:rayleigh, which holds over $\mathbb{C}$ by @eq:man-rayleigh-average. The proof reduces the theorem to a statement on weights.

::: proof
Let $u_1, \dots, u_n$ be an eigenbasis of $A$, and let $x_1, \dots, x_k$ be the columns of $U$. Each $x_j$ has the coordinates $u_i^*x_j$ in the eigenbasis, so @eq:man-rayleigh-average gives
$$ \operatorname{tr}(U^*AU) = \sum_{j = 1}^k \sum_{i = 1}^n \lambda_i(A)|u_i^*x_j|^2 = \sum_{i = 1}^n \lambda_i(A) w_i, \qquad w_i = \sum_{j = 1}^k |u_i^*x_j|^2 = \lVert U^*u_i \rVert^2 . $$
We show $0 \le w_i \le 1$ and $w_1 + \dots + w_n = k$. The matrix $P = UU^*$ satisfies $P^* = P$ and $P^2 = U(U^*U)U^* = P$. For each $v$ the vectors $Pv$ and $v - Pv$ are orthogonal, because $P^*(I - P) = P - P^2 = 0$. So $\lVert v \rVert^2 = \lVert Pv \rVert^2 + \lVert v - Pv \rVert^2 \ge \lVert Pv \rVert^2$. Now $w_i = u_i^*Pu_i = \lVert Pu_i \rVert^2 \le \lVert u_i \rVert^2 = 1$. Let $W$ be the unitary matrix with the columns $u_i$. Then
$$ \sum_i w_i = \operatorname{tr}(W^*PW) = \operatorname{tr}(P) = \operatorname{tr}(UU^*) = \operatorname{tr}(U^*U) = k . $$
Write $\lambda_i$ for $\lambda_i(A)$. Since $\lambda_i \ge \lambda_k$ for $i \le k$ and $\lambda_i \le \lambda_k$ for $i > k$,
$$ \sum_{i = 1}^n \lambda_iw_i - \sum_{i = 1}^k \lambda_i = \sum_{i \le k} (\lambda_i - \lambda_k)(w_i - 1) + \sum_{i > k} (\lambda_i - \lambda_k)w_i + \lambda_k \Big( \sum_{i = 1}^n w_i - k \Big) . $$ {#eq:wmin-weights}
In the first sum each term is at most $0$, since $w_i \le 1$. In the second sum each term is at most $0$, since $w_i \ge 0$. The last term is $0$. So $\operatorname{tr}(U^*AU) \le \lambda_1 + \dots + \lambda_k$. For $U = (u_1, \dots, u_k)$, the matrix $U^*AU$ is $\operatorname{diag}(\lambda_1, \dots, \lambda_k)$, and the trace is the sum.
:::

The proof also shows when the maximum is reached. If $\lambda_k(A) > \lambda_{k + 1}(A)$ and the trace is the maximum, then the second sum of @eq:wmin-weights is $0$, so $U^*u_i = 0$ for $i > k$. So the maximum is reached exactly when the columns of $U$ span $\operatorname{span}(u_1, \dots, u_k)$.

::: example
Take $U = (e_{j_1}, \dots, e_{j_k})$ for distinct indices $j_1, \dots, j_k$. Then $U^*AU$ is a principal submatrix, and the theorem gives
$$ a_{j_1j_1} + \dots + a_{j_kj_k} \le \lambda_1(A) + \dots + \lambda_k(A) . $$
So the sum of any $k$ diagonal entries is at most the sum of the $k$ largest eigenvalues. This is one half of I. Schur's theorem on the diagonal, and Chapter 4 proves the theorem with its converse by A. Horn.
:::

A maximum of linear functions is convex. This is the reason for the next corollary.

::: corollary cor:wmin-fan-sum (Sums of the largest eigenvalues) {lean="none: Mathlib does not have Ky Fan's maximum principle"}
Let $1 \le k \le n$ and put $f_k(A) = \lambda_1(A) + \dots + \lambda_k(A)$ for $A \in H_n$. Then for $A, B \in H_n$ and $0 \le t \le 1$:

1. $f_k(A + B) \le f_k(A) + f_k(B)$, and $f_n(A + B) = f_n(A) + f_n(B)$;
2. $f_k((1 - t)A + tB) \le (1 - t)f_k(A) + tf_k(B)$, so $f_k$ is a convex function on $H_n$.

In particular $\lambda_1$ is convex and $\lambda_n$ is concave on $H_n$.
:::

::: proof
Fix $U$ with $U^*U = I_k$. Then $\operatorname{tr}(U^*(A + B)U) = \operatorname{tr}(U^*AU) + \operatorname{tr}(U^*BU) \le f_k(A) + f_k(B)$ by @thm:wmin-ky-fan. Take the maximum over $U$ on the left. For $k = n$, $f_n$ is the trace, which is linear. For part 2, note $\lambda_i(cA) = c\lambda_i(A)$ for $c \ge 0$, since multiplication by $c$ keeps the order. So $f_k(cA) = cf_k(A)$, and part 1 gives $f_k((1 - t)A + tB) \le f_k((1 - t)A) + f_k(tB) = (1 - t)f_k(A) + tf_k(B)$. Finally $\lambda_n(A) = -\lambda_1(-A)$, and the negative of a convex function is concave.
:::

Part 1 says that $\lambda(A + B)$ has partial sums at most those of $\lambda(A) + \lambda(B)$, with the same total. Chapter 3 calls this relation majorization. The middle eigenvalues are neither convex nor concave in general, and @exr:wmin-lambda2-not-convex gives an example.

::: check chk:wmin-ky-fan
1. Let $A = \operatorname{diag}(3, 1, -2)$. Write down a $3 \times 2$ matrix $U$ with $U^*U = I$ and $\operatorname{tr}(U^*AU) = 4$, and one with $\operatorname{tr}(U^*AU) = 1$.
2. A Hermitian $3 \times 3$ matrix has the diagonal entries $4$, $1$ and $1$. What lower bounds does the example give for $\lambda_1(A)$ and for $\lambda_1(A) + \lambda_2(A)$?
3. Use @cor:wmin-fan-sum with $k = 1$ to prove $\lambda_1(A + B) \le \lambda_1(A) + \lambda_1(B)$, and compare with @cor:man-weyl.
:::
