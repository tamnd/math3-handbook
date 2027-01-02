---
title: Horn's converse
---

Schur's theorem has a converse: each list $d \prec \lambda$ is the diagonal of a real symmetric matrix with the eigenvalues $\lambda$. The proof starts with $\operatorname{diag}(\lambda)$ and follows the T-transforms of @lem:majz-transfers. A T-transform changes two entries of a list, and a rotation in the plane of two coordinates changes two diagonal entries of a matrix. We do each T-transform with one rotation.

For $j \ne k$ and a real $\theta$, let $R = R_{jk}(\theta)$ be the $n \times n$ matrix that agrees with $I$ except for the four entries
$$ r_{jj} = r_{kk} = \cos \theta , \qquad r_{jk} = -\sin \theta , \qquad r_{kj} = \sin \theta . $$
It is a rotation in the plane of $e_j$ and $e_k$, and it is a real orthogonal matrix.

::: lemma lem:shor-rotation (One rotation) {lean="none: Mathlib has rotations of the plane, but not this statement on the diagonal"}
Let $A$ be a real symmetric $n \times n$ matrix, let $j \ne k$, and let $t$ be a number between $a_{jj}$ and $a_{kk}$. Then for some $\theta \in [0, \pi/2]$ the matrix $B = RAR^T$ with $R = R_{jk}(\theta)$ is real symmetric, has the same eigenvalues as $A$, and has the diagonal entries
$$ b_{jj} = t , \qquad b_{kk} = a_{jj} + a_{kk} - t , \qquad b_{ii} = a_{ii} \quad (i \ne j, k) . $$
:::

::: proof
Since $R^T = R^{-1}$, the matrix $B$ is similar to $A$, so it has the same eigenvalues, and $B^T = RA^TR^T = B$. For $i \ne j, k$ we have $R^Te_i = e_i$, so $b_{ii} = e_i^TRAR^Te_i = e_i^TAe_i = a_{ii}$. Row $j$ of $R$ is $\cos \theta \, e_j^T - \sin \theta \, e_k^T$, so
$$ b_{jj} = g(\theta) = a_{jj} \cos^2 \theta - 2a_{jk} \sin \theta \cos \theta + a_{kk} \sin^2 \theta . $$
The function $g$ is continuous, with $g(0) = a_{jj}$ and $g(\pi/2) = a_{kk}$. By @thm:intermediate-value there is a $\theta \in [0, \pi/2]$ with $g(\theta) = t$. The traces of $A$ and $B$ agree, and so do all diagonal entries except those at $j$ and $k$. So $b_{kk} = a_{jj} + a_{kk} - t$.
:::

The entry $a_{jk}$ can be any real number here. If $a_{jk} \ne 0$, the function $g$ may leave the interval between $a_{jj}$ and $a_{kk}$ for some $\theta$, but it takes each value in this interval.

::: theorem thm:shor-horn (Horn) {lean="none: Mathlib has no majorization"}
Let $d, \lambda \in \mathbb{R}^n$ with $d \prec \lambda$. Then there is a real symmetric $n \times n$ matrix with the diagonal $d$ and the eigenvalues $\lambda_1, \dots, \lambda_n$. It can be taken of the form $Q \operatorname{diag}(\lambda^\downarrow) Q^T$, where $Q$ is a permutation matrix times a product of at most $n - 1$ rotations $R_{jk}(\theta)$.
:::

::: proof
The plan: start with $\operatorname{diag}(\lambda^\downarrow)$ and follow the T-transforms of part 1 of @lem:majz-transfers with one rotation each. At the end, put the diagonal in the order of $d$.

Put $x = d^\downarrow$ and $y = \lambda^\downarrow$. Majorization depends only on the decreasing orders, so $x \prec y$, and both lists are decreasing. If $x = y$, which includes the case $n = 1$, put $A_0 = \operatorname{diag}(y)$ and go to the last paragraph with $r = 0$. Otherwise part 1 of @lem:majz-transfers gives T-transforms $T_1, \dots, T_r$ with $r \le n - 1$ and lists $y^{(m)} = T_m \cdots T_1 y$, with $y^{(0)} = y$ and $y^{(r)} = x$.

We build real symmetric matrices $A_0, \dots, A_r$ with the eigenvalues $y_1, \dots, y_n$ such that $A_m$ has the diagonal $y^{(m)}$. Put $A_0 = \operatorname{diag}(y)$. Let $1 \le m \le r$, and let $T_m = sI + (1 - s)P_{jk}$ with $0 \le s \le 1$. Write $p = y^{(m - 1)}_j$ and $q = y^{(m - 1)}_k$. Then $y^{(m)}$ agrees with $y^{(m - 1)}$ outside $j$ and $k$, and
$$ y^{(m)}_j = sp + (1 - s)q , \qquad y^{(m)}_k = (1 - s)p + sq = p + q - y^{(m)}_j . $$
The number $y^{(m)}_j$ lies between $p$ and $q$, which are the diagonal entries of $A_{m - 1}$ at $j$ and $k$. So @lem:shor-rotation with $t = y^{(m)}_j$ gives a rotation $R_m$ such that $A_m = R_mA_{m - 1}R_m^T$ has the diagonal $y^{(m)}$ and the same eigenvalues as $A_{m - 1}$.

