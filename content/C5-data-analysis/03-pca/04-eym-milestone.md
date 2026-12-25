---
title: The Eckart-Young-Mirsky theorem
---

@prop:eym-reconstruction-error says that the first $k$ components reconstruct the data with the error $\lVert X_c - A_k \rVert_F$. A1 proved that no matrix of rank $k$ does better in the Frobenius norm and in the 2-norm (@thm:eckart-young). This section proves the same for every unitarily invariant norm, such as the nuclear norm. The approximation by principal components does not depend on the choice among these norms.

Let $A$ be a real $m \times n$ matrix, $\nu = \min(m, n)$, with the singular values $\sigma_1 \ge \dots \ge \sigma_\nu \ge 0$. Write $\sigma(A) = (\sigma_1(A), \dots, \sigma_\nu(A))$ when the matrix matters, and $\sigma_i(A) = 0$ for $i > \nu$. Let $A_k$ be its truncated SVD of rank $k$ (@eq:svdc-ak). For real matrices, unitary means orthogonal. So a norm is [[unitarily-invariant-norm|unitarily invariant]] when $\lVert Q A Z \rVert = \lVert A \rVert$ for all orthogonal $Q$ and $Z$ (@def:cond-unitarily-invariant). The Schatten and Ky Fan norms of @def:cond-schatten are examples.

## Symmetric gauge functions

::: definition def:eym-symmetric-gauge (Symmetric gauge function)
A function $\Phi : \mathbb{R}^\nu \to \mathbb{R}$ is a **symmetric gauge function** if it is a norm and $\Phi(Px) = \Phi(x)$ and $\Phi(Dx) = \Phi(x)$ for all $x$, every permutation matrix $P$ and every diagonal matrix $D$ with diagonal entries $\pm 1$.
:::

::: lean def:eym-symmetric-gauge
:::

The $p$-norms of vectors are symmetric gauge functions, for $1 \le p \le \infty$. So is the sum of the $j$ largest $\lvert x_i \rvert$. The norm $\lvert x_1 \rvert + 2 \lvert x_2 \rvert$ on $\mathbb{R}^2$ is not one, since a swap of the entries changes it. @fig:eym-gauge draws three unit balls.

::: figure fig:eym-gauge {fig=c5-eym-gauge width=0.55}
The unit balls $\{ x : \Phi(x) \le 1 \}$ in the plane of three symmetric gauge functions: the 1-norm (diamond), the 2-norm (circle) and the max norm (square). They belong to the nuclear, Frobenius and spectral norms of $2 \times 2$ matrices. Each ball is symmetric in the axes and in the diagonals. The point $y = (0.8, 0.6)$ lies on the unit circle, and its shaded box $\lvert x_i \rvert \le \lvert y_i \rvert$ lies inside the circle. The three gauges of $y$ are $1.4$, $1$ and $0.8$.
:::

Each matrix norm of our list is a symmetric gauge function of the singular values. The Frobenius norm is the 2-norm of $\sigma(A)$, the 2-norm is the max norm of $\sigma(A)$, and the nuclear norm is the 1-norm. J. von Neumann proved that this holds for every unitarily invariant norm [@vonneumann1937]. For $x \in \mathbb{R}^\nu$ let $\operatorname{diag}(x)$ be the $m \times n$ matrix with $x_1, \dots, x_\nu$ on the diagonal and zeros elsewhere.

