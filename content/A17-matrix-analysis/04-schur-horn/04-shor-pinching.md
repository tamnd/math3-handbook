---
title: Averages of a matrix over a group
---

Let $A \in H_4$ and $W = \operatorname{diag}(1, 1, -1, -1)$. Conjugation by $W$ changes the signs of the two blocks of size $2 \times 2$ off the diagonal and keeps the two blocks on the diagonal. So the average $\tfrac12 (A + WAW^*)$ is $A$ with the blocks off the diagonal replaced by $0$. An average of unitary conjugates of $A$ can delete parts of a matrix. This section studies such averages.

Fix sizes $n_1, \dots, n_k \ge 1$ with $n_1 + \dots + n_k = n$, and write each $n \times n$ matrix $A$ in blocks $A_{pq}$ of size $n_p \times n_q$. The **pinching** of $A$ is the block diagonal matrix
$$ \mathcal{C}(A) = \begin{pmatrix} A_{11} & & 0 \\ & \ddots & \\ 0 & & A_{kk} \end{pmatrix} . $$
It keeps the blocks on the diagonal and replaces the other blocks by $0$. When all blocks have size $1$, the pinching is the diagonal part $\operatorname{diag}(a_{11}, \dots, a_{nn})$.

::: proposition prop:shor-pinching (A pinching is an average) {lean="none: Mathlib has block matrices, but not this average"}
Let $\omega = e^{2\pi i/k}$, and let $W$ be the block diagonal matrix whose block $p$ is $\omega^{p - 1}I_{n_p}$. Then $W$ is unitary, and for each $n \times n$ matrix $A$
$$ \mathcal{C}(A) = \frac1k \sum_{m = 0}^{k - 1} W^mAW^{-m} . $$
If $A \in H_n$, then $\mathcal{C}(A) \in H_n$ and $\lambda(\mathcal{C}(A)) \prec \lambda(A)$.
:::

::: proof
$W$ is diagonal with entries of absolute value $1$, so $W^*W = I$. The block $(p, q)$ of $W^mAW^{-m}$ is $\omega^{m(p - 1)}A_{pq}\omega^{-m(q - 1)} = \omega^{m(p - q)}A_{pq}$. For an integer $r$,
$$ \sum_{m = 0}^{k - 1} \omega^{mr} = \begin{cases} k & \text{if } k \text{ divides } r , \\ (\omega^{rk} - 1)/(\omega^r - 1) = 0 & \text{otherwise} , \end{cases} $$
since $\omega^{rk} = 1$. For $1 \le p, q \le k$ the number $k$ divides $p - q$ only when $p = q$. So the average has the blocks $A_{pp}$ on the diagonal and $0$ elsewhere.

Let $A \in H_n$. Each $W^mAW^{-m} = W^mA(W^m)^*$ is Hermitian with the eigenvalues of $A$, so the average is Hermitian. Put $f_j(X) = \lambda_1(X) + \dots + \lambda_j(X)$. For $X \in H_n$ and $c \ge 0$ we have $f_j(cX) = cf_j(X)$. So part 1 of @cor:wmin-fan-sum, used $k - 1$ times, gives
$$ f_j(\mathcal{C}(A)) \le \sum_{m = 0}^{k - 1} f_j\Big(\frac1k W^mAW^{-m}\Big) = \frac1k \sum_{m = 0}^{k - 1} f_j(A) = f_j(A) . $$
The traces of $\mathcal{C}(A)$ and $A$ agree, so $\lambda(\mathcal{C}(A)) \prec \lambda(A)$.
:::

Since $W^k = I$, the matrices $I, W, \dots, W^{k - 1}$ form a group, and the pinching is the average of $A$ over this group. For blocks of size $1$ the proposition gives Schur's theorem again: the eigenvalues of $\operatorname{diag}(a_{11}, \dots, a_{nn})$ are the diagonal entries.

## An example with two blocks

For $k = 2$ we have $\omega = -1$, so $W = \operatorname{diag}(I_{n_1}, -I_{n_2})$ and $\mathcal{C}(A) = \tfrac12 (A + WAW^*)$. Take
$$ A = \begin{pmatrix} 2 & 1 & 1 & 0 \\ 1 & 2 & 0 & 1 \\ 1 & 0 & 2 & 1 \\ 0 & 1 & 1 & 2 \end{pmatrix} $$
with two blocks of size $2$, as in @fig:shor-pinching. Here $A = 2I + G$, where $G$ is the adjacency matrix of a cycle of length $4$. The vectors $(1, 1, 1, 1)$, $(1, -1, -1, 1)$, $(1, 0, 0, -1)$ and $(0, 1, -1, 0)$ are eigenvectors of $A$, and its eigenvalues are $4, 0, 2, 2$. The pinching consists of two copies of $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, so $\lambda(\mathcal{C}(A)) = (3, 3, 1, 1)$. The partial sums $3, 6, 7, 8$ are at most $4, 6, 8, 8$, as the proposition says.

