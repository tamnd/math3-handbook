---
title: Golub-Kahan bidiagonalization
---

The QR algorithm for a symmetric matrix starts by reducing the matrix to tridiagonal form, so that each step costs $O(n)$ flops in place of $O(n^{3})$. The SVD has the same first stage. Orthogonal maps on the two sides do not change the singular values. Golub and Kahan used them to bring $A$ to a form with two diagonals, the **Golub-Kahan bidiagonalization** [@golub1965].

::: definition def:svdc-bidiagonal (Bidiagonal matrix)
A square matrix $B$ is **upper bidiagonal** if $b_{ij} = 0$ unless $j = i$ or $j = i + 1$. We write $d_i = b_{ii}$ for the diagonal and $f_i = b_{i, i + 1}$ for the superdiagonal. The matrix is unreduced if every $f_i$ is nonzero.
:::

::: lean def:svdc-bidiagonal
:::

A [[bidiagonal-matrix|bidiagonal matrix]] of order $n$ has $2n - 1$ numbers that may be nonzero, and its SVD has $n$ singular values. If some $f_i = 0$, then $B$ is block diagonal with two bidiagonal blocks, and the SVD splits into two smaller ones.

## Reflections from both sides

The reduction alternates two kinds of [[householder-reflection|Householder reflections]] (@alg:qrl-householder-qr). A reflection $P_k$ from the left makes column $k$ zero below the diagonal. A reflection $Q_k$ from the right acts on columns $k + 1$ to $n$ and makes row $k$ zero beyond the superdiagonal. It does not touch column $k$, so it keeps the zeros that $P_k$ made.

::: algorithm alg:svdc-bidiagonalize (Golub-Kahan bidiagonalization)
1. for $k = 1, \dots, n$:
2. | $(p_k, \beta_k, d_k) \leftarrow \operatorname{House}(A(k{:}m, k))$; $A(k{:}m, k{+}1{:}n) \leftarrow P_k A(k{:}m, k{+}1{:}n)$
3. | if $k \le n - 2$:
4. | | $(q_k, \gamma_k, f_k) \leftarrow \operatorname{House}(A(k, k{+}1{:}n)^{\mathsf T})$; $A(k{+}1{:}m, k{+}1{:}n) \leftarrow A(k{+}1{:}m, k{+}1{:}n) Q_k$
5. | else if $k = n - 1$: $f_k \leftarrow a_{k, k + 1}$
6. $U \leftarrow P_1 \cdots P_n$ and $V \leftarrow Q_1 \cdots Q_{n - 2}$, from the stored vectors if they are needed
:::

@fig:svdc-bidiagonal-steps shows the reflections one after the other on a $6 \times 4$ matrix.

::: figure fig:svdc-bidiagonal-steps {fig=c3-svdc-bidiagonal-steps width=0.95}
@alg:svdc-bidiagonalize on a $6 \times 4$ matrix. Each panel shows the matrix after one more reflection: $P_1$, $Q_1$, $P_2$, $Q_2$, $P_3$, $P_4$. The entries the reflection changed are shaded (accent), the zeros it made are open and marked 0, the zeros made earlier are open, and the entries it kept are grey.
:::