::: proposition prop:eym-ui-gauge (Von Neumann) {lean="none: this library has only the direction from norms to gauge functions, for square matrices"}
Let $\lVert \cdot \rVert$ be a unitarily invariant norm on the real $m \times n$ matrices. Then $\Phi(x) = \lVert \operatorname{diag}(x) \rVert$ is a symmetric gauge function, and
$$ \lVert A \rVert = \Phi(\sigma(A)) \qquad \text{for every } A . $$ {#eq:eym-ui-gauge}
Conversely, for every symmetric gauge function $\Phi$ on $\mathbb{R}^\nu$, the function $A \mapsto \Phi(\sigma(A))$ is a unitarily invariant norm.
:::

::: proof
The map $x \mapsto \operatorname{diag}(x)$ is linear and one to one, so $\Phi$ is a norm. Let $P$ be a permutation matrix of order $\nu$. Let $\tilde P$ be the permutation matrix of order $m$ that acts as $P$ on the first $\nu$ coordinates and fixes the others, and $\tilde P'$ the same of order $n$. Then $\operatorname{diag}(Px) = \tilde P \operatorname{diag}(x) \tilde P'^{\mathsf T}$, and both factors are orthogonal, so $\Phi(Px) = \Phi(x)$.

In the same way, let $D$ be diagonal with entries $\pm 1$, and $\tilde D = \operatorname{diag}(D, I_{m - \nu})$. Then $\operatorname{diag}(Dx) = \tilde D \operatorname{diag}(x)$ with $\tilde D$ orthogonal, so $\Phi(Dx) = \Phi(x)$. Finally, let $A = U \operatorname{diag}(\sigma(A)) V^{\mathsf T}$ be a full SVD, with $U$ and $V$ orthogonal. Then $\lVert A \rVert = \lVert \operatorname{diag}(\sigma(A)) \rVert = \Phi(\sigma(A))$.

For the converse, $\Phi(\sigma(A))$ is unchanged by orthogonal factors, since they do not change $\sigma(A)$. It is positive for $A \ne 0$, and $\sigma(cA) = \lvert c \rvert \sigma(A)$. The triangle inequality is the hard part. It follows from von Neumann's trace inequality @eq:cond-trace-inequality, and @exr:eym-mirsky-gauge asks for the proof.
:::

The converse shows that each symmetric gauge function gives a norm. For the Ky Fan norms C3 proved the triangle inequality directly [@fan1951]. We need two more facts. The first is that a gauge function grows with the absolute values of its entries.

::: proposition prop:eym-gauge-monotone (Monotone gauge)
Let $\Phi$ be a symmetric gauge function on $\mathbb{R}^\nu$. If $\lvert x_i \rvert \le \lvert y_i \rvert$ for $i = 1, \dots, \nu$, then $\Phi(x) \le \Phi(y)$.
:::

::: proof
A change of signs does not change $\Phi$, so we may take $0 \le x_i \le y_i$ for all $i$. We change one entry at a time. Let $x$ and $y$ differ only in entry $i$, with $0 \le x_i \le y_i$; for $y_i = 0$ they are equal. Let $t = x_i / y_i \in [0, 1]$, and let $D_i$ change the sign of entry $i$. Then
$$ x = \frac{1 + t}{2} \, y + \frac{1 - t}{2} \, D_i y , $$
since entry $i$ of the right side is $\frac{1 + t}{2} y_i - \frac{1 - t}{2} y_i = t y_i$ and the other entries are those of $y$. The triangle inequality gives $\Phi(x) \le \frac{1 + t}{2} \Phi(y) + \frac{1 - t}{2} \Phi(D_i y) = \Phi(y)$. In general, go from $y$ to $x$ in $\nu$ such steps, one entry at a time, and $\Phi$ does not increase at any step.
:::

::: lean prop:eym-gauge-monotone
:::

The box in @fig:eym-gauge shows the proposition: all points with $\lvert x_i \rvert \le \lvert y_i \rvert$ lie in the 2-norm ball that has $y$ on its boundary. The proof uses the norm property and the change of signs only. The second fact is a form of Weyl's inequality.

## The milestone

Let $\operatorname{rank} B \le k$, so $\sigma_{k+1}(B) = 0$. Weyl's inequality @lem:weyl-singular with $X = A - B$, $Y = B$ and $j = k + 1$ gives $\sigma_{i+k}(A) \le \sigma_i(A - B) + \sigma_{k+1}(B)$. So
$$ \sigma_i(A - B) \ge \sigma_{i+k}(A) , \qquad i = 1, \dots, \nu . $$ {#eq:eym-weyl-shift}
A matrix of rank $k$ can remove at most $k$ singular values. The $i$-th singular value of what remains is at least $\sigma_{i+k}(A)$.

::: theorem thm:eym-mirsky-approximation (The Eckart-Young-Mirsky theorem) {lean="none: this library has only the error of the truncated matrix, not that it is the least error"}
Let $A$ be a real $m \times n$ matrix and $0 \le k < \nu$. For every unitarily invariant norm with the gauge function $\Phi$ and every $m \times n$ matrix $B$ with $\operatorname{rank} B \le k$,
$$ \lVert A - B \rVert \ge \lVert A - A_k \rVert = \Phi(\sigma_{k+1}, \dots, \sigma_\nu, 0, \dots, 0) . $$ {#eq:eym-mirsky}
:::

::: proof
The matrix $A - A_k = \sum_{j > k} \sigma_j u_j v_j^{\mathsf T}$ has the singular values $\sigma_{k+1}, \dots, \sigma_\nu$ and $k$ zeros. So @prop:eym-ui-gauge gives the equality in @eq:eym-mirsky. Now let $\operatorname{rank} B \le k$. By @eq:eym-weyl-shift, $\sigma_i(A - B) \ge \sigma_{i+k}(A) \ge 0$ for $i = 1, \dots, \nu$, where $\sigma_{i+k}(A) = 0$ for $i + k > \nu$. So the entries of $\sigma(A - B)$ are at least those of $(\sigma_{k+1}, \dots, \sigma_\nu, 0, \dots, 0)$. By @prop:eym-gauge-monotone and @prop:eym-ui-gauge,
$$ \lVert A - B \rVert = \Phi(\sigma(A - B)) \ge \Phi(\sigma_{k+1}, \dots, \sigma_\nu, 0, \dots, 0) = \lVert A - A_k \rVert . $$
:::

This is the **Eckart-Young-Mirsky theorem**. C. Eckart and G. Young proved the Frobenius case in 1936 [@eckart1936], and L. Mirsky proved the general case in 1960 [@mirsky1960]. In words: the best approximation of rank $k$ in every unitarily invariant norm is the truncated SVD, and its error is the norm of the tail $(\sigma_{k+1}, \dots, \sigma_\nu)$ of the singular values. For the max norm of $\sigma$ this is $\sigma_{k+1}$, and for the 2-norm of $\sigma$ it is $(\sigma_{k+1}^2 + \dots + \sigma_\nu^2)^{1/2}$. These are the two cases of @thm:eckart-young, which A1 proved by other means.

The perturbation result of Mirsky, @thm:svdc-mirsky, gives the bound in one line. Put $E = B - A$, so $A + E = B$. Then $\lVert A - B \rVert \ge \lVert \Sigma(A) - \Sigma(B) \rVert$. The diagonal of $\Sigma(A) - \Sigma(B)$ has the entries $\sigma_i(A) - \sigma_i(B)$ for $i \le k$ and $\sigma_i(A)$ for $i > k$. So @prop:eym-gauge-monotone and a permutation give $\lVert A - B \rVert \ge \Phi(\sigma_{k+1}, \dots, \sigma_\nu, 0, \dots, 0)$. Both proofs rest on the same idea: the singular values move by no more than the norm of the change.

## Two corollaries

::: corollary cor:eym-ky-fan (Ky Fan norms) {lean="none: Mathlib has no singular value decomposition of a rectangular matrix, so no Ky Fan norms and no Eckart-Young theorem"}
For $1 \le j \le \nu$ and $0 \le k < \nu$,
$$ \min_{\operatorname{rank} B \le k} \lVert A - B \rVert_{(j)} = \sigma_{k+1} + \sigma_{k+2} + \dots + \sigma_{k+j} , $$
where $\sigma_i = 0$ for $i > \nu$.
:::

::: proof
The Ky Fan $j$-norm is $\Phi(\sigma(A))$ for $\Phi(x)$ the sum of the $j$ largest $\lvert x_i \rvert$. This $\Phi$ is a symmetric gauge function, and @thm:eym-mirsky-approximation applies. The $j$ largest entries of $(\sigma_{k+1}, \dots, \sigma_\nu, 0, \dots, 0)$ are $\sigma_{k+1}, \dots, \sigma_{k+j}$.
:::

::: corollary cor:eym-nuclear (Nuclear and Schatten norms) {lean="none: Mathlib has no singular value decomposition of a rectangular matrix, so no nuclear or Schatten norms"}
For $0 \le k < \nu$ and $1 \le p < \infty$,
$$ \min_{\operatorname{rank} B \le k} \lVert A - B \rVert_* = \sum_{j > k} \sigma_j , \qquad \min_{\operatorname{rank} B \le k} \lVert A - B \rVert_{S_p} = \Bigl( \sum_{j > k} \sigma_j^p \Bigr)^{1/p} . $$ {#eq:eym-nuclear}
:::

::: proof
The Schatten $p$-norm is the $p$-norm of $\sigma(A)$, a symmetric gauge function, and the nuclear norm $\lVert A \rVert_*$ is the case $p = 1$. Apply @thm:eym-mirsky-approximation.
:::

## Uniqueness in the Frobenius norm

The minimizer need not be unique. For $A = \operatorname{diag}(2, 1)$ and $k = 1$, every $B = \operatorname{diag}(b, 0)$ with $1 \le b \le 3$ has $\lVert A - B \rVert_2 = 1$, the least value (@exr:eym-two-norm-unique). If $\sigma_k = \sigma_{k+1}$, the truncated SVD itself is not unique. In the Frobenius norm these are the only failures.

::: theorem thm:eym-frobenius-unique (Uniqueness in the Frobenius norm) {lean="none: Mathlib has no singular value decomposition of a rectangular matrix, so no truncation A_k and no Eckart-Young theorem"}
Let $1 \le k < \nu$ and $\sigma_k > \sigma_{k+1}$. If $\operatorname{rank} B \le k$ and $\lVert A - B \rVert_F = \lVert A - A_k \rVert_F$, then $B = A_k$.
:::

::: proof
The column space of $B$ has dimension at most $k \le m$. Let $P$ be the orthogonal projector of rank $k$ onto a subspace of $\mathbb{R}^m$ of dimension $k$ that contains it, so $PB = B$. Write $A - B = (I - P) A + (PA - B)$. Since $(I - P)(PA - B) = 0$, the two terms are orthogonal in the trace inner product, and
$$ \lVert A - B \rVert_F^2 = \lVert (I - P) A \rVert_F^2 + \lVert PA - B \rVert_F^2 \ge \lVert A \rVert_F^2 - \lVert PA \rVert_F^2 . $$ {#eq:eym-pythagoras}
Let $u_1, \dots, u_m$ be the left singular vectors of a full SVD, with $\sigma_j = 0$ for $j > \nu$. Then $\lVert PA \rVert_F^2 = \operatorname{tr}(P A A^{\mathsf T}) = \sum_j \sigma_j^2 w_j$ with $w_j = \lVert P u_j \rVert^2 \in [0, 1]$ and $\sum_j w_j = \operatorname{tr} P = k$. So $\sum_{j \le k} (w_j - 1) = - \sum_{j > k} w_j$, and
$$ \sum_j \sigma_j^2 w_j - \sum_{j \le k} \sigma_j^2 \le \sigma_k^2 \sum_{j \le k} (w_j - 1) + \sigma_{k+1}^2 \sum_{j > k} w_j = (\sigma_{k+1}^2 - \sigma_k^2) \sum_{j > k} w_j \le 0 . $$
With @eq:eym-pythagoras this gives $\lVert A - B \rVert_F^2 \ge \sum_{j > k} \sigma_j^2 = \lVert A - A_k \rVert_F^2$. Equality holds by assumption, so equality holds in every step. Since $\sigma_{k+1}^2 < \sigma_k^2$, this forces $w_j = 0$ for $j > k$, and then $w_j = 1$ for $j \le k$. So $P u_j = u_j$ for $j \le k$, and $P = U_k U_k^{\mathsf T}$. Equality in @eq:eym-pythagoras also gives $B = PA = U_k U_k^{\mathsf T} A = A_k$.
:::

The proof gives the Frobenius case of @thm:eym-mirsky-approximation once more, by a route that does not use Weyl's inequality. For the principal components it says this. If $\lambda_k > \lambda_{k+1}$, the reconstruction from the first $k$ components is the only best reconstruction from $k$ dimensions.

## A check on the digits

@fig:eym-tail tests @thm:eym-mirsky-approximation on the centred digits $A = X_c$, a $1797 \times 64$ matrix with $\lVert A \rVert_F = 1469.37$ and $\sigma_1 = 567.01$. For each $k$ the program forms $A - A_k$, computes its norms from the matrix, and compares them with the tails of the singular values. They agree to within $10^{-9}$ relative to $\lVert A \rVert_F$.

::: figure fig:eym-tail {fig=c5-eym-tail width=0.9}
The errors of the truncated SVD $A_k$ of the centred digits $A = X_c$ for $k = 0, \dots, 40$. The dots are $\lVert A - A_k \rVert_F$ (upper) and $\lVert A - A_k \rVert_2$ (lower), computed from the matrix $A - A_k$. The curves are the tails $(\sum_{j > k} \sigma_j^2)^{1/2}$ and $\sigma_{k+1}$. The Frobenius error is 1355.57, 991.19, 751.79 and 477.71 at $k = 1, 5, 10$ and 20, and the 2-norm error is 542.25, 325.82, 226.32 and 138.58.
:::

At $k = 13$, the count of @sec:eym-choose for 80 percent, the three errors are
$$ \lVert A - A_{13} \rVert_2 = \sigma_{14} = 195.70 , \qquad \lVert A - A_{13} \rVert_F = 652.35 , \qquad \lVert A - A_{13} \rVert_* = 3696.86 . $$
The relative Frobenius error is $652.35 / 1469.37 = 0.4440$, and $1 - 0.4440^2 = 0.8029$ is the share 80.29 percent of @sec:eym-choose. The test `TestEckartYoungTails` checks the three norms against the tails for $k = 1, 2, 5, 10, 13, 20$ and 29, to $10^{-10}$ relative to the norm of the tail. The error in the 2-norm falls more slowly than in the Frobenius norm. A rank of 13 removes the largest directions, but each remaining direction still carries up to $\sigma_{14}$.

::: check chk:eym-milestone
1. Let $A = \operatorname{diag}(4, 2, 1)$. Find the least error of an approximation of rank 1 in the 2-norm, the Frobenius norm and the nuclear norm.
2. Is $\Phi(x) = \max(\lvert x_1 \rvert, \lvert x_2 \rvert) + \lvert x_1 + x_2 \rvert$ a symmetric gauge function on $\mathbb{R}^2$?
3. Why does @thm:eym-frobenius-unique fail for $A = I_2$ and $k = 1$?
:::
