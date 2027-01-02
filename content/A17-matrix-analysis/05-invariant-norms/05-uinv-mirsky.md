---
title: Mirsky's theorem
---

How much can the singular values change when a matrix changes? For the operator norm, Weyl's inequalities give $|\sigma_i(A) - \sigma_i(B)| \le \lVert A - B \rVert$ for each $i$. Mirsky's theorem bounds the whole list of changes in every unitarily invariant norm. Its proof applies Lidskii's theorem to the Hermitian matrices
$$ J(A) = \begin{pmatrix} 0 & A \\ A^* & 0 \end{pmatrix} \in H_{2n} . $$
For a list $d$, the list $|d|$ has the entries $|d_i|$ as in Section 5.2.

::: theorem thm:uinv-mirsky (Mirsky) {lean="none: Mathlib has no majorization and no unitarily invariant norms"}
Let $A, B \in M_n$. Then
$$ |\sigma(A) - \sigma(B)| \prec_w \sigma(A - B) . $$
Hence $\Phi(\sigma(A) - \sigma(B)) \le \lVert A - B \rVert_\Phi$ for every symmetric gauge function $\Phi$ on $\mathbb{R}^n$.
:::

::: proof
Put $d_i = \sigma_i(A) - \sigma_i(B)$. By @lem:wmin-jordan-wielandt with $m = n$, the eigenvalues of $J(A)$ are $\pm\sigma_i(A)$ for the $i$ with $\sigma_i(A) > 0$, and $0$ for the rest. In decreasing order,
$$ \lambda(J(A)) = (\sigma_1(A), \dots, \sigma_n(A), -\sigma_n(A), \dots, -\sigma_1(A)) . $$
The same holds for $B$ and for $A - B$. Since $J(A) - J(B) = J(A - B)$, @thm:shor-lidskii gives
$$ w = (d_1, \dots, d_n, -d_n, \dots, -d_1) \prec \lambda(J(A - B)) . $$
Let $1 \le k \le n$. The $k$ largest entries of $\lambda(J(A - B))$ are $\sigma_1(A - B), \dots, \sigma_k(A - B)$, so $S_k(w) \le \sum_{i \le k} \sigma_i(A - B)$.

We show that $S_k(w) = S_k(|d|)$. The $2n$ positions of $w$ form $n$ pairs: for each $i$, one position holds $d_i$ and one holds $-d_i$. Choose, for each of $k$ indices $i$ with the largest $|d_i|$, the position of the pair that holds $|d_i|$. These $k$ positions give the sum $S_k(|d|)$, so $S_k(w) \ge S_k(|d|)$ by @eq:majz-max-form. Conversely take any $k$ positions. If both positions of a pair are taken, they add $0$. If one position of the pair $i$ is taken, it adds at most $|d_i|$. At most $k$ pairs are touched, so the sum is at most $S_k(|d|)$. Thus $S_k(|d|) = S_k(w) \le \sum_{i \le k} \sigma_i(A - B)$ for each $k \le n$. This is the weak majorization.

Both lists have entries $\ge 0$. By part 2 of @lem:uinv-gauge-monotone, $\Phi(\sigma(A) - \sigma(B)) = \Phi(|d|) \le \Phi(\sigma(A - B))$.
:::

We call @thm:uinv-mirsky **Mirsky's theorem on singular values**. For $\Phi = \Phi_\infty$ it gives back $\max_i |\sigma_i(A) - \sigma_i(B)| \le \lVert A - B \rVert$, and for the Frobenius norm it gives
$$ \sum_{i = 1}^n (\sigma_i(A) - \sigma_i(B))^2 \le \lVert A - B \rVert_F^2 . $$

The first use is the best approximation of low rank. By @lem:wmin-jordan-wielandt, a matrix $A$ of rank $r$ can be written as $A = \sum_{i = 1}^r \sigma_i(A) f_iv_i^*$ with orthonormal vectors $f_1, \dots, f_r$ and orthonormal vectors $v_1, \dots, v_r$. For $k \ge 0$ put
$$ A_k = \sum_{i = 1}^{\min(k, r)} \sigma_i(A) f_iv_i^* , $$
so $A_0 = 0$ and $A_k = A$ for $k \ge r$. Also $\sigma_i(B) = 0$ for $i > \operatorname{rank} B$, since $B^*B$ has the same rank as $B$.

::: corollary cor:uinv-low-rank (Best approximation of low rank) {lean="none: Mathlib has no singular value decomposition of a complex matrix"}
Let $A \in M_n$ and $k \ge 0$. Then $\operatorname{rank} A_k \le k$, and for every $B \in M_n$ with $\operatorname{rank} B \le k$ and every symmetric gauge function $\Phi$,
$$ \lVert A - A_k \rVert_\Phi = \Phi(\sigma_{k + 1}(A), \dots, \sigma_n(A), 0, \dots, 0) \le \lVert A - B \rVert_\Phi , $$
where the list has $n$ entries.
:::