::: theorem thm:svdc-golub-kahan (Golub-Kahan bidiagonalization) {lean="none: the counts of flops have no model in Lean, and the existence part needs a sequence of Householder reflections, which Mathlib does not have"}
Let $A$ be a real $m \times n$ matrix with $m \ge n$. There are orthogonal matrices $U$ of order $m$ and $V$ of order $n$ with
$$ U^{\mathsf T} A V = \begin{pmatrix} B \\ 0 \end{pmatrix} , $$ {#eq:svdc-gk}
where $B$ is upper bidiagonal of order $n$, and $A$ and $B$ have the same singular values. @alg:svdc-bidiagonalize computes $B$ in $4 m n^{2} - \tfrac43 n^{3}$ flops to leading order. Forming the first $n$ columns of $U$ costs $2 m n^{2} - \tfrac23 n^{3}$ more, and forming $V$ costs $\tfrac43 n^{3}$.
:::

::: proof
Before step $k$, assume that columns $1, \dots, k - 1$ are zero below the diagonal and rows $1, \dots, k - 1$ are zero beyond the superdiagonal. The reflection $P_k$ acts on rows $k$ to $m$, so the earlier rows keep their pattern, and it makes column $k$ zero below row $k$. The columns $1, \dots, k - 1$ have zeros in rows $k$ to $m$, and $P_k$ keeps them. Then $Q_k$ combines columns $k + 1$ to $n$ only. In rows $1, \dots, k - 1$ these columns are zero, and in column $k$ nothing changes. So $Q_k$ keeps the pattern and makes row $k$ zero beyond the superdiagonal. After step $n$ the matrix is $P_n \cdots P_1 A Q_1 \cdots Q_{n - 2}$, which gives @eq:svdc-gk. The singular values agree because $B$ and $A$ differ by orthogonal factors. @exr:svdc-bidiag-cost counts the flops.
:::

The count is twice that of Householder QR (@prop:qrl-householder-cost), since each column and each row costs one reflection. By the argument of @thm:qrl-householder-stable, applied to the reflections on both sides, the computed $B$ is the exact bidiagonal form of $A + \Delta A$ with $\lVert \Delta A \rVert_F$ a modest multiple of $u \lVert A \rVert_F$. So by @thm:svdc-perturbation the first stage changes the singular values by at most that much.

## QR first when the matrix is tall

When $m \gg n$, most of the work in @alg:svdc-bidiagonalize goes into the long left reflections. Chan proposed to compute $A = Q R$ first and to bidiagonalize the triangle $R$ of order $n$ [@chan1982]. Householder QR costs $2 m n^{2} - \tfrac23 n^{3}$ flops, and the bidiagonalization of $R$ costs $\tfrac83 n^{3}$. The total $2 m n^{2} + 2 n^{3}$ is smaller than $4 m n^{2} - \tfrac43 n^{3}$ when $m > \tfrac53 n$ (@exr:svdc-chan). For $m = 10 n$ it is $22 n^{3}$ against $\tfrac{116}{3} n^{3}$.

## Two symmetric matrices with the same information

The matrix $B^{\mathsf T} B$ is symmetric and tridiagonal, with the diagonal entries $d_i^{2} + f_{i - 1}^{2}$ (where $f_0 = 0$) and the off-diagonal entries $d_i f_i$. Its eigenvalues are $\sigma_i^{2}$. The symmetric QR algorithm could run on it, but forming it squares the singular values. A value $\sigma_i < \sqrt{u}\, \sigma_1$ is then below the rounding errors in the entries of size $\sigma_1^{2}$, and it is lost.

The Jordan-Wielandt matrix gives the singular values without squaring. Order the unknowns of $J(B)$ in @eq:svdc-jw as $(v_1, u_1, v_2, u_2, \dots, v_n, u_n)$, writing the coordinates of the two halves alternately. After this symmetric permutation, $J(B)$ becomes the tridiagonal matrix
$$ T_{\mathrm{GK}} = \begin{pmatrix} 0 & d_1 & & & & \\ d_1 & 0 & f_1 & & & \\ & f_1 & 0 & d_2 & & \\ & & d_2 & 0 & \ddots & \\ & & & \ddots & \ddots & d_n \\ & & & & d_n & 0 \end{pmatrix} $$ {#eq:svdc-tgk}
of order $2n$, with zero diagonal and off-diagonal entries $d_1, f_1, d_2, \dots, f_{n - 1}, d_n$. By @prop:svdc-jordan-wielandt its eigenvalues are $\pm \sigma_1, \dots, \pm \sigma_n$. The entries are those of $B$, unsquared. This matrix links the bidiagonal SVD to the Lanczos process: Golub-Kahan bidiagonalization started from a vector is the Lanczos recurrence of Chapter 10 (@eq:arn-lanczos) on $J(A)$.

::: check chk:svdc-bidiagonal
1. How many reflections from the left and from the right does @alg:svdc-bidiagonalize use on a $6 \times 4$ matrix?
2. Write $B^{\mathsf T} B$ for $B$ with $d = (1, 2)$ and $f_1 = 3$.
3. For $m = n$, is QR first worth it?
:::