The matrix $A_r = (R_r \cdots R_1) \operatorname{diag}(y) (R_r \cdots R_1)^T$ has the diagonal $x$. The list $d$ is a reordering of $x$, so $d = Px$ for a permutation matrix $P$, with $d_i = x_{\pi(i)}$ for a permutation $\pi$. The matrix $PA_rP^T$ has the entries $(A_r)_{\pi(i)\pi(l)}$, so its diagonal is $d$. It is real symmetric with the same eigenvalues, and $Q = PR_r \cdots R_1$ has the stated form.
:::

With the steps of @lem:majz-transfers the entry $a_{jk}$ in the lemma is in fact always $0$. So $g(\theta) = p \cos^2 \theta + q \sin^2 \theta$ and the rotation acts on the diagonal exactly as $T_m$, with $s = \cos^2 \theta$. Call two places joined when a chain of earlier rotations links them. An entry $a_{jk} \ne 0$ needs $j$ and $k$ joined. Each rotation joins two groups of places and makes one of its two places agree with $x$ for good. So each group has at most one place that differs from $x$. The places $j$ and $k$ of a step both differ from $x$, so they are not joined. The proof above does not need this remark.

The function `Horn` of `examples/A17/schurhorn` carries out this method. Its tests check the two examples below and many random lists $d \prec \lambda$.

## Two examples

Take $\lambda = (3, 1, 0)$ and $d = (2, 1, 1)$. Part 1 of @lem:majz-transfers takes one step, with $j = 1$, $k = 3$ and $\delta = \min(3 - 2, 1 - 0) = 1$. The rotation $R_{13}(\theta)$ with $\cos^2 \theta = 2/3$ gives
$$ A = \begin{pmatrix} 2 & 0 & \sqrt 2 \\ 0 & 1 & 0 \\ \sqrt 2 & 0 & 1 \end{pmatrix} . $$
The block of the places $1$ and $3$ has the trace $3$ and the determinant $0$, so its eigenvalues are $3$ and $0$.

Now take the even list $d = (4/3, 4/3, 4/3)$. One rotation is not enough here, since a rotation of $\operatorname{diag}(3, 1, 0)$ keeps one diagonal entry in $\{3, 1, 0\}$. The method takes two steps, as in @fig:shor-rotation. The first step has $j = 1$, $k = 2$ and $\delta = \min(3 - 4/3, 4/3 - 1) = 1/3$, so it gives the list $(8/3, 4/3, 0)$. The rotation $R_{12}(\theta)$ with $3\cos^2 \theta + \sin^2 \theta = 8/3$, that is $\cos^2 \theta = 5/6$, gives
$$ A_1 = \begin{pmatrix} 8/3 & \sqrt 5/3 & 0 \\ \sqrt 5/3 & 4/3 & 0 \\ 0 & 0 & 0 \end{pmatrix} . $$
The second step has $j = 1$, $k = 3$ and $\delta = \min(8/3 - 4/3, 4/3 - 0) = 4/3$. Here $a_{13} = 0$, and $R_{13}(\pi/4)$ gives
$$ A_2 = \begin{pmatrix} 4/3 & \sqrt{10}/6 & 4/3 \\ \sqrt{10}/6 & 4/3 & \sqrt{10}/6 \\ 4/3 & \sqrt{10}/6 & 4/3 \end{pmatrix} . $$
We can check the result directly. Rows $1$ and $3$ agree, so $0$ is an eigenvalue. The trace is $4$, and $\operatorname{tr}(A_2^2)$, the sum of the squares of all entries, is $5 \cdot \tfrac{16}{9} + 4 \cdot \tfrac{10}{36} = 10$. So the other two eigenvalues $\mu, \nu$ have $\mu + \nu = 4$ and $\mu^2 + \nu^2 = 10$, and they are $3$ and $1$.

::: figure fig:shor-rotation {fig=a17-shor-rotation width=0.95}
The two steps of the method for the eigenvalues $3, 1, 0$ and the diagonal $(4/3, 4/3, 4/3)$. Left: under $R_{12}(\theta)$ the entries $(1, 1)$ and $(2, 2)$ move from $3$ and $1$ toward $1$ and $3$, and the entry $(1, 1)$ reaches $8/3$ where $\cos^2 \theta = 5/6$. Right: under $R_{13}(\theta)$ the entries $(1, 1)$ and $(3, 3)$ move from $8/3$ and $0$, and they meet at $4/3$ where $\theta = \pi/4$. The entries that the rotation does not touch stay constant.
:::