::: proof
The matrix $A_k$ is a sum of at most $k$ matrices of rank $1$, so its rank is at most $k$. Put $E = A - A_k = \sum_{k < i \le r} \sigma_i(A) f_iv_i^*$. Since the $f_i$ are orthonormal, $E^*E = \sum_{k < i \le r} \sigma_i(A)^2 v_iv_i^*$, and the $v_i$ are orthonormal. So $E^*E$ has the eigenvalues $\sigma_i(A)^2$ for $k < i \le r$ and $0$ otherwise. Thus $\sigma(E)$ is the list $z = (\sigma_{k + 1}(A), \dots, \sigma_n(A), 0, \dots, 0)$, and $\lVert E \rVert_\Phi = \Phi(z)$.

Now let $\operatorname{rank} B \le k$, so $\sigma_i(B) = 0$ for $i > k$. Let $y$ be the list $z$ moved $k$ places to the right, $y = (0, \dots, 0, \sigma_{k + 1}(A), \dots, \sigma_n(A))$. Then $\Phi(y) = \Phi(z)$. For $i \le k$ we have $|y_i| = 0 \le |\sigma_i(A) - \sigma_i(B)|$, and for $i > k$ we have $|y_i| = \sigma_i(A) = |\sigma_i(A) - \sigma_i(B)|$. By part 1 of @lem:uinv-gauge-monotone and @thm:uinv-mirsky,
$$ \Phi(z) = \Phi(y) \le \Phi(\sigma(A) - \sigma(B)) \le \lVert A - B \rVert_\Phi . $$
For $k \ge n$ the list $z$ is $0$, and the claim is clear.
:::

So one matrix $A_k$ is a best approximation of rank at most $k$ in all unitarily invariant norms at once. For real matrices and the operator norm or the Frobenius norm, this is the theorem of Eckart and Young (@thm:eckart-young). In Section 5.1 we saw that other best approximations can exist in some norms.

::: example ex:uinv-rank-one-three (A best approximation of rank 1)
Let
$$ A = \begin{pmatrix} 2 & 1 & 0 \\ 1 & 2 & 0 \\ 0 & 0 & 1 \end{pmatrix} . $$
It is real symmetric with the eigenvectors $u = (1, 1, 0)/\sqrt 2$, $u' = (1, -1, 0)/\sqrt 2$ and $e_3$, and the eigenvalues $3, 1, 1$. They are $\ge 0$, so they are also the singular values, and $A_1 = 3uu^T$:
$$ A_1 = \begin{pmatrix} 3/2 & 3/2 & 0 \\ 3/2 & 3/2 & 0 \\ 0 & 0 & 0 \end{pmatrix} , \qquad A - A_1 = \begin{pmatrix} 1/2 & -1/2 & 0 \\ -1/2 & 1/2 & 0 \\ 0 & 0 & 1 \end{pmatrix} . $$
The error $A - A_1 = u'u'^T + e_3e_3^T$ has the singular values $1, 1, 0$. So the smallest distance from $A$ to a matrix of rank at most $1$ is $1$ in the operator norm. It is $\sqrt 2$ in the Frobenius norm and $2$ in the trace norm. In the operator norm the matrices $(3 + t)uu^T$ with $|t| \le 1$ are at the distance $\max(|t|, 1) = 1$ too.
:::

For Hermitian matrices we can compare eigenvalues, which carry signs, in place of singular values.

::: theorem thm:uinv-hermitian (Eigenvalues of Hermitian matrices) {lean="none: Mathlib has no majorization and no unitarily invariant norms"}
Let $A, B \in H_n$, with the eigenvalues in decreasing order. For every symmetric gauge function $\Phi$ on $\mathbb{R}^n$,
$$ \Phi(\lambda(A) - \lambda(B)) \le \lVert A - B \rVert_\Phi . $$
:::

::: proof
By @thm:shor-lidskii, $\lambda(A) - \lambda(B) \prec \lambda(A - B)$. By part 4 of @thm:majz-hlp, $\lambda(A) - \lambda(B) = \sum_P t_PP\lambda(A - B)$ with weights $t_P \ge 0$ of sum $1$. So
$$ \Phi(\lambda(A) - \lambda(B)) \le \sum_P t_P\Phi(P\lambda(A - B)) = \Phi(\lambda(A - B)) . $$
For a Hermitian matrix $C$ we have $C^*C = C^2$, with the eigenvalues $\lambda_i(C)^2$. So $\sigma(C) = |\lambda(C)|^\downarrow$, and $\Phi(\lambda(C)) = \Phi(\sigma(C)) = \lVert C \rVert_\Phi$. Take $C = A - B$.
:::

Both lists must be in the same order. For $A = B = \operatorname{diag}(1, 0)$ the list $\lambda^\downarrow(A) - \lambda^\uparrow(B) = (1, -1)$ is not $0$, although $A - B = 0$.

::: check chk:uinv-mirsky
1. Find $A_1$ for $A = \operatorname{diag}(1, 4, 2)$, and the distance from $A$ to the matrices of rank at most $1$ in the trace norm.
2. Check @thm:uinv-mirsky for $A = \operatorname{diag}(3, 1)$ and $B = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, whose singular values are $(\sqrt 5 \pm 1)/2$.
3. Why does a matrix of rank at most $k$ have $\sigma_{k + 1} = 0$?
:::