::: figure fig:shor-pinching {fig=a17-shor-pinching width=0.95}
The matrix $A$ of the example, the conjugate $WAW^*$ with $W = \operatorname{diag}(1, 1, -1, -1)$, and their average $\mathcal{C}(A)$. The two shaded blocks on the diagonal are the same in all three matrices. The entries off the diagonal blocks change sign in $WAW^*$, and they cancel in the average.
:::

With more blocks an average of two conjugates is not enough in general. Take $n = 3$, blocks of size $1$, and $A = \tfrac13 \mathbf{1}\mathbf{1}^T$, of rank $1$. Then $\mathcal{C}(A) = \tfrac13 I$ has rank $3$. An average $tUAU^* + (1 - t)VAV^*$ has rank at most $2$, so it is never $\mathcal{C}(A)$. The proposition uses three conjugates here.

## Averages and majorization

The proof of @prop:shor-pinching used only that $\mathcal{C}(A)$ is an average of unitary conjugates of $A$. For two Hermitian matrices, being such an average is the same as majorization of the eigenvalues.

::: theorem thm:shor-uhlmann (Averages of unitary conjugates) {lean="none: Mathlib has no majorization"}
Let $A, B \in H_n$. Then $\lambda(A) \prec \lambda(B)$ if and only if there are unitary matrices $U_1, \dots, U_m$ and numbers $t_1, \dots, t_m \ge 0$ with $t_1 + \dots + t_m = 1$ and
$$ A = \sum_{i = 1}^m t_iU_iBU_i^* . $$
:::

::: proof
Let $A = \sum_i t_iU_iBU_i^*$. As in the proof of @prop:shor-pinching, part 1 of @cor:wmin-fan-sum gives $f_j(A) \le \sum_i t_if_j(U_iBU_i^*) = f_j(B)$ for each $j$. The traces agree, since $\operatorname{tr}(U_iBU_i^*) = \operatorname{tr} B$ and $\sum_i t_i = 1$. So $\lambda(A) \prec \lambda(B)$.

Conversely, let $a = \lambda(A) \prec b = \lambda(B)$. By part 4 of @thm:majz-hlp, $a = \sum_i t_iP_ib$ with permutation matrices $P_i$, $t_i \ge 0$ and $\sum_i t_i = 1$. For a permutation matrix $P$ we have $\operatorname{diag}(Pb) = P\operatorname{diag}(b)P^T$, so $\operatorname{diag}(a) = \sum_i t_iP_i \operatorname{diag}(b) P_i^T$. By the spectral theorem, $A = V\operatorname{diag}(a)V^*$ and $B = Y\operatorname{diag}(b)Y^*$ with $V$ and $Y$ unitary. Then
$$ A = \sum_i t_i \, VP_i \operatorname{diag}(b) P_i^TV^* = \sum_i t_iU_iBU_i^* , \qquad U_i = VP_iY^* , $$
and each $U_i$ is unitary.
:::

The matrices $D = (|u_{ij}|^2)$ of Schur's theorem are doubly stochastic, but not every doubly stochastic matrix has this form. Take
$$ M = \frac12 \begin{pmatrix} 1 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 1 \end{pmatrix} , $$
which is doubly stochastic. Let $U$ be a $3 \times 3$ matrix with $|u_{ij}|^2 = m_{ij}$. Then $u_{13} = u_{31} = 0$, so in rows $1$ and $3$ of $U$ only the entries of column $2$ can both be nonzero. Their inner product is $\overline{u_{12}}\,u_{32}$, of absolute value $1/2$. So these rows are not orthogonal, and $U$ is not unitary. Thus $M$ is not unistochastic.

::: check chk:shor-pinching
1. Find the pinching of $\begin{pmatrix} 1 & 2 & 3 \\ 2 & 4 & 5 \\ 3 & 5 & 6 \end{pmatrix}$ for the blocks of sizes $1$ and $2$, and the matrix $W$ of the proposition.
2. For $k = 3$, write out $\omega^{m(p - q)}$ for $m = 0, 1, 2$ when $p - q = 1$, and check that the sum is $0$.
3. Write $\operatorname{diag}(2, 1, 0)$ as an average of unitary conjugates of $\operatorname{diag}(3, 0, 0)$.
:::