## All diagonals

Schur's theorem and Horn's theorem together describe all diagonals at once.

::: corollary cor:shor-image (The set of all diagonals) {lean="none: Mathlib has no majorization"}
Let $\lambda \in \mathbb{R}^n$. The diagonals of the Hermitian matrices with the eigenvalues $\lambda_1, \dots, \lambda_n$ are exactly the lists $d \prec \lambda$. These are the points of the convex hull of the permutations of $\lambda$, that is, the averages of these permutations with weights $\ge 0$ and the sum $1$. The real symmetric matrices with these eigenvalues give the same set of diagonals.
:::

::: proof
Let $D_{\mathbb{C}}$ and $D_{\mathbb{R}}$ be the sets of the diagonals of the Hermitian and of the real symmetric matrices with these eigenvalues. Let $M$ be the set of the lists $d \prec \lambda$. Each real symmetric matrix is Hermitian, so $D_{\mathbb{R}} \subseteq D_{\mathbb{C}}$. @thm:shor-schur gives $D_{\mathbb{C}} \subseteq M$, and @thm:shor-horn gives $M \subseteq D_{\mathbb{R}}$. So the three sets are equal. By part 4 of @thm:majz-hlp, $M$ is the convex hull of the lists $P\lambda$ with $P$ a permutation matrix.
:::

So the set of all diagonals is the permutahedron of $\lambda$, as in @sec:majz-equivalences, and @fig:shor-hexagon shows it for $\lambda = (3, 1, 0)$. Its corners are the diagonals of the diagonal matrices $P \operatorname{diag}(\lambda) P^T$.

The projections are a special case. A Hermitian matrix $P$ is the orthogonal projection onto some subspace of dimension $k$ exactly when its eigenvalues are $1$, $k$ times, and $0$, $n - k$ times. Indeed, for the projection onto a subspace $W$, an orthonormal basis of $W$ followed by one of $W^\perp$ is an eigenbasis with these eigenvalues. Conversely, if $P = \sum_{i \le k} u_iu_i^*$ for an orthonormal eigenbasis $u_1, \dots, u_n$, then $P$ is the projection onto the span of $u_1, \dots, u_k$ by @prop:orth-projection-formula.

::: corollary cor:shor-projection (The diagonal of a projection) {lean="none: Mathlib has orthogonal projections, but no majorization"}
Let $0 \le k \le n$ and $d \in \mathbb{R}^n$. There is an orthogonal projection of rank $k$ on $\mathbb{C}^n$ with the diagonal $d$ if and only if $0 \le d_i \le 1$ for each $i$ and $d_1 + \dots + d_n = k$. The same holds on $\mathbb{R}^n$.
:::

::: proof
Let $e \in \mathbb{R}^n$ have $k$ entries $1$ and $n - k$ entries $0$. By the remark above and @cor:shor-image, we must show that $d \prec e$ exactly when the two conditions hold. If $d \prec e$, then the totals agree, and part 3 of @prop:majz-order puts each $d_i$ between $0$ and $1$. Conversely, let $0 \le d_i \le 1$ and $\sum_i d_i = k$. For $1 \le m \le n$ we have $S_m(d) \le m$, since each entry is at most $1$, and $S_m(d) \le S_n(d) = k$, since the entries are $\ge 0$. So $S_m(d) \le \min(m, k) = S_m(e)$, and $d \prec e$.
:::

For $k = 0$ the conditions force $d = 0$, and the projection is $0$. For $k = n$ they force $d = (1, \dots, 1)$, and the projection is $I$. For $n = 3$ and $k = 2$, the even list $(2/3, 2/3, 2/3)$ is allowed. The projection onto the plane $x_1 + x_2 + x_3 = 0$ is $P = I - \tfrac13 \mathbf{1}\mathbf{1}^T$, and its diagonal is $(2/3, 2/3, 2/3)$.

::: check chk:shor-horn
1. Run the method for $\lambda = (4, 2, 0)$ and $d = (3, 2, 1)$. How many rotations does it take?
2. Show that $\operatorname{diag}(\lambda)$ conjugated by $R_{jk}(\theta)$ has the entry $(\lambda_j - \lambda_k) \sin \theta \cos \theta$ at the place $(j, k)$.
3. Is there a projection of rank $2$ on $\mathbb{C}^4$ with the diagonal $(1, 1/2, 1/2, 0)$? With the diagonal $(1, 1, 1/2, -1/2)$?
:::
